"""Python reference for the Tea Club cost and pruning bench (learn-bigquery-with-phoebe, b8 and the a2 mini bill).

Reads materials/warehouse-stats.json (built by build_warehouse.py) and recomputes EVERY number the browser engine
assets/bigquery-bench.js prints. compare-canon.py checks the two agree value by value.

Documented inputs (read 2026-12-12; digest-cost.md):
  logical bytes per type (data-types.txt), NULL 0; on-demand $6.25 per TiB, first 1 TiB a month free;
  "rounded up to the nearest MB, with a minimum 10 MB data processed per table referenced by the query, and with
  a minimum 10 MB data processed per query" (pricing.txt; MB taken as 2^20 bytes, the same reading as the
  10485760-byte floor in best-practices-costs.txt); CREATE MODEL for built-in models $312.50 per TiB, no free tier;
  storage per GiB-hour: active logical $0.000031507, long-term logical $0.000021918, first 10 GiB free; long-term
  after 90 days unmodified, per partition; editions pay-as-you-go per slot-hour Standard $0.04, Enterprise $0.06,
  autoscale in multiples of 50 slots, 1-minute minimum; Standard cannot create materialized views or run
  BigQuery ML.

Our modelling (labelled on the widget):
  growth: month 1 = the constructed September 2026 rows; every later month is the one before x G, where G is
  chosen so month 18 holds 2,000 x September (G = 2000^(1/17)); 30-day months; 730 hours a month.
  clustering: each day partition sorted by the cluster column and cut into blocks of 50,000 rows; a filter reads
  only the blocks its values touch (BigQuery does not publish its block size; the dry run reports the real bytes).
  editions: every scheduled batch holds 50 autoscaled slots for the 1-minute minimum and finishes inside it.
  materialized views refresh every 60 minutes (refresh_interval_minutes = 60, our setting); each refresh bills
  the new rows of its base columns, at least 10 MB.
Run: python3 materials/bench_ref.py [--json out.json]
"""
import json, math, os, sys

H = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(H, "warehouse-stats.json")))
MB, GIB, TIB = 1 << 20, 1 << 30, 1 << 40
P = {"tib": 6.25, "ml_tib": 312.50, "free_tib": 1.0, "min_mb": 10, "active": 0.000031507, "longterm": 0.000021918,
     "free_gib": 10.0, "hours": 730, "slot": {"standard": 0.04, "enterprise": 0.06}, "slots": 50,
     "block_rows": 50000, "mv_refresh_min": 60, "days": 30, "growth_x": 2000, "growth_months": 18,
     "usd_gbp": 0.80}
G = P["growth_x"] ** (1.0 / (P["growth_months"] - 1))
RUNS = {"5min": 8640, "15min": 2880, "hourly": 720, "daily": 30}
RUNGS = ["star", "cols", "part", "clus", "mv"]
RUNG_LABEL = {"star": "1. SELECT *", "cols": "2. Selected columns", "part": "3. + partition filter",
              "clus": "4. + clustered filter", "mv": "5. + materialized view"}

# The six Tea Club queries. cols: what the query names; days: its date filter; keys: its cluster filter values.
Q = [
    {"id": "tile", "label": "Revenue tile (dashboard)", "sched": "dash", "mv": "mv_daily_revenue",
     "reads": [{"t": "flat", "cols": ["event_date", "event_name", "platform", "value_gbp"], "days": 1,
                "keys": ["purchase"], "bi": True}]},
    {"id": "cohort", "label": "Weekly cohort (dashboard)", "sched": "dash", "mv": "mv_user_day",
     "reads": [{"t": "flat", "cols": ["event_date", "event_name", "user_pseudo_id"], "days": 14,
                "keys": ["first_open", "session_start"], "bi": True}]},
    {"id": "roas", "label": "Campaign ROAS (daily)", "sched": "daily", "mv": "mv_campaign_daily",
     "reads": [{"t": "installs", "cols": ["appsflyer_id", "install_time", "media_source", "campaign"], "days": 30},
               {"t": "cost", "cols": ["date", "media_source", "campaign", "cost"], "days": 30},
               {"t": "orders", "cols": ["customer_id", "created_at", "value_gbp", "is_test"], "days": 30},
               {"t": "customers", "cols": ["customer_id", "appsflyer_id"]}]},
    {"id": "flatten", "label": "Nested event flatten (daily)", "sched": "daily", "mv": None,
     "reads": [{"t": "raw", "cols": ["event_date", "event_name", "user_pseudo_id", "event_params.key",
                                     "event_params.value.string_value", "event_params.value.int_value",
                                     "event_params.value.double_value"], "days": 1, "nested": True}]},
    {"id": "join", "label": "Customer join (daily)", "sched": "daily", "mv": None,
     "reads": [{"t": "customer", "cols": ["customer_id", "platform", "country", "media_source"]},
               {"t": "flat", "cols": ["event_date", "event_name", "user_id", "value_gbp"], "days": 30,
                "keys": ["purchase", "reorder_tapped"]}]},
    {"id": "train", "label": "Reorder model training (weekly)", "sched": "weekly", "mv": None, "ml": True,
     "reads": [{"t": "customer", "cols": ["platform", "country", "media_source", "days_since_signup", "sessions",
                                          "brew_timer_starts", "reorder_taps", "orders_sept", "revenue_gbp_sept",
                                          "is_subscriber", "reordered_in_october"]}]},
]
DEFAULT = {"months": 18, "dash": "15min", "pricing": "ondemand", "longterm": "append", "anti": False}


def month_rows(t, m):
    return S["tables"][t]["base_rows"] * G ** (m - 1)


def table_rows(t, months):
    tot = sum(month_rows(t, m) for m in range(1, months + 1))
    return tot


def col_bytes(t, cols):
    d = {c[0]: c[2] for c in S["tables"][t]["cols"]}
    return sum(d[c] for c in cols)


def all_cols(t):
    return [c[0] for c in S["tables"][t]["cols"]]


def cluster_rows_per_day(t, n, keys):
    """Rows read in one day partition of n rows sorted by the cluster column, blocks of block_rows."""
    shares = S["tables"][t]["cluster_shares"]
    B = P["block_rows"]
    start, ranges = 0.0, []
    for k, s in shares:
        if k in keys:
            ranges.append((start * n, (start + s) * n))
        start += s
    blocks = set()
    for a, b in ranges:
        lo, hi = int(math.floor(a / B)), int(math.floor((b - 1e-9) / B))
        blocks.update(range(lo, hi + 1))
    nblocks = int(math.ceil(n / B))
    rows = 0.0
    for i in blocks:
        rows += B if i < nblocks - 1 else n - B * (nblocks - 1)
    return rows


def read_bytes(rd, rung, st, brk):
    """Bytes one table read processes at a rung (rung order: star, cols, part, clus)."""
    t, months = rd["t"], st["months"]
    tb = S["tables"][t]
    star = rung == "star" or (brk == "nested_star" and rd.get("nested"))
    cols = all_cols(t) if star else rd["cols"]
    cb = col_bytes(t, cols)
    use_part = RUNGS.index(rung) >= 2 and rd.get("days") and brk != "drop_part" and not (brk == "wrap_part" and rd.get("bi"))
    use_clus = RUNGS.index(rung) >= 3 and rd.get("keys") and tb["cluster"]
    if tb["cumulative"]:
        return table_rows(t, months) * cb, table_rows(t, months)
    if use_part:
        n_day = month_rows(t, months) / P["days"]
        days = rd["days"]
        if use_clus:
            rows = days * cluster_rows_per_day(t, n_day, rd["keys"])
        else:
            rows = days * n_day
        return rows * cb, rows
    # no partition pruning: every day of history; clustering still prunes blocks inside each day
    if use_clus:
        rows = sum(P["days"] * cluster_rows_per_day(t, month_rows(t, m) / P["days"], rd["keys"])
                   for m in range(1, months + 1))
    else:
        rows = table_rows(t, months)
    return rows * cb, rows


def billed(per_table_bytes):
    tbl = [max(math.ceil(b / MB), P["min_mb"]) * MB for b in per_table_bytes]
    return max(sum(tbl), P["min_mb"] * MB)


def mv_bytes(q, st):
    mv = S["mv"][q["mv"]]
    rows = mv["rows_per_day"] * (q["reads"][0].get("days") or 1) * (month_rows(mv["base"], st["months"]) /
                                                                    month_rows(mv["base"], 1))
    return rows * mv["row_bytes"]


def mv_refresh_month(q, st):
    """Billed bytes of one month of automatic refreshes for the query's materialized view."""
    mv = S["mv"][q["mv"]]
    per_day = month_rows(mv["base"], st["months"]) / P["days"] * col_bytes(mv["base"], mv["base_cols"])
    n = 24 * 60 // P["mv_refresh_min"]
    one = max(math.ceil(per_day / n / MB), P["min_mb"]) * MB
    return one * n * P["days"]


def affects(q, brk):
    if brk is None:
        return False
    if brk == "drop_part":
        return any(rd.get("days") for rd in q["reads"])
    if brk == "wrap_part":
        return any(rd.get("bi") for rd in q["reads"])
    return any(rd.get("nested") for rd in q["reads"])


def query(q, rung, st, brk=None):
    eff = rung
    if rung == "mv" and not q["mv"]:
        eff = "clus"
    if eff == "mv" and not affects(q, brk):
        b = mv_bytes(q, st)
        return {"processed": b, "billed": billed([b]), "rows_read": None, "mv": True}
    if eff == "mv":
        eff = "clus"     # a break that hits this query's SQL sends it back to its base tables
    parts = [read_bytes(rd, eff, st, brk) for rd in q["reads"]]
    proc = sum(p[0] for p in parts)
    return {"processed": proc, "billed": billed([p[0] for p in parts]), "rows_read": sum(p[1] for p in parts),
            "mv": False}


def runs(q, st):
    return {"dash": RUNS[st["dash"]], "daily": 30, "weekly": 4}[q["sched"]]


def storage_month(st):
    """USD per month for the stored tables (logical billing), and GiB active / long-term."""
    act = lt = 0.0
    for t, tb in S["tables"].items():
        cb = col_bytes(t, all_cols(t))
        if tb["cumulative"]:
            act += table_rows(t, st["months"]) * cb
            continue
        for m in range(1, st["months"] + 1):
            b = month_rows(t, m) * cb
            if st["longterm"] == "append" and st["months"] - m >= 3:
                lt += b
            else:
                act += b
    act_g, lt_g = act / GIB, lt / GIB
    usd = max(act_g - P["free_gib"], 0) * P["active"] * P["hours"] + lt_g * P["longterm"] * P["hours"]
    return usd, act_g, lt_g


def bill(rung, st, brk=None):
    rows = []
    q_tib = ml_tib = mv_tib = 0.0
    for q in Q:
        r = query(q, rung, st, brk)
        n = runs(q, st)
        r.update({"id": q["id"], "runs": n, "usd_run": r["billed"] / TIB * (P["ml_tib"] if q.get("ml") else P["tib"])})
        r["month_tib"] = r["billed"] * n / TIB
        if q.get("ml"):
            ml_tib += r["month_tib"]
        else:
            q_tib += r["month_tib"]
        if r["mv"]:
            mv_tib += mv_refresh_month(q, st) / TIB
        rows.append(r)
    st_usd, act_g, lt_g = storage_month(st)
    od_query = max(q_tib + mv_tib - P["free_tib"], 0) * P["tib"]
    od_ml = ml_tib * P["ml_tib"]
    windows = RUNS[st["dash"]] + 30 + 4
    slot_h = windows * P["slots"] / 60.0
    out = {"queries": rows, "query_tib": q_tib, "mv_refresh_tib": mv_tib, "ml_tib": ml_tib,
           "ondemand_query_usd": od_query, "ondemand_ml_usd": od_ml, "storage_usd": st_usd,
           "storage_active_gib": act_g, "storage_longterm_gib": lt_g, "slot_hours": slot_h,
           "standard_usd": slot_h * P["slot"]["standard"], "enterprise_usd": slot_h * P["slot"]["enterprise"]}
    out["total_ondemand"] = od_query + od_ml + st_usd
    out["total_standard"] = out["standard_usd"] + st_usd
    out["total_enterprise"] = out["enterprise_usd"] + st_usd
    out["total"] = {"ondemand": out["total_ondemand"], "standard": out["total_standard"],
                    "enterprise": out["total_enterprise"]}[st["pricing"]]
    out["standard_blocked"] = [q["id"] for q in Q if q.get("ml")] + ([q["id"] for q in Q if q["mv"]] if rung == "mv" else [])
    return out


def canon():
    st = dict(DEFAULT)
    c = {"G": G, "ladder": {}, "breaks": {}, "levers": {}, "anti": {}}
    for r in RUNGS:
        c["ladder"][r] = bill(r, st)
    for b in ("drop_part", "wrap_part", "nested_star"):
        c["breaks"][b] = bill("mv", st, b)
    for months in (1, 6, 12, 18):
        s2 = dict(st, months=months)
        c["levers"]["months_%d" % months] = {r: bill(r, s2) for r in ("star", "mv")}
    for d in RUNS:
        s2 = dict(st, dash=d)
        c["levers"]["dash_" + d] = {r: bill(r, s2) for r in ("star", "cols", "part", "mv")}
    c["levers"]["rebuild"] = {r: bill(r, dict(st, longterm="rebuild")) for r in ("mv",)}
    # anti-lever: LIMIT 10 on the revenue tile, rung 2 (selected columns, no partition filter)
    a = query(Q[0], "cols", st)
    c["anti"] = {"rows_returned": 10, "billed": a["billed"], "processed": a["processed"],
                 "usd_run": a["billed"] / TIB * P["tib"]}
    return c


if __name__ == "__main__":
    c = canon()
    if "--json" in sys.argv:
        json.dump(c, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
    for r in RUNGS:
        b = c["ladder"][r]
        print("%-24s query %.3f TiB  mv %.3f TiB  ml %.6f TiB  on-demand $%.2f  standard $%.2f  enterprise $%.2f" % (
            RUNG_LABEL[r], b["query_tib"], b["mv_refresh_tib"], b["ml_tib"], b["total_ondemand"],
            b["total_standard"], b["total_enterprise"]))
        for q in b["queries"]:
            print("    %-8s billed %14d B  $%.4f/run  x%-5d %.4f TiB" % (q["id"], q["billed"], q["usd_run"], q["runs"],
                                                                     q["month_tib"]))
    print("storage", round(c["ladder"]["star"]["storage_usd"], 2), "G", round(G, 4))
    for k, b in c["breaks"].items():
        print("break", k, round(b["total_ondemand"], 2))
    print("anti", c["anti"])
