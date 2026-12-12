"""Writes index.html. Session cards, paths and the knowledge map data come from one list;
the map data is serialised with json.dumps (never an f-string). Run: python3 materials/build-index.py"""
import json, os, sys, html
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STYLE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "index-style.txt")).read()

LEADER = [
  ("a1-what-firebase-is-to-a-data-team.html", "🧭", "What Firebase is to a data team", "#34D399",
   "The slice of Firebase a data and AI team touches, the free Spark plan against pay-as-you-go Blaze, a Firebase project as a Google Cloud project, and where Firebase sits beside AppsFlyer.",
   "start", ["Product map", "Spark vs Blaze"]),
  ("a2-what-analytics-counts.html", "📊", "What Analytics counts", "#34D399",
   "Automatic, recommended and custom events, user properties, consent mode, data thresholds, and why Firebase and AppsFlyer never show the same install count.",
   None, ["first_open", "Consent mode"]),
  ("a3-stability-as-a-metric.html", "🩺", "Stability as a metric", "#FBBF24",
   "Crashlytics, crash-free users against crash-free sessions as documented, velocity alerts, and who owns the alert when it fires at night.",
   None, ["Crash-free users", "Velocity alerts"]),
  ("a4-deciding-with-experiments.html", "🧪", "Deciding with experiments", "#FBBF24",
   "Remote Config and A/B Testing, how a result is reported, when to stop, and a live readout that flips once the test devices leave the data.",
   None, ["Remote Config", "A/B readout"]),
  ("a5-putting-ai-in-the-app.html", "🤖", "Putting AI in the app", "#FB923C",
   "Firebase AI Logic, the two Gemini API providers, App Check, per-user limits and cost, safety settings, and the questions a leader asks before an AI feature ships.",
   None, ["AI Logic", "App Check"]),
  ("a6-the-bigquery-hand-off.html", "📦", "The BigQuery hand-off", "#F87171",
   "Daily and streaming export, the sandbox on Spark, retention, cost and user-data deletion, and a scorecard for the Tea Club setup.",
   "capstone", ["Daily vs streaming", "Scorecard"]),
]
BUILDER = [
  ("b1-project-apps-and-the-emulator-suite.html", "🧱", "Project, apps and the Emulator Suite", "#34D399",
   "A free Spark project, the Tea Club web companion registered, and the Local Emulator Suite running on a demo project, with the rules surprise that greets every first run.",
   "start", ["demo- projects", "Emulators"]),
  ("b2-logging-events-the-way-the-docs-say.html", "🏷️", "Logging events the way the docs say", "#34D399",
   "logEvent and setUserProperties from the web companion, recommended event parameters, DebugView, consent, and an event plan checked against the documented limits.",
   None, ["logEvent", "DebugView"]),
  ("b3-firestore-as-app-data.html", "🗂️", "Firestore as app data", "#FBBF24",
   "Orders, profiles and subscriptions as documents in the emulator, security rules that keep each customer to their own data, and eight rule tests that really ran.",
   None, ["Documents", "Security rules"]),
  ("b4-remote-config-and-ab-testing.html", "🎚️", "Remote Config and A/B Testing", "#FBBF24",
   "Defaults first, fetch and activate, a parameter-driven reorder reminder, and the experiment setup shown from the docs, with what web cannot do.",
   None, ["fetchAndActivate", "Experiment setup"]),
  ("b5-calling-gemini-from-the-app.html", "✨", "Calling Gemini from the app", "#FB923C",
   "Brew Buddy on the Gemini Developer API, the Spark-safe route: App Check with the debug provider, structured output, per-user limits and a remote model name.",
   None, ["getGenerativeModel", "Guards"]),
  ("b6-the-export-schema.html", "🧬", "The export schema", "#FB923C",
   "events_ and events_intraday_ tables, nested event_params and user_properties, the two clocks in every row, flattened on constructed rows in the browser and in DuckDB.",
   None, ["event_params", "Two clocks"]),
  ("b7-validating-firebase-against-appsflyer.html", "⚖️", "Validating Firebase against AppsFlyer", "#FB923C",
   "Duplicates, debug traffic, consent gaps, time zone drift and the intraday overlap, then first_open against AppsFlyer installs split into documented causes.",
   None, ["first_open gap", "Validation checks"]),
  ("b8-the-export-validation-bench.html", "🎛️", "The export validation bench", "#F87171",
   "Seven checks on 10,141 constructed export rows, a six-rung ladder to retention, conversion, revenue and ARPU, three break buttons and an A/B readout that changes its verdict.",
   "capstone", ["Validation ladder", "A/B readout"]),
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

SHORT = {"What Firebase is to a data team": "Firebase for data", "What Analytics counts": "What Analytics counts",
         "Stability as a metric": "Stability", "Deciding with experiments": "Experiments",
         "Putting AI in the app": "AI in the app", "The BigQuery hand-off": "BigQuery hand-off",
         "Project, apps and the Emulator Suite": "Project + emulators", "Logging events the way the docs say": "Logging events",
         "Firestore as app data": "Firestore", "Remote Config and A/B Testing": "Remote Config + A/B",
         "Calling Gemini from the app": "Calling Gemini", "The export schema": "Export schema",
         "Validating Firebase against AppsFlyer": "Validating", "The export validation bench": "The bench"}
mm = {"title": "Firebase for\nData & AI Teams", "centerColor": "#5C3000", "sessions": []}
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
<meta name="description" content="Fourteen sessions on Firebase for data and AI teams: Analytics, Crashlytics, Remote Config and A/B Testing, Firestore as app data, Firebase AI Logic, and the BigQuery export as the hand-off, with builder sessions on a free Spark project and the Local Emulator Suite.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Firebase for Data &amp; AI Teams - Learn with Phoebe">
<meta property="og:description" content="On 10,141 constructed export rows the reorder-reminder experiment reads as a +10.0 point win. Validated, it is -1.1 points and no winner. The bench shows which fix moved it.">
<meta property="og:url" content="https://phoebefu6.github.io/learn-firebase-with-phoebe/">
<meta property="og:image" content="https://phoebefu6.github.io/learn-firebase-with-phoebe/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Firebase for Data &amp; AI Teams - Learn with Phoebe">
<meta name="twitter:description" content="The data path plus AI in Firebase, from the first event to the BigQuery export, with a bench that computes every number.">
<meta name="twitter:image" content="https://phoebefu6.github.io/learn-firebase-with-phoebe/assets/og-cover.png">
<!-- social:end -->
<title>Learn Firebase with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
{STYLE}
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Data Engineering</div>
    <h1>Firebase for <span class="accent">Data &amp; AI Teams</span></h1>
    <p class="sub">Firebase is where an app's events, crashes, experiments, app data and AI calls are born. The scope is the data path plus AI: Analytics, Crashlytics, Remote Config and A/B Testing, Firestore as app data, Firebase AI Logic, and the BigQuery export as the hand-off to the data team. Six leader sessions teach you to judge the setup and the numbers with no account and no code. Eight builder sessions run on a free Spark project and the Local Emulator Suite, and end on a bench that validates a constructed export row by row.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="14">14</b><span>sessions, two tracks</span></div>
      <div class="stat"><b data-count="10141">10141</b><span>export rows on the bench</span></div>
      <div class="stat"><b data-count="7">7</b><span>validation checks</span></div>
      <div class="stat"><b data-count="5">5</b><span>build-alongs really run</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>

<main class="wrap">

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Leader track 🧭 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· six sessions, no code, no account</span></h2>
      <p class="plede">For data, product and engineering leaders who approve what the app collects and what the team builds on it. What Firebase counts and when, how stable is stable, how to read an experiment, what to ask before AI ships, and what arrives in BigQuery.</p>
    </div>

    <div class="course-grid">
{cards(LEADER, "Leader")}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Builder track 🔬 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· eight sessions, a free Spark project, the emulators, a laptop</span></h2>
      <p class="plede">Everything a builder does works on the no-cost Spark plan or in the Local Emulator Suite. Anything that needs the pay-as-you-go Blaze plan or a live export is shown from the Firebase documentation and labelled, and the export sessions run on constructed rows in the browser and in DuckDB.</p>
    </div>

    <div class="course-grid">
{cards(BUILDER, "Builder")}
    </div>
    <p class="bench-link"><a href="courses/b8-the-export-validation-bench.html#bench">🎛️ Open the export validation bench →</a></p>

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
      <p class="plede">Three doors into the same app. Each track starts at its own session 1, because knowing which slice of Firebase you own is what makes the rest decidable.</p>
{path("💼 I approve what ships", [(L(1), "L1"), (L(3), "L3"), (L(4), "L4"), (L(5), "L5")], "the map, stability, experiments, then AI")}
{path("📊 I own the numbers", [(L(2), "L2"), (L(6), "L6"), (B(6), "B6"), (B(7), "B7"), (B(8), "B8")], "what is counted, the hand-off, the schema, validation, the bench")}
{path("🧱 I build the app side", [(B(1), "B1"), (B(2), "B2"), (B(3), "B3"), (B(4), "B4"), (B(5), "B5")], "project, events, app data, config, then Gemini")}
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
      <p class="plede">Pages about data quality should be exact about which of their own numbers are documented, which are computed, and which are constructed.</p>
    </div>
    <table class="clean">
      <tr><th>Claim</th><th>Status</th></tr>
      <tr><td>Definitions, limits, plan rules, field names and method names</td><td>Quoted from the Firebase documentation, Google Analytics help and Google Cloud documentation as read on 12 December 2026, with the page named where it is used. Where two official pages disagree, both are shown. Firebase AI Logic changes fast: re-verify before relying on a model name or a date</td></tr>
      <tr><td>Console and SDK steps that need a live project</td><td>Shown, from the official documentation and labelled. Analytics, Remote Config, A/B Testing and AI Logic have no emulator, so those steps were not run here</td></tr>
      <tr><td>Emulator build-alongs</td><td>Really run on a laptop: firebase-tools 15.39.0, the Firebase JS SDK 13.5.0 and @firebase/rules-unit-testing 6.0.0 on a demo project, with outputs pasted as printed</td></tr>
      <tr><td>The bench</td><td>Computed in the page from seeded rows with defects planted in known quantities. A Python twin recomputes every figure and the two agree; DuckDB 1.5.3 reproduces the checks. It is not Google Analytics: a real property also applies thresholds and modelling that are not public</td></tr>
      <tr><td>The A/B readout</td><td>Our arithmetic, following the documented framing (frequentist, 0.05, one-tailed). It is a teaching readout, not the console's number</td></tr>
      <tr><td>Kettle &amp; Co and the Tea Club app</td><td>Constructed: a fictional tea brand, its app, web companion, project, people and every row. The same app is the running case of the AppsFlyer course</td></tr>
      <tr><td>Firebase codelabs and the Firebase YouTube channel</td><td>The official self-study routes. They are named, not mapped: their content was not read for these pages</td></tr>
    </table>
  </section>

  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">Both tracks at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>

  <footer class="pagefoot">
    <span>learn-firebase-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Neighbours on the shelf: <a href="https://phoebefu6.github.io/learn-appsflyer-with-phoebe/">AppsFlyer ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-gcp-with-phoebe/">Google Cloud ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-product-analytics-with-phoebe/">Product Analytics ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-experimentation-with-phoebe/">Experimentation ↗</a></span>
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
