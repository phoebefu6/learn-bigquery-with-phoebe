"""Print the bench canon as markdown in the SAME formats the widget prints (paste into official-course-map.md
section 5). Pages quote only these strings."""
import json, subprocess, sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import bench_ref as B
MB, GIB, TIB = B.MB, B.GIB, B.TIB
def usd(v): return "${:,.2f}".format(v)
def usd4(v): return "$%.4f" % v
def by(b):
    if b >= TIB: return "%.2f TiB" % (b / TIB)
    if b >= GIB: return "%.2f GiB" % (b / GIB)
    return "{:,} MB".format(int(round(b / MB)))
c = B.canon()
S = B.S
print("Growth factor G = %.4f a month (month 18 = 2,000 x September)." % c["G"])
print("\nConstructed rows (month 1 = September 2026): " + ", ".join("%s %s rows, %.2f logical bytes a row" % (
    t["name"].split(".", 1)[1], "{:,}".format(t["base_rows"]), sum(x[2] for x in t["cols"])) for t in S["tables"].values()))
st = dict(B.DEFAULT)
print("\nRows at 18 months: " + ", ".join("%s %s" % (k, "{:,}".format(int(round(B.table_rows(k, 18))))) for k in S["tables"]))
print("\n| Rung | Query TiB a month | On-demand | Standard | Enterprise |\n|---|---|---|---|---|")
for i, r in enumerate(B.RUNGS):
    b = c["ladder"][r]
    print("| %d. %s | %.3f TiB | %s | %s | %s |" % (i + 1, B.RUNG_LABEL[r][3:], b["query_tib"] + b["mv_refresh_tib"], usd(b["total_ondemand"]), usd(b["total_standard"]), usd(b["total_enterprise"])))
print("\nPer query (billed per run / cost per run):\n\n| Query | " + " | ".join(B.RUNG_LABEL[r] for r in B.RUNGS) + " |\n|---|" + "---|" * 5)
for i, q in enumerate(B.Q):
    print("| %s | " % q["label"] + " | ".join("%s / %s" % (by(c["ladder"][r]["queries"][i]["billed"]), usd4(c["ladder"][r]["queries"][i]["usd_run"])) for r in B.RUNGS) + " |")
b = c["ladder"]["mv"]
print("\nRung 5 detail: storage %s a month (%.2f GiB active, %.2f GiB long-term); CREATE MODEL %s a month (%.6f TiB); MV refreshes %.3f TiB; slot-hours %.2f." % (
    usd(b["storage_usd"]), b["storage_active_gib"], b["storage_longterm_gib"], usd(b["ondemand_ml_usd"]), b["ml_tib"], b["mv_refresh_tib"], b["slot_hours"]))
print("\nBreaks (each alone, on rung 5):")
base = c["ladder"]["mv"]
for k, v in c["breaks"].items():
    ch = sum(1 for x, y in zip(base["queries"], v["queries"]) for f in ("billed", "usd_run", "month_tib") if abs(x[f] - y[f]) > 1e-12)
    ch += sum(1 for f in ("total_ondemand", "total_standard", "total_enterprise", "query_tib") if abs(base[f] - v[f]) > 1e-12)
    print("- %s: %d results change; on-demand %s -> %s; query bytes a month %.3f -> %.3f TiB; " % (k, ch, usd(base["total_ondemand"]), usd(v["total_ondemand"]), base["query_tib"] + base["mv_refresh_tib"], v["query_tib"] + v["mv_refresh_tib"]) +
          "; ".join("%s %s" % (q["id"], by(q["billed"])) for q in v["queries"]))
a = c["anti"]
print("\nAnti-lever (LIMIT 10 on the revenue tile, rung 2): 10 rows on screen, %s billed per run (%s)." % (by(a["billed"]), usd4(a["usd_run"])))
print("\nLevers (on-demand total):")
for k, v in c["levers"].items():
    print("- %s: " % k + "; ".join("%s %s" % (r, usd(x["total_ondemand"])) + (" (std %s, ent %s)" % (usd(x["total_standard"]), usd(x["total_enterprise"])) if r == "mv" else "") for r, x in v.items()))
q0 = c["ladder"]
print("\na2 mini (revenue tile, 2,880 runs): " + "; ".join("%s %s, %s/run, %.2f TiB a month" % (r, by(q0[r]["queries"][0]["billed"]), usd4(q0[r]["queries"][0]["usd_run"]), q0[r]["queries"][0]["billed"] * 2880 / TIB) for r in B.RUNGS))
