# digest-cost - BigQuery cost, storage, partitioning, clustering, editions (read 2026-12-12)

Scope owner: digest-cost. All quotes verbatim from the files named, read 2026-12-12. Hyphens only.

## 1 Files read

| File | URL | Read |
|---|---|---|
| pricing.txt | https://cloud.google.com/bigquery/pricing | sections: overview, on-demand, capacity (Standard / Enterprise / Enterprise Plus tables), storage, data size calc, free operations, free usage tier, flat-rate (legacy) |
| sandbox.txt | https://cloud.google.com/bigquery/docs/sandbox | whole page |
| data-types.txt | https://cloud.google.com/bigquery/docs/reference/standard-sql/data-types | "Data type sizes" section only |
| storage-overview.txt | https://cloud.google.com/bigquery/docs/storage_overview | whole page |
| datasets-intro.txt | https://cloud.google.com/bigquery/docs/datasets-intro | Location, Storage billing models |
| updating-datasets.txt | https://cloud.google.com/bigquery/docs/updating-datasets | default table expiration, storage billing model sections |
| partitioned.txt | https://cloud.google.com/bigquery/docs/partitioned-tables | whole page |
| creating-partitioned.txt | https://cloud.google.com/bigquery/docs/creating-partitioned-tables | SQL tabs, CTAS section |
| querying-partitioned.txt | https://cloud.google.com/bigquery/docs/querying-partitioned-tables | whole page |
| clustered.txt | https://cloud.google.com/bigquery/docs/clustered-tables | whole page |
| creating-clustered.txt | https://cloud.google.com/bigquery/docs/creating-clustered-tables | column rules, SQL tabs |
| querying-clustered.txt | https://cloud.google.com/bigquery/docs/querying-clustered-tables | permissions, best practices |
| best-practices-costs.txt | https://cloud.google.com/bigquery/docs/best-practices-costs | whole page |
| estimate-costs.txt | https://cloud.google.com/bigquery/docs/estimate-costs | same page as best-practices-costs (title "Estimate and control costs"); checked dry run + calculator notes |
| best-practices-perf.txt | https://cloud.google.com/bigquery/docs/best-practices-performance-compute | "Reduce data processed" and headings |
| dry-run.txt | https://cloud.google.com/bigquery/docs/running-queries | Types of queries, Dry run, Query settings |
| cached-results.txt (FETCHED by this agent) | https://cloud.google.com/bigquery/docs/cached-results | top, Pricing and quotas, Exceptions |
| query-plan.txt | https://cloud.google.com/bigquery/docs/query-plan-explanation | see section 2.9 |
| editions-intro.txt | https://cloud.google.com/bigquery/docs/editions-intro | see 2.10 |
| slots.txt | https://cloud.google.com/bigquery/docs/slots | see 2.10 |
| autoscaling.txt | https://cloud.google.com/bigquery/docs/slots-autoscaling-intro | see 2.10 |
| reservations.txt | https://cloud.google.com/bigquery/docs/reservations-intro | whole page |
| custom-quotas.txt | https://cloud.google.com/bigquery/docs/custom-quotas | whole page |
| jobs-schema.txt | https://cloud.google.com/bigquery/docs/information-schema-jobs | schema columns, region qualifier, examples |
| quotas.txt | https://cloud.google.com/bigquery/quotas | query jobs section, partitioned tables section only |
| locations.txt | https://cloud.google.com/bigquery/docs/locations | multi-regions, specify locations, cross-location |

## 2 Facts by topic

### 2.1 Compute pricing models and on-demand rules (pricing.txt)

- Two models: on-demand "you are charged for the number of bytes processed by each query" - pricing.txt, Compute pricing models.
- Capacity: "you are charged for compute capacity used to run queries, measured in slots (virtual CPUs) over time" - pricing.txt, Compute pricing models.
- Default model: "By default, queries are billed using the on-demand (per TiB) pricing model" - pricing.txt, On-demand compute pricing.
- On-demand concurrency: "you will generally have access to up to 2,000 concurrent slots, shared among all queries in a single project" - pricing.txt, On-demand compute pricing.
- Price row: "$6.25 / 1 tebibyte, per 1 month / account" and "The first 1 TiB per month is free." - pricing.txt, On-demand table (region selector first entry "Iowa (us-central1)").
- Column charging: "You're charged according to the total data processed in the columns you select" - pricing.txt, Pricing details.
- Errors and cache free: "You aren't charged for queries that return an error or for queries that retrieve results from the cache" - pricing.txt, Pricing details.
- Rounding and minimums: "Charges are rounded up to the nearest MB, with a minimum 10 MB data processed per table referenced by the query" - pricing.txt, Pricing details. Same sentence continues: "and with a minimum 10 MB data processed per query."
- Cancel: "Canceling a running query job might incur charges up to the full cost for the query" - pricing.txt, Pricing details.
- LIMIT: "you're charged according to the data processed in the columns you select, even if you set an explicit LIMIT" - pricing.txt, Pricing details.
- Shared data: "You are charged for queries run against shared data. The data owner is not charged" - pricing.txt, Pricing details.
- Cost controls listed: "User-level and project-level custom cost controls" and "The maximum bytes billed by a query" - pricing.txt, Pricing details.
- Units: "1 GiB is 2 30 bytes (1,024 MiB)" and "1 tebibyte (TiB) is 2 40 bytes (1,024 GiB)" (superscripts flattened in the export) - pricing.txt, Storage pricing details.
- Data size: "Data size is calculated based on the size of each column's data type." - pricing.txt, Data size calculation.
- Account scope: "Pricing models apply to accounts, not individual projects, unless otherwise specified." - pricing.txt, Key Point.

### 2.2 Free tier, sandbox, free operations

- Free tier storage: "The first 10 GiB per month is free." - pricing.txt, Free usage tier.
- Free tier queries: "The first 1 TiB of query data processed per month is free." - pricing.txt, Free usage tier.
- Sandbox link: "You can try BigQuery's free tier in the BigQuery sandbox without a credit card." - pricing.txt, Free usage tier.
- Sandbox storage: "You are granted a lifetime limit of 10 GiB of storage. This quota is not refunded upon data deletion." - sandbox.txt, Limitations.
- Sandbox compute: "the same free compute limit as the BigQuery free tier of 1 TiB of processed query data each month" - sandbox.txt, Limitations.
- Sandbox expiry: "all tables, views, and partitions automatically expire after 60 days" - sandbox.txt, Limitations.
- Sandbox unsupported: "Streaming data", "Data manipulation language (DML) statements", "Continuous queries", "BigQuery Data Transfer Service", "Edition-only features" - sandbox.txt, Limitations.
- Error: "Running unsupported features without a linked Cloud Billing account returns a `billingNotEnabled` error" - sandbox.txt, Limitations.
- Free-tier exhaustion error: "Your project exceeded quota for free query bytes scanned" - best-practices-costs.txt, Troubleshooting.
- Free ops: "You are not charged for batch loading data using the shared slot pool." - pricing.txt, Free operations.
- Free ops: "You are not charged for copying a table, but you do incur charges for storing the new table." - pricing.txt, Free operations.
- Free ops: "You are not charged for deleting datasets or tables, deleting individual table partitions" - pricing.txt, Free operations.
- Preview free: "use table preview options to view data at no charge and without affecting quotas" - best-practices-costs.txt, Avoid running queries to explore table data (console Preview tab, `bq head`, `tabledata.list`).

### 2.3 Cache (cached-results.txt, pricing.txt, storage-overview.txt)

- Lifetime: "Temporary cached results tables are maintained per user and per project for approximately 24 hours" - cached-results.txt, intro.
- Billing: "`statistics.query.cacheHit` returns as `true`, and you are not charged for the query" - cached-results.txt, Pricing and quotas.
- Quota still applies: "the queries are subject to the BigQuery quota policies" - cached-results.txt, Pricing and quotas.
- Exact text: "the duplicate query text must be the same as the original query" - cached-results.txt, Limitations; also "If the query text has changed in any way, including modified whitespace or comments" (not cached) - Exceptions.
- Not cached when: "When a destination table is specified in the job configuration" - cached-results.txt, Exceptions.
- Not cached: "If the query uses non-deterministic functions; for example, date and time functions such as `CURRENT_TIMESTAMP()`" - cached-results.txt, Exceptions.
- Not cached: "If any of the referenced tables or logical views have changed since the results were previously cached." - cached-results.txt, Exceptions.
- Best effort: "typical cache lifetime is 24 hours, but the cached results are best-effort and may be invalidated sooner" - cached-results.txt, Exceptions.
- Storage: "There are no storage charges for temporary cached query result tables." - pricing.txt, Storage pricing details.
- bq flag to bypass: `--nouse_cache`; Python `use_query_cache=False` - cached-results.txt code samples.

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
- Repeated: "A repeated column is stored as an array, and the size is calculated based on the column data type and the number of values." - data-types.txt.
- On-demand always logical: "BigQuery always uses logical (uncompressed) bytes to calculate on-demand query costs." - best-practices-costs.txt, On-demand query size calculation (note).
- Max row size: "100 MB" - quotas.txt, Query jobs, Maximum row size.

### 2.5 Storage pricing and billing model

- Active: "includes any table or table partition that has been modified in the last 90 days." - pricing.txt, Storage pricing.
- Long-term: "has not been modified for 90 consecutive days. The price of storage for that table automatically drops by approximately 50%." - pricing.txt, Storage pricing.
- No trade-off: "There is no difference in performance, durability, or availability between active and long-term storage." - pricing.txt.
- Per partition: "Each partition of a partitioned table is considered separately for long-term storage pricing." - pricing.txt, Storage pricing details.
- Timer reset: "If the table is edited, the price reverts back to the regular storage pricing, and the 90-day timer starts counting from zero." - pricing.txt. Resetting actions listed: loading, copying into, writing query results to, DML, `CREATE OR REPLACE TABLE`, streaming (Storage Write API).
- Not reset: "Querying a table", "Creating a view that queries a table", "Exporting data from a table", "Copying a table (to another destination table)", "Patching or updating a table resource" - pricing.txt.
- Proration: "Storage pricing is prorated per MiB, per second." - pricing.txt. Worked examples (active logical, us-central1): "For 1 TiB for a full month, you pay $23.552 USD"; "For 100 GiB for half a month, you pay $1.15 USD".
- Long-term mid-cycle: "For tables that reach the 90-day threshold during a billing cycle, the price is prorated accordingly." - pricing.txt.
- External: "Long-term storage pricing applies only to BigQuery storage, not to data stored in external data sources" - pricing.txt.
- Temp tables: "Temporary session tables and temporary multi-statement tables are charged for active storage only." - pricing.txt.
- Time travel: "There are no charges for time travel and failsafe storage for logical storage." - pricing.txt; "Time travel and fail-safe storage are charged separately at active storage rates when you use physical storage billing" - storage-overview.txt, Storage billing models.
- Two models: "BigQuery offers two storage billing models: **logical** (uncompressed) and **physical** (compressed)." - storage-overview.txt.
- Default: "Logical billing: You are billed based on the uncompressed size of the data. This is the default model." - storage-overview.txt.
- Metering only: "Changing your storage billing model only changes the metering configuration." - storage-overview.txt; "Query performance and query latency are not affected" - same section.
- Level: "You set the storage billing model at the dataset level." - storage-overview.txt / datasets-intro.txt.
- Switch rules: "it takes 24 hours for the change to take effect" and "you must wait 14 days before you can change the storage billing model again" - updating-datasets.txt, Update storage billing models.
- Long-term preserved on switch: "Any tables or table partitions in long-term storage are not reset to active storage when you change a dataset's billing model." - storage-overview.txt.
- SQL: `ALTER SCHEMA DATASET_NAME SET OPTIONS( storage_billing_model = 'BILLING_MODEL');` with `LOGICAL` or `PHYSICAL` - updating-datasets.txt. bq: `bq update -d --storage_billing_model=BILLING_MODEL PROJECT_ID:DATASET_NAME`.
- Legacy block: "You can't enroll a dataset in physical storage billing if your organization has any existing legacy flat-rate slot commitments" in the same region - storage-overview.txt.
- Physical overwrite cost: "the replaced data is kept for the duration of the time travel and failsafe windows" - best-practices-costs.txt, Avoid overwriting tables.
- Time travel default: "Reducing the time travel window from the default value of seven days" - best-practices-costs.txt.
- Metadata free: "You aren't charged for metadata storage." - storage-overview.txt, Metadata.
- External tables: "BigQuery does not charge for external table storage" - storage-overview.txt, Table data.
- Columnar: "BigQuery stores table data in *columnar* format, meaning it stores each column separately." - storage-overview.txt, Storage layout.
- Durability: "designed for 99.999999999% (11 9's) annual durability" - storage-overview.txt.

### 2.6 Datasets: location and default table expiration

- Location set at creation: "You specify a location for storing your BigQuery data when you create a dataset." - datasets-intro.txt, Location.
- Fixed: "After you create the dataset, its location cannot be changed directly." - datasets-intro.txt, Location (workarounds: cross-region replication, copy datasets, recreate).
- Default job location: "If default location isn't set, the job runs in the `US` multi-region." - datasets-intro.txt, Location.
- Expiration precedence: "If you set the expiration when the table is created, the dataset's default table expiration is ignored." - updating-datasets.txt, Update default table expiration times.
- No default: "the table never expires" if neither set - updating-datasets.txt.
- Not retroactive: "any tables that already exist in the dataset won't expire unless the expiration time was set on the table when it was created" - updating-datasets.txt.
- Units: console "days", bq "seconds", API "milliseconds" - updating-datasets.txt.
- SQL: `ALTER SCHEMA mydataset SET OPTIONS( default_table_expiration_days = 3.75);` - updating-datasets.txt.
- bq: `bq update --default_table_expiration 7200 mydataset`; "The minimum value is 3600 seconds (one hour)." - updating-datasets.txt.
- API property `defaultTableExpirationMs`; Python `default_table_expiration_ms` - updating-datasets.txt.
- Sandbox: "Once you have upgraded from the BigQuery sandbox, you should update the default expiration times" - sandbox.txt, Upgrade.

### 2.7 Partitioning (partitioned, creating-partitioned, querying-partitioned, quotas)

- Purpose: "improve query performance and control costs by reducing the number of bytes that a query reads" - partitioned.txt, intro.
- Pruning: "If a query uses a qualifying filter on the value of the partitioning column, BigQuery can scan the partitions that match the filter and skip the rest." - partitioned.txt.
- Pruned bytes free: "The pruned partitions are not included when calculating the bytes scanned by the query." - querying-partitioned.txt, Overview.
- Types: integer range ("ranges of values in a specific `INTEGER` column"), time-unit column ("`DATE`,`TIMESTAMP`, or `DATETIME` column"), ingestion time - partitioned.txt, Types of partitioning.
- Granularity: TIMESTAMP/DATETIME "hourly, daily, monthly, or yearly"; DATE "daily, monthly, or yearly"; "Partition boundaries are based on UTC time." - partitioned.txt.
- Default: "Daily partitioning is the default partitioning type." - partitioned.txt.
- Special partitions: `__NULL__` and `__UNPARTITIONED__` ("earlier than 1960-01-01 or later than 2159-12-31") - partitioned.txt.
- Pseudocolumns: "An ingestion-time partitioned table has a pseudocolumn named `_PARTITIONTIME`." and `_PARTITIONDATE` "contains the UTC date" - partitioned.txt; `_PARTITIONDATE` exists "If the partition granularity is daily" - querying-partitioned.txt.
- Not in SELECT *: "The `_PARTITIONTIME` and `_PARTITIONDATE` pseudocolumns are not returned by a `SELECT *` statement." - querying-partitioned.txt.
- Reserved: "Both of these pseudocolumn names are reserved." - querying-partitioned.txt.
- One column only: "BigQuery does not support partitioning by multiple columns." - partitioned.txt, Limitations.
- No in-place convert: "You cannot directly convert an existing non-partitioned table to a partitioned table." - partitioned.txt, Limitations.
- Column rules: must be top-level, cannot be `REPEATED`; no leaf of `RECORD` (`STRUCT`) - partitioned.txt, Limitations.
- Max partitions: "Each partitioned table can have up to 10,000 partitions, excluding the `__NULL__` and `__UNPARTITIONED__` partitions." - quotas.txt, Partitioned tables; partitioned.txt: "a system limit of 10,000 partitions per table".
- Small partitions: cluster instead when "Partitioning results in a small amount of data per partition (approximately less than 10 GB)" - partitioned.txt.
- Sharding: "Partitioning is recommended over table sharding, because partitioned tables perform better." - partitioned.txt.
- Decorator: "`table_name$partition_id`", e.g. daily `my_table$20210712` - partitioned.txt.
- DDL (daily): `CREATE TABLE mydataset.newtable (transaction_id INT64, transaction_date DATE) PARTITION BY transaction_date OPTIONS ( partition_expiration_days = 3, require_partition_filter = TRUE);` - creating-partitioned.txt, SQL.
- Monthly: `PARTITION BY DATE_TRUNC(transaction_date, MONTH)`; timestamp: `PARTITION BY TIMESTAMP_TRUNC(transaction_ts, DAY)` - creating-partitioned.txt.
- Integer: `PARTITION BY RANGE_BUCKET(customer_id, GENERATE_ARRAY(0, 100, 10))` - creating-partitioned.txt.
- CTAS: "`CREATE TABLE ... AS SELECT` ... partitioned by time-unit column or integer range, but not ingestion time" - creating-partitioned.txt, Create a partitioned table from a query result.
- require_partition_filter error: "Cannot query over table 'project_id.dataset.table' without a filter that can be used for partition elimination" - querying-partitioned.txt.
- Filter eligibility: "There must be at least one predicate that only references a partitioning column" - querying-partitioned.txt; `OR` with another column is "not sufficient, and will result in an error".
- Also applies to views: "This requirement also applies to queries on views and materialized views that reference the partitioned table." - querying-partitioned.txt.
- Constant filter: "filter the partitioning column using a constant expression, rather than a dynamic expression" - querying-partitioned.txt. Subquery example `WHERE t1.ts = (SELECT timestamp FROM table3 WHERE key = 2)` "doesn't prune partitions".
- Isolate the column: "isolate the partitioning column on one side of a comparison operator, or wrap the column only in a supported built-in function" - querying-partitioned.txt.
- Supported functions (if other args constant): `DATE_ADD`, `DATE_DIFF`, `DATE_SUB`, `DATE_TRUNC`, `EXTRACT` with `YEAR` part; `DATETIME_DIFF`; `TIMESTAMP_ADD`, `TIMESTAMP_DIFF`, `TIMESTAMP_SUB`, `TIMESTAMP_TRUNC`, `EXTRACT` with `DATE` or `YEAR` parts; `FORMAT_TIMESTAMP` with `%F`, `%Y-%m-%d`, `%Y%m%d` - querying-partitioned.txt.
- Everything else: "Other functions and complex mathematical operations will require a full table scan." - querying-partitioned.txt.
- Defeats pruning examples: `WHERE FORMAT_DATE('%Y-%m-%d %H', ts) = '2025-03-28 20';`, `WHERE EXTRACT(MONTH FROM ts) = 3 AND EXTRACT(HOUR FROM ts) = 20`, `WHERE ts + INTERVAL 1 DAY > CURRENT_TIMESTAMP()` - querying-partitioned.txt.
- Prunes: `WHERE DATE(datehour) = '2025-03-30'` and `CAST(datehour AS DATE) = '2025-03-30'` listed among predicates that "support partition pruning" - querying-partitioned.txt.
- Integer range: "Partition pruning is not supported for functions over an integer range partitioned column." e.g. `customer_id + 1 BETWEEN 30 AND 50` scans entire table - querying-partitioned.txt.
- Other columns: `_PARTITIONTIME + field1 = ...` "Scans all partitions of table2. No pruning." - querying-partitioned.txt.
- AND vs OR: "If `AND` is changed to `OR`, partition pruning won't work" - querying-partitioned.txt.
- Verify: "You can use dry run to verify if partition pruning is supported on your particular query." - querying-partitioned.txt.
- Streaming buffer: filtering strictly on `_PARTITIONTIME` "excludes rows that reside in the streaming buffer"; add `OR _PARTITIONTIME IS NULL` - querying-partitioned.txt.

### 2.8 Clustering (clustered, creating-clustered, querying-clustered)

- What: "Clustered tables in BigQuery sort data in storage blocks based on the values in user-defined clustered columns." - clustered.txt.
- Estimate caveat: "Because the number of blocks to scan isn't known until a query runs, you don't receive an accurate cost estimate before execution." - clustered.txt.
- Slots: "Clustering also doesn't guarantee a reduction in the slots required to query a table." - clustered.txt.
- Block level: "Colocation occurs at the level of the storage blocks, and not at the level of individual rows" - clustered.txt.
- Block pruning billing: "Only the scanned blocks are used to calculate the bytes of data processed by the query." - clustered.txt, Block pruning.
- Multiple references: "BigQuery charges for scanning the columns in the appropriate blocks in each of the respective filters." - clustered.txt.
- Size threshold: "Unpartitioned tables larger than 64 MB are likely to benefit from clustering." - clustered.txt.
- Partition plus cluster when: "You need a strict query cost estimate before you run a query." and "average partition size of at least 10 GB per partition" - clustered.txt.
- Long-term angle: "If your table is not partitioned, then your entire table must not be edited for 90 consecutive days to be considered for long term" pricing - clustered.txt.
- Column types: `BIGNUMERIC`, `BOOL`, `DATE`, `DATETIME`, `GEOGRAPHY`, `INT64`, `NUMERIC`, `RANGE`, `STRING`, `TIMESTAMP`; must be "top-level, non-repeated" - clustered.txt.
- Up to 4: "You can only specify up to four clustering columns." - clustered.txt, Limitations; also creating-clustered.txt.
- Order: "the column order determines which columns take precedence" - clustered.txt; "place the most frequently filtered or aggregated column first" - creating-clustered.txt.
- Filter in sort order: "include one or more of the clustered columns in left-to-right sort order, starting with the first column" - querying-clustered.txt.
- Predicate order irrelevant: "The ordering of the column names inside the filter expression doesn't affect performance." - querying-clustered.txt.
- Functions defeat pruning: `CAST(customer_id AS STRING) = "10000"` "won't prune blocks because a clustered column ... is used in a function" - querying-clustered.txt.
- Column-to-column compare: "block pruning cannot be applied" - querying-clustered.txt.
- STRING: "BigQuery uses only the first 1,024 characters to cluster the data." - clustered.txt.
- Altering: "If you alter an existing non-clustered table to be clustered, the existing data is not automatically clustered." - clustered.txt.
- Reclustering free: "Automatic reclustering has no effect on query capacity." - clustered.txt; listed among free operations "batch load, table copy, automatic reclustering, and data export" - clustered.txt, pricing.
- DDL: `CREATE TABLE mydataset.myclusteredtable ( customer_id STRING, transaction_amount NUMERIC ) CLUSTER BY customer_id OPTIONS ( description = 'a table clustered by customer_id');` - creating-clustered.txt.
- Combined example: `PARTITION BY DATE(timestamp) CLUSTER BY customer_id, product_id, order_id AS SELECT * FROM mydataset.SalesData` - querying-clustered.txt.
- bq: `--clustering_fields` "a comma-separated list of up to four clustering columns. The list cannot contain any spaces." - creating-clustered.txt.
- Query permission: "`bigquery.jobs.create`" on the project plus "`bigquery.tables.getData`" on tables - querying-clustered.txt.
- LIMIT on clustered: "With a clustered table, a `LIMIT` clause can reduce the number of bytes scanned" - best-practices-costs.txt.

### 2.9 Cost estimation, dry run, max bytes billed, LIMIT, SELECT *

- Dry run gives: "estimate of charges in on-demand mode", "validation of your query", "approximate bytes processed by your query in capacity mode" - dry-run.txt, Dry run.
- Dry run free: "Dry runs don't use query slots, and you are not charged for performing a dry run." - dry-run.txt.
- bq: `bq query --use_legacy_sql=false --dry_run '...'`; response "Query successfully validated. Assuming the tables are not modified, running this query will process 10918 bytes of data." - dry-run.txt.
- API: "submit a query job with `dryRun` set to `true`" - dry-run.txt. Python: `bigquery.QueryJobConfig(dry_run=True, use_query_cache=False)` - best-practices-costs.txt.
- Units note: "MB is the smallest measure used by the pricing calculator." - dry-run.txt and best-practices-costs.txt.
- Upper bound: "The estimate of the number of bytes that is billed for a query is an upper bound" - best-practices-costs.txt, Check the estimated cost.
- RLS: "Dry runs on tables that are masked by row-level security always return 0 bytes" - dry-run.txt.
- External: dry run of a federated query "might report a lower bound of 0 bytes" - dry-run.txt.
- Console validator example: "This query will process 623.1 KiB when run." - estimate-costs.txt.
- Max bytes billed: "If the number of estimated bytes is beyond the limit, then the query fails without incurring a charge." - best-practices-costs.txt, Restrict the number of bytes billed per query.
- Clustered caveat: "a query on a clustered table can fail, even though the actual bytes billed wouldn't exceed the maximum bytes billed setting" - best-practices-costs.txt.
- Error text: "`Error: Query exceeded limit for bytes billed: 1000000. 10485760 or higher required.`" - best-practices-costs.txt. (10485760 = 10 x 1,048,576 bytes, i.e. 10 MiB - arithmetic by digest author.)
- Settings: console "Edit > Query settings > Advanced options" field "Maximum bytes billed"; bq `--maximum_bytes_billed`; API `maximumBytesBilled` in `JobConfigurationQuery` or `QueryRequest` - best-practices-costs.txt.
- LIMIT: "For non-clustered tables, applying a `LIMIT` clause to a query doesn't affect the amount of data that is read." - best-practices-costs.txt.
- LIMIT on SELECT *: "Applying a `LIMIT` clause to a `SELECT *` query does not affect the amount of data read." - best-practices-perf.txt, Avoid `SELECT *`.
- SELECT * EXCEPT: `SELECT * EXCEPT (col1, col2, col5) FROM mydataset.newtable` "can greatly reduce the amount of data that is read" - best-practices-perf.txt.
- Projection: "Projection refers to the number of columns that are read by your query." - best-practices-perf.txt.
- CTEs: "`WITH` clauses with common table expressions (CTEs) are used for query readability, not performance." - best-practices-perf.txt.
- Capacity estimates: "it's not possible to estimate the exact cost of an individual query before execution with precise accuracy" - best-practices-costs.txt, Capacity-based query cost estimation.
- On-demand only cap: "When you use the on-demand pricing model, the only way to restrict costs is to configure project-level or user-level daily quotas." - best-practices-costs.txt.
- Small tables: "When you query small tables, even a KB-sized table, you are charged for at least 10 MiB for each query." - best-practices-costs.txt, Troubleshooting.
- Budgets: "Use Cloud Billing budgets to monitor your BigQuery charges in one place." - best-practices-costs.txt.
- Interactive vs batch: "By default, BigQuery runs queries as interactive query jobs"; batch "have lower priority than interactive queries" - dry-run.txt, Types of queries.
- Location rule: "The query must run in the same location as any tables referenced in the query." - dry-run.txt, Query settings.

### 2.10 Query plan (execution details, stages, slot ms) - query-plan.txt

- Stages: "it converts the SQL into an execution graph that consists of *stages*. Stages are composed of *steps*" - query-plan.txt, Background.
- Shuffle: "Stages communicate with one another by using **shuffle**" - query-plan.txt.
- Slot: "an abstracted representation of multiple facets of query execution, including compute, memory, and I/O resources" - query-plan.txt.
- Cost stat: "Top level job statistics provide individual query cost using `totalSlotMs`" - query-plan.txt; `totalSlotMs` = "A cumulative representation of the slot milliseconds used by the query."
- Console: "clicking the **Execution Details** button" - query-plan.txt; graph tab named "Execution graph".
- Stage fields: `id`, `name`, `status`, `inputStages`, `startMs`, `endMs`, `steps`, `recordsRead`, `recordsWritten`, `parallelInputs`, `completedParallelInputs`, `shuffleOutputBytes`, `shuffleOutputBytesSpilled` - query-plan.txt, Stage overview.
- Timing: `waitRatioAvg`/`waitMsAvg`, `readRatioAvg`/`readMsAvg`, `computeRatioAvg`/`computeMsAvg`, `writeRatioAvg`/`writeMsAvg` (plus Max variants) - query-plan.txt, Per-stage timing classification.
- Step categories: `READ`, `WRITE`, `COMPUTE`, `FILTER`, `SORT`, `AGGREGATE`, `LIMIT`, `JOIN`, `ANALYTIC_FUNCTION`, `USER_DEFINED_FUNCTION`, `UPDATE`, `DELETE`, `MERGE`, `EXPORT` - query-plan.txt, Step overview.
- READ and cost: "The amount of data scanned impacts cost when using on-demand slots and affects performance when using reservations." - query-plan.txt, READ step.
- Skew: "compute maximum is significantly higher than the compute average" indicates skew - query-plan.txt, COMPUTE step.
- Plan can change: "BigQuery can modify the query plan while a query is running" (repartition stages) - query-plan.txt.

### 2.11 Editions, slots, autoscaling, reservations, commitments

- Slot: "A BigQuery slot is a *virtual compute unit* used by BigQuery to execute SQL queries" - slots.txt.
- No manual: "You cannot manually change the number of slots used by BigQuery to execute queries." - slots.txt.
- Over-demand: "When query demands exceed available slots, you are not charged for additional slots" - slots.txt, Slot resource economy.
- Three editions: "is available in 3 editions: Standard, Enterprise, and Enterprise Plus." - pricing.txt, Capacity compute pricing.
- Mix: "You can choose to use editions and the on-demand model at the same time on a per-project basis." - editions-intro.txt.
- Edition change: "you must delete and recreate the reservation with the new edition type" - editions-intro.txt.
- Pricing model row: "Slot-hours (1 minute minimum by default; opt in to BigQuery fluid scaling for no minimum duration)" - editions-intro.txt, Administration features.
- SLO: Standard ">=99.9%", Enterprise / Enterprise Plus / on-demand ">=99.99%" - editions-intro.txt.
- Compute model: Standard "Autoscaling"; Enterprise and Enterprise Plus "Autoscaling + Baseline" - editions-intro.txt.
- Standard max reservation size: "1,600 slots"; "10 reservations per administration project, up to 16,000 slots per organization" - editions-intro.txt.
- Commitments: Standard "No access to capacity commitments"; Enterprise / Plus "1-year commitment at 20% discount or 3-year commitment at 40% discount" - editions-intro.txt.
- Standard lacks: "No access to BigQuery ML" (Integrated machine learning row); on-demand has BigQuery ML - editions-intro.txt.
- Standard caching: "Single-user caching"; Enterprise and Plus "Cross-user caching"; on-demand "Single-user caching" - editions-intro.txt.
- Do not gate features with editions: "Don't use edition tiers to restrict access to specific features" - editions-intro.txt.
- Billing granularity: "is billed per second with a one-minute minimum duration by default. You can opt in to BigQuery fluid scaling" - pricing.txt.
- Commitment rules: "are available for one or three year periods", "are regional capacity", "are offered with a 50-slot minimum and increments of 50 slots", "are automatically renewed unless set to cancel" - pricing.txt.
- Capacity scope: applies to "BigQuery ML, DML, and DDL statements"; "does not apply to storage costs or BI Engine costs" - pricing.txt.
- Autoscale step: "Slots always autoscale to a multiple of 50." and "Scaling up is based on actual usage, and is rounded up to the nearest 50 slot increment." - autoscaling.txt.
- Billed scaled not used: "You are charged for the number of scaled slots, not the number of slots used." - autoscaling.txt; "This charge applies even if the job that causes BigQuery to scale up fails."
- Big step: "if your workload requires an additional 450 slots, BigQuery can attempt to scale by 450 slots at once" - autoscaling.txt.
- Scale-down window: "Any autoscaled capacity is retained for at least 60 seconds. This 60-second period is called the scale-down window." - autoscaling.txt. New peak resets it.
- Fluid scaling: "removes the one-minute minimum duration ... This feature doesn't change the 50-slot scaling increments." - autoscaling.txt.
- Baseline: "The baseline is the minimum number of slots that will always be allocated to the reservation, and you will always be charged for them." - autoscaling.txt.
- Order: "Baseline slots. Idle slot sharing (if enabled). ... Autoscale slots." - autoscaling.txt.
- Max: "you assign a reservation a maximum number of slots (the max reservation size)"; autoscale slots = max minus baseline - autoscaling.txt.
- No commitment needed: "You don't need to purchase slot commitments before creating autoscaling reservations." - autoscaling.txt.
- Editions fully on demand: "setting the baseline of the reservation to 0 and the maximum to a setting that meets your workload needs" - best-practices-costs.txt.
- Billing vs JOBS: "BigQuery autoscales in multiples of 50 slots, which leads to billing for the nearest multiple" and "at least 1 minute being charged even if the query used the slots for less time" - best-practices-costs.txt, Troubleshooting.
- Do not use JOBS for billing: "don't use the jobs information schema to match the billing" - autoscaling.txt.
- Model table: on-demand unit "TiB", capacity "slot-hours"; capacity minimum "50 slots per reservation"; on-demand flexibility "(minimum 10 MiB per query)" - reservations.txt, Choosing a model.
- Switch: "You can switch between on-demand and capacity-based billing models at any time." - reservations.txt.
- Prioritization under contention: Enterprise Plus/Enterprise baselines first; "Standard edition and on-demand capacity" last - slots.txt, Capacity prioritization.
- Unassigned default: "without an explicit or inherited assignment, BigQuery automatically applies the on-demand pricing model." - slots.txt.
- Out-of-region job: "If you run a job outside the location of your capacity, pricing for that job automatically shifts to on-demand pricing." - locations.txt.
- Flat-rate retired: "The BigQuery flat-rate pricing model is no longer offered as of July 5, 2023." - pricing.txt.

### 2.12 Custom quotas and query limits (custom-quotas.txt, quotas.txt)

- Quota IDs: `QueryUsagePerDay` (project) and `QueryUsagePerUserPerDay` (each user and service account) - custom-quotas.txt.
- Defaults: "The default limit for the `QueryUsagePerDay` quota is 200 Tebibytes (TiB) of data processed per project per day." and per user "unlimited" - custom-quotas.txt; quotas.txt agrees ("200 Tebibytes (TiB)", "Unlimited").
- On-demand only: "Query usage quotas apply only to the on-demand query pricing model." - custom-quotas.txt.
- Reset: "Daily quotas are reset at midnight Pacific Time." - custom-quotas.txt.
- Proactive: "you can't run an 11 TB query if you have a 10 TB quota" - custom-quotas.txt.
- Approximate: "Custom quotas are approximate." "BigQuery might occasionally run a query that exceeds a quota." - custom-quotas.txt.
- No individual: "You can't assign a custom quota to an individual user or service account." - custom-quotas.txt.
- Role: "Quota Administrator (`role/servicemanagement.quotaAdmin`)" with permission `serviceusage.quotas.update` (role string printed exactly so on the page) - custom-quotas.txt.
- Where: console "IAM & Admin > Quotas & System Limits"; value entered "in TiB" - custom-quotas.txt.
- Lower vs higher: lower "takes effect within a few minutes"; higher "goes through an approval process" - custom-quotas.txt.
- Error: `quotaExceeded`; "Custom quota exceeded: Your usage exceeded the custom quota for QueryUsagePerDay, which is set by your administrator." - custom-quotas.txt.
- Execution time: "A query or multi-statement query can execute for up to 6 hours, and then it fails." - quotas.txt.
- Response size: "10 GB compressed" - quotas.txt.
- On-demand slots: "your project can have up to 2,000 concurrent slots. There is also a 20,000 concurrent slots cap at the organization level." - quotas.txt.
- Max bytes billed in quotas.txt: NOT STATED (the setting is documented in best-practices-costs.txt).

### 2.13 INFORMATION_SCHEMA.JOBS (jobs-schema.txt)

- Synonyms: "`INFORMATION_SCHEMA.JOBS` and `INFORMATION_SCHEMA.JOBS_BY_PROJECT` are synonymous" - jobs-schema.txt.
- Permissions: `bigquery.jobs.listAll`, `bigquery.jobs.create` - jobs-schema.txt, Required permissions.
- Region qualifier: "Queries against this view must include a region qualifier." Syntax ``[PROJECT_ID.]`region-REGION`.INFORMATION_SCHEMA.JOBS[_BY_PROJECT]``, e.g. `` `region-us` `` or `` `myproject`.`region-us-central1`.INFORMATION_SCHEMA.JOBS `` - jobs-schema.txt, Scope and syntax.
- Location match: "The location of the query execution must match the region of the `INFORMATION_SCHEMA` view." - jobs-schema.txt.
- Case: "`INFORMATION_SCHEMA` view names are case-sensitive." - jobs-schema.txt.
- Layout: "partitioned by the `creation_time` column and clustered by `project_id` and `user_email`" - jobs-schema.txt, Schema.
- Retention: "job history for the past 180 days" - jobs-schema.txt, Data retention.
- `total_bytes_processed` (`INTEGER`): "Total bytes processed by the job." - jobs-schema.txt.
- `total_bytes_billed` (`INTEGER`): on-demand "contains the total bytes billed for the job"; flat-rate "informational only" - jobs-schema.txt.
- RLS: both bytes columns "values are empty for queries that read from tables with row-level access policies" - jobs-schema.txt.
- `total_slot_ms` (`INTEGER`): "Slot milliseconds for the last execution of the job, excluding prior retries, if any." - jobs-schema.txt.
- `cache_hit` (`BOOLEAN`): "Whether the query results of this job were from a cache." (parent of multi-statement is `NULL`) - jobs-schema.txt.
- `statement_type` (`STRING`): "For example, `DELETE`, `INSERT`, `SCRIPT`, `SELECT`, or `UPDATE`." - jobs-schema.txt.
- Other useful: `creation_time` ("Partitioning column"), `job_type` (`QUERY`, `LOAD`, `EXTRACT`, `COPY`), `priority` (`INTERACTIVE`, `BATCH`), `user_email`, `reservation_id`, `error_result`, `referenced_tables` ("Only populated for query jobs that are not cache hits") - jobs-schema.txt.
- Exclude SCRIPT: "exclude the `SCRIPT` statement type, otherwise some values might be counted twice" - jobs-schema.txt.
- Filter creation_time: "filter on the `creation_time` column whenever possible" (prunes partitions) - jobs-schema.txt, Examples.
- Dry-run caveat on JOBS: estimate "might be significantly higher than the actual bytes processed" because only `creation_time` filters count - jobs-schema.txt.
- Billing example converts with `total_bytes_billed / 1024 / 1024 / 1024 / 1024` times `PRICE_PER_TIB`, and "Jobs are billed by end_time in PST8PDT timezone" - jobs-schema.txt, Compare on-demand job usage to billing data.
- Errors and cancels: example `isBillable` = `error_result IS NULL OR error_result.reason = 'stopped'` - jobs-schema.txt.
- BQML multiplier: "Built-in BigQuery ML models apply a 50x billing multiplier to total_bytes_billed for on-demand CREATE_MODEL queries." (SQL comment) - jobs-schema.txt.
- Average slots: `SAFE_DIVIDE(total_slot_ms, TIMESTAMP_DIFF(end_time, start_time, MILLISECOND))` - jobs-schema.txt.

### 2.14 Locations (locations.txt, datasets-intro.txt)

- Multi-regions: `EU` ("member states of the European Union") and `US` ("Data centers in the United States") - locations.txt, Multi-regions.
- Single region inside: "When you select a multi-region, you let BigQuery select a single region within the multi-region where your data is stored and processed." - locations.txt.
- US storage: "only stored in one of the following locations: `us-central1` (Iowa), `us-west1` (Oregon), or `us-central2` (Oklahoma)" - locations.txt. EU: `europe-west1` or `europe-west4`.
- No redundancy: "Selecting a multi-region location does not provide cross-region replication or regional redundancy" - locations.txt.
- Upcoming change: "Later this year, BigQuery will stop using the term *multi-region*." `US` will colocate with `us-central1`, `EU` with `europe-west4` - locations.txt (note).
- Match rule: "BigQuery returns an error if the specified location does not match the location of the datasets in the request." - locations.txt, Specify locations.
- Region vs multi-region: "Single-region locations don't match multi-region locations, even where the single-region location is contained within the multi-region location." Mixed refs run as a "global query" - locations.txt.
- How to specify: console "Data location"; SQL `@@location` system variable; bq `--location`; API `location` in `jobReference` - locations.txt.
- Default: "If default location isn't set, the job runs in the `US` multi-region." - locations.txt, Default location.
- Reservations regional: "If your only capacity commitment is in the `EU` then you can't create a reservation in the `US`." - locations.txt.
- Dataset location fixed: "After you create the dataset, its location cannot be changed directly." - datasets-intro.txt.
- Cross-region copy cost: "If you are copying tables across regions, you are charged for data replication." - pricing.txt, Free operations.
- Two zones: "BigQuery automatically stores copies of your data in two different zones within a single region" - locations.txt.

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
| Commitment size | "50-slot minimum and increments of 50 slots" | pricing.txt |
| Commitment discount | "1-year commitment at 20% discount or 3-year commitment at 40% discount" | editions-intro.txt |
| Standard max reservation | "1,600 slots" | editions-intro.txt |
| Active logical storage | "$0.000031507 / 1 gibibyte hour" | pricing.txt |
| Long-term logical storage | "$0.000021918 / 1 gibibyte hour" | pricing.txt |
| Active physical storage | "$0.000054795 / 1 gibibyte hour" | pricing.txt |
| Long-term physical storage | "$0.000027397 / 1 gibibyte hour" | pricing.txt |
| Monthly equivalents (digest arithmetic x 730 h, matching the page's "$23.552" per TiB-month example) | active logical ~$0.023/GiB-month; long-term logical ~$0.016; active physical ~$0.040; long-term physical ~$0.020 | computed from pricing.txt |
| Long-term threshold | "not been modified for 90 consecutive days" | pricing.txt |
| Billing model switch | 24 h to take effect; 14 days before switching again | updating-datasets.txt |
| Default time travel | "seven days" | best-practices-costs.txt |
| Sandbox storage / expiry | 10 GiB lifetime; 60 days | sandbox.txt |
| Default `QueryUsagePerDay` | "200 Tebibytes (TiB)" | custom-quotas.txt, quotas.txt |
| On-demand concurrent slots | "2,000 slots per project", "20,000 slots per organization" | quotas.txt |
| Max partitions per table | "10,000 partitions" | quotas.txt |
| Max clustering columns | "up to four" | clustered.txt |
| Cluster benefit threshold | "larger than 64 MB" | clustered.txt |
| Partition size guidance | "at least 10 GB per partition" | clustered.txt |
| Cache lifetime | "approximately 24 hours" | cached-results.txt |
| JOBS retention | "past 180 days" | jobs-schema.txt |
| Query max runtime | "6 hours" | quotas.txt |
| Min default table expiration (bq) | "3600 seconds (one hour)" | updating-datasets.txt |
| Storage Read API free bytes | "300 TiB per month for each billing account" | pricing.txt (Storage Read API) |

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
