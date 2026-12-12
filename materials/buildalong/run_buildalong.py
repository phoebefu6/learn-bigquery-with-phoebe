"""Run every Builder build-along that shows output, LOCALLY, and pin the printed output.

There is no Google Cloud account behind this course build, so nothing here ran in BigQuery. Each step runs the same
logic on the same constructed files in DuckDB (or scikit-learn for b7) and the pages say so, with the dialect
differences named. Bytes-processed numbers are NEVER measured here: where a page shows bytes, they are computed
from BigQuery's documented logical sizes by materials/bench_ref.py and labelled computed.

Run from a scratch directory (outputs land beside this file in outputs/):
  cd <scratch> && python3 <repo>/materials/buildalong/run_buildalong.py
"""
import csv, json, math, os, sys, platform
import duckdb

HERE = os.path.dirname(os.path.abspath(__file__))
MAT = os.path.dirname(HERE)
DATA = os.path.join(MAT, "data")
OUT = os.path.join(HERE, "outputs")
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, MAT)
import bench_ref as B

VER = "Python %s, DuckDB %s" % (platform.python_version(), duckdb.__version__)


def pin(name, lines):
    txt = "# %s\n# tool: %s\n# run: 2026-12-12, from a scratch directory, on materials/data (constructed)\n\n%s\n" % (
        name, VER, "\n".join(lines))
    open(os.path.join(OUT, name + ".txt"), "w").write(txt)
    print(txt)


con = duckdb.connect()
f = lambda n: os.path.join(DATA, n).replace("'", "''")

# ---------- b1: load the Tea Club files (stand-in for bq load / the console's Create table) ----------
con.execute("CREATE TABLE events AS SELECT * FROM read_json('%s', format='newline_delimited')" % f("firebase_events_sept.jsonl"))
con.execute("CREATE TABLE installs AS SELECT * FROM read_csv('%s', header=true, all_varchar=true)" % f("appsflyer_installs_sept.csv"))
con.execute("CREATE TABLE cost AS SELECT * FROM read_csv('%s', header=true)" % f("appsflyer_cost_sept.csv"))
con.execute("CREATE TABLE customers AS SELECT * FROM read_csv('%s', header=true, types={'appsflyer_id': 'VARCHAR'})" % f("kettle_customers.csv"))
con.execute("CREATE TABLE orders AS SELECT * FROM read_csv('%s', header=true, types={'customer_id': 'VARCHAR'})" % f("kettle_orders.csv"))
con.execute("CREATE TABLE customer AS SELECT * FROM read_csv('%s', header=true)" % f("teaclub_customer.csv"))
lines = []
for t, fn in [("events", "firebase_events_sept.jsonl"), ("installs", "appsflyer_installs_sept.csv"),
              ("cost", "appsflyer_cost_sept.csv"), ("customers", "kettle_customers.csv"),
              ("orders", "kettle_orders.csv"), ("customer", "teaclub_customer.csv")]:
    n = con.execute("SELECT COUNT(*) FROM %s" % t).fetchone()[0]
    lines.append("%-10s %7d rows  %9d bytes on disk  (%s)" % (t, n, os.path.getsize(os.path.join(DATA, fn)), fn))
lines.append("")
lines.append("events: top-level columns as DuckDB reads the NDJSON: " + ", ".join(
    r[0] for r in con.execute("DESCRIBE events").fetchall()))
lines.append("events.event_params type: " + con.execute(
    "SELECT column_type FROM (DESCRIBE events) WHERE column_name = 'event_params'").fetchone()[0])
pin("b1_load", lines)

# ---------- b2: what a query costs at September size vs at 18 months (computed, documented sizes) ----------
S = B.S
lines = ["Computed by materials/bench_ref.py from documented logical sizes; not a dry run.", ""]
for label, t, cols in [("SELECT * FROM events_flat", "flat", B.all_cols("flat")),
                       ("SELECT event_date, event_name, platform, value_gbp FROM events_flat", "flat",
                        ["event_date", "event_name", "platform", "value_gbp"]),
                       ("SELECT * FROM events_* (nested export)", "raw", B.all_cols("raw"))]:
    for months in (1, 18):
        rows = B.table_rows(t, months)
        b = rows * B.col_bytes(t, cols)
        bil = B.billed([b])
        lines.append("%-66s months %2d  rows %12s  processed %15s B  billed %6d MB  $%.4f" % (
            label, months, "{:,}".format(int(round(rows))), "{:,}".format(int(round(b))), bil // B.MB,
            bil / B.TIB * B.P["tib"]))
pin("b2_costs", lines)

# ---------- b3: partition layout of the September mart (the build), pruning computed ----------
con.execute("""CREATE TABLE events_flat AS
  SELECT * FROM read_csv('%s', header=true, all_varchar=true)
  WHERE _table LIKE 'events_2%%'""" % f("events_flat.csv"))
lines = []
n_days = con.execute("SELECT COUNT(DISTINCT event_date) FROM events_flat").fetchone()[0]
mn, mx = con.execute("SELECT MIN(cnt), MAX(cnt) FROM (SELECT event_date, COUNT(*) cnt FROM events_flat GROUP BY 1)").fetchone()
lines.append("delivered daily rows: %d in %d day partitions (smallest %d rows, largest %d rows)" % (
    con.execute("SELECT COUNT(*) FROM events_flat").fetchone()[0], n_days, mn, mx))
lines.append("one day (2026-09-15) by event_name, the clustered order:")
for r in con.execute("""SELECT event_name, COUNT(*) FROM events_flat WHERE event_date = '20260915'
                        GROUP BY 1 ORDER BY 1""").fetchall():
    lines.append("  %-20s %4d" % r)
lines.append("")
st = dict(B.DEFAULT)
for r in ("cols", "part", "clus"):
    q = B.query(B.Q[0], r, st)
    lines.append("revenue tile at 18 months, rung %-5s processed %15s B  billed %6d MB" % (
        r, "{:,}".format(int(round(q["processed"]))), q["billed"] // B.MB))
pin("b3_partitions", lines)

# ---------- b4: UNNEST the nested export ----------
lines = []
lines.append("rows in events: %d" % con.execute("SELECT COUNT(*) FROM events").fetchone()[0])
lines.append("event_params elements (CROSS JOIN UNNEST rows): %d" % con.execute(
    "SELECT COUNT(*) FROM events, UNNEST(event_params) AS p").fetchone()[0])
lines.append("rows with an empty user_properties array: %d" % con.execute(
    "SELECT COUNT(*) FROM events WHERE len(user_properties) = 0").fetchone()[0])
lines.append("events kept by CROSS JOIN UNNEST(user_properties): %d" % con.execute(
    "SELECT COUNT(DISTINCT event_bundle_sequence_id) FROM events, UNNEST(user_properties) AS up").fetchone()[0])
lines.append("events kept by LEFT JOIN UNNEST(user_properties) ON TRUE: %d" % con.execute(
    """SELECT COUNT(DISTINCT e.event_bundle_sequence_id) FROM events e
       LEFT JOIN (SELECT event_bundle_sequence_id AS b, UNNEST(user_properties) AS up FROM events) u
       ON u.b = e.event_bundle_sequence_id""").fetchone()[0])
lines.append("")
lines.append("purchase revenue by currency, value read from event_params (scalar subquery per row):")
for r in con.execute("""
    SELECT (SELECT p.value.string_value FROM UNNEST(event_params) AS t(p) WHERE p.key = 'currency') AS currency,
           COUNT(*) AS purchases,
           ROUND(SUM((SELECT p.value.double_value FROM UNNEST(event_params) AS t(p) WHERE p.key = 'value')), 2) AS value
    FROM events WHERE event_name = 'purchase' GROUP BY 1 ORDER BY 1 NULLS LAST""").fetchall():
    lines.append("  %-6s %4d purchases  value %s" % (r[0], r[1], r[2]))
pin("b4_unnest", lines)

# ---------- b5: the revenue tile as a view, and as a pre-aggregated table (what a materialized view stores) ----------
con.execute("""CREATE VIEW v_tile AS
  SELECT event_date, platform, SUM(CAST(NULLIF(value, '') AS DOUBLE) /
         CASE WHEN currency = 'JPY' THEN 190 ELSE 1 END) AS revenue_gbp
  FROM events_flat WHERE event_name = 'purchase' AND COALESCE(debug_mode, '') = '' GROUP BY 1, 2""")
con.execute("CREATE TABLE mv_like AS SELECT * FROM v_tile")
lines = ["view rows: %d; pre-aggregated table rows: %d (one per day and platform with a purchase)" % (
    con.execute("SELECT COUNT(*) FROM v_tile").fetchone()[0], con.execute("SELECT COUNT(*) FROM mv_like").fetchone()[0]),
    "September revenue by platform, GBP (duplicates still in, debug removed, iOS 1.2.0 purchases carry no value):"]
for r in con.execute("SELECT platform, ROUND(SUM(revenue_gbp), 2) FROM mv_like GROUP BY 1 ORDER BY 1").fetchall():
    lines.append("  %-8s %10.2f" % r)
pin("b5_views", lines)

# ---------- b6: one customer table from three sources, join validated ----------
lines = []
q = lambda s: con.execute(s).fetchone()[0]
lines.append("kettle_ops.customers rows: %d (distinct customer_id %d)" % (q("SELECT COUNT(*) FROM customers"),
                                                                       q("SELECT COUNT(DISTINCT customer_id) FROM customers")))
lines.append("customers with an appsflyer_id: %d; matched in appsflyer installs: %d" % (
    q("SELECT COUNT(*) FROM customers WHERE appsflyer_id IS NOT NULL"),
    q("SELECT COUNT(*) FROM customers c JOIN installs i ON i.appsflyer_id = c.appsflyer_id")))
lines.append("customers LEFT JOIN installs: %d rows (fan-out check: must equal customers)" % q(
    "SELECT COUNT(*) FROM customers c LEFT JOIN installs i ON i.appsflyer_id = c.appsflyer_id"))
lines.append("orders: %d (test %d, no customer %d); real orders with a customer: %d" % (
    q("SELECT COUNT(*) FROM orders"), q("SELECT COUNT(*) FROM orders WHERE is_test"),
    q("SELECT COUNT(*) FROM orders WHERE customer_id IS NULL"),
    q("SELECT COUNT(*) FROM orders WHERE NOT is_test AND customer_id IS NOT NULL")))
good = q("SELECT ROUND(SUM(value_gbp), 2) FROM orders WHERE NOT is_test AND customer_id IS NOT NULL")
fan = q("""SELECT ROUND(SUM(o.value_gbp), 2) FROM orders o
           JOIN events_flat e ON e.user_id = o.customer_id AND e.event_name = 'session_start'
           WHERE NOT o.is_test""")
lines.append("revenue from real orders with a customer: GBP %.2f" % good)
lines.append("same SUM after joining orders to every session_start of the customer (the fan-out): GBP %.2f (x%.2f)" % (
    fan, fan / good))
lines.append("")
lines.append("revenue by media_source (customers -> installs -> orders, real orders only):")
for r in con.execute("""SELECT COALESCE(NULLIF(i.media_source, ''), CASE WHEN i.appsflyer_id IS NULL THEN 'web or no install row' ELSE 'organic' END) AS src,
                               COUNT(DISTINCT c.customer_id), COUNT(o.order_id), ROUND(SUM(o.value_gbp), 2)
                        FROM customers c LEFT JOIN installs i ON i.appsflyer_id = c.appsflyer_id
                        JOIN orders o ON o.customer_id = c.customer_id AND NOT o.is_test
                        WHERE NOT c.is_test GROUP BY 1 ORDER BY 4 DESC""").fetchall():
    lines.append("  %-24s customers %4d  orders %4d  GBP %9.2f" % r)
pin("b6_join", lines)

# ---------- b7: a laptop stand-in for CREATE MODEL ... LOGISTIC_REG + ML.EVALUATE ----------
import sklearn
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.metrics import precision_score, recall_score, accuracy_score, f1_score, log_loss, roc_auc_score
import pandas as pd
df = pd.read_csv(os.path.join(DATA, "teaclub_customer.csv"))
y = (df["reordered_in_october"].astype(str).str.lower() == "true").astype(int)
cat = ["platform", "country", "media_source"]
num = ["days_since_signup", "sessions", "brew_timer_starts", "reorder_taps", "orders_sept", "revenue_gbp_sept"]
df["is_subscriber"] = (df["is_subscriber"].astype(str).str.lower() == "true").astype(int)
num.append("is_subscriber")
X = df[cat + num]
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=20261212, stratify=None)
pipe = make_pipeline(ColumnTransformer([("c", OneHotEncoder(handle_unknown="ignore"), cat), ("n", StandardScaler(), num)]),
                     LogisticRegression(max_iter=1000))
pipe.fit(Xtr, ytr)
p = pipe.predict_proba(Xte)[:, 1]
lines = ["scikit-learn %s LogisticRegression (L2, C=1.0, one-hot + standardised), random 80/20 split, seed 20261212" % sklearn.__version__,
         "rows %d (label true %d), train %d, evaluate %d" % (len(df), int(y.sum()), len(Xtr), len(Xte)), ""]
for thr in (0.5, 0.35):
    pr = (p >= thr).astype(int)
    lines.append("threshold %.2f: precision %.3f  recall %.3f  accuracy %.3f  f1_score %.3f  log_loss %.3f  roc_auc %.3f" % (
        thr, precision_score(yte, pr, zero_division=0), recall_score(yte, pr), accuracy_score(yte, pr),
        f1_score(yte, pr), log_loss(yte, p), roc_auc_score(yte, p)))
lines.append("")
lines.append("base rate in the evaluation rows: %.3f (a model that always says 'no' scores accuracy %.3f)" % (
    yte.mean(), 1 - yte.mean()))
pin("b7_model", lines)
