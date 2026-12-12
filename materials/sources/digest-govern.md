# digest-govern - datasets, loading, DML, views, MVs, scheduling, IAM, RLS/CLS, wildcard, GA4/Firebase export, PDE guide

Read date for all sources: 2026-12-12. Course: BigQuery for Data & AI Teams.

## 1 Files read

| File | URL |
|---|---|
| dataset-create.txt | https://cloud.google.com/bigquery/docs/datasets |
| batch-loading.txt | https://cloud.google.com/bigquery/docs/batch-loading-data |
| loading-csv.txt | https://cloud.google.com/bigquery/docs/loading-data-cloud-storage-csv |
| table-expiration.txt | https://cloud.google.com/bigquery/docs/managing-tables |
| dml.txt | https://cloud.google.com/bigquery/docs/reference/standard-sql/dml-syntax |
| views.txt | https://cloud.google.com/bigquery/docs/views-intro |
| authorized-views.txt | https://cloud.google.com/bigquery/docs/authorized-views |
| mv-intro.txt | https://cloud.google.com/bigquery/docs/materialized-views-intro |
| mv-create.txt | https://cloud.google.com/bigquery/docs/materialized-views-create |
| mv-best.txt | https://cloud.google.com/bigquery/docs/materialized-views-best-practices |
| scheduling.txt | https://cloud.google.com/bigquery/docs/scheduling-queries |
| access-control.txt | https://cloud.google.com/bigquery/docs/access-control |
| control-access-datasets.txt | https://cloud.google.com/bigquery/docs/control-access-to-resources-iam |
| iam-predefined.txt | https://cloud.google.com/bigquery/docs/access-control-basic-roles |
| row-level.txt | https://cloud.google.com/bigquery/docs/row-level-security-intro |
| column-level.txt | https://cloud.google.com/bigquery/docs/column-level-security-intro |
| policy-tags.txt | https://cloud.google.com/bigquery/docs/column-level-security |
| wildcard.txt | https://cloud.google.com/bigquery/docs/querying-wildcard-tables |
| firebase-bq.txt | https://firebase.google.com/docs/projects/bigquery-export |
| ga-bq-setup.txt | https://support.google.com/analytics/answer/9358801 |
| ga4-export-schema.txt | https://support.google.com/analytics/answer/7029846 |
| ga4-demo.txt | https://developers.google.com/analytics/bigquery/web-ecommerce-demo-dataset |
| pde-guide.txt | https://cloud.google.com/learn/certification/guides/data-engineer |
| sandbox.txt | https://cloud.google.com/bigquery/docs/sandbox |
| pricing.txt | https://cloud.google.com/bigquery/pricing |
| editions-intro.txt | https://cloud.google.com/bigquery/docs/editions-intro |
| **ga-bq-link.txt** (NEW, fetched via fetch_docs.py) | https://support.google.com/analytics/answer/9823238 "Set up BigQuery Export" - needed for location-at-link-time, sandbox, payment and export limits |
| **pde-exam-guide.txt** (NEW, PDF via curl + pypdf, header added) | https://services.google.com/fh/files/misc/professional_data_engineer_exam_guide_english.pdf - the "standard exam guide" linked from pde-guide.txt; needed because the landing page has no section detail |
| skills-boost.txt | https://www.cloudskillsboost.google/paths/16 - 403. Re-tried 2026-12-12: https://www.cloudskillsboost.google/catalog?keywords=bigquery -> 403; https://www.skills.google/catalog?keywords=bigquery -> 403. NOT FETCHABLE. |

## 2 Facts by topic

### 2.1 Datasets (dataset-create.txt)
- Location is fixed: "The dataset location can only be set at creation time. After a dataset is created, its location cannot be changed." - dataset-create.txt, Dataset limitations
- SQL: `CREATE SCHEMA PROJECT_ID.DATASET_ID OPTIONS (default_table_expiration_days = ..., default_partition_expiration_days = ..., description = ..., labels = [...], location = 'LOCATION', max_time_travel_hours = HOURS, storage_billing_model = BILLING_MODEL)` - dataset-create.txt, SQL
- bq: `bq --location=LOCATION mk --dataset --default_table_expiration=TABLE_EXPIRATION ... PROJECT_ID:DATASET_ID` (bq expiration in seconds) - dataset-create.txt, bq
- Table expiration minimum: "The minimum value is 0.042 days (one hour)." (SQL) / "The minimum value is 3600 seconds (one hour)." (bq) - dataset-create.txt, SQL / bq

### 2.2 Table expiration (table-expiration.txt = managing-tables)
- "When a table expires, it is deleted along with all of the data it contains." Recoverable: "you can undelete the expired table within the time travel window specified for the dataset" - table-expiration.txt, Update a table's expiration time
- SQL: `ALTER TABLE mydataset.mytable SET OPTIONS (expiration_timestamp = TIMESTAMP '2025-02-03 12:34:56');` - table-expiration.txt, SQL
- bq: `bq update --expiration 432000 mydataset.mytable` (5 days in seconds) - table-expiration.txt, bq

### 2.3 Batch loading and CSV (batch-loading.txt, loading-csv.txt, pricing.txt)
- bq syntax: `bq --location=LOCATION load --source_format=FORMAT PROJECT_ID:DATASET.TABLE PATH_TO_SOURCE SCHEMA`; FORMAT is "`CSV`, `AVRO`, `PARQUET`, `ORC`, or `NEWLINE_DELIMITED_JSON`." - batch-loading.txt, Loading data from local files, bq
- "You can also use the `--autodetect` flag instead of supplying a schema definition." - batch-loading.txt, bq
- Console upload limit: "files loaded from a local data source cannot exceed 100 MB. For larger files, load the file from Cloud Storage." - batch-loading.txt, Loading data from local files, Limitations
- Load cost (batch-loading): "There is no charge for batch loading data into BigQuery using the shared slot pool." - batch-loading.txt, Pricing
- Load cost (pricing): "By default, you are not charged for batch loading data from Cloud Storage or from local files into BigQuery." - pricing.txt, Data ingestion pricing, Pricing details
- Pricing table: "Free using the shared slot pool named default-pipeline." then "Once the data is loaded into BigQuery, you are charged for storage." - pricing.txt, Batch Loading row
- Overwrite trap: `--replace` / `WRITE_TRUNCATE` "also deletes the table schema, row level security, and removes any Cloud KMS key." Append (`--noreplace`, `WRITE_APPEND`) is the default. - loading-csv.txt, Appending to or overwriting a table
- SQL load: `LOAD DATA OVERWRITE mydataset.mytable (x INT64,y STRING) FROM FILES (format = 'CSV', uris = ['gs://bucket/path/file.csv']);` - loading-csv.txt, SQL
- CSV limits: "CSV files don't support nested or repeated data." / "Remove byte order mark (BOM) characters." / "The maximum size for a gzip file is 4 GB." - loading-csv.txt, Limitations
- Autodetect header trap: autodetect "does not automatically detect headers if all of the columns are string types." - loading-csv.txt, Limitations
- CSV options (bq flags exactly): `--field_delimiter` (or `-F`, default `,`), `--skip_leading_rows` (default `0`), `--max_bad_records` (default `0`), `--allow_quoted_newlines` (default `false`), `--allow_jagged_rows` (default `false`), `--null_marker`, `--null_markers`, `--ignore_unknown_values`, `--quote`, `--encoding` (`-E`), `--source_column_match` (`POSITION` / `NAME`), `--preserve_ascii_control_characters`, `--time_zone`, `--date_format`, `--datetime_format`, `--time_format`, `--timestamp_format` - loading-csv.txt, CSV options table + bq

### 2.4 Scheduled queries (scheduling.txt)
- Uses DTS: "Scheduled queries use features of BigQuery Data Transfer Service." - scheduling.txt, Before you begin
- Not transfers for quota: "they are not transfers and are not subject to the load jobs quota." - scheduling.txt, Quotas
- Price: "Scheduled queries are priced the same as manual BigQuery queries." - scheduling.txt, Pricing
- Duplicate-run trap: "Scheduled queries running exactly on the hour (for example, 09:00) might trigger multiple times" - use "08:58 or 09:03". - scheduling.txt, Limitations
- Destination templating: `{run_date}` and `{run_time[+\-offset]|"time_format"}`; e.g. `mytable_{run_time|"%Y%m%d"}` gives `mytable_20180215` - scheduling.txt, Templating
- bq: `bq query --display_name=name --destination_table=table --schedule=interval`, e.g. `--schedule='every 24 hours'` - scheduling.txt, bq Option 1

### 2.5 DML (dml.txt)
- Cost basis: "If you use on-demand billing, BigQuery charges for data manipulation language (DML) statements based on the number of bytes processed" - dml.txt, On-demand query size calculation
- Bytes table (non-partitioned): `INSERT` = q; `UPDATE` = q + t; `DELETE` = q + t; `MERGE` = q if only `INSERT` clauses, else q + t, where t is "The size of the table being updated by the DML statement before any modifications are made." - dml.txt, Non-partitioned tables
- `UPDATE target_name SET ... [FROM ...] WHERE condition`; "Each `UPDATE` statement must include the `WHERE` keyword" and "To update all rows in the table, use `WHERE true`." - dml.txt, UPDATE
- "The `WHERE` keyword is mandatory for any `DELETE` statement." - dml.txt, DELETE
- Sandbox: "Data manipulation language (DML) statements" listed as unsupported; "Running unsupported features without a linked Cloud Billing account returns a `billingNotEnabled` error." - sandbox.txt, Limitations
- Sandbox workaround implied by docs: `CREATE OR REPLACE TABLE ... AS SELECT` is DDL, not DML; whether CTAS runs in sandbox is NOT STATED in sandbox.txt (do not claim it without a test)

### 2.6 Logical views (views.txt)
- Definition: "A *logical view* is a virtual table defined by a SQL query, and is the default type of view in BigQuery." - views.txt, intro
- "the query that defines a logical view runs each time the view is queried" - views.txt, intro
- Cost: "Queries are billed according to the total amount of data in all table fields referenced directly or indirectly by the top-level query." - views.txt, Logical views pricing

### 2.7 Authorized views (authorized-views.txt)
- Purpose: share "a subset of data from a dataset with specific users and groups" - principals "can't access the source dataset directly." - authorized-views.txt, intro
- User roles: "`roles/bigquery.jobUser` (or `roles/bigquery.user`)" on the project where the query runs, plus "`roles/bigquery.dataViewer` IAM role to the dataset that contains the authorized view." - authorized-views.txt, User permissions on the project and dataset for the view
- "You can't change the SQL query of an authorized view unless you're a data owner." - same file, Required roles note

### 2.8 Materialized views (mv-intro.txt, mv-create.txt, mv-best.txt)
- Definition: "precomputed views that periodically cache the results of a query to accelerate performance and reduce execution costs" - mv-intro.txt, intro
- Smart tuning conditions: MV must "Belong to the same project as one of its base tables or the project that the query is running in", "Use the same set of base tables as the query", "Include all columns being read", "Include all rows being read." - mv-best.txt, Smart tuning
- Smart tuning not supported for: MVs that "reference logical views", MVs "with UNION ALL or LEFT OUTER JOIN", "Non-incremental materialized views", CDC tables, and "Queries run in a project assigned to a Standard reservation" - mv-best.txt, Smart tuning
- Syntax: `CREATE MATERIALIZED VIEW PROJECT_ID.DATASET.MATERIALIZED_VIEW_NAME AS ( QUERY_EXPRESSION );` - mv-create.txt, Create a standard incremental materialized view, SQL
- Options seen: `OPTIONS (enable_refresh = true, refresh_interval_minutes = 120, max_staleness = INTERVAL "4:0:0" HOUR TO SECOND)` and `allow_non_incremental_definition = true` - mv-create.txt, Manage staleness and refresh frequency / Create with allow_non_incremental_definition
- Aggregates allowed (incremental): 17 functions incl. `COUNT`, `COUNTIF`, `SUM`, `AVG`, `MIN`, `MAX`, `APPROX_COUNT_DISTINCT`, `HLL_COUNT.INIT`, `ARRAY_AGG` - mv-create.txt, Aggregate requirements
- Limits: "You can't update the query for a materialized view after you create it." / "You can't nest materialized views over other materialized views." / can't query "external tables (except BigLake tables), wildcard tables, logical views, or snapshots" - mv-intro.txt, Limitations
- "You can't create materialized views over `INFORMATION_SCHEMA` views." - mv-intro.txt, Base table and nesting limitations
- `max_staleness` "must be between 30 minutes and 3 days, inclusive." - mv-intro.txt, Scope and regional limitations
- Cost lines: MVs "incur costs" for "Querying materialized views.", "Maintaining materialized views, such as when materialized views are refreshed.", "Storing materialized view tables." - mv-intro.txt, Materialized views pricing
- Editions: On-demand "Supported" for create, refresh, smart tuning; Standard edition "Not supported" for create and refresh, "Direct query of existing materialized views only"; Enterprise and Enterprise Plus "Supported" - mv-intro.txt, BigQuery editions support table
- Sandbox: NOT STATED in any MV file or sandbox.txt. MV refresh is a background job billed by bytes on on-demand; whether the sandbox allows create/refresh needs a live test (do not assert).

### 2.9 IAM: predefined roles (access-control.txt: only the "BigQuery roles" and "BigQuery Data Policy roles" rows read)
- `roles/bigquery.dataViewer` (BigQuery Data Viewer): on a dataset, "Get (query), replicate, and export table data and create snapshots." Lowest level: "Dataset - These resources within a dataset: - Table - View - Routine". "mapped to the `READER` BigQuery basic role." - access-control.txt, BigQuery roles
- `roles/bigquery.dataEditor` (BigQuery Data Editor): on a dataset, "Create, update, get, list, and delete the dataset's tables and views." and "Read (query), export, replicate, and update table data." - access-control.txt, BigQuery roles
- `roles/bigquery.dataOwner` (BigQuery Data Owner): on a dataset "All permissions for the dataset and for all of the resources within the dataset"; on a table "All permissions for row access policies except permission to override time travel restrictions." and "Set categories and column-level data policies." - access-control.txt, BigQuery roles
- `roles/bigquery.user` (BigQuery User): "When granted on a project, this role also provides the ability to run jobs, including queries, within the project." Also "allows the creation of new datasets within the project; the creator is granted the BigQuery Data Owner role" - access-control.txt, BigQuery roles
- `roles/bigquery.jobUser` (BigQuery Job User): "Provides permissions to run jobs, including queries, within the project." "This role can only be granted on Resource Manager resources (projects, folders, and organizations)." - access-control.txt, BigQuery roles
- `roles/bigquery.admin` (BigQuery Admin): "Provides permissions to manage all resources within the project." "BigQuery Admin is typically granted at the project level." - access-control.txt, BigQuery roles
- `roles/bigquery.filteredDataViewer` (BigQuery Filtered Data Viewer): "Access to view filtered table data defined by a row access policy." "is a system-managed role. Grant the role by using row-level access policies." - access-control.txt, BigQuery roles
- `roles/bigquerydatapolicy.maskedReader` (Masked Reader): "Masked read access to sub-resources tagged by the policy tag associated with a data policy" - access-control.txt, BigQuery Data Policy roles

### 2.10 IAM: resource levels and basic roles (control-access-datasets.txt, iam-predefined.txt)
- Levels: "you can view, grant, and revoke access controls for datasets, tables, views, and routines." Models: "you can't grant access to individual models using Identity and Access Management (IAM) roles." - control-access-datasets.txt, intro
- Inheritance: "The table or view also inherits access controls specified at the dataset level and higher." - control-access-datasets.txt, Predefined roles that grant access to tables and views
- Dataset DCL: `GRANT `roles/bigquery.dataViewer` ON SCHEMA `myProject`.myDataset TO "user:user@example.com", "user:user2@example.com"` - control-access-datasets.txt, Grant access to a dataset, SQL
- Table/view DCL: `GRANT `ROLE_LIST` ON RESOURCE_TYPE RESOURCE_NAME TO "USER_LIST"`, RESOURCE_TYPE values "`TABLE`, `VIEW`, `MATERIALIZED VIEW` and `EXTERNAL TABLE`." - control-access-datasets.txt, Work with table and view access controls, SQL
- Dataset basic roles: `READER` ("Can read, query, copy or export tables in the dataset."), `WRITER` ("Can edit or append data in the dataset"), `OWNER` - iam-predefined.txt, Basic roles for datasets

### 2.11 Row-level security (row-level.txt)
- Syntax: `CREATE ROW ACCESS POLICY apac_filter ON dataset1.table1 GRANT TO ("group:sales-apac@example.com") FILTER USING (region="APAC" );` - row-level.txt, Filter row data based on region
- Per-user: `GRANT TO ("domain:example.com") FILTER USING (Email=SESSION_USER());` - row-level.txt, Filter row data based on sensitive data
- Deny by default: "Any users or groups not specifically included in the allowed list are denied access." - row-level.txt, How row-level security works
- TRUE filter trap: "users that previously had full access must be added to a `TRUE` filter to maintain their access." - same section, Note
- Price: "Row-level security is included with BigQuery at no additional cost." But "Row-level access policy filters don't participate in query pruning on partitioned and clustered tables." - row-level.txt, Pricing
- Edition: "This feature may not be available when using reservations that are created with certain BigQuery editions." - row-level.txt, Note + Other limitations. editions-intro.txt "Fine-grained security controls" row: Standard = "No access to fine-grained security controls"; Enterprise, Enterprise Plus and On-demand list "Row-level security" - editions-intro.txt, Analysis features
- Limits: "You cannot apply row-level access policies on JSON columns." / "Wildcard table queries are not supported over tables with row access policies." / "Row access policies cannot be applied to temporary tables." / "Previewing or browsing tables is incompatible with row-level security." / "Table sampling is not compatible with row-level security." / "a 100 MB limit on results from top-level subqueries" - row-level.txt, Other limitations

### 2.12 Column-level security, policy tags, data masking (column-level.txt, policy-tags.txt)
- Mechanism: "fine-grained access to sensitive columns using either *policy tags* (based on Data Catalog) or *data governance tags* (based on Resource Manager tags)." - column-level.txt, intro
- Workflow: "Define a taxonomy and policy tags", "Assign policy tags to your BigQuery columns", "Enforce access control on the taxonomy", "Manage access on the policy tags" - column-level.txt, Column-level access control workflow
- Both checks: "A user needs both dataset permission and policy tag permission" - column-level.txt, workflow Note
- Reader role: "Fine-Grained Reader/`datacatalog.categoryFineGrainedReader`" with `datacatalog.categories.fineGrainedGet`, "Applies at the policy tag level." - column-level.txt, Roles used with column-level access control
- No access: `SELECT *` gives "an error which lists the columns that the user cannot access"; fix with `SELECT * EXCEPT (ssn) FROM ...` - column-level.txt, Query tables
- Limits: "A column can have only one policy tag." / "A table can have at most 1,000 unique policy tags." / "A project can have at most 40 taxonomies per location." / "A taxonomy can have at most 100 policy tags." / hierarchy "no more than five levels deep" - column-level.txt, Limitations
- Edition: "This feature may not be available when using reservations that are created with certain BigQuery editions." - column-level.txt, Note; editions-intro.txt row as in 2.11 (Standard: none; Enterprise / Enterprise Plus / On-demand: "Column-level access control", "Dynamic data masking", "Custom data masking")
- Data masking: "Data masking lets you mask sensitive data by substituting null, default, or hashed content in place of the column's actual value." - column-level.txt, intro; role `roles/bigquerydatapolicy.maskedReader` - access-control.txt

### 2.13 Wildcard tables (wildcard.txt)
- Syntax: `<project-id>.<dataset-id>.<table-prefix>*` in backticks; "The wildcard character can appear only as the final character of a wildcard table name." - wildcard.txt, Wildcard table syntax
- `_TABLE_SUFFIX`: "This column contains the values matched by the wildcard character" e.g. `WHERE _TABLE_SUFFIX BETWEEN '29' AND '40'` - same section
- Cost: "Using `_TABLE_SUFFIX` can greatly reduce the number of bytes scanned, which helps reduce the cost of running your queries." - wildcard.txt, Filter selected tables using _TABLE_SUFFIX
- Trap: "filters on `_TABLE_SUFFIX` that include conditions without constant expressions don't limit the number of tables scanned" - same section
- Cache: "Cached results are not supported for queries against multiple tables using a wildcard" - "you are billed for each query." - wildcard.txt, Limitations
- Schema: "BigQuery uses the schema for the most recently created table that matches the wildcard as the schema for the wildcard table." - wildcard.txt, Schema used for query evaluation

### 2.14 Firebase / GA4 export landing (firebase-bq.txt, ga-bq-setup.txt, ga-bq-link.txt, ga4-export-schema.txt)
- Dataset name: "a single dataset named \"analytics_<property_id>\" is added to your BigQuery project." - ga4-export-schema.txt, Datasets
- Firebase spelling of the same: "(`analytics_ANALYTICS_PROPERTY_ID`)" - firebase-bq.txt, Change the location for existing exports
- Daily table: "a table named events_YYYYMMDD is created each day if the Daily export option is enabled." - ga4-export-schema.txt, Tables
- Intraday: "events_intraday_YYYYMMDD ... is deleted at the end of each day once events_YYYYMMDD is complete." - ga4-export-schema.txt, Tables
- Query advice: "You should query events_YYYYMMDD rather than events_intraday_YYYYMMDD so you're querying a stable dataset for the day." - ga-bq-setup.txt, Streaming export
- Sandbox: "If you are using BigQuery sandbox, there is no intraday import of events, and additional limits apply." - ga4-export-schema.txt, Tables
- Sandbox allowed: "You can export Google Analytics data to the BigQuery sandbox free of charge (sandbox limits apply)." - ga-bq-link.txt, Step 2
- Location at link time: "Select a location for the data. (If your project already has a dataset for the Analytics property, you can't configure this option.)" - ga-bq-link.txt, Step 3
- Standard export limit: "Standard properties have a daily BigQuery Export limit of 1 million events." - ga-bq-setup.txt, intro; "There is no limit on the number of events for Streaming export." - ga-bq-link.txt, BigQuery Export limits
- Streaming cost: "$0.05 per gigabyte of data. 1 gigabyte equates to approximately 600,000 Google Analytics events" - ga-bq-setup.txt, Export types note
- Key columns: `event_date` STRING "(YYYYMMDD format in the registered timezone of your app)"; `event_timestamp` INTEGER "(in microseconds, UTC)"; `event_name`; `event_params` RECORD (repeated) with `event_params.key`, `event_params.value.string_value`, `.int_value`, `.double_value`, `.float_value`; `user_pseudo_id` ("The pseudonymous id (e.g., app instance ID)"); `user_id`; `user_properties`; `device.*`; `geo`; `app_info.*`; `items` - ga4-export-schema.txt, Columns

### 2.15 Public GA4 sample dataset (ga4-demo.txt)
- Path: `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_*` (sample query FROM clause) - ga4-demo.txt, Using the dataset
- Range: "a sample of obfuscated BigQuery event export data for three months from 2020-11-01 to 2021-01-31." - ga4-demo.txt, intro
- Caveat: "Certain fields will contain placeholder values including <Other>, NULL, and ''." and "internal consistency of the dataset might be somewhat limited." - ga4-demo.txt, Limitations
- Sandbox: "You can use the BigQuery Sandbox mode for free with certain limitations." - ga4-demo.txt, Pre-requisite

### 2.16 Professional Data Engineer exam guide (pde-guide.txt landing + pde-exam-guide.txt PDF)
- Sections exactly as named in the PDF, with weights: "Section 1: Designing data processing systems (~22% of the exam)"; "Section 2: Ingesting and processing the data (~25% of the exam)"; "Section 3: Storing the data (~20% of the exam)"; "Section 4: Preparing and using data for analysis (~15% of the exam)"; "Section 5: Maintaining and automating data workloads (~18% of the exam)" - pde-exam-guide.txt
- BigQuery-relevant subsections (verbatim names, with the bullet that names BigQuery or a BigQuery feature):
  - "1.1 Designing for security and compliance" - "Identity and Access Management (e.g., Cloud IAM and organization policies)", "Designing the project, dataset, and table architecture to ensure proper data governance"
  - "1.4 Designing data migrations" - "(e.g., BigQuery Data Transfer Service, Database Migration Service, Transfer Appliance, Google Cloud networking, Datastream)"
  - "2.2 Building the pipelines" - "Identifying the services (e.g., Dataflow, Apache Beam, Dataproc, Cloud Data Fusion, BigQuery, Pub/Sub, ...)", "Data acquisition and import"
  - "3.1 Selecting storage systems" - "Choosing managed services (e.g., BigQuery, BigLake, ...)", "Planning for storage costs and performance", "Lifecycle management of data"
  - "3.2 Planning for using a data warehouse" - "Designing the data model", "Deciding the degree of data normalization"
  - "3.4 Designing for a data platform" - "(e.g., Dataplex, Dataplex Catalog, BigQuery, Cloud Storage)"
  - "4.1 Preparing data for visualization" - "BigQuery features for business intelligence (e.g., BI Engine, materialized views)", "Troubleshooting poor performing queries", "Security, data masking, Identity and Access Management (IAM), and Cloud Data Loss Prevention (Cloud DLP)"
  - "4.2 Preparing data for AI and ML" - "(e.g., BigQueryML)", "Preparing unstructured data for embeddings and retrieval-augmented generation (RAG )"
  - "4.3 Sharing data" - "BigQuery sharing (Analytics Hub)"
  - "5.1 Optimizing resources" - "Minimizing costs per required business need for data"
  - "5.2 Designing automation and repeatability" - "Scheduling and orchestrating jobs in a repeatable way"
  - "5.3 Organizing workloads based on business requirements" - "Capacity management (e.g., BigQuery Editions and reservations)", "Interactive or batch query jobs"
  - "5.4 Monitoring and troubleshooting processes" - "(e.g., Cloud Monitoring, Cloud Logging, BigQuery admin panel)", "Troubleshooting error messages, billing issues, and quotas"

### 2.17 Google Cloud Skills Boost (NOT FETCHABLE - all items "reported" from web search snippets, 2026-12-12)
- All catalog/path pages returned 403 (see section 1). Search results REPORTED these course pages exist (titles as shown in results, unverified):
  - "BigQuery for Data Analysts" (course_templates/865; result snippet reported ~10.5 hours, intermediate; also seen under paths/18) - reported
  - "Exploring and Preparing your Data with BigQuery" (course_templates/14; "From Data to Insights" series) - reported
  - "BigQuery for Data Warehousing" (course_templates/679) - reported
  - "BigQuery for Marketing Analysts" (course_templates/678) - reported
  - course_templates/624 under paths/16 (snippet: JSON, arrays and structs in BigQuery, skill badge) - reported, title not visible
- The PDE landing page names the prep path only as "Data Engineer Learning Path" and renewal via "Google Skills" - pde-guide.txt (verified)

## 3 Sandbox verdicts table

Anchor quote (sandbox.txt, Limitations): unsupported "including but not limited to" "Streaming data", "Data manipulation language (DML) statements", "Continuous queries", "BigQuery Data Transfer Service", "Edition-only features"; "Running unsupported features without a linked Cloud Billing account returns a `billingNotEnabled` error."

| Capability | Verdict | Quote and file |
|---|---|---|
| Create dataset (`CREATE SCHEMA`, `bq mk`) | Works, with forced default expiration | "If your project is not associated with a billing account, BigQuery automatically sets the default table expiration" - dataset-create.txt; "automatically expire after 60 days" - sandbox.txt |
| Table expiration / TTL | Works; capped at 60 days | "you can't specify a longer default table expiration." - dataset-create.txt; "all tables, views, and partitions automatically expire after 60 days." - sandbox.txt |
| Batch load (`bq load`, console upload, `LOAD DATA`) | Works (load is free; storage counts to 10 GiB lifetime) | "you are not charged for batch loading data from Cloud Storage or from local files" - pricing.txt; "lifetime limit of 10 GiB of storage. This quota is not refunded upon data deletion." - sandbox.txt. Note: sandbox.txt does not name batch loading explicitly; it is not in the unsupported list. |
| Console local upload > 100 MB | Not possible anywhere | "files loaded from a local data source cannot exceed 100 MB" - batch-loading.txt |
| Streaming (Storage Write API, GA4 streaming/intraday) | Needs billing | "Streaming data" unsupported - sandbox.txt; "there is no intraday import of events" - ga4-export-schema.txt |
| DML (`INSERT`, `UPDATE`, `DELETE`, `MERGE`) | Needs billing | "Data manipulation language (DML) statements" - sandbox.txt |
| `TRUNCATE TABLE` | NOT STATED | Listed on the DML syntax page as "a metadata operation" - dml.txt; sandbox.txt does not single it out. Test before teaching. |
| Logical views | Works (expire after 60 days) | "all tables, views, and partitions automatically expire after 60 days." - sandbox.txt; cost = underlying query - views.txt |
| Authorized views | NOT STATED (no billing dependency named) | authorized-views.txt never mentions sandbox; needs dataset ACL edits only |
| Materialized views (create, refresh, smart tuning) | NOT STATED | No MV file mentions sandbox. On-demand "Supported" for create/refresh - mv-intro.txt; sandbox excludes "Edition-only features" - sandbox.txt. MV is not edition-only per mv-intro.txt, but refresh is a background job. Do not assume; test. |
| Scheduled queries | Needs billing (by inference from two quotes) | "Scheduled queries use features of BigQuery Data Transfer Service." - scheduling.txt + "BigQuery Data Transfer Service" unsupported - sandbox.txt. Neither page says "scheduled queries do not work in sandbox" in one sentence. |
| IAM grants (dataset/table/view, `GRANT`/`REVOKE`) | NOT STATED | No IAM page mentions sandbox |
| Row-level security | NOT STATED | row-level.txt: "may not be available when using reservations that are created with certain BigQuery editions"; editions-intro.txt lists RLS under On-demand. Sandbox silent. |
| Column-level security / policy tags / masking | NOT STATED (and requires Data Catalog API) | column-level.txt: "requires the use of both BigQuery and Data Catalog."; editions-intro.txt lists it under On-demand. Sandbox silent. |
| Wildcard tables | Works (query feature, no exclusion) | Not in sandbox.txt unsupported list; free compute "1 TiB of processed query data each month" - sandbox.txt |
| GA4 daily export into sandbox | Works, with limits | "export Google Analytics data to the BigQuery sandbox free of charge (sandbox limits apply)" - ga-bq-link.txt |
| Firebase export (Spark plan) | Works via sandbox | "If your Firebase project is on the no-cost Spark pricing plan, you can use the BigQuery sandbox" - firebase-bq.txt |
| Public GA4 sample dataset | Works | "You can use the BigQuery Sandbox mode for free with certain limitations." - ga4-demo.txt |

## 4 Prices and numbers (read 2026-12-12; re-verify before delivery)

All read 2026-12-12; re-verify before delivery. USD; pricing.txt default region rows (first region listed Iowa us-central1).

| Item | Value | File |
|---|---|---|
| Batch load (shared pool) | "Free using the shared slot pool named default-pipeline." | pricing.txt |
| Storage Write API (REST) streaming | "$0.01 / 200 mebibyte"; "Individual rows are calculated using a 1 KB minimum size." | pricing.txt |
| Free tier | Storage "The first 10 GiB per month is free."; Queries "The first 1 TiB of query data processed per month is free." | pricing.txt |
| Sandbox storage | "lifetime limit of 10 GiB of storage" | sandbox.txt |
| Sandbox expiry | "60 days" | sandbox.txt |
| Console local file cap | "100 MB" | batch-loading.txt |
| gzip CSV cap | "4 GB" | loading-csv.txt |
| MV `max_staleness` | "between 30 minutes and 3 days, inclusive" | mv-intro.txt |
| RLS subquery result cap | "100 MB" | row-level.txt |
| Policy tags | 1 per column; 1,000 per table; 40 taxonomies per project per location; 100 tags per taxonomy; 5 levels; names 200 bytes | column-level.txt |
| GA4 standard daily export | "1 million events" | ga-bq-setup.txt, ga-bq-link.txt, firebase-bq.txt |
| GA4 360 daily export | "up to 20B events per day" | ga-bq-setup.txt |
| GA4 streaming export cost | "$0.05 per gigabyte"; "approximately 600,000 Google Analytics events" per GB | ga-bq-setup.txt |
| GA4 sample dataset range | "2020-11-01 to 2021-01-31" | ga4-demo.txt |
| PDE exam | 2 hours; $200; 40-50 questions; valid 2 years; renewal exam 1 hour, $100, 20 questions | pde-guide.txt |
| PDE section weights | ~22 / ~25 / ~20 / ~15 / ~18 % | pde-exam-guide.txt |

## 5 Docs disagree

1. **GA4 late-event window: three days vs two calendar days plus today.** ga4-export-schema.txt: Analytics "will update the daily tables (events_YYYYMMDD) with events for those dates for up to three days after the dates of the events." vs ga-bq-setup.txt: "Analytics will update daily tables for up to 2 calendar days, plus today beyond the date of the table". Course: say "late events can land for a few days; re-query recent days", quote both.
2. **GA4 export to sandbox: free vs payment required.** ga-bq-link.txt Pricing and billing: "You need to have a valid form of payment on file in Cloud in order for the export to proceed." Same page, next paragraph: "You can also export Analytics data to the BigQuery sandbox free of charge but keep in mind that sandbox limits apply." ga-bq-setup.txt adds: "exports that exceed the sandbox limits incur charges".
3. **GA4 daily export limit wording.** firebase-bq.txt: "limited to 1 million events per day" (all GA exports) vs ga-bq-link.txt: "1 million events for Daily (batch) exports. There is no limit on the number of events for Streaming export." Not a true contradiction, but the Firebase page omits the streaming exception.
4. **MV background refresh assignment name.** mv-create.txt: Standard doesn't support "`BACKGROUND` reservation assignments" and refreshes use "those background slots" vs mv-intro.txt: "`AUTOMATIC_MATERIALIZED_VIEW_REFRESH` reservation assignment". Two names for the refresh assignment; check reservations docs before printing either.
5. **Firebase "initial propagation" vs GA "within 24 hours".** firebase-bq.txt: "The initial propagation of data for export may take up to 48 hours." vs ga-bq-link.txt: "data should start flowing to your BigQuery project within 24 hours." Different scopes (backfill vs first data), but a learner will read them as conflicting.
6. **Load cost phrasing (consistent, worth noting).** batch-loading.txt: "There is no charge for batch loading data into BigQuery using the shared slot pool." pricing.txt: "By default, you are not charged for batch loading data from Cloud Storage or from local files". Both agree; pricing.txt adds "When load jobs are assigned to a reservation, they lose access to the free pool."

## 6 NOT STATED list

- Sandbox status of materialized views (create, refresh, smart tuning): NOT STATED in sandbox.txt, mv-intro.txt, mv-create.txt, mv-best.txt.
- Sandbox status of scheduled queries as one explicit sentence: NOT STATED in scheduling.txt or sandbox.txt (only the DTS link, see section 3).
- Sandbox status of `TRUNCATE TABLE` and of `CREATE TABLE AS SELECT` / `CREATE OR REPLACE TABLE`: NOT STATED in sandbox.txt or dml.txt.
- Sandbox status of row-level security, column-level security, policy tags, data masking, authorized views, IAM grants: NOT STATED in sandbox.txt, row-level.txt, column-level.txt, policy-tags.txt, authorized-views.txt, control-access-datasets.txt.
- A named edition requirement for RLS/CLS on the RLS/CLS pages: NOT STATED (only "may not be available when using reservations that are created with certain BigQuery editions"); the edition matrix lives in editions-intro.txt.
- Data Catalog price for policy tags: NOT STATED in column-level.txt (links out only).
- Scheduled query extra fee beyond query cost: NOT STATED; scheduling.txt says "priced the same as manual BigQuery queries"; scheduled queries are not in the DTS connector price table in pricing.txt.
- Logical view storage cost: NOT STATED as a number in views.txt; mv-intro.txt says "No extra storage or background maintenance cost".
- Exact MV refresh frequency default or cap: NOT STATED in the three MV files read (only examples `refresh_interval_minutes = 60` / `120`).
- GA4 dataset location options list: NOT STATED in ga-bq-link.txt (only "Select a location for the data").
- GA4 sample dataset location (US/EU): NOT STATED in ga4-demo.txt.
- An app (Firebase) public sample dataset: NOT STATED in ga4-demo.txt.
- Skills Boost course hours, levels, lab lists: NOT FETCHABLE (403); search-snippet values only, marked "reported" in 2.17.
- Console upload limit for non-console routes (bq local file size cap): NOT STATED in batch-loading.txt (the 100 MB cap is stated for the Google Cloud console only).
