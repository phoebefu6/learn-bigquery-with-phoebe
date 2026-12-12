"""Print the bench canon as markdown (course map section 5) from bench_ref.py, and write it into
official-course-map.md between the section 5 heading and section 6. Pages quote ONLY these values, in these formats.
Run: python3 materials/print-canon.py"""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import bench_ref as B
D = json.load(open(os.path.join(H, "teaclub-export.json")))
C = B.canon(D)
def gbp(p): return "£{:,.2f}".format(p / 100.0)
def gu(v): return "n/a" if v is None else "£%.2f" % v
def pc(v): return "n/a" if v is None else "%.1f%%" % v
def n(v): return "{:,}".format(v)
def pts(v): return "%+.1f pts" % v
L = []
pl = D["meta"]["planted"]
L.append("### 5.1 Rows delivered (constructed, seed %d)\n" % D["meta"]["seed"])
L.append("- %s delivered rows = %s originals + %s duplicate copies + %s copies from `events_intraday_20260930`. %s user rows "
         "(%s app instances from the AppsFlyer September installs and reinstalls, 150 web companion users, %s QA debug instances)." % (
         n(len(D["rows"]) + len(D["dup"]) + len(D["intraday"])), n(len(D["rows"])), n(len(D["dup"])), n(len(D["intraday"])),
         n(len(D["users"])), n(pl["af_installs"] + pl["af_reinstall_rows"]), n(pl["debug_instances"])))
L.append("- Window: daily tables `events_20260901` to `events_20260930`, property time zone Europe/London (UTC+1 all month), "
         "dataset `analytics_412000042`. Constructed rate 1 GBP = 190 JPY. Experiment `firebase_exp_3` ran 1 to 28 September.\n")
L.append("### 5.2 Stage 1 - Validate (found = planted on every check)\n")
L.append("| Check | Found | Planted | Note |\n|---|---|---|---|")
lab = {"dup": "Exact duplicate rows inside one table", "debug": "Rows with debug_mode = 1", "consent": "Rows with no user_pseudo_id",
       "tz": "Rows whose UTC date differs from event_date", "novalue": "purchase rows with no currency and no value",
       "intraday": "Intraday rows the daily table already holds", "reinstall": "Reinstall first_opens (previous_first_open_count above 0)"}
for c in C["checks"]:
    note = ""
    if c["id"] == "consent": note = "%s of them carry a user_id" % n(c["with_user_id"])
    if c["id"] == "novalue": note = "all iOS 1.2.0 (%s); item prices put the missing revenue near %s" % (n(c["ios_120"]), gbp(c["est_pence"]))
    if c["id"] == "dup": note = "%s of them are purchase rows" % n(pl["duplicate_purchase_rows"])
    if c["id"] == "reinstall": note = "AppsFlyer Reinstalls report: %s rows" % n(pl["af_reinstall_rows"])
    L.append("| %s | %s | %s | %s |" % (lab[c["id"]], n(c["found"]), n(c["planted"]), note))
g = C["gap"]
L.append("\nfirst_open against AppsFlyer (September, Android + iOS): AppsFlyer installs %s + reinstalls %s + QA debug %s + duplicate rows %s + "
         "intraday copies %s = first_open rows as delivered %s (Android %s, iOS %s). Matched installs counted as distinct user_pseudo_id: %s "
         "(%s first launches carry no identifier).\n" % (n(g["af"]), n(g["reinstall"]), n(g["debug"]), n(g["dup"]), n(g["intraday"]),
         n(g["raw_rows"]), n(g["raw_android"]), n(g["raw_ios"]), n(g["identified_new"]), n(g["consent_missing"])))
L.append("### 5.3 Stage 2 - the ladder\n")
L.append("| Rung | Rows | first_open rows | New users | Active users | Day 1 | Day 7 | Purchase conversion | Purchases | Revenue | ARPU |\n|---|---|---|---|---|---|---|---|---|---|---|")
names = {"raw": "1. Rows as delivered", "dedup": "2. Deduplicated", "debug": "3. Debug traffic removed", "consent": "4. Consent-aware",
         "tz": "5. Time zone aligned", "intraday": "6. Intraday de-overlapped"}
for r in C["ladder"]:
    h = r["head"]
    L.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (names[r["rung"]], n(h["rows"]), n(h["first_opens"]), n(h["new_users"]),
             n(h["active_users"]), pc(h["ret1"]), pc(h["ret7"]), pc(h["conversion"]), n(h["purchases"]), gbp(h["revenue"]), gu(h["arpu"])))
h = C["anti"]["head"]
L.append("| Anti-lever (count every row, skip validation) | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (n(h["rows"]), n(h["first_opens"]),
         n(h["new_users"]), n(h["active_users"]), pc(h["ret1"]), pc(h["ret7"]), pc(h["conversion"]), n(h["purchases"]), gbp(h["revenue"]), gu(h["arpu"])))
for idx, title in ((0, "rung 1 (raw)"), (5, "rung 6 (validated)")):
    r = C["ladder"][idx]
    L.append("\nBy platform, %s:\n\n| Platform | New users | Day 7 | Purchase conversion | Purchases | Revenue | ARPU |\n|---|---|---|---|---|---|---|" % title)
    for i, a in enumerate(r["plat"]):
        L.append("| %s | %s | %s | %s | %s | %s | %s |" % (["Android", "iOS", "Web (first_visit users)"][i], n(a["new_users"]), pc(a["ret7"]),
                 pc(a["conversion"]), n(a["purchases"]), gbp(a["revenue"]), gu(a["arpu"])))
r = C["ladder"][5]
L.append("\nBy traffic_source.source (constructed values), rung 6:\n\n| Source | New users | Day 7 | Purchase conversion | Revenue |\n|---|---|---|---|---|")
for i, a in enumerate(r["src"]):
    L.append("| `%s` | %s | %s | %s | %s |" % (D["sources"][i], n(a["new_users"]), pc(a["ret7"]), pc(a["conversion"]), gbp(a["revenue"])))
L.append("\n### 5.4 Break buttons (each alone, on rung 6)\n")
bl = {"web_as_install": "Count web first_visit as installs", "reinstall_as_new": "Count reinstalls as new users", "mix_currency": "Add JPY values as if they were GBP"}
for b, v in C["breaks"].items():
    h = v["head"]
    L.append("- **%s**: %d results change. New users %s, day 1 %s, day 7 %s, purchase conversion %s, revenue %s, ARPU %s." % (
        bl[b], v["changed"], n(h["new_users"]), pc(h["ret1"]), pc(h["ret7"]), pc(h["conversion"]), gbp(h["revenue"]), gu(h["arpu"])))
L.append("\n### 5.5 Stage 3 - A/B readout (`firebase_exp_3`, goal: a purchase before 28 September)\n")
L.append("| Rung | Baseline | Variant | Difference | One-tailed p | 95% interval |\n|---|---|---|---|---|---|")
for r in C["ladder"]:
    a = r["ab"]
    L.append("| %s | %s (%s of %s) | %s (%s of %s) | %s | %.3f | %+.1f to %+.1f pts |" % (names[r["rung"]], pc(a["rate0"]), n(a["c0"]), n(a["n0"]),
             pc(a["rate1"]), n(a["c1"]), n(a["n1"]), pts(a["diff"]), a["p"], a["lo"], a["hi"]))
raw, val = C["ladder"][0], C["ladder"][5]
L.append("\nTwo-number headline: as delivered the variant wins by %s (p %.3f); validated it is %s (p %.3f), no winner. "
         "Revenue as delivered %s, with the anti-lever %s, validated %s. The %d QA debug instances were all in the variant and every one bought something.\n" % (
         pts(raw["ab"]["diff"]), raw["ab"]["p"], pts(val["ab"]["diff"]), val["ab"]["p"], gbp(raw["head"]["revenue"]), gbp(C["anti"]["head"]["revenue"]),
         gbp(val["head"]["revenue"]), raw["ab"]["n1"] - val["ab"]["n1"]))
text = "\n".join(L)
print(text)
p = os.path.join(H, "official-course-map.md")
m = open(p).read()
m = re.sub(r"(## 5\. Bench canon\n\n).*?(\n## 6\.)", lambda mm: mm.group(1) + text + "\n" + mm.group(2), m, flags=re.S)
open(p, "w").write(m)
