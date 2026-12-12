# Digest brief (for the three source-digest agents, learn-bigquery-with-phoebe, 2026-12-12)

You turn official source pages already saved on disk into ONE digest file of verified facts that page authors will
quote. Sources live in `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-bigquery-with-phoebe/materials/sources/*.txt`
(each starts with SOURCE url and READ date 2026-12-12; most are the docs' own markdown export).

Rules
- Read every file assigned to you (large reference files: read the sections your scope needs, say which). If a fact
  you need sits on a linked page that is not on disk, fetch it with
  `python3 /Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-bigquery-with-phoebe/materials/sources/fetch_docs.py <name>=<url>`
  (it saves `<name>.txt` with the header) and list it in your digest. Never fill a gap from memory.
- Every fact: one line, a SHORT verbatim quote in quotation marks (under 25 words), then the file name and the
  section. Paraphrase only around quotes. If a page does not state something, write "NOT STATED in <file>".
- Copy SQL syntax, function names, option names, role names, column names and limits EXACTLY as the page prints
  them (e.g. `CREATE MODEL`, `OPTIONS(model_type='logistic_reg', input_label_cols=[...])`, `ML.EVALUATE`,
  `PARTITION BY`, `CLUSTER BY`, `require_partition_filter`, `maximum_bytes_billed`, `total_bytes_billed`,
  `roles/bigquery.dataViewer`).
- No em dashes or en dashes anywhere in your file: hyphens only.
- Context: a course for data and AI teams, "BigQuery for Data & AI Teams". Running case (constructed): Kettle & Co
  "Tea Club" app whose AppsFlyer and Firebase Analytics exports land in BigQuery. Builders use the free BigQuery
  SANDBOX (no card). For each capability in your scope give a **sandbox verdict**: works in sandbox / needs billing /
  NOT STATED, each with its quote (sandbox.txt "Limitations" is the anchor; DML, streaming, Data Transfer Service and
  edition-only features are listed there as unsupported).
- Write `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-bigquery-with-phoebe/materials/sources/digest-<name>.md`
  EARLY (headings first, then fill section by section, saving as you go). Sections: 1 Files read (name, url);
  2 Facts by topic; 3 Sandbox verdicts table; 4 Prices and numbers with the date read (re-verify before delivery);
  5 Docs disagree (two official pages saying different things: quote both); 6 NOT STATED list. Under ~35 KB.
- Return only: the digest path, its size, and the 5 most important facts for a course lead (one line each).
