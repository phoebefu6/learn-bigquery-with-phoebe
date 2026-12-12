"""Build the CONSTRUCTED Kettle & Co Tea Club BigQuery warehouse files and the cost bench's data file.

Everything here is invented (seeded, reproducible) and labelled constructed. Inputs:
  materials/data/firebase_events_sept.jsonl   from build_firebase_rows.py (the sibling course's rows, unchanged)
  materials/data/events_flat.csv              same rows, params flattened
  materials/data/_bridge_users.csv            which AppsFlyer install each app user came from
  materials/data/appsflyer_installs_sept.csv  the AppsFlyer September installs + reinstalls (learn-appsflyer)
  learn-appsflyer-with-phoebe/materials/data/cost.csv   AppsFlyer cost rows (September copied)

Outputs (materials/data/, all loadable in the BigQuery sandbox; CSV has a header row):
  appsflyer_cost_sept.csv     appsflyer_raw.cost
  kettle_customers.csv        kettle_ops.customers  (Kettle's backend: one row per signed-up customer)
  kettle_orders.csv           kettle_ops.orders     (Kettle's backend: one row per order)
  teaclub_customer.csv        teaclub_mart.customer (one row per real customer, features + October label for b7)
  materials/warehouse-stats.json   per-column logical bytes per row, computed from the rows above with the
                                   documented data type sizes (data-types.txt "size in logical bytes")
  assets/bigquery-bench-data.js    the same object for the browser (json.dumps, never string building)

Run: python3 materials/build_warehouse.py
"""
import csv, json, math, os, random
from collections import Counter, defaultdict
from datetime import datetime

H = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(H)
D = os.path.join(H, "data")
SEED = 20261212
R = random.Random(SEED + 7)
FX_JPY_PER_GBP = 190
AF_COST = os.path.expanduser("~/Documents/Claude_Work/github_repo/learn-appsflyer-with-phoebe/materials/data/cost.csv")
PRICE = {"assam_breakfast_100g": (850, 1800), "sencha_100g": (1100, 2100), "matcha_40g": (1300, 2600),
         "earl_grey_100g": (950, 1900), "autumn_blend_100g": (1050, 2000), "tea_club_monthly": (1400, 2600)}


# ---------- documented logical sizes (data-types.txt, "size in logical bytes"; NULL is 0) ----------
def size(typ, v):
    if v is None or v == "":
        return 0
    if typ in ("STRING", "BYTES"):
        return 2 + len(str(v).encode("utf-8"))
    if typ == "BOOL":
        return 1
    if typ == "NUMERIC":
        return 16
    return 8          # INT64, FLOAT64, DATE, DATETIME, TIME, TIMESTAMP


def avg_cols(rows, schema):
    n = len(rows)
    return [[c, t, round(sum(size(t, r.get(c)) for r in rows) / n, 4)] for c, t in schema]


# ---------- 1. raw Firebase export, nested (analytics_412000042.events_YYYYMMDD) ----------
raw = [json.loads(l) for l in open(os.path.join(D, "firebase_events_sept.jsonl"))]
RAW_LEAVES = [  # leaf path, type (the GA4 export schema's types for these fields)
    ("event_date", "STRING"), ("event_timestamp", "INT64"), ("event_name", "STRING"),
    ("event_params.key", "STRING"), ("event_params.value.string_value", "STRING"),
    ("event_params.value.int_value", "INT64"), ("event_params.value.float_value", "FLOAT64"),
    ("event_params.value.double_value", "FLOAT64"), ("event_bundle_sequence_id", "INT64"),
    ("user_id", "STRING"), ("user_pseudo_id", "STRING"),
    ("privacy_info.analytics_storage", "STRING"), ("privacy_info.ads_storage", "STRING"),
    ("user_properties.key", "STRING"), ("user_properties.value.string_value", "STRING"),
    ("device.category", "STRING"), ("device.operating_system", "STRING"), ("geo.country", "STRING"),
    ("app_info.id", "STRING"), ("app_info.version", "STRING"), ("traffic_source.source", "STRING"),
    ("platform", "STRING"), ("stream_id", "STRING"),
]


def leaf_values(obj, path):
    parts = path.split(".")
    cur = [obj]
    for p in parts:
        nxt = []
        for c in cur:
            if c is None:
                continue
            v = c.get(p) if isinstance(c, dict) else None
            if isinstance(v, list):
                nxt.extend(v)
            elif v is not None:
                nxt.append(v)
        cur = nxt
    return cur


raw_cols = []
for path, typ in RAW_LEAVES:
    tot = sum(size(typ, v) for r in raw for v in leaf_values(r, path))
    raw_cols.append([path, typ, round(tot / len(raw), 4)])

# ---------- 2. the mart's flat events (teaclub_mart.events_flat): deduplicated, QA debug rows removed ----------
flat = [r for r in csv.DictReader(open(os.path.join(D, "events_flat.csv"))) if r["_table"].startswith("events_2")]
seen, mart = set(), []
for r in flat:
    k = tuple(r[c] for c in r if c != "_table")
    if k in seen:
        continue
    seen.add(k)
    if r["debug_mode"] == "1":
        continue
    v = r["value"]
    r["value_gbp"] = "" if v == "" else round(float(v) / (FX_JPY_PER_GBP if r["currency"] == "JPY" else 1), 2)
    r["event_date"] = r["event_date"][:4] + "-" + r["event_date"][4:6] + "-" + r["event_date"][6:]
    mart.append(r)
MART_SCHEMA = [("event_date", "DATE"), ("event_timestamp", "TIMESTAMP"), ("event_name", "STRING"),
               ("user_pseudo_id", "STRING"), ("user_id", "STRING"), ("platform", "STRING"), ("app_version", "STRING"),
               ("country", "STRING"), ("traffic_source", "STRING"), ("transaction_id", "STRING"),
               ("currency", "STRING"), ("value", "FLOAT64"), ("value_gbp", "FLOAT64"), ("item_id", "STRING"),
               ("quantity", "INT64"), ("firebase_exp_3", "STRING")]
mart_cols = avg_cols(mart, MART_SCHEMA)
ev_counts = Counter(r["event_name"] for r in mart)
cluster_shares = [[k, ev_counts[k] / len(mart)] for k in sorted(ev_counts)]

# ---------- 3. AppsFlyer (appsflyer_raw.installs, appsflyer_raw.cost) ----------
inst = list(csv.DictReader(open(os.path.join(D, "appsflyer_installs_sept.csv"))))
INST_SCHEMA = [("appsflyer_id", "STRING"), ("event_name", "STRING"), ("install_time", "TIMESTAMP"),
               ("media_source", "STRING"), ("campaign", "STRING"), ("platform", "STRING"),
               ("country_code", "STRING"), ("customer_user_id", "STRING"), ("install_app_store", "STRING")]
inst_cols = avg_cols(inst, INST_SCHEMA)
cost = [r for r in csv.DictReader(open(AF_COST)) if r["date"].startswith("2026-09")]
with open(os.path.join(D, "appsflyer_cost_sept.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(cost[0].keys()))
    w.writeheader()
    w.writerows(cost)
COST_SCHEMA = [("date", "DATE"), ("media_source", "STRING"), ("campaign", "STRING"), ("cost", "NUMERIC"),
               ("cost_currency", "STRING"), ("clicks", "INT64")]
cost_cols = avg_cols(cost, COST_SCHEMA)

# ---------- 4. Kettle's backend (kettle_ops.customers, kettle_ops.orders) ----------
bridge = list(csv.DictReader(open(os.path.join(D, "_bridge_users.csv"))))
af_by_id = {r["appsflyer_id"]: r for r in inst}
customers = []
for b in bridge:
    if not b["customer_id"]:
        continue
    first = b["signup_t_utc"]
    if not first:   # reinstalls already had an account before September: created in August (constructed)
        first = "2026-08-%02d 12:00:00" % (1 + int(b["user_index"]) % 28)
    customers.append({"customer_id": b["customer_id"], "created_at": first, "platform": b["platform"],
                      "country": b["country"], "appsflyer_id": b["appsflyer_id"],
                      "is_test": "true" if b["debug"] == "1" else "false"})
# one row per customer: the QA test devices share a handful of test accounts, so keep each account's first row
customers.sort(key=lambda r: (r["customer_id"], r["created_at"]))
_seen = set()
customers = [c for c in customers if not (c["customer_id"] in _seen or _seen.add(c["customer_id"]))]
with open(os.path.join(D, "kettle_customers.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(customers[0].keys()))
    w.writeheader()
    w.writerows(customers)
CUST_SCHEMA = [("customer_id", "STRING"), ("created_at", "TIMESTAMP"), ("platform", "STRING"),
               ("country", "STRING"), ("appsflyer_id", "STRING"), ("is_test", "BOOL")]
cust_cols = avg_cols(customers, CUST_SCHEMA)

pid_to_cust = {b["user_pseudo_id"]: b["customer_id"] for b in bridge if b["user_pseudo_id"] and b["customer_id"]}
test_cust = {c["customer_id"] for c in customers if c["is_test"] == "true"}
orders, seen_txn = [], set()
for r in flat:     # the backend records every order once, with its real price, test accounts flagged
    if r["event_name"] != "purchase" or r["transaction_id"] in seen_txn:
        continue
    seen_txn.add(r["transaction_id"])
    cust = r["user_id"] or pid_to_cust.get(r["user_pseudo_id"], "")
    cur = r["currency"] or ("JPY" if r["country"] == "JP" else "GBP")
    q = int(r["quantity"] or 1)
    pence, yen = PRICE[r["item_id"]]
    val = (yen * q) if cur == "JPY" else round(pence * q / 100, 2)
    ts = datetime.utcfromtimestamp(int(r["event_timestamp"]) / 1e6).strftime("%Y-%m-%d %H:%M:%S")
    orders.append({"order_id": r["transaction_id"], "customer_id": cust, "created_at": ts, "currency": cur,
                   "value": val, "value_gbp": round(val / FX_JPY_PER_GBP, 2) if cur == "JPY" else val,
                   "item_id": r["item_id"], "quantity": q, "platform": r["platform"],
                   "is_test": "true" if (r["debug_mode"] == "1" or cust in test_cust) else "false"})
orders.sort(key=lambda r: r["order_id"])
with open(os.path.join(D, "kettle_orders.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(orders[0].keys()))
    w.writeheader()
    w.writerows(orders)
ORD_SCHEMA = [("order_id", "STRING"), ("customer_id", "STRING"), ("created_at", "TIMESTAMP"), ("currency", "STRING"),
              ("value", "NUMERIC"), ("value_gbp", "NUMERIC"), ("item_id", "STRING"), ("quantity", "INT64"),
              ("platform", "STRING"), ("is_test", "BOOL")]
ord_cols = avg_cols(orders, ORD_SCHEMA)

# ---------- 5. the mart customer table + the constructed October label (b7) ----------
agg = defaultdict(Counter)
for r in mart:
    c = r["user_id"] or pid_to_cust.get(r["user_pseudo_id"], "")
    if c:
        agg[c][r["event_name"]] += 1
ordagg = defaultdict(lambda: [0, 0.0, 0])
for o in orders:
    if o["customer_id"] and o["is_test"] == "false":
        a = ordagg[o["customer_id"]]
        a[0] += 1
        a[1] += float(o["value_gbp"])
        a[2] |= 1 if o["item_id"] == "tea_club_monthly" else 0
mc = []
for c in customers:
    if c["is_test"] == "true":
        continue
    a = af_by_id.get(c["appsflyer_id"], {})
    n_ord, rev, sub = ordagg[c["customer_id"]]
    ev = agg[c["customer_id"]]
    days = (datetime(2026, 9, 30, 23, 0) - datetime.strptime(c["created_at"], "%Y-%m-%d %H:%M:%S")).days
    row = {"customer_id": c["customer_id"], "platform": c["platform"], "country": c["country"],
           "media_source": a.get("media_source", "") or ("organic" if a else "web"),
           "campaign": a.get("campaign", ""), "days_since_signup": days, "sessions": ev["session_start"],
           "brew_timer_starts": ev["brew_timer_started"], "reorder_taps": ev["reorder_tapped"],
           "orders_sept": n_ord, "revenue_gbp_sept": round(rev, 2), "is_subscriber": "true" if sub else "false"}
    z = (-2.2 + 0.85 * min(n_ord, 3) + 1.1 * sub + 0.18 * min(ev["brew_timer_started"], 8)
         + 0.7 * (ev["reorder_tapped"] > 0) + 0.05 * min(ev["session_start"], 12) - 0.35 * (c["country"] == "JP"))
    row["reordered_in_october"] = "true" if R.random() < 1 / (1 + math.exp(-z)) else "false"
    mc.append(row)
with open(os.path.join(D, "teaclub_customer.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(mc[0].keys()))
    w.writeheader()
    w.writerows(mc)
MC_SCHEMA = [("customer_id", "STRING"), ("platform", "STRING"), ("country", "STRING"), ("media_source", "STRING"),
             ("campaign", "STRING"), ("days_since_signup", "INT64"), ("sessions", "INT64"),
             ("brew_timer_starts", "INT64"), ("reorder_taps", "INT64"), ("orders_sept", "INT64"),
             ("revenue_gbp_sept", "NUMERIC"), ("is_subscriber", "BOOL"), ("reordered_in_october", "BOOL")]
mc_cols = avg_cols(mc, MC_SCHEMA)

# ---------- 6. materialized view shapes (rows per day, from the constructed rows) ----------
days_in = 30
mv_rev_rows = len({(r["event_date"], r["platform"]) for r in mart if r["event_name"] == "purchase"}) / days_in
mv_ud_rows = len({(r["event_date"], r["user_pseudo_id"], r["event_name"]) for r in mart
                  if r["event_name"] in ("first_open", "session_start")}) / days_in
mv_cd_rows = len({(r["install_time"][:10], r["media_source"], r["campaign"]) for r in inst}) / days_in
mv_cd_bytes = (8 + 2 + sum(len(r["media_source"].encode()) for r in inst) / len(inst)
               + 2 + sum(len(r["campaign"].encode()) for r in inst) / len(inst) + 8 + 16 + 16)

stats = {
    "read": "2026-12-12", "seed": SEED,
    "counts": {"raw_daily_rows": len(raw), "mart_rows": len(mart), "installs_rows": len(inst),
               "cost_rows": len(cost), "customers_rows": len(customers), "orders_rows": len(orders),
               "orders_test": sum(1 for o in orders if o["is_test"] == "true"),
               "orders_no_customer": sum(1 for o in orders if not o["customer_id"]),
               "mart_customer_rows": len(mc), "label_true": sum(1 for r in mc if r["reordered_in_october"] == "true"),
               "mart_dropped_duplicates": len(flat) - len(seen), "mart_dropped_debug": len(seen) - len(mart),
               "ev_counts": dict(sorted(ev_counts.items()))},
    "tables": {
        "raw": {"name": "kettle-teaclub-prod.analytics_412000042.events_*", "sharded": True, "partition": "_TABLE_SUFFIX",
                "cluster": [], "base_rows": len(raw), "cumulative": False, "cols": raw_cols},
        "flat": {"name": "kettle-teaclub-prod.teaclub_mart.events_flat", "sharded": False, "partition": "event_date",
                 "cluster": ["event_name"], "base_rows": len(mart), "cumulative": False, "cols": mart_cols,
                 "cluster_shares": cluster_shares},
        "installs": {"name": "kettle-teaclub-prod.appsflyer_raw.installs", "sharded": False,
                     "partition": "DATE(install_time)", "cluster": ["media_source"], "base_rows": len(inst),
                     "cumulative": False, "cols": inst_cols},
        "cost": {"name": "kettle-teaclub-prod.appsflyer_raw.cost", "sharded": False, "partition": "date",
                 "cluster": [], "base_rows": len(cost), "cumulative": False, "cols": cost_cols},
        "orders": {"name": "kettle-teaclub-prod.kettle_ops.orders", "sharded": False, "partition": "DATE(created_at)",
                   "cluster": ["customer_id"], "base_rows": len(orders), "cumulative": False, "cols": ord_cols},
        "customers": {"name": "kettle-teaclub-prod.kettle_ops.customers", "sharded": False, "partition": None,
                      "cluster": [], "base_rows": len(customers), "cumulative": True, "cols": cust_cols},
        "customer": {"name": "kettle-teaclub-prod.teaclub_mart.customer", "sharded": False, "partition": None,
                     "cluster": [], "base_rows": len(mc), "cumulative": True, "cols": mc_cols},
    },
    "mv": {
        "mv_daily_revenue": {"base": "flat", "rows_per_day": mv_rev_rows, "row_bytes": 8 + (2 + 7) + 8,
                             "base_cols": ["event_date", "event_name", "platform", "value_gbp"]},
        "mv_user_day": {"base": "flat", "rows_per_day": mv_ud_rows, "row_bytes": 8 + (2 + 32) + (2 + 12),
                        "base_cols": ["event_date", "event_name", "user_pseudo_id"]},
        "mv_campaign_daily": {"base": "installs", "rows_per_day": mv_cd_rows, "row_bytes": round(mv_cd_bytes, 4),
                              "base_cols": ["install_time", "media_source", "campaign", "appsflyer_id"]},
    },
}
with open(os.path.join(H, "warehouse-stats.json"), "w") as f:
    json.dump(stats, f, indent=1)
js = ("/* CONSTRUCTED Kettle & Co Tea Club warehouse statistics (seed %d), generated by materials/build_warehouse.py. "
      "Do not edit by hand. */\nvar BQD = %s;\nif (typeof module !== \"undefined\") module.exports = BQD; "
      "else window.BIGQUERY_BENCH_DATA = BQD;\n" % (SEED, json.dumps(stats, separators=(",", ":"))))
with open(os.path.join(ROOT, "assets", "bigquery-bench-data.js"), "w") as f:
    f.write(js)
print(json.dumps(stats["counts"], indent=1))
for k, t in stats["tables"].items():
    print(k, t["base_rows"], "bytes/row", round(sum(c[2] for c in t["cols"]), 2))
print({k: round(v["rows_per_day"], 2) for k, v in stats["mv"].items()})
