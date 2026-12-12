# Digest: digest-ml-nested (BigQuery ML, Gemini and AI functions, nested and repeated data)

Read date: 2026-12-12. Course: "BigQuery for Data & AI Teams". Running case: Kettle & Co "Tea Club" app (constructed).
Every quote is verbatim from the file named. Scope B is FAST-MOVING: re-read before delivery.

## 1 Files read

| File | URL | Sections read |
|---|---|---|
| bqml-intro.txt | https://cloud.google.com/bigquery/docs/bqml-introduction | all |
| bqml-e2e.txt | https://cloud.google.com/bigquery/docs/e2e-journey | both tables |
| create-model.txt | https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create | permissions, syntax, TRANSFORM, inputs, limits |
| create-glm.txt | https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-glm | syntax, all options used here, limits, examples |
| ml-evaluate.txt | https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-evaluate | syntax, output, limits, costs, examples |
| ml-predict.txt | https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-predict | Syntax, Arguments, Output, Missing data imputation, Permissions, Examples |
| pricing.txt | https://cloud.google.com/bigquery/pricing | on-demand compute, storage, data size, Gemini pointer, BigQuery ML pricing, free tier |
| sandbox.txt | https://cloud.google.com/bigquery/docs/sandbox | all |
| gemini-overview.txt | https://cloud.google.com/bigquery/docs/gemini-overview | all |
| gemini-setup.txt | https://cloud.google.com/gemini/docs/bigquery/set-up-gemini | all |
| ai-functions.txt | https://cloud.google.com/bigquery/docs/generative-ai-overview | all |
| ai-functions-list.txt | https://cloud.google.com/bigquery/docs/ai-functions-overview | 404, empty |
| ai-generate.txt | https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-generate | Input, Syntax, Arguments, Output, Manage inference costs, Provisioned Throughput, Locations |
| nested.txt | https://cloud.google.com/bigquery/docs/nested-repeated | all |
| arrays.txt | https://cloud.google.com/bigquery/docs/arrays | accessing, lengths, flattening, nested arrays, scanning, aggregation |
| ga4-export-schema.txt | https://support.google.com/analytics/answer/7029846 | datasets, tables, event, event_params, user, user_properties, items |
| data-types.txt | https://cloud.google.com/bigquery/docs/reference/standard-sql/data-types | Data type sizes |
| best-practices-costs.txt | https://cloud.google.com/bigquery/docs/best-practices-costs | On-demand query size calculation, Avoid running queries to explore table data (searched whole file for nested/STRUCT: no hits) |
| best-practices-perf.txt | https://cloud.google.com/bigquery/docs/best-practices-performance-compute | Avoid repeated joins; Use nested and repeated fields (grep only) |
| **Fetched by this digest (2026-12-12):** | | |
| bqml-tutorial-create.txt | https://cloud.google.com/bigquery/docs/create-machine-learning-model | fetched |
| bqml-tutorial-logreg.txt | https://cloud.google.com/bigquery/docs/logistic-regression-prediction | fetched |
| bqml-tutorial-linreg.txt | https://cloud.google.com/bigquery/docs/linear-regression-tutorial | fetched |
| troubleshoot-billing.txt | https://cloud.google.com/bigquery/docs/troubleshoot-access-control | fetched |
| gemini-pricing.txt | https://cloud.google.com/products/gemini/pricing | fetched |
| ai-permissions.txt | https://cloud.google.com/bigquery/docs/permissions-for-ai-functions | fetched |
| ai-semantic-tutorial.txt | https://cloud.google.com/bigquery/docs/semantic-analysis | fetched |
| ai-generate-tutorial.txt | https://cloud.google.com/bigquery/docs/generate-text-tutorial-gemini | fetched |
| ml-generate-text.txt | https://cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-generate-text | fetched |
| bp-nested.txt | https://cloud.google.com/bigquery/docs/best-practices-performance-nested | fetched |

Note: there is no BigQuery ML page about the sandbox. I searched every BQML file above for "sandbox": zero hits.

## 2 Facts by topic
### A. BigQuery ML (stable reference pages; pricing is not stable)

#### A1 What BigQuery ML is, model families (bqml-intro.txt)
- Models live in datasets: "BigQuery ML models are stored in BigQuery datasets, similar to tables and views." (bqml-intro.txt, intro)
- Edition gate: "BigQuery ML isn't available in the Standard edition." (bqml-intro.txt, Limitations)
- **Internally trained** ("The following models are built in to BigQuery ML:"): Contribution analysis, Linear regression, Logistic regression, K-means clustering, Matrix factorization, Principal component analysis (PCA), Time series (`ARIMA_PLUS`, `ARIMA_PLUS_XREG`; plus `AI.FORECAST` with TimesFM, Preview). (bqml-intro.txt, Internally trained models)
- Logistic labels: "Labels can have up to 50 unique values." Linear labels: "Labels are real-valued, meaning they cannot be positive infinity or negative infinity or a NaN". (bqml-intro.txt, Internally trained models)
- Dry run works for internal: "You can perform a dry run on the `CREATE MODEL` statements for internally trained models to get an estimate of how much data they will process". (bqml-intro.txt, Internally trained models)
- **Externally trained** ("external to BigQuery ML and trained in Agent Platform"): DNN, Wide & Deep, Autoencoder, Boosted trees, Random forest, AutoML. "You can't perform a dry run on the `CREATE MODEL` statements for externally trained models". (bqml-intro.txt, Externally trained models)
- **Remote models** reference a deployed model's HTTPS endpoint; "The `CREATE MODEL` statements for remote models don't process any bytes and don't incur BigQuery charges." (bqml-intro.txt, Remote models)
- **Imported models** from Cloud Storage: ONNX, TensorFlow, TensorFlow Lite, XGBoost; "The `CREATE MODEL` statements for imported models don't process any bytes and don't incur BigQuery charges." (bqml-intro.txt, Imported models)

#### A2 End-to-end journey (bqml-e2e.txt)
- Linear & logistic regression: create with `CREATE MODEL`; tuning `ML.TRIAL_INFO`; weights `ML.WEIGHTS`; info `ML.FEATURE_INFO`, `ML.TRAINING_INFO`. (bqml-e2e.txt, Model creation user journeys)
- Use: `ML.EVALUATE`, `ML.CONFUSION_MATRIX`, `ML.ROC_CURVE`, inference `ML.PREDICT`. "`ML.CONFUSION_MATRIX` is only applicable to classification models." "`ML.ROC_CURVE` is only applicable to binary classification models." (bqml-e2e.txt, Model use user journeys, footnotes 1-2)

#### A3 CREATE MODEL general (create-model.txt)
- Permissions: "`bigquery.jobs.create`", "`bigquery.models.create`", "`bigquery.models.getData`", "`bigquery.models.updateData`", "`bigquery.connections.delegate` (for remote models)"; roles listed: BigQuery Studio Admin, BigQuery Admin. (create-model.txt, Required permissions)
- Label types: regression "`INT64` `NUMERIC` `BIGNUMERIC` `FLOAT64`"; classification "Any groupable data type". (create-model.txt, Supported data types for input label columns)
- Limits: "the size of the model must be 90 MB or less or the query fails." "The label column cannot contain `NULL` values." "Only one `CREATE` statement is allowed." (create-model.txt, Limitations)

#### A4 CREATE MODEL for LINEAR_REG / LOGISTIC_REG (create-glm.txt)
- Syntax head: `{CREATE MODEL | CREATE MODEL IF NOT EXISTS | CREATE OR REPLACE MODEL} model_name OPTIONS(model_option_list) AS query_statement` (create-glm.txt, CREATE MODEL syntax)
- `MODEL_TYPE = { 'LINEAR_REG' | 'LOGISTIC_REG' }` - "Specify the model type. This option is required." (create-glm.txt, MODEL_TYPE)
- Docs use both cases: reference examples write `MODEL_TYPE='LOGISTIC_REG'`; the tutorial writes `OPTIONS(model_type='logistic_reg')`. (create-glm.txt Examples; bqml-tutorial-create.txt, Create a logistic regression model)
- `INPUT_LABEL_COLS = string_array` - "A one-element `ARRAY` of string values. Defaults to `label`." (create-glm.txt, INPUT_LABEL_COLS)
- `AUTO_CLASS_WEIGHTS = { TRUE | FALSE }` - balances classes "in inverse proportion to the frequency of that class"; "Only use this option with logistic regression models."; "The default value is `FALSE`." Formula: `total_input_rows / (input_rows_for_class_n * number_of_unique_classes)`. (create-glm.txt, AUTO_CLASS_WEIGHTS)
- `CLASS_WEIGHTS`: "You can't specify this option if `AUTO_CLASS_WEIGHTS` is `TRUE`." Example `CLASS_WEIGHTS=[('0', 0.9), ('1', 0.1)]`. (create-glm.txt, CLASS_WEIGHTS; Examples)
- `ENABLE_GLOBAL_EXPLAIN = { TRUE | FALSE }` - "This option must be `TRUE` if you want to use the `ML.GLOBAL_EXPLAIN` function"; "The default value is `FALSE`." (create-glm.txt, ENABLE_GLOBAL_EXPLAIN)
- `MAX_ITERATIONS`: "The default value is `20`." (create-glm.txt, MAX_ITERATIONS)
- `DATA_SPLIT_METHOD = { 'AUTO_SPLIT' | 'RANDOM' | 'CUSTOM' | 'SEQ' | 'NO_SPLIT' }`; "`AUTO_SPLIT`: This is the default value." (create-glm.txt, DATA_SPLIT_METHOD)
- AUTO_SPLIT default behaviour (no tuning): "If there are fewer than 500 rows in the input data, then all rows are used as training data." "between 500 and 50,000 rows ... 20% of the data is used as evaluation data and 80% is used as training data." "more than 50,000 rows, then 10,000 rows are used as evaluation data". (create-glm.txt, DATA_SPLIT_METHOD)
- AUTO_SPLIT with tuning and >500 rows: "10% of the data is used as evaluation data", "10% is used as test data", "80% is used as training data". (create-glm.txt, DATA_SPLIT_METHOD)
- RANDOM is reproducible: "A random split is deterministic: different training runs produce the same split results if the same underlying training data is used." Based on FARM_FINGERPRINT "including the column name and schema". (create-glm.txt, DATA_SPLIT_METHOD)
- CUSTOM (no tuning): BOOL column; "Rows with a value of `TRUE` or `NULL` are used as evaluation data, rows with a value of `FALSE` are used as training data." (create-glm.txt, DATA_SPLIT_METHOD)
- `DATA_SPLIT_EVAL_FRACTION = float64_value` - "Use when you are specifying `RANDOM` or `SEQ`"; "The default is `0.2`." (create-glm.txt, DATA_SPLIT_EVAL_FRACTION)
- Limits: logistic "label column can contain up to 50 unique values"; linear label "cannot be +/- infinity or `NaN`". (create-glm.txt, Limitations)
- Tutorial model (copyable pattern): `CREATE OR REPLACE MODEL \`bqml_tutorial.sample_model\` OPTIONS(model_type='logistic_reg') AS SELECT IF(totals.transactions IS NULL, 0, 1) AS label, ...` on `bigquery-public-data.google_analytics_sample.ga_sessions_*`. (bqml-tutorial-create.txt, Create a logistic regression model)

#### A5 ML.EVALUATE (ml-evaluate.txt)
- Classification and regression syntax: `ML.EVALUATE( MODEL \`PROJECT_ID.DATASET.MODEL\` [, { TABLE \`PROJECT_ID.DATASET.TABLE\` | (QUERY_STATEMENT) }], STRUCT( [THRESHOLD AS threshold] [, TRIAL_ID AS trial_id]) )` (ml-evaluate.txt, Classification & regression)
- No input: "the evaluation metrics that are generated for the model during training are returned." (ml-evaluate.txt, Arguments)
- Label: "If `input_label_cols` is unspecified, the column named `label` in the training data is used." (ml-evaluate.txt, Arguments)
- Threshold: "You can only use the `THRESHOLD` argument with binary-class classification models. The default value is `0.5`." and "You must specify a value for either the `TABLE` or `QUERY_STATEMENT` argument in order to specify a threshold." (ml-evaluate.txt, Arguments)
- Example: `ML.EVALUATE(MODEL \`mydataset.mymodel\`, (SELECT custom_label, column1, column2 FROM \`mydataset.mytable\`), STRUCT(0.55 AS threshold))` (ml-evaluate.txt, Examples)
- Classification output columns: `trial_id` (only with tuning), `precision`, `recall`, `accuracy`, `f1_score`, `log_loss`, `roc_auc`, each "a `FLOAT64` value". (ml-evaluate.txt, Output > Classification)

#### A6 ML.PREDICT (ml-predict.txt)
- Syntax: `ML.PREDICT( MODEL \`PROJECT_ID.DATASET.MODEL_NAME\`, { TABLE \`PROJECT_ID.DATASET.TABLE\` | (QUERY_STATEMENT) } STRUCT( [THRESHOLD AS threshold] [, KEEP_ORIGINAL_COLUMNS AS keep_original_columns] [, TRIAL_ID AS trial_id]) )` (ml-predict.txt, Syntax; note the page prints no comma before STRUCT, but its own example uses one)
- Naming: "The output column names for the model are `predicted_<label_column_name>` and, for classification models, `predicted_<label_column_name>_probs`." (ml-predict.txt, Output)
- Binary logistic: `predicted_<label_column_name>` "contains one of the two input labels"; `predicted_<label_column_name>_probs` "an `ARRAY<STRUCT>` value in the form `[<label, probability>]`". (ml-predict.txt, Classification models)
- Threshold: "Predictions above the threshold are positive predictions." "The default value is `0.5`." Example `STRUCT(0.55 AS threshold)`. (ml-predict.txt, Arguments; Specify a custom threshold)
- Permission: "You must have the `bigquery.models.getData` ... permission in order to run `ML.PREDICT`." (ml-predict.txt, Permissions)

### B. Gemini in BigQuery and AI functions (FAST-MOVING: re-read every page before delivery; model names and function lists changed within months)

#### B1 Gemini in BigQuery = assistance in the console (gemini-overview.txt, gemini-setup.txt, gemini-pricing.txt)
- What it is: "Gemini in BigQuery, which is part of the Gemini for Google Cloud product suite, provides AI-powered assistance". (gemini-overview.txt, intro)
- Data use: "Enabling Gemini in BigQuery grants Gemini permission to access this data, which includes your tables and query history." and "Gemini in BigQuery doesn't use your data to train or fine-tune its models." (gemini-overview.txt, How Gemini in BigQuery uses your data)
- Compliance caveat: Gemini in BigQuery "doesn't support the same compliance and security offerings as BigQuery." (gemini-overview.txt and gemini-setup.txt, Note)
- Setup: "your team must enable required APIs and grant roles"; done by someone "with the `serviceusage.services.enable` IAM permission"; the console "prompts you to enable additional Google Cloud APIs". (gemini-setup.txt, Enable required APIs and grant roles)
- Roles: "BigQuery Studio User", "BigQuery Studio Admin". Permissions: `cloudaicompanion.entitlements.get`, `cloudaicompanion.instances.completeCode`, `cloudaicompanion.instances.completeTask`, `cloudaicompanion.instances.generateCode`, `cloudaicompanion.operations.get`, `cloudaicompanion.topics.create`. (gemini-setup.txt)
- Pricing: "Core features around building data driven experiences are available to all editions at no additional cost. This includes SQL code assist, Python code assist, Data Canvas, and Data preparation." Columns shown: Standard, Enterprise, Enterprise Plus, On-demand compute. (gemini-pricing.txt, Gemini in BigQuery Pricing Overview)

#### B2 AI functions map (ai-functions.txt = generative-ai-overview)
- Four categories: "General-purpose AI functions", "Managed AI functions", "Utility functions" (`AI.COUNT_TOKENS`), "Task-specific functions" (Cloud AI APIs). (ai-functions.txt, intro)
- General-purpose: `AI.GENERATE` "sending requests to a Gemini Enterprise Agent Platform Gemini model and returning that model's response"; remote-model text generation via "`AI.GENERATE_TEXT` table-valued function"; structured output via `AI.GENERATE` (STRUCT) or `AI.GENERATE_TABLE` ("calls a remote model and is a table-valued function"). (ai-functions.txt, General-purpose AI functions)
- Managed (scalar return "such as a `BOOL`, `FLOAT64`, or `STRING`"): `AI.IF` (filter, "in a `WHERE` or `JOIN` clause"), `AI.SCORE` (rank, "in an `ORDER BY` clause"), `AI.CLASSIFY` ("in a `GROUP BY` clause"), `AI.AGG` (aggregate by instructions). (ai-functions.txt, Managed AI functions)
- Optimized mode: for `AI.IF` and `AI.CLASSIFY`, "training a lightweight, distilled model on a sample of your data". (ai-functions.txt, Note)
- `ML.GENERATE_TEXT` status: still documented; "For new queries, we recommend that you use `AI.GENERATE_TEXT` instead." (ml-generate-text.txt, Note). ai-functions.txt does not mention `ML.GENERATE_TEXT`.
- Models listed today include `gemini-4-argon`, `gemini-3.5-flash`, `gemini-3.5-flash-lite` (10 names in all). (ai-functions.txt, Locations)
- Cost: "queries against remote models also incur charges from Agent Platform." Track via billing report, service "Vertex AI", label key `bigquery_job_id_prefix`; "It can take up to 24 hours for some charges to appear". (ai-functions.txt, Pricing; Track costs)

#### B3 AI.GENERATE exact syntax (ai-generate.txt)
- Syntax: `AI.GENERATE( [ prompt => ] 'PROMPT', [, endpoint => 'ENDPOINT'] [, model_params => MODEL_PARAMS] [, output_schema => 'OUTPUT_SCHEMA'] [, connection_id => 'CONNECTION'] [, request_type => 'REQUEST_TYPE'] )` (ai-generate.txt, Syntax)
- Prompt: "a `STRING` or `STRUCT` value"; "The prompt must be the first argument that you specify." STRUCT fields concatenate "similarly to a `CONCAT` operation". (ai-generate.txt, Arguments)
- Endpoint optional: "If you don't specify an `ENDPOINT` value, BigQuery ML selects a recent stable version of Gemini to use. The default endpoint is `gemini-3.5-flash-lite`." (ai-generate.txt, Arguments)
- Connection optional: format `[PROJECT_ID].LOCATION.CONNECTION_ID`; "If you don't specify a connection, then the query uses your Google Account user credentials." (ai-generate.txt, Arguments)
- When to use a connection: "If your query job is expected to run for 48 hours or longer, you should use a BigQuery connection". Roles for user credentials: `roles/bigquery.jobUser` and "Agent Platform User (`roles/aiplatform.user`)"; "if you are the project owner, you already have all the required permissions". (ai-permissions.txt, intro; Required roles)
- `output_schema` types: "Supported data types include `STRING`, `INT64`, `FLOAT64`, `BOOL`, `ARRAY`, and `STRUCT`." Example `output_schema => 'name STRING, age INT64, phone_number STRING'`. (ai-generate.txt, Arguments; intro)
- Return struct: `result` ("a `STRING` value containing the model's response"; "`NULL` if the request fails or is filtered"; replaced by custom schema when `output_schema` is set), `full_response` ("a JSON value"), `status` ("This value is empty if the operation was successful."). (ai-generate.txt, Output)
- Cost control: row counts "might differ from what you expect, particularly when running complex queries, such as `JOIN` or `ORDER BY ... LIMIT`"; recommended to "write the results of your query to a separate table beforehand". (ai-generate.txt, Manage inference costs)

#### B4 Managed functions tutorial (ai-semantic-tutorial.txt, fetched 2026-12-12)
- Uses `AI.IF`, `AI.SCORE`, `AI.CLASSIFY`. Example: `AI.CLASSIFY(review_text, categories => ['positive', 'negative', 'neutral']) AS sentiment`. (ai-semantic-tutorial.txt, Categorize overall sentiment)
- Sandbox statement: "If you don't want to enable billing or provide a credit card, the steps in this document still work. BigQuery provides you a sandbox to perform the steps." (ai-semantic-tutorial.txt, Before you begin step 2)
- Roles: `roles/bigquery.jobUser`, `roles/bigquery.dataEditor` (no `roles/aiplatform.user` listed). (ai-semantic-tutorial.txt, Required roles)
- Sample data built with `CREATE TABLE ... AS (SELECT * FROM UNNEST([STRUCT<review_id INT64, review_text STRING> ...]))`, not INSERT, so no DML needed. (ai-semantic-tutorial.txt, Create sample data)

#### B5 Remote-model AI.GENERATE_TEXT tutorial (ai-generate-tutorial.txt, fetched)
- "Enable the BigQuery, BigQuery Connection, and Agent Platform API APIs" (apiids `bigquery.googleapis.com,bigqueryconnection.googleapis.com,aiplatform.googleapis.com`). (ai-generate-tutorial.txt, Before you begin)
- Billable: "You incur costs for calls to the Agent Platform service that's represented by the remote model." (ai-generate-tutorial.txt, Costs)

### C. Nested and repeated data (stable)

#### C1 STRUCT / RECORD and REPEATED (nested.txt)
- "To create a column with nested data, set the data type of the column to `RECORD` in the schema. A `RECORD` can be accessed as a `STRUCT` type in GoogleSQL." (nested.txt, Define nested and repeated columns)
- "To create a column with repeated data, set the mode of the column to `REPEATED`"; "A repeated field can be accessed as an `ARRAY` type". (nested.txt, Define)
- "A `RECORD` column can have `REPEATED` mode, which is represented as an array of `STRUCT` types." "An array cannot contain another array directly." (nested.txt, Define)
- Why: "store related data, such as a book and its authors, in a single BigQuery table instead of in separate tables that you join." "BigQuery performs best when your data is denormalized." (nested.txt, intro; When to use)
- Performance page: nested data "lets you reduce or eliminate expensive table joins and network shuffling"; "With repeated data, shuffling is not necessary."; caveat "star schemas are typically optimized ... performance might not be significantly different". (bp-nested.txt, intro; Using nested and repeated fields; Data denormalization)
- Limits: "A schema cannot contain more than 15 levels of nested `RECORD` types." "`RECORD` type is incompatible with `UNION`, `INTERSECT`, `EXCEPT DISTINCT`, and `SELECT DISTINCT`." (nested.txt, Limitations)
- DDL: `CREATE TABLE IF NOT EXISTS mydataset.mytable (id STRING, ..., addresses ARRAY<STRUCT<status STRING, address STRING, ...>>)` (nested.txt, SQL)
- Access: STRUCT fields with "the dot operator"; a position with "an array subscript operator", e.g. `addresses[offset(0)].address`. (nested.txt, Query nested and repeated columns)
- All elements: "use the `UNNEST` operator with a `CROSS JOIN`", e.g. `FROM mydataset.mytable CROSS JOIN UNNEST(addresses) AS a WHERE a.state != 'NY'`. (nested.txt, Query nested and repeated columns)
- Writing rows into nested columns uses `INSERT INTO ... values (...)` (DML). (nested.txt, Insert data in nested columns)

#### C2 Arrays, UNNEST, joins, ARRAY_AGG, OFFSET (arrays.txt)
- Definition: "an ordered list consisting of zero or more values of the same data type"; "arrays of arrays aren't supported." (arrays.txt, intro)
- Index: `OFFSET(index)` "for zero-based indexes", `ORDINAL(index)` one-based; "`OFFSET` and `ORDINAL` will raise errors if the index is out of range"; use `SAFE_OFFSET` / `SAFE_ORDINAL` "to return `NULL`". (arrays.txt, Accessing array elements)
- Flatten: "`UNNEST` takes an `ARRAY` and returns a table with a single row for each element". "Because `UNNEST` destroys the order of the `ARRAY` elements", use "`WITH OFFSET`" plus `ORDER BY`. (arrays.txt, Converting elements in an array to rows)
- THE row-drop rule: "Flattening arrays with `INNER JOIN` excludes rows that have empty or `NULL` arrays. If you want to include these rows, use `LEFT JOIN`." Example output keeps `Nathan` (empty array) and `David` (NULL array) with `finish_time` `NULL`. (arrays.txt, Querying ARRAY-type fields in a struct)
- Aggregate: `ARRAY_AGG(fruit)` "is in an arbitrary order"; ordered form `ARRAY_AGG(fruit ORDER BY fruit)`. (arrays.txt, Arrays and aggregation)

#### C3 GA4 / Firebase export schema (ga4-export-schema.txt)
- Dataset: "a single dataset named "analytics_<property_id>" is added to your BigQuery project". (ga4-export-schema.txt, Datasets)
- Tables: "a table named events_YYYYMMDD is created each day if the Daily export option is enabled." Streaming: "events_intraday_YYYYMMDD ... is deleted at the end of each day once events_YYYYMMDD is complete." (ga4-export-schema.txt, Tables)
- Sandbox: "If you are using BigQuery sandbox, there is no intraday import of events, and additional limits apply." (ga4-export-schema.txt, Tables)
- Repeated: "some RECORDS such as items and event_params are repeatable." (ga4-export-schema.txt, Columns)
- event_params: "The event_params RECORD is repeated for each key that is associated with an event." Fields: `event_params.key` (STRING), `event_params.value` (RECORD), `event_params.value.string_value` (STRING), `event_params.value.int_value` (INTEGER), `event_params.value.double_value` (FLOAT), `event_params.value.float_value` (FLOAT, "This field is not currently in use."). (ga4-export-schema.txt, event_params RECORD)
- Params vary: "The set of parameters stored in the event_params RECORD is unique to each implementation." (ga4-export-schema.txt, event_params RECORD)
- user_properties: "It is repeated for each key that is associated with a user." Fields `.key`, `.value.string_value`, `.value.int_value`, `.value.double_value`, `.value.float_value`, `.value.set_timestamp_micros`. (ga4-export-schema.txt, user_properties RECORD)
- items: "It is repeated for each item." Fields include `items.item_id`, `items.item_name`, `items.item_brand`, `items.item_variant`; nested `item_params` with the same `value.*_value` pattern. (ga4-export-schema.txt, items; item_params RECORD)
- Export cap: "Standard properties have a daily BigQuery Export limit of 1 million events." (ga-bq-setup.txt); "There is no limit for Google Analytics 360 users." (firebase-bq.txt, Note)
- Sandbox export: "You can export to a free instance of BigQuery (BigQuery sandbox), but exports that exceed the sandbox limits incur charges." (ga-bq-setup.txt)

#### C4 How nested columns are sized and billed (data-types.txt, pricing.txt, best-practices-costs.txt)
- `STRUCT`: "0 logical bytes + the size of the contained fields". `ARRAY`: "The sum of the size of its elements", e.g. 4 x `INT64` = "32 logical bytes". (data-types.txt, Data type sizes)
- "A `NULL` value for any data type is calculated as 0 logical bytes." "A repeated column is stored as an array". (data-types.txt, Data type sizes)
- Columnar billing: "You're charged according to the total data processed in the columns you select, and the total data per column is calculated based on the types of data in the column." (pricing.txt, On-demand compute pricing)
- LIMIT does not help: "you're charged according to the data processed in the columns you select, even if you set an explicit LIMIT"; "For non-clustered tables, a `LIMIT` clause won't reduce compute costs." (pricing.txt; best-practices-costs.txt, Avoid running queries to explore table data)
- Selecting one STRUCT field (e.g. `device.category`) bills only that leaf field: NOT STATED in best-practices-costs.txt, pricing.txt, data-types.txt or bp-nested.txt. The course may demonstrate it with a dry run (`total_bytes_processed`) but must label it as measured, not documented.

## 3 Sandbox verdicts table

Anchor (sandbox.txt, Limitations): unsupported features are "including but not limited to" streaming, "Data manipulation language (DML) statements", continuous queries, "BigQuery Data Transfer Service", "Edition-only features". Running them "without a linked Cloud Billing account returns a `billingNotEnabled` error". BigQuery ML, Gemini and AI functions are NOT named on that list, and the list is explicitly not exhaustive.

| Capability | Verdict | Evidence (quote, file) |
|---|---|---|
| `CREATE MODEL` LOGISTIC_REG / LINEAR_REG | NOT STATED | sandbox.txt does not list BigQuery ML. bqml-intro.txt: "BigQuery ML isn't available in the Standard edition." (sandbox has no edition; not stated whether this applies). Logistic and linear tutorials: "Verify that billing is enabled for your Google Cloud project." (bqml-tutorial-logreg.txt, bqml-tutorial-linreg.txt). No CREATE MODEL free tier stated (pricing.txt). Verify live in a sandbox project before building a lab on it. |
| `ML.EVALUATE`, `ML.PREDICT` | NOT STATED (sandbox); free-tier eligible when billed | "Charges from evaluation, inspection, and prediction queries are included in the 1 TiB of data per month under the BigQuery analysis free tier." (pricing.txt) |
| Remote / imported models (`CREATE MODEL` with endpoint, ONNX etc.) | NOT STATED; remote models need Agent Platform calls | "queries against remote models also incur charges from Agent Platform." (bqml-intro.txt, Pricing) |
| Matrix factorization | needs billing (editions) | "Matrix factorization is only available to editions customers or customers with reservations (Enterprise or Enterprise+)." (pricing.txt) |
| Gemini in BigQuery (SQL/Python assist, canvas, data prep) | NOT STATED for sandbox | "available to all editions at no additional cost" (gemini-pricing.txt); columns list Standard, Enterprise, Enterprise Plus, On-demand; sandbox not mentioned. |
| Data insights, metadata generation | NOT STATED for sandbox | "available to customers using BigQuery on-demand compute, Enterprise edition, or Enterprise Plus edition." (gemini-setup.txt) |
| `AI.IF`, `AI.SCORE`, `AI.CLASSIFY` (managed) | works in sandbox per tutorial | "If you don't want to enable billing or provide a credit card, the steps in this document still work. BigQuery provides you a sandbox to perform the steps." (ai-semantic-tutorial.txt). Fast-moving: re-check. |
| `AI.AGG` | NOT STATED | not in the tutorial; ai-functions.txt lists it only. |
| `AI.GENERATE` | NOT STATED | ai-generate.txt has no billing or sandbox line; examples "assume that you have granted the Agent Platform User role". |
| `AI.GENERATE_TEXT` / `ML.GENERATE_TEXT` with remote model + connection | NOT STATED; tutorial treats it as billable | "Enable the BigQuery, BigQuery Connection, and Agent Platform API APIs"; "You incur costs for calls to the Agent Platform service" (ai-generate-tutorial.txt). |
| Query nested / repeated columns (dot, `UNNEST`, `ARRAY_AGG`) | works (plain queries; not on the unsupported list) | sandbox.txt: queries get "1 TiB of processed query data each month". |
| `CREATE TABLE ... AS SELECT` with `ARRAY<STRUCT>` | works, but tables expire | DDL not on the list; "tables, views, and partitions automatically expire after 60 days." (sandbox.txt) |
| `INSERT INTO` nested columns (nested.txt examples) | needs billing | DML is listed as unsupported (sandbox.txt). Use CTAS or a load job instead. |
| GA4 / Firebase daily export into sandbox | works with limits | "there is no intraday import of events, and additional limits apply." (ga4-export-schema.txt); "exports that exceed the sandbox limits incur charges." (ga-bq-setup.txt) |
| GA4 streaming (intraday) export | needs billing | "Upgrade from the sandbox if you want intraday imports." (ga4-export-schema.txt) |

## 4 Prices and numbers (read 2026-12-12; re-verify before delivery)

| Item | Value as printed | File, section |
|---|---|---|
| CREATE MODEL, built-in models (logistic, linear, k-means, PCA, time series, contribution analysis), on-demand | "$312.50 / 1 tebibyte" (worked example: "100873011200 / 1099511627776 x $312.5 = $28.669" for "the US multi-regional location") | pricing.txt, BigQuery ML on-demand pricing; pricing example |
| CREATE MODEL, external (AutoML, DNN, Wide-and-Deep, boosted tree, random forest, autoencoder) | "$6.25 / 1 tebibyte" plus "Passthrough Gemini platform cost (for training)" | pricing.txt |
| Evaluation, inspection, prediction (all except remote) | "$6.25 / 1 tebibyte"; included in the 1 TiB free tier | pricing.txt |
| Free tier: storage | "The first 10 GiB per month is free." "BigQuery ML models and training data stored in BigQuery are included in the BigQuery storage free tier." | pricing.txt, Free usage tier |
| Free tier: queries | "The first 1 TiB of query data processed per month is free." | pricing.txt, Free usage tier |
| Free tier for CREATE MODEL | NOT STATED (no 10 GiB CREATE MODEL line exists in pricing.txt today) | pricing.txt |
| Iteration cap | "stops at 50 iterations for iterative models" | pricing.txt footnote 1 |
| Gemini in BigQuery core features | "no additional cost" | gemini-pricing.txt |
| AI.GENERATE default endpoint | `gemini-3.5-flash-lite` | ai-generate.txt |
| Pricing names also billed at Gemini batch rates | `AI.GENERATE_BOOL`, `AI.GENERATE_DOUBLE`, `AI.GENERATE_INT`, `ML.GENERATE_EMBEDDING` | pricing.txt |
| Sandbox storage | "lifetime limit of 10 GiB of storage" | sandbox.txt |
| Sandbox compute | "1 TiB of processed query data each month" | sandbox.txt |
| Sandbox expiry | "automatically expire after 60 days" | sandbox.txt |
| GA4 export cap (standard) | "1 million events" per day | ga-bq-setup.txt |

## 5 Docs disagree

1. Function naming, text generation. pricing.txt lists "ML.GENERATE_TEXT" as the inference function for Gemini, Claude and open models. ai-functions.txt names only "`AI.GENERATE_TEXT` table-valued function". ml-generate-text.txt: "For new queries, we recommend that you use `AI.GENERATE_TEXT` instead." Teach `AI.GENERATE_TEXT`, mention `ML.GENERATE_TEXT` as the older name.
2. Vendor naming. bqml-intro.txt and ai-generate.txt say "Agent Platform" / "Gemini Enterprise Agent Platform"; pricing.txt says "Gemini platform"; ml-evaluate.txt links "Agent Platform pricing" at a vertex-ai URL; ai-functions.txt says "For services, select **Vertex AI**" in billing. Same service, three names.
3. Roles to create a model. create-model.txt lists "BigQuery Studio Admin" and "BigQuery Admin". bqml-tutorial-create.txt says "BigQuery Data Editor (`roles/bigquery.dataEditor`)" and "BigQuery User (`roles/bigquery.user`)".
4. AI functions without billing vs Agent Platform charges. ai-semantic-tutorial.txt: "the steps in this document still work" without billing. ai-functions.txt: "queries against remote models also incur charges from Agent Platform" and pricing.txt bills `AI.IF, AI.SCORE`, `AI.CLASSIFY` at "Generative AI in Gemini platform batch pricing". How sandbox calls are paid is NOT STATED. Test live.
5. ML.PREDICT output types (same page, internally odd). Regression: `predicted_<label_column_name>` "a `STRING` value". Binary `_probs`: "an `ARRAY<STRUCT>` value"; multiclass `_probs`: "a `FLOAT64` value". Syntax block has no comma before `STRUCT(`, while the page's own example has one. Treat the example as authoritative and verify output types in a live run.
6. Data split fractions (create-glm.txt, same page). Default is "`0.2`" (a fraction), but the example says "if you specify `20.00` for `DATA_SPLIT_EVAL_FRACTION` and `8.0` for `DATA_SPLIT_TEST_FRACTION`, your training dataset is 72%". Use fractions (0.2) in course SQL.
7. Option case. Reference pages use `MODEL_TYPE='LOGISTIC_REG'`; tutorial and create-model.txt TRANSFORM example use `OPTIONS(model_type='linear_reg', input_label_cols=['label_col'])`. Both appear in official docs; pick one case and say option names are case-insensitive only if verified (NOT STATED).
8. Gemini scope by edition. gemini-pricing.txt: core features "available to all editions"; gemini-setup.txt: insights and metadata generation only for "on-demand compute, Enterprise edition, or Enterprise Plus edition" (Standard edition absent). Not a contradiction, but the two lists differ by feature.

## 6 NOT STATED list

- Whether `CREATE MODEL` (any type) runs in the BigQuery sandbox: NOT STATED in sandbox.txt, bqml-intro.txt, create-model.txt, create-glm.txt, pricing.txt or the three BQML tutorials.
- Any free tier for CREATE MODEL bytes (e.g. "first 10 GiB per month"): NOT STATED in pricing.txt (2026-12-12).
- Whether "BigQuery ML isn't available in the Standard edition" applies to sandbox or plain on-demand projects: NOT STATED in bqml-intro.txt.
- Which exact APIs Gemini in BigQuery setup enables: NOT STATED in gemini-setup.txt (console "prompts you to enable additional Google Cloud APIs").
- Gemini in BigQuery in sandbox: NOT STATED in gemini-overview.txt, gemini-setup.txt, gemini-pricing.txt.
- `AI.GENERATE` / `AI.AGG` / `AI.GENERATE_TABLE` in sandbox, and whether they need a billing account: NOT STATED in ai-generate.txt or ai-functions.txt.
- How managed AI function calls are paid when run from a sandbox: NOT STATED.
- Whether selecting one STRUCT subfield bills only that subfield: NOT STATED in best-practices-costs.txt, pricing.txt, data-types.txt, bp-nested.txt.
- Whether `UNNEST` of a REPEATED column bills the whole array column: NOT STATED (only "columns you select", pricing.txt).
- Whether `CREATE MODEL` option names are case-insensitive: NOT STATED in create-glm.txt or create-model.txt.
- ai-functions-list.txt (ai-functions-overview URL) returned 404: no content.
- The per-region CREATE MODEL price: the pricing.txt table is flattened (region list, then prices); only the US multi-region value $312.5 is confirmed by the worked example.
