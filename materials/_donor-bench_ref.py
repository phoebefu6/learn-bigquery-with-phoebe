"""Python reference for the export validation bench (learn-firebase-with-phoebe, b8).

Reproduces every number assets/firebase-bench.js prints, from the same constructed rows
(materials/teaclub-export.json). compare-canon.py checks the two BY VALUE.

Definitions (also in the course map section 4; "our definition" where the docs give none):
  delivered rows = originals + duplicate copies (D.dup) + events_intraday_20260930 copies (D.intraday)
  rungs (cumulative): raw, dedup (drop exact copies inside one table), debug (drop rows with debug_mode = 1),
    consent (user-level numerators use only rows that carry a user_pseudo_id), tz (days from event_date, the property time
    zone, instead of the UTC date of event_timestamp), intraday (drop events_intraday_ rows whose day has a daily table)
  user key = user_pseudo_id; a row with no user_pseudo_id is never a user (as COUNT(DISTINCT) ignores NULL), but
    its purchase still counts in event-level revenue. Before the consent rung ARPU divides ALL revenue by identified
    users (the mixed numerator a naive query produces); from the consent rung on it divides identified revenue only
  new users = keys with a first_open whose previous_first_open_count is 0 (app platforms)
  retention day N = cohort users with a session_start on first day + N / cohort users whose first day + N is inside
    the window (our definition)
  revenue = purchase value converted to GBP at the constructed 1 GBP = 190 JPY; ARPU = revenue / active users;
  purchase conversion = cohort users with at least one purchase / cohort users (our definitions)
  A/B readout: users with user property firebase_exp_3 = "0" or "1"; converted = a purchase before 28 Sept
    (local); one-tailed two-proportion z test and a 95% interval on the difference (our arithmetic, following the
    documented framing: frequentist, 0.05, one-tailed)
Run: python3 materials/bench_ref.py [--json]
"""
import json, math, os, sys

H = os.path.dirname(os.path.abspath(__file__))
RUNGS = ["raw", "dedup", "debug", "consent", "tz", "intraday"]
BREAKS = ["web_as_install", "reinstall_as_new", "mix_currency"]
E_FO, E_FV, E_SS, E_PU = 0, 1, 2, 7


def phi(z):
    # Abramowitz and Stegun 7.1.26 for erf, the same steps as the JS engine
    x = abs(z) / math.sqrt(2.0)
    t = 1.0 / (1.0 + 0.3275911 * x)
    y = 1.0 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * math.exp(-x * x)
    return 0.5 * (1.0 + y) if z >= 0 else 0.5 * (1.0 - y)


def delivered(D):
    out = []
    for i in range(len(D["rows"])):
        out.append((i, 0))
    for i in D["dup"]:
        out.append((i, 0))
    for i in D["intraday"]:
        out.append((i, 1))
    return out


def rung_rows(D, L, k):
    users = D["users"]
    seen = set()
    out = []
    for (i, tb) in L:
        r = D["rows"][i]
        if k >= 1:
            if (tb, i) in seen:
                continue
            seen.add((tb, i))
        if k >= 2 and users[r[0]][6] == 1:
            continue
        if k >= 5 and tb == 1:
            continue
        out.append((i, tb))
    return out


def gbp_pence(r, mix):
    cur, val = r[4], r[5]
    if cur < 0:
        return 0.0
    if cur == 0:
        return float(val)
    if mix:
        return float(val) * 100.0
    return float(val) * 100.0 / 190.0


def metrics(D, rows, k, br):
    users = D["users"]
    days = D["meta"]["days"]
    tz = D["meta"]["tz_offset_s"]
    ident = k >= 3

    def day(t):
        return t // 86400 if k >= 4 else (t - tz) // 86400

    def key(u):
        return users[u][0]

    rev_id = 0.0     # revenue on rows that carry a user_pseudo_id
    rev_id_plat = [0.0, 0.0, 0.0]
    rev_id_src = [0.0 for _ in D["sources"]]
    first = {}       # key -> first day (cohort)
    wfirst = {}      # key -> first day of first_visit (web new users, platform table)
    plat_of = {}
    src_of = {}
    sess = {}
    buyers = set()
    active = set()
    n_rows = 0
    n_fo = 0
    n_pu = 0
    rev = 0.0
    per_plat = [[0, 0.0] for _ in range(3)]     # purchases, revenue
    per_src = [[0, 0.0] for _ in range(len(D["sources"]))]
    act_plat = [set(), set(), set()]
    act_src = [set() for _ in D["sources"]]
    for (i, tb) in rows:
        r = D["rows"][i]
        u = r[0]
        e = r[2]
        kk = key(u)
        n_rows += 1
        p = users[u][1]
        s = users[u][4]
        if e == E_FO:
            n_fo += 1
        if e == E_PU:
            n_pu += 1
            g = gbp_pence(r, br.get("mix_currency"))
            rev += g
            per_plat[p][0] += 1
            per_plat[p][1] += g
            per_src[s][0] += 1
            per_src[s][1] += g
        if kk == "":
            continue           # no identifier: never a user (SQL COUNT(DISTINCT) ignores NULL)
        if e == E_PU:
            g = gbp_pence(r, br.get("mix_currency"))
            rev_id += g
            rev_id_plat[p] += g
            rev_id_src[s] += g
        active.add(kk)
        act_plat[p].add(kk)
        act_src[s].add(kk)
        d = day(r[1])
        cohort = (e == E_FO and (r[3] == 0 or br.get("reinstall_as_new"))) or (e == E_FV and br.get("web_as_install"))
        if cohort:
            if kk not in first or d < first[kk]:
                first[kk] = d
            plat_of[kk] = p
            src_of[kk] = s
        if e == E_FV and (kk not in wfirst or d < wfirst[kk]):
            wfirst[kk] = d
        if e == E_SS:
            sess.setdefault(kk, set()).add(d)
        if e == E_PU:
            buyers.add(kk)

    def ret(n, keys, fdict):
        el = 0
        rt = 0
        for kk in keys:
            fd = fdict[kk]
            if fd + n <= days - 1:
                el += 1
                if fd + n in sess.get(kk, ()):
                    rt += 1
        return (100.0 * rt / el) if el else None

    def block(keys, purchases, revenue, revid, act, fdict):
        n = len(keys)
        conv = sum(1 for kk in keys if kk in buyers)
        num = revid if ident else revenue      # consent-aware: user-level numerator from identified rows only
        return {
            "new_users": n, "active_users": len(act), "purchases": purchases, "revenue": revenue,
            "arpu": (num / 100.0 / len(act)) if act else None,
            "conversion": (100.0 * conv / n) if n else None,
            "ret1": ret(1, keys, fdict), "ret7": ret(7, keys, fdict),
        }

    keys = sorted(first)
    head = block(keys, n_pu, rev, rev_id, active, first)
    head["rows"] = n_rows
    head["first_opens"] = n_fo
    plat = []
    for p in range(3):
        ks = [kk for kk in keys if plat_of[kk] == p]
        fd = first
        if p == 2 and not br.get("web_as_install"):
            # web has no first_open: its new users are first_visit users, shown in the platform table only
            ks = sorted(wfirst)
            fd = wfirst
        plat.append(block(ks, per_plat[p][0], per_plat[p][1], rev_id_plat[p], act_plat[p], fd))
    src = []
    for s in range(len(D["sources"])):
        ks = [kk for kk in keys if src_of[kk] == s]
        src.append(block(ks, per_src[s][0], per_src[s][1], rev_id_src[s], act_src[s], first))
    return head, plat, src, first, buyers


def ab(D, rows, k):
    users = D["users"]
    tz = D["meta"]["tz_offset_s"]
    end = D["meta"]["exp_end_day"]

    def day(t):
        return t // 86400 if k >= 4 else (t - tz) // 86400

    grp = {}
    conv = set()
    for (i, tb) in rows:
        r = D["rows"][i]
        u = users[r[0]]
        if u[5] < 0:
            continue
        kk = u[0]
        if kk == "":
            continue
        grp[kk] = u[5]
        if r[2] == E_PU and day(r[1]) < end:
            conv.add(kk)
    n = [0, 0]
    c = [0, 0]
    for kk, v in grp.items():
        n[v] += 1
        if kk in conv:
            c[v] += 1
    r0 = c[0] / n[0]
    r1 = c[1] / n[1]
    pp = (c[0] + c[1]) / (n[0] + n[1])
    se = math.sqrt(pp * (1 - pp) * (1.0 / n[0] + 1.0 / n[1]))
    z = (r1 - r0) / se
    se2 = math.sqrt(r0 * (1 - r0) / n[0] + r1 * (1 - r1) / n[1])
    diff = 100.0 * (r1 - r0)
    return {"n0": n[0], "n1": n[1], "c0": c[0], "c1": c[1], "rate0": 100.0 * r0, "rate1": 100.0 * r1,
            "diff": diff, "z": z, "p": 1.0 - phi(z),
            "lo": diff - 100.0 * 1.959964 * se2, "hi": diff + 100.0 * 1.959964 * se2}


def checks(D, L):
    users = D["users"]
    rows = D["rows"]
    tz = D["meta"]["tz_offset_s"]
    pl = D["meta"]["planted"]
    seen = set()
    dup = 0
    dbg = 0
    den = 0
    den_uid = 0
    utc = 0
    nov = 0
    nov_est = 0
    nov_ios120 = 0
    intra = 0
    signup = {a: b for a, b in D["signup_t"]}
    daily_idx = set(i for (i, tb) in L if tb == 0)
    for (i, tb) in L:
        r = rows[i]
        u = users[r[0]]
        if (tb, i) in seen:
            dup += 1
        seen.add((tb, i))
        if u[6] == 1:
            dbg += 1
        if u[0] == "":
            den += 1
            if r[0] in signup and r[1] >= signup[r[0]]:
                den_uid += 1
        if (r[1] - tz) // 86400 != r[1] // 86400:
            utc += 1
        if r[2] == E_PU and r[4] < 0:
            nov += 1
            it = D["items"][r[6]]
            nov_est += it[3] * r[7]
            if u[1] == 1 and u[3] == "1.2.0":
                nov_ios120 += 1
        if tb == 1 and i in daily_idx:
            intra += 1
    reinst = sum(1 for r in rows if r[2] == E_FO and r[3] > 0 and users[r[0]][6] == 0)
    return [
        {"id": "dup", "found": dup, "planted": pl["duplicate_rows"]},
        {"id": "debug", "found": dbg, "planted": pl["debug_rows"]},
        {"id": "consent", "found": den, "planted": pl["consent_denied_rows"], "with_user_id": den_uid},
        {"id": "tz", "found": utc, "planted": pl["utc_date_differs_rows"]},
        {"id": "novalue", "found": nov, "planted": pl["purchase_no_value_rows"], "ios_120": nov_ios120,
         "est_pence": nov_est},
        {"id": "intraday", "found": intra, "planted": pl["intraday_rows"]},
        {"id": "reinstall", "found": reinst, "planted": pl["af_reinstall_rows"]},
    ]


def gap(D, L):
    users = D["users"]
    rows = D["rows"]
    dupset = set(D["dup"])
    raw_fo = [0, 0]
    parts = {"af": D["meta"]["planted"]["af_installs"], "matched": 0, "reinstall": 0, "debug": 0, "dup": 0,
             "intraday": 0}
    seen = set()
    for (i, tb) in L:
        r = rows[i]
        if r[2] != E_FO:
            continue
        u = users[r[0]]
        raw_fo[u[1]] += 1
        first_copy = (tb, i) not in seen
        seen.add((tb, i))
        if tb == 1:
            parts["intraday"] += 1
        elif not first_copy:
            parts["dup"] += 1
        elif u[6] == 1:
            parts["debug"] += 1
        elif r[3] > 0:
            parts["reinstall"] += 1
        else:
            parts["matched"] += 1
    ident = set(users[rows[i][0]][0] for i in range(len(rows))
                if rows[i][2] == E_FO and rows[i][3] == 0 and users[rows[i][0]][6] == 0 and users[rows[i][0]][0] != "")
    parts["raw_rows"] = raw_fo[0] + raw_fo[1]
    parts["raw_android"] = raw_fo[0]
    parts["raw_ios"] = raw_fo[1]
    parts["identified_new"] = len(ident)
    parts["consent_missing"] = parts["matched"] - len(ident)
    return parts


def changed(a, b):
    n = 0

    def walk(x, y):
        nonlocal n
        if isinstance(x, dict):
            for kk in x:
                walk(x[kk], y[kk])
        elif isinstance(x, list):
            for p, q in zip(x, y):
                walk(p, q)
        else:
            if x != y and not (x is not None and y is not None and abs(x - y) < 1e-9):
                n += 1
    walk(a, b)
    return n


def canon(D):
    L = delivered(D)
    out = {"checks": checks(D, L), "gap": gap(D, L), "ladder": []}
    for k, name in enumerate(RUNGS):
        rows = rung_rows(D, L, k)
        head, plat, src, _, _ = metrics(D, rows, k, {})
        out["ladder"].append({"rung": name, "head": head, "plat": plat, "src": src, "ab": ab(D, rows, k)})
    val = out["ladder"][-1]
    rows5 = rung_rows(D, L, 5)
    out["breaks"] = {}
    for b in BREAKS:
        head, plat, src, _, _ = metrics(D, rows5, 5, {b: True})
        res = {"head": head, "plat": plat, "src": src}
        out["breaks"][b] = {"head": head, "plat": plat, "src": src,
                            "changed": changed({"head": val["head"], "plat": val["plat"], "src": val["src"]}, res)}
    rows0 = rung_rows(D, L, 0)
    head, plat, src, _, _ = metrics(D, rows0, 0, {b: True for b in BREAKS})
    out["anti"] = {"head": head, "plat": plat, "src": src, "ab": ab(D, rows0, 0)}
    return out


if __name__ == "__main__":
    D = json.load(open(os.path.join(H, "teaclub-export.json")))
    C = canon(D)
    if "--json" in sys.argv:
        print(json.dumps(C))
    else:
        for c in C["checks"]:
            print(c)
        print(C["gap"])
        for r in C["ladder"]:
            h = r["head"]
            a = r["ab"]
            print("%-9s rows %5d fo %4d new %4d active %4d pur %4d rev %10.2f arpu %.2f conv %.1f d1 %.1f d7 %.1f | ab %d/%d %.1f vs %.1f diff %.1f p %.3f" % (
                r["rung"], h["rows"], h["first_opens"], h["new_users"], h["active_users"], h["purchases"], h["revenue"] / 100,
                h["arpu"], h["conversion"], h["ret1"], h["ret7"], a["n0"], a["n1"], a["rate0"], a["rate1"], a["diff"], a["p"]))
        for b, v in C["breaks"].items():
            h = v["head"]
            print(b, "changed", v["changed"], "new", h["new_users"], "rev %.2f" % (h["revenue"] / 100), "conv %.1f d7 %.1f" % (h["conversion"], h["ret7"]))
        h = C["anti"]["head"]
        a = C["anti"]["ab"]
        print("anti new", h["new_users"], "rev %.2f" % (h["revenue"] / 100), "ab diff %.1f p %.3f" % (a["diff"], a["p"]))
