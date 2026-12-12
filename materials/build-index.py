"""Writes index.html. Session cards, paths and the knowledge map data come from one list;
the map data is serialised with json.dumps (never an f-string). Run: python3 materials/build-index.py"""
import json, os, sys, html
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STYLE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "index-style.txt")).read()

LEADER = [
  ("a1-what-you-are-paying-for.html", "🧾", "What you are paying for", "#34D399",
   "Two meters, storage and compute; on-demand per TiB against editions per slot-hour; the free tier; and what the no-card sandbox lets a team try.",
   "start", ["Two meters", "On-demand vs editions"]),
  ("a2-where-the-bill-comes-from.html", "🔎", "Where the bill comes from", "#34D399",
   "Why SELECT * is the costliest habit, how partitions and clusters skip data, long-term storage, and a live mini bill for one dashboard tile.",
   None, ["Bytes scanned", "Pruning"]),
  ("a3-one-warehouse-three-sources.html", "🧩", "One warehouse, three sources", "#FBBF24",
   "AppsFlyer, the Firebase export and the backend landing in one project: datasets, locations chosen once, and one owner per dataset.",
   None, ["Datasets", "Locations"]),
  ("a4-who-can-see-what.html", "🔐", "Who can see what", "#FBBF24",
   "Dataset and table roles, authorized views, row access policies and policy tags, and an access matrix for the Tea Club warehouse.",
   None, ["IAM roles", "Row and column security"]),
  ("a5-ai-in-the-warehouse.html", "🤖", "AI in the warehouse", "#FB923C",
   "BigQuery ML, Gemini in BigQuery and AI functions in SQL: what each costs, what data it sees, and the five questions a leader asks first.",
   None, ["BigQuery ML", "AI functions"]),
  ("a6-running-it-well.html", "🛡️", "Running it well", "#F87171",
   "Maximum bytes billed, custom quotas, the job log as a receipt, what each habit is worth, and a scorecard for the Tea Club warehouse.",
   "capstone", ["Guardrails", "Scorecard"]),
]
BUILDER = [
  ("b1-sandbox-datasets-and-loading.html", "🧱", "Sandbox, datasets and loading", "#34D399",
   "A no-card sandbox project, datasets in the EU, and the Tea Club files loaded and counted, with the same load really run in DuckDB.",
   "start", ["Sandbox", "Load jobs"]),
  ("b2-reading-what-a-query-costs.html", "🧮", "Reading what a query costs", "#34D399",
   "Dry run, bytes processed against bytes billed, execution details and INFORMATION_SCHEMA.JOBS, with byte costs computed from documented type sizes.",
   None, ["Dry run", "Bytes billed"]),
  ("b3-partitioning-and-clustering.html", "🗂️", "Partitioning and clustering, measured", "#FBBF24",
   "Both built with DDL, the rules that keep pruning working, and the filters that quietly defeat it, measured on the constructed event mart.",
   None, ["PARTITION BY", "CLUSTER BY"]),
  ("b4-nested-and-repeated-data.html", "🧬", "Nested and repeated data", "#FBBF24",
   "ARRAY and STRUCT in the Firebase export, UNNEST, and why CROSS JOIN UNNEST drops events that LEFT JOIN UNNEST keeps, really run in DuckDB.",
   None, ["UNNEST", "event_params"]),
  ("b5-views-materialized-views-and-scheduled-queries.html", "⏱️", "Views, materialized views and scheduled queries", "#FB923C",
   "What each one costs per read and per refresh, which the sandbox allows, and a clean-events view really run on the constructed rows.",
   None, ["Materialized views", "Scheduling"]),
  ("b6-joining-appsflyer-and-firebase.html", "🔗", "Joining AppsFlyer and Firebase", "#FB923C",
   "One customer table that holds both ids, a validated join with row counts and a fan-out check, and revenue by media source.",
   None, ["Join keys", "Fan-out check"]),
  ("b7-bigquery-ml.html", "🧠", "BigQuery ML", "#FB923C",
   "A reorder model with CREATE MODEL, ML.EVALUATE and ML.PREDICT shown from the docs, beside a laptop stand-in read against its base rate.",
   None, ["CREATE MODEL", "Base rate"]),
  ("b8-the-cost-and-pruning-bench.html", "🎛️", "The cost and pruning bench", "#F87171",
   "Six Tea Club queries on 18 months of constructed history: a five-rung ladder from SELECT * to materialized views, three break buttons and four levers.",
   "capstone", ["Cost ladder", "Breaks and levers"]),
]

def cards(rows, track):
    out = []
    for i, (f, icon, title, diff, blurb, flag, _) in enumerate(rows, 1):
        label = f"{track} session {i}" + (" · start here" if flag == "start" else "")
        meta = ""
        if flag == "start":
            meta = '\n        <span class="meta"><span class="pill amber">▶ Start here</span></span>'
        elif flag == "capstone":
            meta = f'\n        <span class="meta"><span class="pill amber">the {track.lower()} capstone</span></span>'
        out.append(f'''      <a class="course-card" href="courses/{f}" style="--diff:{diff}">
        <span class="cicon">{icon}</span>
        <span class="cnum">{label}</span>
        <h3>{html.escape(title)}</h3>
        <p>{html.escape(blurb)}</p>{meta}
      </a>''')
    return "\n".join(out)

SHORT = {"What you are paying for": "Paying for", "Where the bill comes from": "The bill",
         "One warehouse, three sources": "Three sources", "Who can see what": "Who sees what",
         "AI in the warehouse": "AI in the warehouse", "Running it well": "Running it well",
         "Sandbox, datasets and loading": "Sandbox + loading", "Reading what a query costs": "Query costs",
         "Partitioning and clustering, measured": "Partition + cluster", "Nested and repeated data": "Nested data",
         "Views, materialized views and scheduled queries": "Views + schedules", "Joining AppsFlyer and Firebase": "Joining sources",
         "BigQuery ML": "BigQuery ML", "The cost and pruning bench": "The bench"}
mm = {"title": "BigQuery for\nData & AI Teams", "centerColor": "#004A77", "sessions": []}
for rows in (LEADER, BUILDER):
    for f, icon, title, diff, blurb, flag, concepts in rows:
        mm["sessions"].append({"label": SHORT.get(title, title), "href": "courses/" + f, "color": diff,
                               "concepts": [{"label": c, "href": "courses/" + f} for c in concepts]})

L = lambda i: "courses/" + LEADER[i - 1][0]
B = lambda i: "courses/" + BUILDER[i - 1][0]
def path(name, steps, note):
    parts = []
    for i, (href, lab) in enumerate(steps):
        if i: parts.append('        <span class="parr">→</span>')
        parts.append(f'        <a class="pstep" href="{href}">{lab}</a>')
    return f'      <div class="path"><b>{name}</b>\n' + "\n".join(parts) + f'\n        <span style="font-size:.82rem;color:var(--muted)">{note}</span>\n      </div>'

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Fourteen sessions on BigQuery for data and AI teams: what the bill is made of, partitioning and clustering, access control, nested data, joining AppsFlyer and Firebase, BigQuery ML and AI functions, with builder sessions in the free sandbox and a cost bench that computes every number.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="BigQuery for Data &amp; AI Teams - Learn with Phoebe">
<meta property="og:description" content="On a constructed warehouse grown to 18 months, six queries cost $175.76 a month with SELECT * and $0.46 pruned. The bench shows which fix moved it, and which habit undoes it.">
<meta property="og:url" content="https://phoebefu6.github.io/learn-bigquery-with-phoebe/">
<meta property="og:image" content="https://phoebefu6.github.io/learn-bigquery-with-phoebe/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="BigQuery for Data &amp; AI Teams - Learn with Phoebe">
<meta name="twitter:description" content="The warehouse plus BigQuery ML and AI functions, from the first load to a cost bench that computes every number.">
<meta name="twitter:image" content="https://phoebefu6.github.io/learn-bigquery-with-phoebe/assets/og-cover.png">
<!-- social:end -->
<title>Learn BigQuery with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
{STYLE}
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Data Engineering</div>
    <h1>BigQuery for <span class="accent">Data &amp; AI Teams</span></h1>
    <p class="sub">BigQuery is where an app's marketing, product and order data meet, and where the bill is decided one query at a time. The scope is the warehouse plus BigQuery ML, with Gemini in BigQuery and AI functions as the AI part. Six leader sessions teach you to read the bill, the access model and the AI options with no account and no code. Eight builder sessions run in the free, no-card sandbox and in DuckDB on a laptop, and end on a bench that prices six real queries rung by rung.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="14">14</b><span>sessions, two tracks</span></div>
      <div class="stat"><b data-count="6">6</b><span>queries on the bench</span></div>
      <div class="stat"><b data-count="5">5</b><span>rungs on the cost ladder</span></div>
      <div class="stat"><b data-count="5">5</b><span>build-alongs really run</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>

<main class="wrap">

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Leader track 🧭 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· six sessions, no code, no account</span></h2>
      <p class="plede">For data, analytics and finance leaders who own the warehouse budget and decide who sees what. What you pay for and why, where three sources land, who can read which rows, what AI in the warehouse costs, and the fences that keep the bill where you put it.</p>
    </div>

    <div class="course-grid">
{cards(LEADER, "Leader")}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Builder track 🔬 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· eight sessions, the free sandbox, a laptop</span></h2>
      <p class="plede">Builders work in the BigQuery sandbox, which needs no credit card. Anything the sandbox refuses, or that its pages do not mention, is said so on the step and shown from the BigQuery documentation; the same SQL shapes really run in DuckDB on the constructed Tea Club files.</p>
    </div>

    <div class="course-grid">
{cards(BUILDER, "Builder")}
    </div>
    <p class="bench-link"><a href="courses/b8-the-cost-and-pruning-bench.html#bench">🎛️ Open the cost and pruning bench →</a></p>

    <div class="diff-legend">
      <span><i style="background:#34D399"></i>start here</span>
      <span><i style="background:#FBBF24"></i>foundations</span>
      <span><i style="background:#FB923C"></i>hands-on</span>
      <span><i style="background:#F87171"></i>advanced and capstone</span>
    </div>
  </section>

  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Three doors into the same warehouse. Each track starts at its own session 1, because knowing which meter you are on decides what every later fix is worth.</p>
{path("💼 I own the budget", [(L(1), "L1"), (L(2), "L2"), (L(6), "L6"), (B(8), "B8")], "the meters, the drivers, the fences, then the bench")}
{path("🔐 I own the data", [(L(3), "L3"), (L(4), "L4"), (B(1), "B1"), (B(6), "B6")], "sources, access, loading, then the join")}
{path("🧱 I write the queries", [(B(2), "B2"), (B(3), "B3"), (B(4), "B4"), (B(5), "B5"), (B(7), "B7"), (B(8), "B8")], "costs, pruning, nested data, views, models, the bench")}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Fourteen stamps across both tracks, and they live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is real here 🧾</h2>
      <p class="plede">Pages about cost should be exact about which of their own numbers are documented, which are computed, and which are constructed.</p>
    </div>
    <table class="clean">
      <tr><th>Claim</th><th>Status</th></tr>
      <tr><td>Prices, limits, sandbox rules, SQL syntax, role and function names</td><td>Quoted from the BigQuery documentation and pricing page as read on 12 December 2026, prices in the page's default region, Iowa (us-central1), with the page named where it is used. Where two official pages disagree, both are shown. Prices and the AI function list change: re-verify before relying on them</td></tr>
      <tr><td>Steps that need billing or a live project</td><td>Shown, from the BigQuery documentation and labelled. Where the sandbox pages say nothing about a feature, the page says "not stated" rather than guessing. No bytes, slot times or model metrics are invented</td></tr>
      <tr><td>Build-alongs</td><td>The same SQL shapes really run on a laptop in DuckDB 1.5.3 on the constructed files, and the model stand-in in scikit-learn 1.9.0, with outputs pasted as printed</td></tr>
      <tr><td>The bench</td><td>Computed in the page from the constructed tables' statistics, the documented type sizes and the published prices. A Python twin recomputes every figure and the two agree. It is not BigQuery: block pruning and slot time are our stated models</td></tr>
      <tr><td>Kettle &amp; Co and the Tea Club app</td><td>Constructed: a fictional tea brand, its app, project, people and every row. The same app is the running case of the AppsFlyer and Firebase courses</td></tr>
      <tr><td>Google Cloud Skills Boost BigQuery paths</td><td>The official self-study route. Named, not mapped: its catalogue could not be read for these pages</td></tr>
    </table>
  </section>

  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">Both tracks at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>

  <footer class="pagefoot">
    <span>learn-bigquery-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Neighbours on the shelf: <a href="https://phoebefu6.github.io/learn-gcp-with-phoebe/">Google Cloud ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-firebase-with-phoebe/">Firebase ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-appsflyer-with-phoebe/">AppsFlyer ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-sql-with-phoebe/">SQL ↗</a></span>
  </footer>

</main>

<script>
window.MINDMAP_DATA = {json.dumps(mm, indent=2, ensure_ascii=False)};
</script>
<script src="assets/app.js?v=1"></script>
<script src="assets/mindmap.js?v=1"></script>
</body>
</html>
'''
open(os.path.join(REPO, "index.html"), "w").write(PAGE)
print("index.html written", len(PAGE))
