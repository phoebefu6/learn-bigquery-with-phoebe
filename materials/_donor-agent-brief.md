# Agent brief - shared by every fan-out page of learn-firebase-with-phoebe

Internal build document; never linked from an audience page. Filled from
~/.claude/skills/course-builder/references/agent-brief.template.md on 2026-12-12.

You are writing ONE static HTML session page. No servers, no npm. **If your target file already
exists on disk, do not write it; report that and stop.** Write the file, return its path and one
line of coverage. No HTML in your reply. Never launch sub-agents.

## Read first, in this order

1. The template page for YOUR track. Copy its structure, classes, SVG grammar and quiz markup
   EXACTLY, including 4 options per question:
   - Leader: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-firebase-with-phoebe/courses/a1-what-firebase-is-to-a-data-team.html`
   - Builder: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-firebase-with-phoebe/courses/b1-project-apps-and-the-emulator-suite.html`
   (`b8-the-export-validation-bench.html` is the capstone; read it for the canon wording if your page cites bench numbers.)
2. The course map (source map): `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-firebase-with-phoebe/materials/official-course-map.md`
   Sections 1 (running case, event mapping), 2 (Spark verdicts), 3 (verified facts), 5 (bench canon), 6 (docs
   disagree), 8 (seams), 9 (per-session), 11 (citations). Use ONLY its numbers; never invent a statistic.
3. Your outline: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-firebase-with-phoebe/materials/outlines/<id>.md`
4. The digest(s) your outline names, in `materials/sources/digest-*.md`. **A digest is a pointer, not the
   source: before you put any sentence in quotation marks, grep the raw `.txt` file the digest names
   (same folder) and copy the words exactly as they appear there.** One digest quote already proved
   wrong ("There's" vs "There is"). If the raw file does not contain the words, do not quote them.
5. The stylesheet `:root` block: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-firebase-with-phoebe/assets/style.css`

## Page skeleton (keep every component)

toolbar (crumb EXACTLY "Leader session N of 6" or "Builder session N of 8", #toggle-all, #zoom-toggle) ·
masthead (eyebrow "Learn Firebase with Phoebe · Leader track · Session N of 6" or "... · Builder track · Session N of 8",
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
https://phoebefu6.github.io/learn-firebase-with-phoebe/courses/<file>); `<title>Leader session N · <Title> - learn
firebase with phoebe</title>` (Builder likewise); `<link rel="stylesheet" href="../assets/style.css?v=1">`.
Nothing else external (a4 adds the two bench scripts, see its outline).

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
- **SDK, CLI and console names are copied from the docs exactly. Never invent a method, flag, parameter, menu
  item or field.** If the docs you have do not show it, do not write it.
- **Code that was really run** is ONLY what is in `materials/buildalong/outputs/` (b1, b2, b3, b6, b7). Paste those
  outputs as printed (you may trim lines; say "trimmed"). Every other code block is labelled
  "shown, from the Firebase docs" in its `span.label`, and its output is never invented.
- Contested or missing evidence: teach the disagreement (map section 6), naming both pages; never resolve it.
  Genkit's plan position is NOT STATED; the Crashlytics sandbox export is disputed.
- Citations in the covered rows: page title, URL without https:// and without .md.txt, "read 12 December 2026",
  as in the template pages. The URL is the `SOURCE:` line at the top of the raw `.txt`.
- NEVER "lottery" or "lotteries".
- Default to the English word. Any Chinese term carries its English in brackets right after it, every time.
- Never use Phoebe's own projects or employers; Kettle & Co is constructed and the page says "constructed".
  People are roles (the marketing lead, the mobile developer, the data team of three analysts, the finance partner),
  never names.
- Light surfaces only. No dark panels.
- Titles, widget ids and class names must not collide with siblings: do not reuse `af-*` or `az-*` ids/classes; the
  bench owns `fb-*`; your figure prefix is your page id (see below).
- Leader pages: no code blocks except one short read-only illustration if the outline asks; Leader build-alongs
  produce a written artifact (sheet, checklist, scorecard, question list), not code.
- Seams (map section 8): one sentence and one absolute link for a sibling's topic, never teach it.

## Figure grammar (hand-drawn, every figure)

Palette, ONLY these hexes: ink `#22180E`, muted `#5C5045`, deep `#5C3000`, accent `#994F00`, mid `#E07800`,
soft `#FFC98A`, wash `#FFF7EC`, Firebase orange `#FF9100`, orange wash `#FFEBD1`, sun `#FFC400`, contrast blue
`#8AB4F8`, contrast ink `#1A4FA8`, blue wash `#EAF1FE`, faint `#CDBFAE`, hairline `#F0E6D8`, `#FFFFFF` · universal
reds `#991B1B` `#FEF2F2` `#FCA5A5` only for a wrong-way panel.

- `<figure class="zoomable">` > `<svg viewBox="0 0 880 H" xmlns="http://www.w3.org/2000/svg" role="img"
  aria-label="the data, not the shape">` > `<defs>` + `<style>` + content, then
  `<figcaption>🔍 Click to zoom - takeaway</figcaption>`. Grow H, never W.
- Prefix unique per figure, used for every class and id: page id + letter, e.g. `a3`, `a3b`, `a3c`, `a3d` (first
  figure plain page id). Classes `.a3H .a3L .a3S .a3A .a3N .a3W .a3C` as in the templates.
- Copy the template's defs exactly (wobble filter `PSk` with feTurbulence + feDisplacementMap scale 2.2, arrowhead
  `PAr`). ALL shapes in ONE `<g filter="url(#PSk)" fill="none" stroke="#22180E" stroke-width="2"
  stroke-linecap="round" stroke-linejoin="round">`; extra plain strokes may sit in an unfiltered `<g>`.
- ALL `<text>` outside any filtered group, sans stack, never below 11px. White text (`#FFFFFF`) only on `#5C3000`
  or `#994F00`. On `#FF9100` and `#FFC400` text is ink `#22180E`.
- Fit: max chars ≈ (box width - 20) / 7 at 12px, 6.4px/char at 11px; full-width note under 110 chars; at least
  14px baseline gap between 11px lines and 16px between 12px lines; bottom note 22px below the last row, H clears it
  by 8px. When in doubt, shorten. The gate flags text-collision when two lines' boxes overlap.
- Floor: one figure per Part plus one in the build-along (4 figures). Draw the MECHANISM (what flows where, which
  field holds what, which path is cut), never a metaphor literally, never decoration.

## Voice and honesty

Every Part gets a real-world story: either the constructed Kettle & Co case or a clearly marked "constructed but
familiar scene". Never invent a real company's incident. Firebase AI Logic changes fast: model names and dates
carry "as read on 12 December 2026, re-verify" (map section 7).

## Cross-links (absolute URLs)

- AppsFlyer: https://phoebefu6.github.io/learn-appsflyer-with-phoebe/
- Google Cloud: https://phoebefu6.github.io/learn-gcp-with-phoebe/
- Product analytics: https://phoebefu6.github.io/learn-product-analytics-with-phoebe/
- Experimentation: https://phoebefu6.github.io/learn-experimentation-with-phoebe/
- Prompt engineering: https://phoebefu6.github.io/learn-prompt-engineering-with-phoebe/
- Hub: https://phoebefu6.github.io/learn-with-phoebe/

## Footer chains and session titles

Leader: a1 What Firebase is to a data team → a2 What Analytics counts → a3 Stability as a metric → a4 Deciding with
experiments → a5 Putting AI in the app → a6 The BigQuery hand-off.
Builder: b1 Project, apps and the Emulator Suite → b2 Logging events the way the docs say → b3 Firestore as app
data → b4 Remote Config and A/B Testing → b5 Calling Gemini from the app → b6 The export schema → b7 Validating
Firebase against AppsFlyer → b8 The export validation bench.
Footer left: "Leader session N of 6 · learn-firebase-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a
href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a>" (Builder likewise).
Footer right: `<a href="<prev file>">← Previous: <title></a> &nbsp;·&nbsp; <a href="<next file>">Next: <title> →</a>`
(a6: Previous + "Course home →" to ../index.html).
File names: exactly as in map section 9.
