# Agent brief - shared by every fan-out page of learn-bigquery-with-phoebe

Internal build document; never linked from an audience page. Filled from
~/.claude/skills/course-builder/references/agent-brief.template.md on 2026-12-12.

You are writing ONE static HTML session page. No servers, no npm. **If your target file already
exists on disk, do not write it; report that and stop.** Write the file, return its path and one
line of coverage. No HTML in your reply. Never launch sub-agents.

## Read first, in this order

1. The template page for YOUR track. Copy its structure, classes, SVG grammar and quiz markup
   EXACTLY, including 4 options per question:
   - Leader: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-bigquery-with-phoebe/courses/a1-what-you-are-paying-for.html`
   - Builder: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-bigquery-with-phoebe/courses/b1-sandbox-datasets-and-loading.html`
   (`b8-the-cost-and-pruning-bench.html` is the capstone; read it for the canon wording if your page cites bench numbers.)
2. The course map (source map): `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-bigquery-with-phoebe/materials/official-course-map.md`
   Sections 1 (running case, datasets, owners, constructed counts), 2 (sandbox verdicts), 3 (prices, docs
   disagree), 5 (bench canon), 6 (build-along outputs really run), 8 (seams), 9 (per-session), 11 (citations).
   Use ONLY its numbers; never invent a statistic.
3. Your outline: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-bigquery-with-phoebe/materials/outlines/<id>.md`
4. The digest(s) your outline names, in `materials/sources/digest-*.md` (`digest-cost.md`, `digest-govern.md`,
   `digest-ml-nested.md`). **A digest is a pointer, not the source: before you put any sentence in quotation marks,
   grep the raw `.txt` file the digest names (same folder) and copy the words exactly as they appear there.** The
   `.md.txt` exports wrap lines and put links inside brackets, so search with `tr '\n' ' ' < file.txt | grep -o
   '...'` and quote the rendered words (drop the `[`, `](url)`). One digest quote already proved not verbatim
   ("You are charged for the number of scaled slots" is really "billing is calculated according to the number of
   scaled slots, not the number of slots used"). If the raw file does not contain the words, do not quote them.
5. The stylesheet `:root` block: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-bigquery-with-phoebe/assets/style.css`

## Page skeleton (keep every component)

toolbar (crumb EXACTLY "Leader session N of 6" or "Builder session N of 8", #toggle-all, #zoom-toggle) ·
masthead (eyebrow "Learn BigQuery with Phoebe · Leader track · Session N of 6" or "... · Builder track · Session N of 8",
h1 with one `<span class="accent">` around the bracketed word from the map's section 9 title, .sub, .chip-row with the
level chip "🟢 Foundations" (sessions 1-2), "🟡 Intermediate" (3-4), "🟠 Hands-on" (Leader 5, Builder 5-7),
"🔴 Capstone" (Leader 6) plus audience chips and "45 min", .agenda a1-a4) · main.wrap · section#intro (Part 0:
kicker, .lede, .legend pills, .callout.win "★ What you walk out with tonight") · 3 Parts, each
`section.section#part-N` with section-kicker (klabel "Part N · covers ...", h2, `.tag.concept "N min live"`), a
`.lede`, ONE figure, `details.card` accordions (summary: `.mode.live` or `.mode.self`, title, `.mini`, `.caret ▶`),
at least one `.callout.example` with `span.ex-pill` "Real world" on the page · section#demo-1 Build-along (kicker
`.tag.demo "★ 22 min · everyone builds"` or similar, .lede, ONE figure, `.steps > .step`, each with a
`.prompt-box.good` carrying a `span.label`; one `.prompt-box.bad` after the steps; one `.callout.tip`) ·
section#exercise Homework (ol, 4 items) · section#quiz (3 x `.quiz-q data-answer="0-based"`, `p.qtext`, 4 x
`button.qopt` "A · ...", `p.qwhy`; one `p.quiz-score` after the last; vary the correct letter) · section#official,
h2 EXACTLY "What this session teaches, and where it came from", `.covered > .covered-row` (pill solid ✓ / light ◐ +
name + note), then the `.mono` line EXACTLY "Every fact on this page, and its verification tier, is recorded in the
course's source map." · section.cheat#cheatsheet (h3 "Leader session N cheat sheet <span>· pin this</span>" or
"Builder session N ...", .grid-2 of six .cheat-item) · `.callout.next` with `.nx-pill` "Next session" ·
footer.pagefoot · `<script src="../assets/app.js?v=1">`.

Head: the template's social meta block with this page's own title/description/url (og:url
https://phoebefu6.github.io/learn-bigquery-with-phoebe/courses/<file>); `<title>Leader session N · <Title> - learn
bigquery with phoebe</title>` (Builder likewise); `<link rel="stylesheet" href="../assets/style.css?v=1">`.
Nothing else external (a2 adds the two bench scripts, see its outline; b8 owns the full bench).

First `details.card` in the FIRST Part is `open`; no other. Sentence case headings. Warm practitioner voice,
concrete, never dry. Inside prompt-boxes escape `&` `<` `>`. 450 to 650 lines is guidance about depth, never a
target: never collapse whitespace, dissolve a list into a paragraph, or drop a component to fit.

## Hard rules (a violation is rework)

- NEVER an em dash or en dash, anywhere (prose, code, aria-labels, comments). Hyphen only.
- No meta text: never "this course", "in this course", "the course teaches", "banned here". The two exact estate
  phrases above are the only self-references; "session 5" cross-references are fine.
- Attribution "by Phoebe Fu". Never "built with" a tool.
- Every number comes from the map or is labelled constructed. Bench numbers are ONLY the map section 5 canon.
  For anything not really run, print "your numbers will differ" and never invent output as if run.
- **SQL syntax, function names, options, role names, column names and console labels are copied from the raw
  BigQuery docs exactly. Never invent a function, option, flag, role, menu item or field.** If the docs you have do
  not show it, do not write it. Use BigQuery's GoogleSQL in SQL boxes (backtick-quoted
  `kettle-teaclub-prod.dataset.table` names).
- **Output that was really run** is ONLY what is in `materials/buildalong/outputs/` (b1_load, b2_costs, b3_partitions,
  b4_unnest, b5_views, b6_join, b7_model). Paste it as printed (you may trim lines; say "trimmed") and label the box
  as the map's section 6 says: "run locally in DuckDB on the same files" (b1, b4, b5, b6), "computed from documented
  sizes" (b2, b3), "a laptop stand-in, scikit-learn" (b7). Name the DuckDB dialect differences when you show both.
  Every BigQuery-only block (dry run panel, execution details, INFORMATION_SCHEMA.JOBS, CREATE MODEL, ML.EVALUATE,
  AI functions, row access policies, policy tags, scheduled queries, authorized views, materialized views) is
  labelled "shown, from the BigQuery docs" in its `span.label`, and NEVER shows invented output (no invented bytes,
  slot-ms, metrics or rows). A bytes figure on any page is either bench canon (map section 5, labelled computed) or
  absent.
- **Sandbox honesty**: every Builder step that depends on a feature the map's section 2 marks "needs billing" or
  "NOT STATED" says so in the step, with what the learner does instead (DuckDB route, or read the docs' example).
- Contested or missing evidence: teach the disagreement (map section 3.2), naming both pages; never resolve it.
- Citations in the covered rows: page title, URL without https:// and without .md.txt, "read 12 December 2026",
  as in the template pages. The URL is the `SOURCE:` line at the top of the raw `.txt`.
- NEVER "lottery" or "lotteries".
- Default to the English word. Any Chinese term carries its English in brackets right after it, every time.
- Never use Phoebe's own projects or employers; Kettle & Co is constructed and the page says "constructed".
  People are roles (the marketing lead, the mobile developer, the backend developer, the data team of three analysts,
  the finance partner), never names.
- Light surfaces only. No dark panels.
- Titles, widget ids and class names must not collide: do not reuse `af-*`, `az-*` or `fb-*` ids/classes; the
  bench owns `bq-*`; your figure prefix is your page id (see below).
- Leader pages: no code blocks except one short read-only illustration if the outline asks; Leader build-alongs
  produce a written artifact (sheet, checklist, scorecard, question list), not code.
- Seams (map section 8): one sentence and one absolute link for a sibling's topic, never teach it.

## Figure grammar (hand-drawn, every figure)

Palette, ONLY these hexes: ink `#121317`, muted `#45474D`, deep `#004A77`, accent `#00639B`, mid `#3998D3`,
soft `#C2E7FF`, wash `#F1F9FF`, sky band `#7FCFFF`, sky wash `#DFF3FF`, Google yellow `#FBBC04`, warm ink `#8A5A00`,
warm wash `#FEF7E0`, Google green `#00AF57`, faint `#C4C7C5`, hairline `#E6EAF0`, `#FFFFFF` · universal reds
`#991B1B` `#FEF2F2` `#FCA5A5` only for a wrong-way panel.

- `<figure class="zoomable">` > `<svg viewBox="0 0 880 H" xmlns="http://www.w3.org/2000/svg" role="img"
  aria-label="the data, not the shape">` > `<defs>` + `<style>` + content, then
  `<figcaption>🔍 Click to zoom - takeaway</figcaption>`. Grow H, never W.
- Prefix unique per figure, used for every class and id: page id + letter, e.g. `a3`, `a3b`, `a3c`, `a3d` (first
  figure plain page id). Classes `.a3H .a3L .a3S .a3A .a3N .a3W .a3C` as in the templates.
- Copy the template's defs exactly (wobble filter `PSk` with feTurbulence + feDisplacementMap scale 2.2, arrowhead
  `PAr`). ALL shapes in ONE `<g filter="url(#PSk)" fill="none" stroke="#121317" stroke-width="2"
  stroke-linecap="round" stroke-linejoin="round">`; extra plain strokes may sit in an unfiltered `<g>`.
- ALL `<text>` outside any filtered group, sans stack, never below 11px. White text (`#FFFFFF`) only on `#004A77`
  or `#00639B`. On `#7FCFFF`, `#FBBC04`, `#00AF57`, `#C2E7FF` and `#3998D3` every text is INK `#121317` (set
  `style="fill:#121317"` on muted-class text placed on a fill, as the template does): muted on a coloured fill fails
  the text-on-fill check that runs on every page.
- Fit: max chars ≈ (box width - 20) / 7 at 12px, 6.4px/char at 11px; full-width note under 110 chars; at least
  14px baseline gap between 11px lines and 16px between 12px lines; bottom note 22px below the last row, H clears it
  by 8px. When in doubt, shorten. The gate flags text-collision when two lines' boxes overlap.
- Floor: one figure per Part plus one in the build-along (4 figures). Draw the MECHANISM (what flows where, which
  field holds what, which path is cut), never a metaphor literally, never decoration.

## Voice and honesty

Every Part gets a real-world story: either the constructed Kettle & Co case or a clearly marked "constructed but
familiar scene". Never invent a real company's incident. Prices, sandbox limits and the AI function list change fast: they
carry "as read on 12 December 2026, re-verify" (map section 7).

## Cross-links (absolute URLs)

- Google Cloud (IAM basics, resource hierarchy): https://phoebefu6.github.io/learn-gcp-with-phoebe/
- Firebase (export schema meaning): https://phoebefu6.github.io/learn-firebase-with-phoebe/
- AppsFlyer (attribution, raw data): https://phoebefu6.github.io/learn-appsflyer-with-phoebe/
- SQL: https://phoebefu6.github.io/learn-sql-with-phoebe/
- Data warehouse modelling: https://phoebefu6.github.io/learn-data-warehouse-with-phoebe/
- Intro to ML: https://phoebefu6.github.io/learn-intro-ml-with-phoebe/
- Prompt engineering: https://phoebefu6.github.io/learn-prompt-engineering-with-phoebe/
- Hub: https://phoebefu6.github.io/learn-with-phoebe/

## Footer chains and session titles

Leader: a1 What you are paying for → a2 Where the bill comes from → a3 One warehouse, three sources → a4 Who can see
what → a5 AI in the warehouse → a6 Running it well.
Builder: b1 Sandbox, datasets and loading → b2 Reading what a query costs → b3 Partitioning and clustering, measured
→ b4 Nested and repeated data → b5 Views, materialized views and scheduled queries → b6 Joining AppsFlyer and
Firebase → b7 BigQuery ML → b8 The cost and pruning bench.
Footer left: "Leader session N of 6 · learn-bigquery-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a
href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a>" (Builder likewise).
Footer right: `<a href="<prev file>">← Previous: <title></a> &nbsp;·&nbsp; <a href="<next file>">Next: <title> →</a>`
(a6: Previous + "Course home →" to ../index.html).
File names: exactly as in map section 9.
