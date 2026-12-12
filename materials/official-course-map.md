# Official course map: learn-bigquery-with-phoebe

"BigQuery for Data & AI Teams". Bucket deng, difficulty 3, audience both, format interactive. Two tracks, 14 sessions
x 45 min: Leader a1-a6 (no account, no code: judges cost, design, access and AI questions) and Builder b1-b8 (own free
BigQuery SANDBOX project, no card; plus local DuckDB / Python for the parts the sandbox does not allow; b8 is the
bench). Scope Phoebe chose: **warehouse + BigQuery ML**, with Gemini in BigQuery and AI functions as the AI part of
a5 and b7.

**Fast-moving product. Re-verify prices, sandbox limits and the AI function list before delivery** (section 7).
Everything below was read on 2026-12-12.

## 0. Evidence tiers (use these words on pages)

- **read at source**: the official page text was read on 2026-12-12. cloud.google.com/bigquery/docs pages were read
  through the docs' own markdown export (`<url>.md.txt`, served from docs.cloud.google.com); the pricing page,
  support.google.com and a few others as HTML. Raw text: `materials/sources/<name>.txt` (each file starts with its URL).
- **digest**: three digests hold the verified facts with verbatim quotes: `materials/sources/digest-cost.md`
  (pricing, storage, partitioning, clustering, dry run, editions, quotas, JOBS; longer cut in `digest-cost-full.md`),
  `digest-govern.md` (datasets, loading, DML, views, MVs, scheduling, IAM, RLS/CLS, wildcard, GA4 export, PDE guide),
  `digest-ml-nested.md` (BigQuery ML, Gemini in BigQuery, AI functions, nested and repeated data). Page agents MUST
  grep the raw `.txt` before quoting; if a digest says NOT STATED, the page says "the documentation read does not say".
- **docs disagree**: where two official pages say different things (section 3.2), the page teaches the disagreement
  and names both pages. Never resolve it silently.
- **constructed**: Kettle & Co, the Tea Club app, every row, count, id, project, dataset owner and person.
- **computed**: bytes and dollars from `materials/bench_ref.py` = the bench, from documented sizes and prices.
  Never "measured". No page shows a bytes-processed number as if a dry run printed it.
- **modelled**: the growth curve, clustering as sorted 50,000-row blocks, 60-minute view refreshes, the editions slot
  time (each labelled on the widget).

## 1. The running case (constructed; every page that uses it says "constructed")

**Kettle & Co "Tea Club"**, FIXED in `learn-appsflyer-with-phoebe/materials/official-course-map.md` section 1 and
`learn-firebase-with-phoebe/materials/official-course-map.md` section 1. Reused, never contradicted:
- Kettle & Co: fictional direct-to-consumer tea brand (UK, entering Japan; GBP; Japan storefront JPY). People are
  ROLES, never names: the marketing lead, the data team of three analysts, the finance partner, the mobile developer.
  NEW role here: **the backend developer** (owns Kettle's order system and its nightly export).
- App "Kettle & Co: Tea Club": Android `co.kettleandco.teaclub`, iOS `id1620000042`. UK launch 2026-08-01, Japan from
  2026-08-15. Time zone Europe/London (UTC+1 in September 2026). Constructed rates 1 GBP = 190 JPY; 1 USD = 0.80 GBP.
- AppsFlyer September canon: 859 unique installs (430 iOS, 429 Android) + 32 reinstall rows = 891 install rows in
  `appsflyer_installs_sept.csv`. Media sources `Facebook Ads`, `Apple Search Ads`, `steepmedia_int`, `brewreach_int`
  (fictional networks), `Email`, `teabox_qr`, organic (empty). Customer ids `KC-` + six digits.
- Firebase canon: project **`kettle-teaclub-prod`** (Blaze), GA property 412000042, dataset **`analytics_412000042`**,
  daily tables `events_20260901` .. `events_20260930`, 10,141 delivered rows in the Firebase course (= 9,779 daily rows
  + 362 intraday copies of 30 September). The validated ladder in the Firebase course ends on **9,122 rows**.
  Events and the `af_` mapping: Firebase map section 1 (copy, never re-derive).
- Rows here are THE SAME rows: `materials/build_firebase_rows.py` is the sibling's generator (seed 20261212), and its
  `events_flat.csv` is byte-identical to the sibling's.

**New here (fixed; do not vary):**
- Firebase project = Google Cloud project `kettle-teaclub-prod` (one line; resource hierarchy belongs to learn-gcp).
- **Location: `EU` multi-region for every Kettle dataset** (chosen when the Firebase link and the datasets were
  created; "The dataset location can only be set at creation time" - dataset-create.txt). Prices on pages and in
  the bench are the pricing page's default view, **Iowa (us-central1)**, as read; the EU list price sits behind the
  page's region selector and was not visible in the saved copy (re-verify).
- Four datasets, one owner each (roles):

| Dataset | What lands | How | Owner (role) |
|---|---|---|---|
| `analytics_412000042` | Firebase / GA4 export, `events_YYYYMMDD` (date-sharded, nested) | Firebase BigQuery link, daily | the mobile developer (link), the data team (reads) |
| `appsflyer_raw` | `installs`, `cost` | AppsFlyer Data Locker (premium feature; Data Locker times are UTC, per the AppsFlyer map) | the marketing lead |
| `kettle_ops` | `customers`, `orders` | nightly batch load (load jobs are free) from Kettle's order system | the backend developer |
| `teaclub_mart` | `events_flat`, `customer`, views, `reorder_model` | built by the data team with SQL | the data team |

- Mart design: `teaclub_mart.events_flat` = daily export rows deduplicated, QA debug rows removed, params flattened,
  `value_gbp` added (JPY / 190): **9,122 rows for September**; `PARTITION BY event_date`, `CLUSTER BY event_name`.
  `appsflyer_raw.installs` `PARTITION BY DATE(install_time)` `CLUSTER BY media_source`; `appsflyer_raw.cost` by
  `date`; `kettle_ops.orders` by `DATE(created_at)` clustered by `customer_id`. `customers` and `customer` unpartitioned.
- The join key: Kettle's backend stored the AppsFlyer ID at sign-up (constructed), so
  `events_flat.user_id = customers.customer_id` and `customers.appsflyer_id = installs.appsflyer_id`. AppsFlyer's own
  in-app events carry different KC ids in the AppsFlyer course and are NOT used here.
- Builder learners: their own sandbox project (pages show `teaclub-sandbox-<you>`), datasets `teaclub_raw` and
  `teaclub_mart` created in `EU`, files from `materials/data/` shipped in the repo (see section 6).

**Constructed September counts (build_warehouse.py, warehouse-stats.json):**
- `firebase_events_sept.jsonl` 9,779 nested rows (9,596 originals + 183 duplicate copies; intraday copies left out:
  the sandbox has no intraday table). 18,218 `event_params` elements; 510 rows have an empty `user_properties` array.
- `events_flat` (mart) 9,122 rows: 183 duplicates and 474 debug rows dropped. Event counts: add_to_cart 943,
  begin_checkout 563, brew_timer_started 1,075, first_open 891, first_visit 150, purchase 476, reorder_tapped 91,
  session_start 4,313, sign_up 556, trial_start 64.
- `kettle_ops.customers` 594 (481 with an AppsFlyer id, all matched; the rest web sign-ups or no install row; QA
  test accounts flagged `is_test`). `kettle_ops.orders` 594: 118 test, 174 guest orders without a customer, 302 real
  orders with a customer worth GBP 4,443.73. `appsflyer_raw.cost` 180 September rows.
- `teaclub_mart.customer` 588 real customers (test accounts out); label `reordered_in_october` true for 157
  (constructed from a seeded rule; NOT real behaviour).

## 2. Sandbox verdicts (quote the digest line on the page; "not stated" is a verdict)

Anchor, sandbox.txt "Limitations": "lifetime limit of 10 GiB of storage. This quota is not refunded upon data
deletion"; free compute "1 TiB of processed query data each month"; "all tables, views, and partitions automatically
expire after 60 days"; unsupported "including but not limited to" Streaming data, DML, Continuous queries, BigQuery
Data Transfer Service, Edition-only features; "Running unsupported features without a linked Cloud Billing account
returns a `billingNotEnabled` error."

| Capability | Verdict | Source |
|---|---|---|
| Create dataset, choose location | works; default table expiration forced (60 days) | dataset-create, sandbox |
| Batch load CSV / newline-delimited JSON (console upload, `bq load`, `LOAD DATA`) | works; load is free; local files max 100 MB | batch-loading, pricing |
| Query, incl. public datasets, nested fields, UNNEST, wildcard tables | works, 1 TiB a month | sandbox, digest-ml-nested 3 |
| `CREATE TABLE ... PARTITION BY ... CLUSTER BY ... AS SELECT` (DDL) | works by implication (DDL not on the unsupported list); tables and partitions expire after 60 days | sandbox; digest-cost 3 |
| DML (`INSERT`, `UPDATE`, `DELETE`, `MERGE`) | needs billing | sandbox |
| Dry run, bytes processed, execution details, `INFORMATION_SCHEMA.JOBS`, `maximum_bytes_billed` | NOT STATED either way (not on the unsupported list) | digest-cost 3 |
| Logical views | works (expire after 60 days) | sandbox, views |
| Authorized views, dataset/table IAM grants | NOT STATED | digest-govern 3 |
| Materialized views | NOT STATED (on-demand supports create and refresh; Standard edition cannot create) | mv-intro |
| Scheduled queries | needs billing, by inference: they "use features of BigQuery Data Transfer Service", which the sandbox lists as unsupported | scheduling + sandbox |
| Row-level security, column-level security / policy tags | NOT STATED; column-level needs Data Catalog | row-level, column-level |
| Editions, reservations, autoscaling | needs billing ("Edition-only features") | sandbox |
| `CREATE MODEL` (LOGISTIC_REG / LINEAR_REG) | NOT STATED; the logistic and linear tutorials say "Verify that billing is enabled"; "BigQuery ML isn't available in the Standard edition" | bqml-intro, tutorials |
| `ML.EVALUATE`, `ML.PREDICT` | NOT STATED for sandbox; billed in the 1 TiB free tier when billed | pricing |
| `AI.IF`, `AI.SCORE`, `AI.CLASSIFY` | works without billing per the semantic-analysis tutorial ("the steps in this document still work") | ai-semantic-tutorial |
| `AI.GENERATE`, `AI.GENERATE_TEXT` | NOT STATED; the tutorial treats Agent Platform calls as billable | ai-generate, ai-generate-tutorial |
| Gemini in BigQuery (SQL code assist, data canvas) | NOT STATED for sandbox; core features "available to all editions at no additional cost" | gemini-pricing |
| Firebase / GA4 daily export into a sandbox | works with limits, no intraday; docs disagree on payment (3.2) | ga4-export-schema, ga-bq-link |

**Consequence for Builder pages:** every SQL block that depends on a NOT STATED or billing-only feature is labelled
"shown, from the BigQuery docs; needs billing" or "not stated for the sandbox: try it, and if you see
`billingNotEnabled`, read the output here". Outputs on pages come from `materials/buildalong/outputs/` (DuckDB or
scikit-learn, really run) or are clearly "shown, from the BigQuery docs".

## 3. Prices, limits and disagreements (read 2026-12-12; re-verify before delivery)

### 3.1 Snapshot (pricing.txt default region Iowa us-central1 unless said)
- On-demand "$6.25 / 1 tebibyte"; "The first 1 TiB per month is free". "Charges are rounded up to the nearest MB, with
  a minimum 10 MB data processed per table referenced by the query, and with a minimum 10 MB data processed per query."
  Charged by columns selected "even if you set an explicit LIMIT on the results". Errors and cache hits are free.
- Logical sizes (data-types.txt): INT64, FLOAT64, DATE, DATETIME, TIME, TIMESTAMP 8; BOOL 1; NUMERIC 16; BIGNUMERIC
  32; STRING and BYTES 2 + UTF-8 size; STRUCT 0 + fields; ARRAY sum of elements; NULL 0. On-demand billing uses
  logical bytes whatever the storage billing model.
- Storage per GiB-hour: active logical $0.000031507, long-term logical $0.000021918, active physical $0.000054795,
  long-term physical $0.000027397; first 10 GiB free each month; long-term after "90 consecutive days" unmodified,
  each partition separately; "For 1 TiB for a full month, you pay $23.552" (active logical, us-central1).
- Editions pay-as-you-go per slot-hour (us-central1): Standard $0.04, Enterprise $0.06, Enterprise Plus $0.10;
  "Billed per second with a 1-minute minimum"; "Slots always autoscale to a multiple of 50"; "You are charged for
  the number of scaled slots, not the number of slots used"; scale-down window 60 seconds; commitments 50-slot minimum.
- BigQuery ML: CREATE MODEL for built-in models (logistic, linear and others) "$312.50 / 1 tebibyte", no free tier
  in today's page; evaluation and prediction "$6.25 / 1 tebibyte" inside the 1 TiB free tier.
- Quotas: `QueryUsagePerDay` default "200 Tebibytes (TiB)" per project per day; per user "unlimited"; up to 10,000
  partitions per table; up to four clustering columns; cache approximately 24 hours; JOBS history 180 days.

### 3.2 Docs disagree (teach the disagreement; name both pages)
1. **10 MB or 10 MiB minimum.** pricing: "minimum 10 MB"; best-practices-costs: "10 MiB"; the max-bytes-billed error
   prints "10485760 or higher required" (= 10 MiB). The bench reads MB as 2^20 bytes (same reading as learn-gcp).
2. **Free tier scope.** pricing: 1 TiB "per 1 month / account"; best-practices-costs: "Each project is provided with
   1 TB of free tier querying per month".
3. **Long-term discount.** "approximately 50%" (pricing) but the logical rates printed are a ~30% drop
   ($0.000031507 to $0.000021918); the physical rates are a 50% drop.
4. **LIMIT.** pricing: charged "even if you set an explicit LIMIT"; best-practices-costs: "With a clustered table, a
   `LIMIT` clause can reduce the number of bytes scanned". The bench never credits LIMIT.
5. **What resets the 90-day timer** (pricing vs best-practices-costs: table property edits).
6. **GA4 late events:** "up to three days" (ga4-export-schema) vs "2 calendar days, plus today" (ga-bq-setup).
7. **GA4 export to the sandbox:** "valid form of payment on file" and "free of charge" on the same page (ga-bq-link).
8. **Text generation name:** pricing lists `ML.GENERATE_TEXT`; ml-generate-text.txt: "For new queries, we recommend
   that you use `AI.GENERATE_TEXT` instead". Vendor naming: Agent Platform / Gemini platform / Vertex AI.
9. **Roles to create a model:** create-model.txt (BigQuery Studio Admin, BigQuery Admin) vs the tutorial (Data
   Editor + BigQuery User).
10. **MV refresh assignment name:** `BACKGROUND` (mv-create) vs `AUTOMATIC_MATERIALIZED_VIEW_REFRESH` (mv-intro).

## 4. The bench (b8) and the mini bill (a2)

One engine `assets/bigquery-bench.js`, one data file `assets/bigquery-bench-data.js` (json.dumps of
`materials/warehouse-stats.json`). Builders: `build_firebase_rows.py` then `build_warehouse.py`. Python reference
`bench_ref.py`; node runner `run-bench-node.js`; `compare-canon.py` compares by value (2,156 values) and fails a
planted 0.1% fault; `print-canon.py` prints section 5. Page API: `window.BIGQUERY_BENCH.setRung(id)` (`star`,
`cols`, `part`, `clus`, `mv`), `.setLever(name, value)` (`months` 1/3/6/12/18, `dash` `5min`/`15min`/`hourly`/`daily`,
`pricing` `ondemand`/`standard`/`enterprise`, `longterm` `append`/`rebuild`, `anti`), `.setBreak(name, on)`
(`drop_part`, `wrap_part`, `nested_star`), `.setAnti(on)`, `.reset()`, `.canon()`. Mount `<div id="bq-bench">`.
Mini widget on a2: mount `<div id="bq-mini">`, `window.BIGQUERY_BILL.set(rung)`.

Six queries (fixed): Revenue tile (dashboard), Weekly cohort (dashboard), Campaign ROAS (daily), Nested event
flatten (daily), Customer join (daily), Reorder model training (weekly, priced as CREATE MODEL). Dashboard queries use
`CURRENT_DATE('Europe/London')`, so the cache never serves them (cached-results.txt: non-deterministic date functions
are not cached). Defaults: 18 months, refresh every 15 minutes (2,880 runs a month), on-demand, append-only storage.

Scale (constructed, stated on the widget): month 1 = the constructed September; each month = the one before x
**1.5638**, so month 18 = 2,000 x September (54,230,920 raw rows, 50,587,427 mart rows at 18 months).

Honesty rail (on the widget): "Tables are constructed for Kettle & Co and scaled up as shown. Byte sizes and prices
follow BigQuery's published documentation as read on the date shown; real bytes billed depend on storage layout and
block-level pruning that the console's dry run reports exactly."

## 5. Bench canon (generated by `materials/print-canon.py`; pages quote ONLY these values, in these formats)

Growth factor G = 1.5638 a month (month 18 = 2,000 x September).

Constructed rows (month 1 = September 2026): analytics_412000042.events_* 9,779 rows, 241.51 logical bytes a row, teaclub_mart.events_flat 9,122 rows, 107.52 logical bytes a row, appsflyer_raw.installs 891 rows, 79.83 logical bytes a row, appsflyer_raw.cost 180 rows, 68.00 logical bytes a row, kettle_ops.orders 594 rows, 94.00 logical bytes a row, kettle_ops.customers 594 rows, 49.27 logical bytes a row, teaclub_mart.customer 588 rows, 104.49 logical bytes a row

Rows at 18 months: raw 54,230,920, flat 50,587,427, installs 4,941,175, cost 998,217, orders 3,294,117, customers 3,294,117, customer 3,260,843

| Rung | Query TiB a month | On-demand | Standard | Enterprise |
|---|---|---|---|---|
| 1. SELECT * | 29.034 TiB | $175.76 | $97.29 | $145.86 |
| 2. Selected columns | 11.367 TiB | $65.25 | $97.29 | $145.86 |
| 3. + partition filter | 1.265 TiB | $2.12 | $97.29 | $145.86 |
| 4. + clustered filter | 0.923 TiB | $0.46 | $97.29 | $145.86 |
| 5. + materialized view | 0.735 TiB | $0.46 | $97.29 | $145.86 |

Per query (billed per run / cost per run):

| Query | 1. SELECT * | 2. Selected columns | 3. + partition filter | 4. + clustered filter | 5. + materialized view |
|---|---|---|---|---|---|
| Revenue tile (dashboard) | 5.07 GiB / $0.0309 | 1.46 GiB / $0.0089 | 18 MB / $0.0001 | 10 MB / $0.0001 | 10 MB / $0.0001 |
| Weekly cohort (dashboard) | 5.07 GiB / $0.0309 | 2.51 GiB / $0.0153 | 433 MB / $0.0026 | 321 MB / $0.0019 | 247 MB / $0.0015 |
| Campaign ROAS (daily) | 893 MB / $0.0053 | 529 MB / $0.0032 | 253 MB / $0.0015 | 253 MB / $0.0015 | 37 MB / $0.0002 |
| Nested event flatten (daily) | 12.20 GiB / $0.0745 | 4.80 GiB / $0.0293 | 60 MB / $0.0004 | 60 MB / $0.0004 | 60 MB / $0.0004 |
| Customer join (daily) | 5.38 GiB / $0.0329 | 1.49 GiB / $0.0091 | 616 MB / $0.0037 | 189 MB / $0.0011 | 189 MB / $0.0011 |
| Reorder model training (weekly) | 325 MB / $0.0969 | 250 MB / $0.0745 | 250 MB / $0.0745 | 250 MB / $0.0745 | 250 MB / $0.0745 |

Rung 5 detail: storage $0.16 a month (13.75 GiB active, 4.70 GiB long-term); CREATE MODEL $0.30 a month (0.000954 TiB); MV refreshes 0.021 TiB; slot-hours 2428.33.

Breaks (each alone, on rung 5):
- drop_part: 17 results change; on-demand $0.46 -> $38.93; query bytes a month 0.735 -> 7.156 TiB; tile 456 MB; cohort 2.04 GiB; roas 529 MB; flatten 4.80 GiB; join 537 MB; train 250 MB
- wrap_part: 8 results change; on-demand $0.46 -> $37.96; query bytes a month 0.735 -> 7.000 TiB; tile 456 MB; cohort 2.04 GiB; roas 37 MB; flatten 60 MB; join 189 MB; train 250 MB
- nested_star: 4 results change; on-demand $0.46 -> $0.46; query bytes a month 0.735 -> 0.737 TiB; tile 10 MB; cohort 247 MB; roas 37 MB; flatten 151 MB; join 189 MB; train 250 MB

Anti-lever (LIMIT 10 on the revenue tile, rung 2): 10 rows on screen, 1.46 GiB billed per run ($0.0089).

Levers (on-demand total):
- months_1: star $0.01; mv $0.01 (std $97.13, ent $145.70)
- months_6: star $0.01; mv $0.01 (std $97.13, ent $145.70)
- months_12: star $6.17; mv $0.03 (std $97.14, ent $145.71)
- months_18: star $175.76; mv $0.46 (std $97.29, ent $145.86)
- dash_5min: star $531.92; cols $204.85; part $17.60; mv $7.62 (std $289.29, ent $433.86)
- dash_15min: star $175.76; cols $65.25; part $2.12; mv $0.46 (std $97.29, ent $145.86)
- dash_hourly: star $42.20; cols $12.91; part $0.46; mv $0.46 (std $25.29, ent $37.86)
- dash_daily: star $0.55; cols $0.46; part $0.46; mv $0.46 (std $2.29, ent $3.36)
- rebuild: mv $0.49 (std $97.33, ent $145.89)

a2 mini (revenue tile, 2,880 runs): star 5.07 GiB, $0.0309/run, 14.25 TiB a month; cols 1.46 GiB, $0.0089/run, 4.10 TiB a month; part 18 MB, $0.0001/run, 0.05 TiB a month; clus 10 MB, $0.0001/run, 0.03 TiB a month; mv 10 MB, $0.0001/run, 0.03 TiB a month


Two-number headline: SELECT * on a 15-minute dashboard costs **$175.76 a month** on demand; selected columns
$65.25; with partition filters $2.12; with cluster filters and views **$0.46** (storage $0.16 + CREATE MODEL $0.30;
queries inside the free TiB). Standard edition $97.29 and Enterprise $145.86 on every rung (our slot model).
Anti-lever: LIMIT 10 shows 10 rows and bills 1.46 GiB a run.

## 6. Build-along outputs (really run) and what is "shown"

`materials/buildalong/run_buildalong.py`, run from a scratch directory, Python 3.11.11, DuckDB 1.5.3, scikit-learn
1.9.0; outputs pinned in `materials/buildalong/outputs/b1_load.txt` .. `b7_model.txt`. Pages paste them as printed
(trim allowed, say "trimmed") and label them "run locally in DuckDB on the same files; BigQuery's console shows
the same rows" (b1, b4, b5, b6) or "computed from documented sizes" (b2, b3) or "a laptop stand-in, scikit-learn"
(b7). DuckDB dialect differences to name: DuckDB reads NDJSON with `read_json`, BigQuery loads it with a load job;
DuckDB `UNNEST(event_params) AS t(p)` vs BigQuery `UNNEST(event_params) AS p`; DuckDB lists vs BigQuery ARRAY.

Key outputs: b1 row counts (events 9,779; installs 891; cost 180; customers 594; orders 594; customer 588). b4 18,218
`event_params` elements; 510 rows with empty `user_properties`; CROSS JOIN UNNEST(user_properties) keeps 9,094
events, LEFT JOIN keeps 9,596 (distinct bundle ids); purchases by currency GBP 396 (6,119.50), JPY 138 (407,000),
no currency 66. b5 tile view 89 rows; Android 3,045.42, iOS 2,151.55, Web 1,094.63 GBP. b6 customers LEFT JOIN
installs 594 rows (no fan-out), real orders with a customer GBP 4,443.73, joined to every session_start GBP
18,158.99 (x4.09 fan-out). b7 (588 rows, 157 true; 470 train, 118 evaluate): threshold 0.50 precision 0.650 recall
0.520 accuracy 0.839 f1_score 0.578 log_loss 0.421 roc_auc 0.798; base rate 0.212 (always-no accuracy 0.788).

Everything else that is BigQuery-only (dry run panel, execution details, `INFORMATION_SCHEMA.JOBS`, `CREATE MODEL`,
`ML.EVALUATE` output, `AI.*`, row access policies, policy tags, scheduled queries, authorized views) is "shown, from
the BigQuery docs" with syntax copied from the raw `.txt`, and never shows invented output.

## 7. Re-verify before delivery
- Every price in 3.1 (pricing changes without notice), especially CREATE MODEL $312.50 per TiB and the lost CREATE
  MODEL free tier; the EU region price.
- Sandbox limits (10 GiB lifetime, 60-day expiry, unsupported list).
- AI functions list (`AI.IF`, `AI.SCORE`, `AI.CLASSIFY`, `AI.AGG`, `AI.GENERATE`, `AI.GENERATE_TABLE`,
  `AI.GENERATE_TEXT`), their sandbox status, and the Agent Platform / Vertex AI naming.
- Gemini in BigQuery feature list and editions.

## 8. Seams (teach only our side; one line and one absolute link each)

| Sibling | They own | We own |
|---|---|---|
| learn-gcp-with-phoebe (live) https://phoebefu6.github.io/learn-gcp-with-phoebe/ | resource hierarchy, IAM basics, BigQuery at overview incl. its own taxi cost meter | BigQuery in depth; link for IAM basics |
| learn-sql-with-phoebe https://phoebefu6.github.io/learn-sql-with-phoebe/ | the SQL language | BigQuery dialect specifics only |
| learn-data-warehouse-with-phoebe https://phoebefu6.github.io/learn-data-warehouse-with-phoebe/ | star schema, SCD, modelling theory | partition/cluster/physical design and cost |
| learn-firebase-with-phoebe (live) https://phoebefu6.github.io/learn-firebase-with-phoebe/ | meaning of the Analytics export schema, validation of the rows | querying it at scale and its cost |
| learn-appsflyer-with-phoebe (live) https://phoebefu6.github.io/learn-appsflyer-with-phoebe/ | attribution, raw-data meaning, Data Locker | landing and joining it |
| learn-intro-ml-with-phoebe https://phoebefu6.github.io/learn-intro-ml-with-phoebe/ | modelling theory | BigQuery ML as a product feature |
| learn-prompt-engineering-with-phoebe https://phoebefu6.github.io/learn-prompt-engineering-with-phoebe/ | prompting | AI functions as SQL features |
| learn-snowflake / learn-databricks (live) | their platforms | one comparison line at most |

## 9. Per-session coverage (outlines: `materials/outlines/<id>.md`)

Accent word in [brackets]. Difficulty chips: Leader a1-a2 🟢 Foundations, a3-a4 🟡 Intermediate, a5 🟠 Hands-on,
a6 🔴 Capstone; Builder b1-b2 🟢, b3-b4 🟡, b5-b7 🟠, b8 🔴.

| id | file | title | covers |
|---|---|---|---|
| a1 | a1-what-you-are-paying-for.html | What you are [paying] for | storage vs compute billing, on-demand vs capacity (editions), sandbox limits |
| a2 | a2-where-the-bill-comes-from.html | Where the [bill] comes from | bytes scanned, SELECT *, partition and cluster pruning, logical vs physical storage, long-term storage; mini bill widget |
| a3 | a3-one-warehouse-three-sources.html | One warehouse, three [sources] | AppsFlyer + Firebase + Kettle backend landing, datasets and locations, table ownership |
| a4 | a4-who-can-see-what.html | Who can [see] what | dataset/table IAM, authorized views, row- and column-level security, policy tags |
| a5 | a5-ai-in-the-warehouse.html | AI in the [warehouse] | BigQuery ML, Gemini in BigQuery, AI functions; what a leader asks first |
| a6 | a6-running-it-well.html | Running it [well] | maximum bytes billed, custom quotas, cost guardrails, Tea Club warehouse scorecard |
| b1 | b1-sandbox-datasets-and-loading.html | Sandbox, datasets and [loading] | sandbox project, datasets in EU, load the Tea Club files |
| b2 | b2-reading-what-a-query-costs.html | Reading what a query [costs] | dry run, bytes processed vs billed, execution details, INFORMATION_SCHEMA.JOBS |
| b3 | b3-partitioning-and-clustering.html | Partitioning and clustering, [measured] | build both with DDL, pruning rules, what defeats pruning |
| b4 | b4-nested-and-repeated-data.html | Nested and [repeated] data | UNNEST on the Firebase export, ARRAY/STRUCT, CROSS vs LEFT JOIN UNNEST, public GA4 sample |
| b5 | b5-views-materialized-views-and-scheduled-queries.html | Views, materialized views and [scheduled] queries | cost of each; what the sandbox allows |
| b6 | b6-joining-appsflyer-and-firebase.html | Joining AppsFlyer and [Firebase] | one customer table, join validated (row counts, fan-out check) |
| b7 | b7-bigquery-ml.html | [BigQuery ML] | reorder model, CREATE MODEL LOGISTIC_REG + ML.EVALUATE + ML.PREDICT; laptop stand-in |
| b8 | b8-the-cost-and-pruning-bench.html | The cost and pruning [bench] | THE BENCH + capstone |

b3 title note: learn-gcp already ships "Partitioning and clustering" as its b3 title, so the approved title carries
", measured" here (file name unchanged).

## 10. Not covered (say so where relevant)
BI Engine and Looker, Dataflow and Pub/Sub, BigQuery Omni, Dataform, vector search in depth, migration services,
BigLake beyond one line, the Storage Write API and streaming, continuous queries, BigQuery sharing (Analytics Hub),
physical storage billing in depth, remote and imported models, matrix factorization, Gemini in BigQuery's data
insights and canvas in depth. Official learning: Google Cloud Skills Boost BigQuery paths returned 403 to automated
fetch (named as "reported", digest-govern 2.17); the Professional Data Engineer exam guide PDF was read
(sections and weights in digest-govern 2.16).

## 11. Citation appendix (all read 2026-12-12; file in materials/sources)

- `access-control.txt`: https://cloud.google.com/bigquery/docs/access-control - BigQuery IAM roles and permissions
- `ai-functions.txt`: https://cloud.google.com/bigquery/docs/generative-ai-overview - Generative AI overview
- `ai-generate-tutorial.txt`: https://cloud.google.com/bigquery/docs/generate-text-tutorial-gemini
- `ai-generate.txt`: https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-generate - The AI.GENERATE function
- `ai-permissions.txt`: https://cloud.google.com/bigquery/docs/permissions-for-ai-functions - Set permissions for generative AI functions that call Gemini Enterprise Agent Pl
- `ai-semantic-tutorial.txt`: https://cloud.google.com/bigquery/docs/semantic-analysis
- `arrays.txt`: https://cloud.google.com/bigquery/docs/arrays
- `authorized-views.txt`: https://cloud.google.com/bigquery/docs/authorized-views - Authorized views
- `autoscaling.txt`: https://cloud.google.com/bigquery/docs/slots-autoscaling-intro - Understand slots  |  BigQuery  |  Google Cloud Documentation
- `batch-loading.txt`: https://cloud.google.com/bigquery/docs/batch-loading-data - Batch load data
- `best-practices-costs.txt`: https://cloud.google.com/bigquery/docs/best-practices-costs - Estimate and control costs
- `best-practices-perf.txt`: https://cloud.google.com/bigquery/docs/best-practices-performance-compute - Optimize query computation
- `bp-nested.txt`: https://cloud.google.com/bigquery/docs/best-practices-performance-nested - Use nested and repeated fields
- `bqml-e2e.txt`: https://cloud.google.com/bigquery/docs/e2e-journey - End-to-end user journeys for ML models
- `bqml-intro.txt`: https://cloud.google.com/bigquery/docs/bqml-introduction - Introduction to ML in BigQuery
- `bqml-tutorial-create.txt`: https://cloud.google.com/bigquery/docs/create-machine-learning-model - Create a machine learning model in BigQuery ML by using SQL
- `bqml-tutorial-linreg.txt`: https://cloud.google.com/bigquery/docs/linear-regression-tutorial - Set partial ordering mode for BigQuery DataFrames.
- `bqml-tutorial-logreg.txt`: https://cloud.google.com/bigquery/docs/logistic-regression-prediction - Set partial ordering mode for BigQuery DataFrames.
- `cached-results.txt`: https://cloud.google.com/bigquery/docs/cached-results - Use cached query results
- `clustered.txt`: https://cloud.google.com/bigquery/docs/clustered-tables - Introduction to clustered tables
- `column-level.txt`: https://cloud.google.com/bigquery/docs/column-level-security-intro - Introduction to column-level access control
- `control-access-datasets.txt`: https://cloud.google.com/bigquery/docs/control-access-to-resources-iam - Control access to resources with IAM
- `create-glm.txt`: https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-glm - The CREATE MODEL statement for generalized linear models
- `create-model.txt`: https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create - The CREATE MODEL statement
- `creating-clustered.txt`: https://cloud.google.com/bigquery/docs/creating-clustered-tables - Create clustered tables
- `creating-partitioned.txt`: https://cloud.google.com/bigquery/docs/creating-partitioned-tables - Create partitioned tables
- `custom-quotas.txt`: https://cloud.google.com/bigquery/docs/custom-quotas - Create custom query quotas
- `data-types.txt`: https://cloud.google.com/bigquery/docs/reference/standard-sql/data-types
- `dataset-create.txt`: https://cloud.google.com/bigquery/docs/datasets - Create datasets
- `datasets-intro.txt`: https://cloud.google.com/bigquery/docs/datasets-intro - Introduction to datasets
- `dml.txt`: https://cloud.google.com/bigquery/docs/reference/standard-sql/dml-syntax - Data manipulation language (DML) statements in GoogleSQL
- `dry-run.txt`: https://cloud.google.com/bigquery/docs/running-queries - Run a query
- `editions-intro.txt`: https://cloud.google.com/bigquery/docs/editions-intro - Understand
- `estimate-costs.txt`: https://cloud.google.com/bigquery/docs/estimate-costs - Estimate and control costs  |  BigQuery  |  Google Cloud Documentation
- `firebase-bq.txt`: https://firebase.google.com/docs/projects/bigquery-export
- `ga-bq-link.txt`: https://support.google.com/analytics/answer/9823238 - Set up BigQuery Export - Analytics Help
- `ga-bq-setup.txt`: https://support.google.com/analytics/answer/9358801 - BigQuery Export - Analytics Help
- `ga4-demo.txt`: https://developers.google.com/analytics/bigquery/web-ecommerce-demo-dataset - BigQuery sample dataset for Google Analytics ecommerce web implementation  |
- `ga4-export-schema.txt`: https://support.google.com/analytics/answer/7029846 - BigQuery Export schema - Analytics Help
- `gemini-overview.txt`: https://cloud.google.com/bigquery/docs/gemini-overview - Gemini in BigQuery overview
- `gemini-pricing.txt`: https://cloud.google.com/products/gemini/pricing - Gemini for Google Cloud pricing
- `gemini-setup.txt`: https://cloud.google.com/gemini/docs/bigquery/set-up-gemini - Set up Gemini in BigQuery  |  Google Cloud Documentation
- `iam-predefined.txt`: https://cloud.google.com/bigquery/docs/access-control-basic-roles - Basic roles and permissions
- `jobs-schema.txt`: https://cloud.google.com/bigquery/docs/information-schema-jobs - JOBS view
- `loading-csv.txt`: https://cloud.google.com/bigquery/docs/loading-data-cloud-storage-csv - Load CSV data from Cloud Storage
- `locations.txt`: https://cloud.google.com/bigquery/docs/locations - BigQuery locations
- `ml-evaluate.txt`: https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-evaluate - The ML.EVALUATE function
- `ml-generate-text.txt`: https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-generate-text - The ML.GENERATE_TEXT function
- `ml-predict.txt`: https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-predict - The ML.PREDICT function
- `mv-best.txt`: https://cloud.google.com/bigquery/docs/materialized-views-best-practices - Use materialized views  |  BigQuery  |  Google Cloud Documentation
- `mv-create.txt`: https://cloud.google.com/bigquery/docs/materialized-views-create - Create materialized views
- `mv-intro.txt`: https://cloud.google.com/bigquery/docs/materialized-views-intro - Introduction to materialized views
- `nested.txt`: https://cloud.google.com/bigquery/docs/nested-repeated - Specify nested and repeated columns in table schemas
- `partitioned.txt`: https://cloud.google.com/bigquery/docs/partitioned-tables - Introduction to partitioned tables
- `pde-exam-guide.txt`: https://services.google.com/fh/files/misc/professional_data_engineer_exam_guide_english.pdf
- `pde-guide.txt`: https://cloud.google.com/learn/certification/guides/data-engineer - Professional Data Engineer Certification  |  Learn  |  Google Cloud
- `policy-tags.txt`: https://cloud.google.com/bigquery/docs/column-level-security - Restrict access with column-level access control
- `pricing.txt`: https://cloud.google.com/bigquery/pricing - BigQuery
- `query-plan.txt`: https://cloud.google.com/bigquery/docs/query-plan-explanation
- `querying-clustered.txt`: https://cloud.google.com/bigquery/docs/querying-clustered-tables - Query clustered tables
- `querying-partitioned.txt`: https://cloud.google.com/bigquery/docs/querying-partitioned-tables - Query partitioned tables
- `quotas.txt`: https://cloud.google.com/bigquery/quotas - Quotas and limits  |  BigQuery  |  Google Cloud Documentation
- `reservations.txt`: https://cloud.google.com/bigquery/docs/reservations-intro - Introduction to workload management
- `row-level.txt`: https://cloud.google.com/bigquery/docs/row-level-security-intro - Introduction to BigQuery row-level
- `sandbox.txt`: https://cloud.google.com/bigquery/docs/sandbox - Try BigQuery using the sandbox
- `scheduling.txt`: https://cloud.google.com/bigquery/docs/scheduling-queries - Scheduling queries
- `slots.txt`: https://cloud.google.com/bigquery/docs/slots - Understand slots
- `storage-overview.txt`: https://cloud.google.com/bigquery/docs/storage_overview - Overview of BigQuery storage
- `table-expiration.txt`: https://cloud.google.com/bigquery/docs/managing-tables - Manage tables
- `troubleshoot-billing.txt`: https://cloud.google.com/bigquery/docs/troubleshoot-access-control - Troubleshoot access control issues
- `updating-datasets.txt`: https://cloud.google.com/bigquery/docs/updating-datasets - Update dataset properties
- `views.txt`: https://cloud.google.com/bigquery/docs/views-intro - Introduction to logical views
- `wildcard.txt`: https://cloud.google.com/bigquery/docs/querying-wildcard-tables - Query multiple tables using a wildcard table
