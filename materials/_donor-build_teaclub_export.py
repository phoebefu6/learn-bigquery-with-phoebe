"""Build the CONSTRUCTED Kettle & Co Tea Club Google Analytics BigQuery export (September 2026) for the export
validation bench.

Everything here is invented (seeded, reproducible). Field names follow the Google Analytics BigQuery Export schema
(support.google.com/analytics/answer/7029846, read 2026-12-12; digest: materials/sources/digest-export.md 2.6).
The app users are the September 2026 AppsFlyer installs of the sibling course (learn-appsflyer-with-phoebe, its
deduplicated installs report plus its Reinstalls report), copied to materials/data/appsflyer_installs_sept.csv,
so the two courses describe the same people.

Defects are planted on purpose and COUNTED in meta.planted so every check in the bench prints rows found against
rows planted:
  duplicate event rows (the iOS 1.3.0 build re-sends a bundle), debug-mode traffic left in (QA devices, all in the
  experiment variant), consent-denied rows without user_pseudo_id, event_timestamp (UTC) vs event_date (property
  time zone) drift, iOS 1.2.0 purchases without currency and value, and the events_intraday_20260930 table read
  alongside events_20260930.

Outputs
  materials/teaclub-export.json          compact arrays, the one input of bench_ref.py and the node runner
  assets/firebase-bench-data.js          the same object for the browser (json.dumps, never string building)
  materials/data/events_flat.csv         one row per event, params flattened, for DuckDB in b6 / b7
  materials/data/events_sample.json      40 rows in the nested export shape (b6)
  materials/data/appsflyer_installs_sept.csv   the AppsFlyer side for b7

Run: python3 materials/build_teaclub_export.py [--refresh-af]
"""
import csv, json, math, os, random, sys
from datetime import datetime, timedelta, timezone

H = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(H)
SEED = int(os.environ.get("FB_SEED", "20261212"))
R = random.Random(SEED)
TZ = 3600                       # Europe/London, UTC+1 all of September 2026
T0 = datetime(2026, 9, 1, tzinfo=timezone.utc) - timedelta(seconds=TZ)   # local midnight 1 Sept, as UTC
DAYS = 30
END = DAYS * 86400
AF_SRC = os.path.expanduser("~/Documents/Claude_Work/github_repo/learn-appsflyer-with-phoebe/materials/data/installs.csv")
AF_COPY = os.path.join(H, "data", "appsflyer_installs_sept.csv")

EVENTS = ["first_open", "first_visit", "session_start", "sign_up", "trial_start", "add_to_cart", "begin_checkout",
          "purchase", "reorder_tapped", "brew_timer_started"]
EV = {n: i for i, n in enumerate(EVENTS)}
PLATFORMS = ["ANDROID", "IOS", "WEB"]
SOURCES = ["google-play", "(direct)", "kettle_email", "teabox_qr", "brew_buddy_web"]   # constructed traffic_source.source values
ITEMS = [  # item_id, item_name, item_category, GBP pence, JPY
    ("assam_breakfast_100g", "Assam Breakfast tin", "tea", 850, 1800),
    ("sencha_100g", "Sencha tin", "tea", 1100, 2100),
    ("matcha_40g", "Ceremonial Matcha tin", "tea", 1300, 2600),
    ("earl_grey_100g", "Earl Grey tin", "tea", 950, 1900),
    ("autumn_blend_100g", "Autumn Blend tin", "tea", 1050, 2000),
    ("tea_club_monthly", "Tea Club subscription", "subscription", 1400, 2600),
]
HOURS = [1, .5, .3, .2, .2, .4, 1, 2.5, 4, 4, 3.5, 3.5, 4.5, 4.5, 3.5, 3.5, 4, 5, 6, 7, 7.5, 6.5, 4.5, 2.5]
EXP_END_DAY = 28               # experiment ran 1 Sept .. 28 Sept (days 0..27)


def hexid(n=32):
    return "".join(R.choice("0123456789abcdef") for _ in range(n))


def local_sec_in_day():
    h = R.choices(range(24), HOURS)[0]
    return h * 3600 + R.randrange(3600)


def refresh_af():
    rows = list(csv.DictReader(open(AF_SRC)))
    seen, out = set(), []
    for r in rows:
        k = (r["appsflyer_id"], r["install_time"])
        if k in seen:
            continue
        seen.add(k)
        if r["install_time"] >= "2026-09-01" and r["install_time"] < "2026-10-01":
            out.append(r)
    cols = ["appsflyer_id", "event_name", "install_time", "media_source", "campaign", "platform", "country_code",
            "customer_user_id", "install_app_store"]
    os.makedirs(os.path.dirname(AF_COPY), exist_ok=True)
    with open(AF_COPY, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in out:
            w.writerow([r[c] for c in cols])


if "--refresh-af" in sys.argv or not os.path.exists(AF_COPY):
    refresh_af()
AF = list(csv.DictReader(open(AF_COPY)))
AF.sort(key=lambda r: (r["install_time"], r["appsflyer_id"]))

users = []      # [pseudo_id, platform, country, app_version, source, exp_variant, debug, consent, user_id, prev_first_open]
rows = []       # originals: [user_idx, t, event_idx, *extra]; bundle id = 1000 + index after sort
planted = {}
kc_next = [170001]
txn_next = [1]


def new_kc():
    kc_next[0] += R.randrange(1, 9)
    return "KC-%06d" % kc_next[0]


def src_for(ms, plat):
    if ms == "Email":
        return 2
    if ms == "teabox_qr":
        return 3
    return 0 if plat == 0 else 1


def add(u, t, e, *extra):
    rows.append([u, int(t), EV[e]] + list(extra))


def basket(country):
    k = R.choices([1, 2, 3], [6, 3, 1])[0]
    it = R.randrange(5)
    cur = 1 if country == "JP" else 0
    val = (ITEMS[it][4] if cur else ITEMS[it][3]) * k
    return it, k, cur, val


def life(u, plat, country, t_first, is_new, exp_on, ver):
    """Activity of one app or web user from their first moment in the window."""
    d0 = int(t_first // 86400)
    signed = users[u][8] != ""
    days = [d0]
    p_base = 0.46 if plat < 2 else 0.30
    for d in range(d0 + 1, DAYS):
        k = d - d0
        if R.random() < p_base * math.exp(-k / 8.0) + 0.05:
            days.append(d)
    subscribed = False
    for d in days:
        t = d * 86400 + local_sec_in_day() if d != d0 else t_first + R.randrange(5, 50)
        t = min(t, END - 1)
        add(u, t, "session_start")
        tt = t
        if d == d0 and not signed and R.random() < (0.55 if plat < 2 else 0.7):
            tt += R.randrange(30, 600)
            add(u, tt, "sign_up", 0 if plat < 2 else 1)
            users[u][8] = new_kc()
            signed = True
            if R.random() < 0.14:
                tt += R.randrange(20, 300)
                add(u, tt, "trial_start")
        if plat < 2 and R.random() < 0.28:
            tt += R.randrange(10, 900)
            add(u, tt, "brew_timer_started", R.randrange(5))
        if exp_on and plat < 2 and d - d0 >= 2 and d < EXP_END_DAY and R.random() < 0.10:
            tt += R.randrange(10, 300)
            add(u, tt, "reorder_tapped", users[u][5])
        p_cart = (0.20 if plat < 2 else 0.32) * (1.06 if users[u][5] == 1 else 1.0)
        if R.random() < p_cart:
            it, k, cur, val = basket(country)
            tt += R.randrange(20, 600)
            add(u, tt, "add_to_cart", cur, val, it, k)
            if R.random() < 0.62:
                tt += R.randrange(20, 400)
                add(u, tt, "begin_checkout", cur, val, it, k)
                if R.random() < 0.70:
                    tt += R.randrange(20, 300)
                    txn = txn_next[0]; txn_next[0] += 1
                    if plat == 1 and ver == "1.2.0":
                        add(u, tt, "purchase", txn, -1, -1, it, k)
                    else:
                        add(u, tt, "purchase", txn, cur, val, it, k)
        if signed and not subscribed and R.random() < 0.035:
            subscribed = True
            cur = 1 if country == "JP" else 0
            val = ITEMS[5][4] if cur else ITEMS[5][3]
            tt += R.randrange(20, 300)
            txn = txn_next[0]; txn_next[0] += 1
            if plat == 1 and ver == "1.2.0":
                add(u, tt, "purchase", txn, -1, -1, 5, 1)
            else:
                add(u, tt, "purchase", txn, cur, val, 5, 1)


def to_t(local_str):
    dt = datetime.strptime(local_str, "%Y-%m-%d %H:%M:%S")
    return (dt - datetime(2026, 9, 1)).total_seconds()


# ---------- app users: one per AppsFlyer September install or reinstall row ----------
n_denied = 0
for r in AF:
    plat = 0 if r["platform"] == "android" else 1
    reinstall = r["event_name"] == "reinstall"
    consent = 0 if (r["country_code"] == "GB" and R.random() < 0.08) else 1
    ver = "1.3.0"
    if plat == 1 and R.random() < 0.30:
        ver = "1.2.0"
    pid = hexid() if consent else ""
    exp = -1
    if not reinstall and consent:
        exp = R.randrange(2) if R.random() < 0.5 else -1
    users.append([pid, plat, r["country_code"], ver, src_for(r["media_source"], plat), exp, 0, consent,
                  r["customer_user_id"] if reinstall else "", 1 if reinstall else 0])
    u = len(users) - 1
    n_denied += 0 if consent else 1
    t = to_t(r["install_time"]) + R.randrange(1, 40)       # received a few seconds after the first launch
    add(u, t, "first_open", users[u][9])
    life(u, plat, r["country_code"], t, not reinstall, exp >= 0, ver)

# ---------- web companion users (first_visit, never in the experiment) ----------
N_WEB = 150
for i in range(N_WEB):
    d = R.randrange(DAYS)
    t = d * 86400 + local_sec_in_day()
    users.append([hexid(10) + "." + str(1756000000 + R.randrange(2600000)), 2, R.choices(["GB", "JP"], [4, 1])[0],
                  "web", R.choice([2, 4, 4, 1]), -1, 0, 1, "", 0])
    u = len(users) - 1
    add(u, t, "first_visit")
    life(u, 2, users[u][2], t, True, False, "web")

# ---------- QA debug devices: reinstall loops and test purchases, all forced into the variant ----------
N_DEBUG = 6
debug_rows0 = len(rows)
for i in range(N_DEBUG):
    plat = i % 2
    for k in range(R.randrange(5, 9)):          # each reinstall is a new app instance
        users.append([hexid(), plat, "GB", "1.3.0", 1, 1, 1, 1, "KC-100%03d" % (i + 1), k])
        u = len(users) - 1
        d = R.randrange(0, EXP_END_DAY - 1)
        t = d * 86400 + R.randrange(9 * 3600, 18 * 3600)
        add(u, t, "first_open", k)
        add(u, t + 5, "session_start")
        for j in range(R.randrange(2, 5)):
            it, q, cur, val = basket("GB")
            tt = t + 60 * (j + 1)
            add(u, tt, "add_to_cart", cur, val, it, q)
            add(u, tt + 10, "begin_checkout", cur, val, it, q)
            txn = txn_next[0]; txn_next[0] += 1
            add(u, tt + 20, "purchase", txn, cur, val, it, q)
        add(u, t + 400, "reorder_tapped", 1)
planted["debug_rows"] = len(rows) - debug_rows0
planted["debug_instances"] = sum(1 for x in users if x[6])

rows = [x for x in rows if 0 <= x[1] < END]     # the export window: local 1 to 30 September
rows.sort(key=lambda x: (x[1], x[2], x[0]))
for i, x in enumerate(rows):
    x.append(i)          # temporary original index, stripped before writing

# ---------- planted: duplicate rows (the iOS 1.3.0 build re-sends a bundle on a flaky network) ----------
dups = []
for i, x in enumerate(rows):
    u = users[x[0]]
    if u[1] == 1 and u[3] == "1.3.0" and not u[6] and R.random() < 0.07:
        dups.append(i)
planted["duplicate_rows"] = len(dups)
planted["duplicate_purchase_rows"] = sum(1 for i in dups if rows[i][2] == EV["purchase"])
for x in rows:
    x.pop()

# ---------- planted: the intraday table read alongside the daily table for 30 Sept ----------
intra = [i for i, x in enumerate(rows) if x[1] >= 29 * 86400]
planted["intraday_rows"] = len(intra)
# delivered = originals + duplicate copies + intraday copies (the engine materialises them in this order)
DELIV = [(i, 0) for i in range(len(rows))] + [(i, 0) for i in dups] + [(i, 1) for i in intra]

# ---------- counts the checks must find ----------
planted["consent_denied_instances"] = n_denied
planted["consent_denied_rows"] = sum(1 for i, tb in DELIV if users[rows[i][0]][0] == "")
planted["consent_denied_rows_with_user_id"] = 0   # filled below once user_id timing is known
planted["utc_date_differs_rows"] = sum(1 for i, tb in DELIV if ((rows[i][1] - TZ) // 86400) != (rows[i][1] // 86400))
planted["purchase_no_value_rows"] = sum(1 for i, tb in DELIV if rows[i][2] == EV["purchase"] and rows[i][4] == -1)
planted["reinstall_first_opens"] = sum(1 for x in rows if x[2] == EV["first_open"] and x[3] > 0
                                       and not users[x[0]][6])
planted["af_installs"] = sum(1 for r in AF if r["event_name"] == "install")
planted["af_reinstall_rows"] = sum(1 for r in AF if r["event_name"] == "reinstall")

# user_id becomes visible from the sign_up moment (or from the first row for reinstalls that already had one)
signup_t = {}
for x in rows:
    if x[2] == EV["sign_up"] and x[0] not in signup_t:
        signup_t[x[0]] = x[1]
for i, u in enumerate(users):
    if u[8] and i not in signup_t:
        signup_t[i] = -1
planted["consent_denied_rows_with_user_id"] = sum(
    1 for i, tb in DELIV if users[rows[i][0]][0] == "" and rows[i][0] in signup_t and rows[i][1] >= signup_t[rows[i][0]])

D = {
    "meta": {
        "seed": SEED, "window": "events_20260901 .. events_20260930 (+ events_intraday_20260930)",
        "t0_utc": T0.strftime("%Y-%m-%dT%H:%M:%SZ"), "tz_offset_s": TZ, "days": DAYS, "exp_end_day": EXP_END_DAY,
        "property_id": "412000042", "project_id": "kettle-teaclub-prod", "experiment": "firebase_exp_3",
        "fx_jpy_per_gbp": 190, "read": "2026-12-12", "planted": planted,
    },
    "events": EVENTS, "platforms": PLATFORMS, "sources": SOURCES, "items": ITEMS,
    "users": users, "signup_t": [[k, v] for k, v in sorted(signup_t.items())], "rows": rows,
    "dup": dups, "intraday": intra,
}
with open(os.path.join(H, "teaclub-export.json"), "w") as f:
    json.dump(D, f, separators=(",", ":"))
js = ("/* CONSTRUCTED Kettle & Co Tea Club export rows (seed %d), generated by materials/build_teaclub_export.py. "
      "Do not edit by hand. */\nvar D = %s; if (typeof module !== \"undefined\") module.exports = D; "
      "else window.FIREBASE_BENCH_DATA = D;\n" % (SEED, json.dumps(D, separators=(",", ":"))))
with open(os.path.join(ROOT, "assets", "firebase-bench-data.js"), "w") as f:
    f.write(js)

# ---------- flat CSV and nested sample for the Builder sessions ----------
def iso(t):
    return (T0 + timedelta(seconds=t)).strftime("%Y-%m-%d %H:%M:%S")


def micros(x, bid):
    return int((T0 + timedelta(seconds=x[1])).timestamp()) * 1000000 + (bid * 7919) % 1000000


def nested(i, tb):
    x = rows[i]
    bid = 1000 + i
    u = users[x[0]]
    e = EVENTS[x[2]]
    p = []
    if u[6]:
        p.append({"key": "debug_mode", "value": {"int_value": 1}})
    p.append({"key": "ga_session_id", "value": {"int_value": int((T0 + timedelta(seconds=x[1])).timestamp())}})
    if e == "first_open":
        p.append({"key": "previous_first_open_count", "value": {"int_value": x[3]}})
    if e == "sign_up":
        p.append({"key": "method", "value": {"string_value": ["app", "web"][x[3]]}})
    if e in ("add_to_cart", "begin_checkout"):
        p += [{"key": "currency", "value": {"string_value": ["GBP", "JPY"][x[3]]}},
              {"key": "value", "value": {"double_value": x[4] / (100.0 if x[3] == 0 else 1.0)}}]
    if e == "purchase":
        p.append({"key": "transaction_id", "value": {"string_value": "T%06d" % x[3]}})
        if x[4] >= 0:
            p += [{"key": "currency", "value": {"string_value": ["GBP", "JPY"][x[4]]}},
                  {"key": "value", "value": {"double_value": x[5] / (100.0 if x[4] == 0 else 1.0)}}]
    if e == "reorder_tapped":
        p.append({"key": "copy_variant", "value": {"int_value": x[3]}})
    if e == "brew_timer_started":
        p.append({"key": "blend", "value": {"string_value": ITEMS[x[3]][0]}})
    up = []
    if u[5] >= 0:
        up.append({"key": "firebase_exp_3", "value": {"string_value": str(u[5])}})
    if u[0]:
        up.append({"key": "tea_club_tier", "value": {"string_value": "free"}})
    uid = u[8] if (x[0] in signup_t and x[1] >= signup_t[x[0]]) else None
    return {
        "_table": ("events_intraday_" if tb else "events_") + (T0 + timedelta(seconds=x[1] + TZ)).strftime("%Y%m%d"),
        "event_date": (T0 + timedelta(seconds=x[1] + TZ)).strftime("%Y%m%d"),
        "event_timestamp": micros(x, bid), "event_name": e, "event_params": p,
        "event_bundle_sequence_id": bid, "user_id": uid, "user_pseudo_id": u[0] or None,
        "privacy_info": {"analytics_storage": "Yes" if u[7] else "No", "ads_storage": "Yes" if u[7] else "No"},
        "user_properties": up,
        "device": {"category": "mobile" if u[1] < 2 else "desktop", "operating_system": ["Android", "iOS", "Web"][u[1]]},
        "geo": {"country": {"GB": "United Kingdom", "JP": "Japan"}[u[2]]},
        "app_info": None if u[1] == 2 else {"id": "co.kettleandco.teaclub", "version": u[3]},
        "traffic_source": None if tb else {"source": SOURCES[u[4]]},
        "platform": PLATFORMS[u[1]], "stream_id": ["4120000421", "4120000422", "4120000423"][u[1]],
    }


cols = ["_table", "event_date", "event_timestamp", "event_name", "user_pseudo_id", "user_id", "platform", "app_version",
        "country", "traffic_source", "analytics_storage", "debug_mode", "previous_first_open_count", "transaction_id",
        "currency", "value", "item_id", "quantity", "firebase_exp_3", "event_bundle_sequence_id"]
with open(os.path.join(H, "data", "events_flat.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(cols)
    for i, tb in DELIV:
        x = rows[i]
        n = nested(i, tb)
        prm = {q["key"]: list(q["value"].values())[0] for q in n["event_params"]}
        u = users[x[0]]
        item = qty = ""
        if EVENTS[x[2]] in ("add_to_cart", "begin_checkout"):
            item, qty = ITEMS[x[5]][0], x[6]
        if EVENTS[x[2]] == "purchase":
            item, qty = ITEMS[x[6]][0], x[7]
        w.writerow([n["_table"], n["event_date"], n["event_timestamp"], n["event_name"], n["user_pseudo_id"] or "",
                    n["user_id"] or "", n["platform"], u[3], u[2], "" if tb else SOURCES[u[4]],
                    n["privacy_info"]["analytics_storage"], prm.get("debug_mode", ""),
                    prm.get("previous_first_open_count", ""), prm.get("transaction_id", ""), prm.get("currency", ""),
                    prm.get("value", ""), item, qty, str(u[5]) if u[5] >= 0 else "", n["event_bundle_sequence_id"]])
pick = [(i, 0) for i, r in enumerate(rows) if r[2] in (EV["purchase"], EV["first_open"], EV["session_start"])][:30] + \
       [(i, 0) for i, r in enumerate(rows) if users[r[0]][0] == ""][:4] + \
       [(i, 0) for i, r in enumerate(rows) if users[r[0]][6]][:3] + [(i, 1) for i in intra[:3]]
with open(os.path.join(H, "data", "events_sample.json"), "w") as f:
    json.dump([nested(i, tb) for i, tb in pick], f, indent=1)

size = os.path.getsize(os.path.join(ROOT, "assets", "firebase-bench-data.js"))
print("users", len(users), "rows", len(rows), "data.js bytes", size)
print(json.dumps(planted, indent=1))
