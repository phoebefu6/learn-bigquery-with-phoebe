# digest-cost - BigQuery cost, storage, partitioning, clustering, editions (read 2026-12-12)

- Three editions: "is available in 3 editions: Standard, Enterprise, and Enterprise Plus." - pricing.txt, Capacity compute pricing.
All quotes verbatim from the files named, read 2026-12-12. Partial reads: pricing (on-demand, capacity, storage, free tier), data-types (Data type sizes), quotas (query jobs, partitioned tables), jobs-schema (schema, scope, billing examples), locations (multi-regions, specify, default), dry-run (Dry run, Query settings), updating-datasets (expiration, billing model); the rest whole. estimate-costs.txt is the same page as best-practices-costs.txt (redirect). cached-results.txt was fetched by this agent with fetch_docs.py.

## 1 Files read

| File | URL |
|---|---|
| pricing.txt | https://cloud.google.com/bigquery/pricing |
| sandbox.txt | https://cloud.google.com/bigquery/docs/sandbox |
| data-types.txt | https://cloud.google.com/bigquery/docs/reference/standard-sql/data-types |
| storage-overview.txt | https://cloud.google.com/bigquery/docs/storage_overview |
| datasets-intro.txt | https://cloud.google.com/bigquery/docs/datasets-intro |
| updating-datasets.txt | https://cloud.google.com/bigquery/docs/updating-datasets |
| partitioned.txt | https://cloud.google.com/bigquery/docs/partitioned-tables |
| creating-partitioned.txt | https://cloud.google.com/bigquery/docs/creating-partitioned-tables |
| querying-partitioned.txt | https://cloud.google.com/bigquery/docs/querying-partitioned-tables |
| clustered.txt | https://cloud.google.com/bigquery/docs/clustered-tables |
| creating-clustered.txt | https://cloud.google.com/bigquery/docs/creating-clustered-tables |
| querying-clustered.txt | https://cloud.google.com/bigquery/docs/querying-clustered-tables |
| best-practices-costs.txt | https://cloud.google.com/bigquery/docs/best-practices-costs |
| estimate-costs.txt | https://cloud.google.com/bigquery/docs/estimate-costs |
| best-practices-perf.txt | https://cloud.google.com/bigquery/docs/best-practices-performance-compute |
| dry-run.txt | https://cloud.google.com/bigquery/docs/running-queries |
| cached-results.txt | https://cloud.google.com/bigquery/docs/cached-results |
| query-plan.txt | https://cloud.google.com/bigquery/docs/query-plan-explanation |
| editions-intro.txt | https://cloud.google.com/bigquery/docs/editions-intro |
| slots.txt | https://cloud.google.com/bigquery/docs/slots |
| autoscaling.txt | https://cloud.google.com/bigquery/docs/slots-autoscaling-intro |
| reservations.txt | https://cloud.google.com/bigquery/docs/reservations-intro |
| custom-quotas.txt | https://cloud.google.com/bigquery/docs/custom-quotas |
| jobs-schema.txt | https://cloud.google.com/bigquery/docs/information-schema-jobs |
| quotas.txt | https://cloud.google.com/bigquery/quotas |
| locations.txt | https://cloud.google.com/bigquery/docs/locations |

## 2 Facts by topic

### 2.1 Compute pricing models and on-demand rules (pricing.txt)

- Two models: on-demand "you are charged for the number of bytes processed by each query" - pricing.txt, Compute pricing models.
- Capacity: "you are charged for compute capacity used to run queries, measured in slots (virtual CPUs) over time" - pricing.txt, Compute pricing models.
- Default model: "By default, queries are billed using the on-demand (per TiB) pricing model" - pricing.txt, On-demand compute pricing.
- On-demand concurrency: "you will generally have access to up to 2,000 concurrent slots, shared among all queries in a single project" - pricing.txt, On-demand compute pricing.
- Column charging: "You're charged according to the total data processed in the columns you select" - pricing.txt, Pricing details.
- Errors and cache free: "You aren't charged for queries that return an error or for queries that retrieve results from the cache" - pricing.txt, Pricing details.
- Rounding and minimums: "Charges are rounded up to the nearest MB, with a minimum 10 MB data processed per table referenced by the query" - pricing.txt, Pricing details. Same sentence continues: "and with a minimum 10 MB data processed per query."
- Cancel: "Canceling a running query job might incur charges up to the full cost for the query" - pricing.txt, Pricing details.
- LIMIT: "you're charged according to the data processed in the columns you select, even if you set an explicit LIMIT" - pricing.txt, Pricing details.
- Cost controls listed: "User-level and project-level custom cost controls" and "The maximum bytes billed by a query" - pricing.txt, Pricing details.
- Units: "1 GiB is 2 30 bytes (1,024 MiB)" and "1 tebibyte (TiB) is 2 40 bytes (1,024 GiB)" (superscripts flattened in the export) - pricing.txt, Storage pricing details.

### 2.2 Free tier, sandbox, free operations

- Free tier storage: "The first 10 GiB per month is free." - pricing.txt, Free usage tier.
- Free tier queries: "The first 1 TiB of query data processed per month is free." - pricing.txt, Free usage tier.
- Sandbox storage: "You are granted a lifetime limit of 10 GiB of storage. This quota is not refunded upon data deletion." - sandbox.txt, Limitations.
- Sandbox compute: "the same free compute limit as the BigQuery free tier of 1 TiB of processed query data each month" - sandbox.txt, Limitations.
- Sandbox expiry: "all tables, views, and partitions automatically expire after 60 days" - sandbox.txt, Limitations.
- Sandbox unsupported: "Streaming data", "Data manipulation language (DML) statements", "Continuous queries", "BigQuery Data Transfer Service", "Edition-only features" - sandbox.txt, Limitations.
- Error: "Running unsupported features without a linked Cloud Billing account returns a `billingNotEnabled` error" - sandbox.txt, Limitations.
- Free ops: "You are not charged for batch loading data using the shared slot pool." - pricing.txt, Free operations.

### 2.3 Cache (cached-results.txt, pricing.txt, storage-overview.txt)

- Lifetime: "Temporary cached results tables are maintained per user and per project for approximately 24 hours" - cached-results.txt, intro.
- Billing: "`statistics.query.cacheHit` returns as `true`, and you are not charged for the query" - cached-results.txt, Pricing and quotas.
- Not cached when: "When a destination table is specified in the job configuration" - cached-results.txt, Exceptions.
- Not cached: "If the query uses non-deterministic functions; for example, date and time functions such as `CURRENT_TIMESTAMP()`" - cached-results.txt, Exceptions.

### 2.4 Data type logical byte sizes (data-types.txt, "Data type sizes")

Table heading: "Use the following table to see the size in logical bytes for each supported data type."

| Type | Size (verbatim) |
|---|---|
| `ARRAY` | "The sum of the size of its elements." Example: 4 x `INT64` "is calculated as 32 logical bytes (4 entries x 8 logical bytes)" |
| `BIGNUMERIC` | "32 logical bytes" |
| `BOOL` | "1 logical byte" |
| `BYTES` | "2 logical bytes + the number of logical bytes in the value" |
| `DATE` | "8 logical bytes" |
| `DATETIME` | "8 logical bytes" |
| `FLOAT64` | "8 logical bytes" |
| `GEOGRAPHY` | "16 logical bytes + 24 logical bytes * the number of vertices in the geography type" |
| `INT64` | "8 logical bytes" |
| `INTERVAL` | "16 logical bytes" |
| `JSON` | "The number of logical bytes in UTF-8 encoding of the JSON-formatted string equivalent after canonicalization." |
| `NUMERIC` | "16 logical bytes" |
| `RANGE` | "16 logical bytes" |
| `STRING` | "2 logical bytes + the UTF-8 encoded string size" |
| `STRUCT` | "0 logical bytes + the size of the contained fields" |
| `TIME` | "8 logical bytes" |
| `TIMESTAMP` | "8 logical bytes" |

- NULL: "A `NULL` value for any data type is calculated as 0 logical bytes." - data-types.txt, Data type sizes.
- On-demand always logical: "BigQuery always uses logical (uncompressed) bytes to calculate on-demand query costs." - best-practices-costs.txt, On-demand query size calculation (note).

### 2.5 Storage pricing and billing model

- Active: "includes any table or table partition that has been modified in the last 90 days." - pricing.txt, Storage pricing.
- Long-term: "has not been modified for 90 consecutive days. The price of storage for that table automatically drops by approximately 50%." - pricing.txt, Storage pricing.
- Per partition: "Each partition of a partitioned table is considered separately for long-term storage pricing." - pricing.txt, Storage pricing details.
- Timer reset: "If the table is edited, the price reverts back to the regular storage pricing, and the 90-day timer starts counting from zero." - pricing.txt. Resetting actions listed: loading, copying into, writing query results to, DML, `CREATE OR REPLACE TABLE`, streaming (Storage Write API).
- Not reset: "Querying a table", "Creating a view that queries a table", "Exporting data from a table", "Copying a table (to another destination table)", "Patching or updating a table resource" - pricing.txt.
- Two models: "BigQuery offers two storage billing models: **logical** (uncompressed) and **physical** (compressed)." - storage-overview.txt.
- Default: "Logical billing: You are billed based on the uncompressed size of the data. This is the default model." - storage-overview.txt.
- Switch rules: "it takes 24 hours for the change to take effect" and "you must wait 14 days before you can change the storage billing model again" - updating-datasets.txt, Update storage billing models.
- SQL: `ALTER SCHEMA DATASET_NAME SET OPTIONS( storage_billing_model = 'BILLING_MODEL');` with `LOGICAL` or `PHYSICAL` - updating-datasets.txt. bq: `bq update -d --storage_billing_model=BILLING_MODEL PROJECT_ID:DATASET_NAME`.
- Time travel default: "Reducing the time travel window from the default value of seven days" - best-practices-costs.txt.

### 2.6 Datasets: location and default table expiration

- Location set at creation: "You specify a location for storing your BigQuery data when you create a dataset." - datasets-intro.txt, Location.
- Fixed: "After you create the dataset, its location cannot be changed directly." - datasets-intro.txt, Location (workarounds: cross-region replication, copy datasets, recreate).
- Default job location: "If default location isn't set, the job runs in the `US` multi-region." - datasets-intro.txt, Location.
- Expiration precedence: "If you set the expiration when the table is created, the dataset's default table expiration is ignored." - updating-datasets.txt, Update default table expiration times.
- SQL: `ALTER SCHEMA mydataset SET OPTIONS( default_table_expiration_days = 3.75);` - updating-datasets.txt.
- bq: `bq update --default_table_expiration 7200 mydataset`; "The minimum value is 3600 seconds (one hour)." - updating-datasets.txt.

### 2.7 Partitioning (partitioned, creating-partitioned, querying-partitioned, quotas)

- Pruned bytes free: "The pruned partitions are not included when calculating the bytes scanned by the query." - querying-partitioned.txt, Overview.
- Types: integer range ("ranges of values in a specific `INTEGER` column"), time-unit column ("`DATE`,`TIMESTAMP`, or `DATETIME` column"), ingestion time - partitioned.txt, Types of partitioning.
- Pseudocolumns: "An ingestion-time partitioned table has a pseudocolumn named `_PARTITIONTIME`." and `_PARTITIONDATE` "contains the UTC date" - partitioned.txt; `_PARTITIONDATE` exists "If the partition granularity is daily" - querying-partitioned.txt.
- One column only: "BigQuery does not support partitioning by multiple columns." - partitioned.txt, Limitations.
- No in-place convert: "You cannot directly convert an existing non-partitioned table to a partitioned table." - partitioned.txt, Limitations.
- Max partitions: "Each partitioned table can have up to 10,000 partitions, excluding the `__NULL__` and `__UNPARTITIONED__` partitions." - quotas.txt, Partitioned tables; partitioned.txt: "a system limit of 10,000 partitions per table".
- DDL (daily): `CREATE TABLE mydataset.newtable (transaction_id INT64, transaction_date DATE) PARTITION BY transaction_date OPTIONS ( partition_expiration_days = 3, require_partition_filter = TRUE);` - creating-partitioned.txt, SQL.
- Integer: `PARTITION BY RANGE_BUCKET(customer_id, GENERATE_ARRAY(0, 100, 10))` - creating-partitioned.txt.
- require_partition_filter error: "Cannot query over table 'project_id.dataset.table' without a filter that can be used for partition elimination" - querying-partitioned.txt.
- Filter eligibility: "There must be at least one predicate that only references a partitioning column" - querying-partitioned.txt; `OR` with another column is "not sufficient, and will result in an error".
- Constant filter: "filter the partitioning column using a constant expression, rather than a dynamic expression" - querying-partitioned.txt. Subquery example `WHERE t1.ts = (SELECT timestamp FROM table3 WHERE key = 2)` "doesn't prune partitions".
- Isolate the column: "isolate the partitioning column on one side of a comparison operator, or wrap the column only in a supported built-in function" - querying-partitioned.txt.
- Supported functions (if other args constant): `DATE_ADD`, `DATE_DIFF`, `DATE_SUB`, `DATE_TRUNC`, `EXTRACT` with `YEAR` part; `DATETIME_DIFF`; `TIMESTAMP_ADD`, `TIMESTAMP_DIFF`, `TIMESTAMP_SUB`, `TIMESTAMP_TRUNC`, `EXTRACT` with `DATE` or `YEAR` parts; `FORMAT_TIMESTAMP` with `%F`, `%Y-%m-%d`, `%Y%m%d` - querying-partitioned.txt.
- Everything else: "Other functions and complex mathematical operations will require a full table scan." - querying-partitioned.txt.
- Defeats pruning examples: `WHERE FORMAT_DATE('%Y-%m-%d %H', ts) = '2025-03-28 20';`, `WHERE EXTRACT(MONTH FROM ts) = 3 AND EXTRACT(HOUR FROM ts) = 20`, `WHERE ts + INTERVAL 1 DAY > CURRENT_TIMESTAMP()` - querying-partitioned.txt.
- Prunes: `WHERE DATE(datehour) = '2025-03-30'` and `CAST(datehour AS DATE) = '2025-03-30'` listed among predicates that "support partition pruning" - querying-partitioned.txt.
- Integer range: "Partition pruning is not supported for functions over an integer range partitioned column." e.g. `customer_id + 1 BETWEEN 30 AND 50` scans entire table - querying-partitioned.txt.
- AND vs OR: "If `AND` is changed to `OR`, partition pruning won't work" - querying-partitioned.txt.
- Verify: "You can use dry run to verify if partition pruning is supported on your particular query." - querying-partitioned.txt.

### 2.8 Clustering (clustered, creating-clustered, querying-clustered)

- Estimate caveat: "Because the number of blocks to scan isn't known until a query runs, you don't receive an accurate cost estimate before execution." - clustered.txt.
- Block pruning billing: "Only the scanned blocks are used to calculate the bytes of data processed by the query." - clustered.txt, Block pruning.
- Partition plus cluster when: "You need a strict query cost estimate before you run a query." and "average partition size of at least 10 GB per partition" - clustered.txt.
- Column types: `BIGNUMERIC`, `BOOL`, `DATE`, `DATETIME`, `GEOGRAPHY`, `INT64`, `NUMERIC`, `RANGE`, `STRING`, `TIMESTAMP`; must be "top-level, non-repeated" - clustered.txt.
- Up to 4: "You can only specify up to four clustering columns." - clustered.txt, Limitations; also creating-clustered.txt.
- Order: "the column order determines which columns take precedence" - clustered.txt; "place the most frequently filtered or aggregated column first" - creating-clustered.txt.
- Filter in sort order: "include one or more of the clustered columns in left-to-right sort order, starting with the first column" - querying-clustered.txt.
- Functions defeat pruning: `CAST(customer_id AS STRING) = "10000"` "won't prune blocks because a clustered column ... is used in a function" - querying-clustered.txt.
- DDL: `CREATE TABLE mydataset.myclusteredtable ( customer_id STRING, transaction_amount NUMERIC ) CLUSTER BY customer_id OPTIONS ( description = 'a table clustered by customer_id');` - creating-clustered.txt.
- LIMIT on clustered: "With a clustered table, a `LIMIT` clause can reduce the number of bytes scanned" - best-practices-costs.txt.

### 2.9 Cost estimation, dry run, max bytes billed, LIMIT, SELECT *

- Dry run gives: "estimate of charges in on-demand mode", "validation of your query", "approximate bytes processed by your query in capacity mode" - dry-run.txt, Dry run.
- Dry run free: "Dry runs don't use query slots, and you are not charged for performing a dry run." - dry-run.txt.
- bq: `bq query --use_legacy_sql=false --dry_run '...'`; response "Query successfully validated. Assuming the tables are not modified, running this query will process 10918 bytes of data." - dry-run.txt.
- API: "submit a query job with `dryRun` set to `true`" - dry-run.txt. Python: `bigquery.QueryJobConfig(dry_run=True, use_query_cache=False)` - best-practices-costs.txt.
- Upper bound: "The estimate of the number of bytes that is billed for a query is an upper bound" - best-practices-costs.txt, Check the estimated cost.
- Max bytes billed: "If the number of estimated bytes is beyond the limit, then the query fails without incurring a charge." - best-practices-costs.txt, Restrict the number of bytes billed per query.
- Clustered caveat: "a query on a clustered table can fail, even though the actual bytes billed wouldn't exceed the maximum bytes billed setting" - best-practices-costs.txt.
- Error text: "`Error: Query exceeded limit for bytes billed: 1000000. 10485760 or higher required.`" - best-practices-costs.txt. (10485760 = 10 x 1,048,576 bytes, i.e. 10 MiB - arithmetic by digest author.)
- Settings: console "Edit > Query settings > Advanced options" field "Maximum bytes billed"; bq `--maximum_bytes_billed`; API `maximumBytesBilled` in `JobConfigurationQuery` or `QueryRequest` - best-practices-costs.txt.
- LIMIT: "For non-clustered tables, applying a `LIMIT` clause to a query doesn't affect the amount of data that is read." - best-practices-costs.txt.
- LIMIT on SELECT *: "Applying a `LIMIT` clause to a `SELECT *` query does not affect the amount of data read." - best-practices-perf.txt, Avoid `SELECT *`.
- SELECT * EXCEPT: `SELECT * EXCEPT (col1, col2, col5) FROM mydataset.newtable` "can greatly reduce the amount of data that is read" - best-practices-perf.txt.
- On-demand only cap: "When you use the on-demand pricing model, the only way to restrict costs is to configure project-level or user-level daily quotas." - best-practices-costs.txt.
- Small tables: "When you query small tables, even a KB-sized table, you are charged for at least 10 MiB for each query." - best-practices-costs.txt, Troubleshooting.

### 2.10 Query plan (execution details, stages, slot ms) - query-plan.txt

- Stages: "it converts the SQL into an execution graph that consists of *stages*. Stages are composed of *steps*" - query-plan.txt, Background.
- Shuffle: "Stages communicate with one another by using **shuffle**" - query-plan.txt.
- Cost stat: "Top level job statistics provide individual query cost using `totalSlotMs`" - query-plan.txt; `totalSlotMs` = "A cumulative representation of the slot milliseconds used by the query."
- READ and cost: "The amount of data scanned impacts cost when using on-demand slots and affects performance when using reservations." - query-plan.txt, READ step.

### 2.11 Editions, slots, autoscaling, reservations, commitments

- Commitments: Standard "No access to capacity commitments"; Enterprise / Plus "1-year commitment at 20% discount or 3-year commitment at 40% discount" - editions-intro.txt.
- Autoscale step: "Slots always autoscale to a multiple of 50." and "Scaling up is based on actual usage, and is rounded up to the nearest 50 slot increment." - autoscaling.txt.
- Billed scaled not used: "You are charged for the number of scaled slots, not the number of slots used." - autoscaling.txt; "This charge applies even if the job that causes BigQuery to scale up fails."
- Scale-down window: "Any autoscaled capacity is retained for at least 60 seconds. This 60-second period is called the scale-down window." - autoscaling.txt. New peak resets it.
- Fluid scaling: "removes the one-minute minimum duration ... This feature doesn't change the 50-slot scaling increments." - autoscaling.txt.
- Baseline: "The baseline is the minimum number of slots that will always be allocated to the reservation, and you will always be charged for them." - autoscaling.txt.
- Max: "you assign a reservation a maximum number of slots (the max reservation size)"; autoscale slots = max minus baseline - autoscaling.txt.
- Editions fully on demand: "setting the baseline of the reservation to 0 and the maximum to a setting that meets your workload needs" - best-practices-costs.txt.
- Billing vs JOBS: "BigQuery autoscales in multiples of 50 slots, which leads to billing for the nearest multiple" and "at least 1 minute being charged even if the query used the slots for less time" - best-practices-costs.txt, Troubleshooting.
- Do not use JOBS for billing: "don't use the jobs information schema to match the billing" - autoscaling.txt.
- Out-of-region job: "If you run a job outside the location of your capacity, pricing for that job automatically shifts to on-demand pricing." - locations.txt.

### 2.12 Custom quotas and query limits (custom-quotas.txt, quotas.txt)

- Quota IDs: `QueryUsagePerDay` (project) and `QueryUsagePerUserPerDay` (each user and service account) - custom-quotas.txt.
- Defaults: "The default limit for the `QueryUsagePerDay` quota is 200 Tebibytes (TiB) of data processed per project per day." and per user "unlimited" - custom-quotas.txt; quotas.txt agrees ("200 Tebibytes (TiB)", "Unlimited").
- On-demand only: "Query usage quotas apply only to the on-demand query pricing model." - custom-quotas.txt.
- Reset: "Daily quotas are reset at midnight Pacific Time." - custom-quotas.txt.
- Error: `quotaExceeded`; "Custom quota exceeded: Your usage exceeded the custom quota for QueryUsagePerDay, which is set by your administrator." - custom-quotas.txt.
- Max bytes billed in quotas.txt: NOT STATED (the setting is documented in best-practices-costs.txt).

### 2.13 INFORMATION_SCHEMA.JOBS (jobs-schema.txt)

- Region qualifier: "Queries against this view must include a region qualifier." Syntax ``[PROJECT_ID.]`region-REGION`.INFORMATION_SCHEMA.JOBS[_BY_PROJECT]``, e.g. `` `region-us` `` or `` `myproject`.`region-us-central1`.INFORMATION_SCHEMA.JOBS `` - jobs-schema.txt, Scope and syntax.
- Location match: "The location of the query execution must match the region of the `INFORMATION_SCHEMA` view." - jobs-schema.txt.
- Retention: "job history for the past 180 days" - jobs-schema.txt, Data retention.
- `total_bytes_processed` (`INTEGER`): "Total bytes processed by the job." - jobs-schema.txt.
- `total_bytes_billed` (`INTEGER`): on-demand "contains the total bytes billed for the job"; flat-rate "informational only" - jobs-schema.txt.
- RLS: both bytes columns "values are empty for queries that read from tables with row-level access policies" - jobs-schema.txt.
- `total_slot_ms` (`INTEGER`): "Slot milliseconds for the last execution of the job, excluding prior retries, if any." - jobs-schema.txt.
- `cache_hit` (`BOOLEAN`): "Whether the query results of this job were from a cache." (parent of multi-statement is `NULL`) - jobs-schema.txt.
- `statement_type` (`STRING`): "For example, `DELETE`, `INSERT`, `SCRIPT`, `SELECT`, or `UPDATE`." - jobs-schema.txt.
- Exclude SCRIPT: "exclude the `SCRIPT` statement type, otherwise some values might be counted twice" - jobs-schema.txt.
- Filter creation_time: "filter on the `creation_time` column whenever possible" (prunes partitions) - jobs-schema.txt, Examples.
- Billing example converts with `total_bytes_billed / 1024 / 1024 / 1024 / 1024` times `PRICE_PER_TIB`, and "Jobs are billed by end_time in PST8PDT timezone" - jobs-schema.txt, Compare on-demand job usage to billing data.

### 2.14 Locations (locations.txt, datasets-intro.txt)

- Multi-regions: `EU` ("member states of the European Union") and `US` ("Data centers in the United States") - locations.txt, Multi-regions.
- Match rule: "BigQuery returns an error if the specified location does not match the location of the datasets in the request." - locations.txt, Specify locations.
- Region vs multi-region: "Single-region locations don't match multi-region locations, even where the single-region location is contained within the multi-region location." Mixed refs run as a "global query" - locations.txt.
- Default: "If default location isn't set, the job runs in the `US` multi-region." - locations.txt, Default location.
- Dataset location fixed: "After you create the dataset, its location cannot be changed directly." - datasets-intro.txt.

## 3 Sandbox verdicts

Anchor: sandbox.txt Limitations. "Unsupported" list: "Streaming data", "Data manipulation language (DML) statements", "Continuous queries", "BigQuery Data Transfer Service", "Edition-only features" ("including but not limited to").

| Capability | Verdict | Quote / basis |
|---|---|---|
| Query public data, on-demand bytes | works in sandbox | "the same free compute limit as the BigQuery free tier of 1 TiB of processed query data each month" - sandbox.txt |
| Storage | works, capped | "lifetime limit of 10 GiB of storage. This quota is not refunded upon data deletion." - sandbox.txt |
| Tables / partitions lifetime | works, 60-day expiry | "all tables, views, and partitions automatically expire after 60 days" - sandbox.txt |
| Partitioned tables (`PARTITION BY`, `require_partition_filter`) | works (implied) | not on the unsupported list; sandbox.txt names "partitions" among resources that expire. Explicit "supported" statement NOT STATED |
| Clustered tables (`CLUSTER BY`) | NOT STATED | not on unsupported list; no mention in sandbox.txt |
| Re-cluster existing data via `UPDATE` | needs billing | DML unsupported - "Data manipulation language (DML) statements" - sandbox.txt |
| Dry run / query validator | works (inferred) | sandbox tutorial: "a check mark appears along with the amount of data that the query processes" - sandbox.txt; "you are not charged for performing a dry run" - dry-run.txt |
| `maximum_bytes_billed` setting | NOT STATED | no sandbox mention |
| Query cache | NOT STATED for sandbox | cache is "Single-user caching" for on-demand - editions-intro.txt |
| Table Preview tab / `bq head` | NOT STATED for sandbox | preview is "at no charge and without affecting quotas" - best-practices-costs.txt |
| Default table expiration change | works only after upgrade per docs | "Once you have upgraded from the BigQuery sandbox, you should update the default expiration times" - sandbox.txt |
| Storage billing model switch (`storage_billing_model`) | NOT STATED | no sandbox mention |
| `INFORMATION_SCHEMA.JOBS` | NOT STATED | no sandbox mention |
| Custom query quotas | NOT STATED | quotas apply "only to the on-demand query pricing model" - custom-quotas.txt |
| Editions, reservations, autoscaling, commitments | needs billing | "Edition-only features" unsupported - sandbox.txt; upgrade step 2 "Explore BigQuery editions" after "Enable billing" |
| Streaming (streaming buffer, `_PARTITIONTIME IS NULL` patterns) | needs billing | "Streaming data" unsupported - sandbox.txt |
| Error on unsupported feature | - | "returns a `billingNotEnabled` error" - sandbox.txt |

## 4 Prices and numbers (date read 2026-12-12; re-verify before delivery)

Default region on pricing.txt: every price table's region selector lists "Iowa (us-central1)" first (the rendered default); storage worked examples say "if you are using active logical storage in us-central1". All prices below are that default region, USD. Prices for `US` / `EU` multi-region are NOT STATED in the export (only the default selection rendered).

| Item | Value | Source |
|---|---|---|
| On-demand query | "$6.25 / 1 tebibyte" | pricing.txt |
| Free query tier | "The first 1 TiB per month is free." | pricing.txt |
| Free storage tier | "The first 10 GiB per month is free." (each storage SKU row) | pricing.txt |
| Minimum per table referenced | "minimum 10 MB data processed per table referenced by the query" | pricing.txt |
| Minimum per query | "a minimum 10 MB data processed per query" | pricing.txt |
| Rounding | "Charges are rounded up to the nearest MB" | pricing.txt |
| Max bytes billed floor shown in error | "10485760 or higher required" | best-practices-costs.txt |
| Standard slot-hour (PAYG) | "$0.04 / 1 hour" | pricing.txt |
| Standard BigQuery CUD 1 yr / 3 yr | "$0.036 / 1 hour" / "$0.032 / 1 hour" | pricing.txt |
| Enterprise slot-hour (PAYG) | "$0.06 / 1 hour" | pricing.txt |
| Enterprise BigQuery CUD 1 yr / 3 yr | "$0.054" / "$0.048" | pricing.txt |
| Enterprise Resource CUD 1 yr / 3 yr | "$0.048" / "$0.036" | pricing.txt |
| Enterprise Plus slot-hour (PAYG) | "$0.10 / 1 hour" | pricing.txt |
| Enterprise Plus BigQuery CUD 1 yr / 3 yr | "$0.09" / "$0.08" | pricing.txt |
| Enterprise Plus Resource CUD 1 yr / 3 yr | "$0.08" / "$0.06" | pricing.txt |
| Edition billing granularity | "Billed per second with a 1-minute minimum" (fluid scaling: per-second, no minimum) | pricing.txt |
| Autoscale increment | "Slots always autoscale to a multiple of 50." | autoscaling.txt |
| Scale-down window | "retained for at least 60 seconds" | autoscaling.txt |
| Commitment discount | "1-year commitment at 20% discount or 3-year commitment at 40% discount" | editions-intro.txt |
| Active logical storage | "$0.000031507 / 1 gibibyte hour" | pricing.txt |
| Long-term logical storage | "$0.000021918 / 1 gibibyte hour" | pricing.txt |
| Active physical storage | "$0.000054795 / 1 gibibyte hour" | pricing.txt |
| Long-term physical storage | "$0.000027397 / 1 gibibyte hour" | pricing.txt |
| Monthly equivalents (digest arithmetic x 730 h, matching the page's "$23.552" per TiB-month example) | active logical ~$0.023/GiB-month; long-term logical ~$0.016; active physical ~$0.040; long-term physical ~$0.020 | computed from pricing.txt |
| Sandbox storage / expiry | 10 GiB lifetime; 60 days | sandbox.txt |
| Default `QueryUsagePerDay` | "200 Tebibytes (TiB)" | custom-quotas.txt, quotas.txt |
| Long-term threshold / billing-model switch | "90 consecutive days" / 24 h effect, 14 days between switches | pricing.txt / updating-datasets.txt |
| Commitment size | "50-slot minimum and increments of 50 slots" | pricing.txt |
| Limits | "10,000 partitions" per table; "up to four" clustering columns; "2,000 slots per project" on-demand; cache "approximately 24 hours"; JOBS "past 180 days" | quotas.txt; clustered.txt; quotas.txt; cached-results.txt; jobs-schema.txt |

Bench recipe inputs (verbatim-backed): bytes = sum over referenced columns of per-type logical bytes x rows (data-types.txt); NULL = 0 bytes; per table max(bytes, 10 MB); per query max(sum, 10 MB); round up to MB; first 1 TiB/month free; then $6.25 per TiB (2^40 bytes). Whether "MB" means 10^6 or 2^20 bytes: see section 5.

## 5 Docs disagree

1. 10 MB vs 10 MiB minimum. pricing.txt: "a minimum 10 MB data processed per table referenced by the query". best-practices-costs.txt: "The minimum "processed data per referenced table" billed for a BigQuery query is 10 MiB". reservations.txt also says "(minimum 10 MiB per query)". The max-bytes-billed error prints "10485760 or higher required" (= 10 MiB). Rounding unit "nearest MB" is never defined as 10^6 or 2^20 bytes (NOT STATED).
2. Free tier scope and unit. pricing.txt: "The first 1 TiB ... free" and "per 1 month / account". best-practices-costs.txt: "Each project is provided with 1 TB of free tier querying per month". (account vs project; TiB vs TB)
3. Long-term discount size. pricing.txt and best-practices-costs.txt say "approximately 50%" / "drops by 50 percent", but pricing.txt's own us-central1 logical rates ($0.000021918 vs $0.000031507 per GiB-hour) are a ~30% drop (digest arithmetic); physical rates ($0.000027397 vs $0.000054795) are a 50% drop.
4. What resets the 90-day timer. pricing.txt lists as NOT resetting: "Patching or updating a table resource". best-practices-costs.txt lists as possibly moving data back to active: "Adding or modifying table properties like description, labels, or expiration" and "`ALTER` statements that change the table schema".
5. LIMIT. pricing.txt: charged "even if you set an explicit LIMIT on the results" (no exception). best-practices-costs.txt: "With a clustered table, a `LIMIT` clause can reduce the number of bytes scanned".
6. Commitments for Standard. editions-intro.txt: Standard "No access to capacity commitments"; pricing.txt Standard table still shows "BigQuery CUD - 1 Year" "$0.036" and "3 Year" "$0.032" columns (spend-based CUDs, distinct from slot commitments; the page does not explain the difference in the export).
7. Pruning with functions. querying-partitioned.txt intro section says for integer range "Partition pruning is not supported for functions over an integer range partitioned column", while for time columns it lists functions that DO prune (`DATE_TRUNC`, `TIMESTAMP_TRUNC`, `EXTRACT` with `YEAR`, and examples `DATE(datehour)`, `CAST(datehour AS DATE)`). Not a contradiction, but course copy must not say "any function on the partition column defeats pruning".
8. Partition size thresholds. partitioned.txt: consider clustering when partitions are "approximately less than 10 GB"; clustered.txt: partition+cluster when "average partition size of at least 10 GB". Consistent, but clustered.txt says unpartitioned tables "larger than 64 MB" benefit from clustering - different unit of advice, do not conflate.

## 6 NOT STATED

- Prices for `US` and `EU` multi-region (on-demand, editions, storage): NOT STATED in pricing.txt export (only "Iowa (us-central1)" default rendered).
- Definition of "MB" in "rounded up to the nearest MB" (10^6 vs 2^20): NOT STATED in pricing.txt.
- Hours per month used for storage GiB-hour prices: NOT STATED in pricing.txt (730 inferred from the "$23.552" example).
- Whether clustering, dry run, `maximum_bytes_billed`, cache, `INFORMATION_SCHEMA.JOBS`, custom quotas or storage billing model switch work in the sandbox: NOT STATED in sandbox.txt.
- Whether DDL `CREATE TABLE ... PARTITION BY` / CTAS is supported in sandbox: NOT STATED in sandbox.txt (only DML is listed as unsupported).
- Maximum bytes billed in quotas.txt: NOT STATED (only in best-practices-costs.txt).
- Partition count limit for clustering columns or max clustered table size: NOT STATED in clustered.txt.
- Cache lifetime in pricing.txt: NOT STATED (only cached-results.txt).
- Whether `cache_hit = TRUE` jobs show `total_bytes_billed = 0`: NOT STATED in jobs-schema.txt.
- Free tier for edition (capacity) compute: NOT STATED in pricing.txt (free tier names only "Queries (analysis)" and "Storage").
