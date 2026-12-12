# Lead report - learn-bigquery-with-phoebe (2026-12-12)

Repo: /Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-bigquery-with-phoebe (not git-initialised, not pushed; hub untouched; no og-cover)
Leader: a1 What you are paying for · a2 Where the bill comes from · a3 One warehouse, three sources · a4 Who can see what · a5 AI in the warehouse · a6 Running it well
Builder: b1 Sandbox, datasets and loading · b2 Reading what a query costs · b3 Partitioning and clustering, measured · b4 Nested and repeated data · b5 Views, materialized views and scheduled queries · b6 Joining AppsFlyer and Firebase · b7 BigQuery ML · b8 The cost and pruning bench
Hand-authored: a1, b1, b8, index.html (materials/build-index.py). Agents (no model override): a2-a6, b2-b7.

Brand (assets/style.css): indigo #00639B, deep #004A77, mid #3998D3, soft #C2E7FF, sky band #7FCFFF, green #00AF57, yellow #FBBC04, ink #121317; 0 required contrast pairs fail (palette_check.py).
Delta E (CIEDE2000) to learn-gcp #1A73E8: indigo 11.3, sky 27.3, deep 18.5 (target >= 10 met). AppsFlyer 8.7, Firebase 45.3, Snowflake 5.2.
Nearest siblings on indigo: #0369A1 (asking-right-questions, data-observability) 2.2, data-literacy #14699C 2.3. Distinctness rests on the sky band (nearest 20.0) - flagged below.

Tea Club facts reused: AppsFlyer map s1 (859 installs + 32 reinstalls = 891 rows, media sources, KC ids) and Firebase map s1 (kettle-teaclub-prod, analytics_412000042, 9,779 daily rows, mart 9,122). Rows regenerated with the sibling's generator, seed 20261212; events_flat.csv byte-identical (cmp). New: EU location, four datasets with owners, backend developer role, customers table bridging appsflyer_id.

Sandbox verdicts (map s2, sandbox.txt + feature pages): works - load, query, CTAS/DDL, logical views, AI.IF/AI.SCORE/AI.CLASSIFY (ai-semantic-tutorial). Needs billing - DML, streaming, editions, scheduled queries (by inference: scheduling.txt "use features of BigQuery Data Transfer Service" + sandbox list). NOT STATED - dry run, JOBS, max bytes billed, materialized views, authorized views, RLS/CLS, CREATE MODEL (tutorials: "Verify that billing is enabled"), AI.GENERATE, Gemini in BigQuery. GA4 export: no intraday in sandbox (ga4-export-schema).
Prices, read 2026-12-12, pricing page default region Iowa us-central1: on-demand $6.25/TiB, 1 TiB free, 10 MB min per table and query; storage active $0.000031507, long-term $0.000021918 per GiB-hour, 10 GiB free; Standard $0.04, Enterprise $0.06 per slot-hour; CREATE MODEL $312.50/TiB. EU price not visible in saved copy.

Bench canon (18 months, 6 queries, on demand / Standard / Enterprise): SELECT * $175.76/$97.29/$145.86; columns $65.25; + partition $2.12; + cluster $0.46; + MV $0.46. Breaks on rung 5: drop_part $38.93, wrap_part $37.96, nested_star $0.46. Anti: 10 rows, 1.46 GiB billed. Python bench_ref.py vs node: 2,156 values agree, browser data == JSON (compare-canon.py exit 0; --plant exit 1). Browser API reproduced the ladder, dash 5 min ($531.92 / std $289.29), wrap break and anti text exactly.
Build-alongs really run: b1, b4, b5, b6 in DuckDB 1.5.3 (Python 3.11.11); b7 stand-in scikit-learn 1.9.0; b2, b3 computed from documented sizes. Shown from the BigQuery docs, no output: dry run, execution details, JOBS, CREATE SCHEMA, bq load, MVs, scheduled queries, authorized views, RLS/policy tags, CREATE MODEL/ML.EVALUATE/ML.PREDICT, AI functions. Nothing ran in real BigQuery (no account).
Sources: ~75 docs pages fetched at source (cloud.google.com .md.txt exports + 2 GA help pages + PDE exam guide PDF), quotes grepped against raw files. Reported only: Google Cloud Skills Boost (403), named not mapped.

Gates (logs in /private/tmp/claude-504/s/827606533202/scratchpad/learn-bigquery/):
- gate.sh: exit 0 - 14 pages, 56 figures, 0 defects; LAYOUT 30 page-widths, 0 defects (gate.log)
- pre-publish.py: exit 1, only OGCOVER missing (pp.log); --fix-journey: arrays already match (fixj.log)
- contrast-probe.js: exit 0 - 15 pages, 4,532 text elements, 0 failures (contrast.log)
- svg-text-on-fill.js: [] on all 15 pages at 1280 and 390 (browser.log, headless Playwright on :8659)
Browser checks: no horizontal overflow and no console errors at 1280/390; quiz click marks correct and shows the why; computed fill on figure text (#121317 / #004A77); a2 mini bill set() all 5 rungs. Not checked: real Browser-pane screenshots, print, phone touch; launch.json entry for :8826 not added.

Brief corrections / open issues:
1. b3 h1 is "Partitioning and clustering, measured" (learn-gcp b3 owns the plain title); a4 "Who can see what" is near learn-data-access-control a1 - kept.
2. Firebase KC ids do not match AppsFlyer in-app KC ids (32 overlap); join runs through a constructed backend customers table.
3. Indigo is within Delta E 2.2-5.2 of several blue siblings; only the learn-gcp target was specified. Phoebe may want a check.
4. Fixed in shared bench: a2 mini bill crashed (usd_run undefined) - found by a2 agent; anti note named raw .txt files - now page names; bench js ?v=4.
5. b3 uses bq load --date_format=YYYYMMDD (flag documented, format string from format elements, untested in BigQuery).
6. Slot time for editions and 50,000-row cluster blocks are our models, stated on b8; 10 docs-disagree items taught as disagreements (map s3).
7. og-cover.png still to make (main thread).
