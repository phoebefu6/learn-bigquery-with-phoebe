/* learn-bigquery-with-phoebe - the Tea Club cost and pruning bench (b8) and the mini bill (a2).
   One engine. Twin: materials/bench_ref.py (compare-canon.py checks every value).
   Data: assets/bigquery-bench-data.js (window.BIGQUERY_BENCH_DATA), built by materials/build_warehouse.py.
   Page API: window.BIGQUERY_BENCH.setRung(id) / .setLever(name, value) / .setBreak(name, on) / .setAnti(on)
   / .reset() / .canon(); window.BIGQUERY_BILL.set(rungId) on a2. */
(function (root) {
  "use strict";
  var MB = 1048576, GIB = 1073741824, TIB = 1099511627776;
  var P = { tib: 6.25, ml_tib: 312.50, free_tib: 1.0, min_mb: 10, active: 0.000031507, longterm: 0.000021918,
    free_gib: 10.0, hours: 730, slot: { standard: 0.04, enterprise: 0.06 }, slots: 50, block_rows: 50000,
    mv_refresh_min: 60, days: 30, growth_x: 2000, growth_months: 18, usd_gbp: 0.80 };
  var G = Math.pow(P.growth_x, 1.0 / (P.growth_months - 1));
  var RUNS = { "5min": 8640, "15min": 2880, "hourly": 720, "daily": 30 };
  var RUNGS = ["star", "cols", "part", "clus", "mv"];
  var RUNG_LABEL = { star: "SELECT *", cols: "Selected columns", part: "+ partition filter",
    clus: "+ clustered filter", mv: "+ materialized view" };
  var Q = [
    { id: "tile", label: "Revenue tile (dashboard)", sched: "dash", mv: "mv_daily_revenue",
      reads: [{ t: "flat", cols: ["event_date", "event_name", "platform", "value_gbp"], days: 1, keys: ["purchase"], bi: true }] },
    { id: "cohort", label: "Weekly cohort (dashboard)", sched: "dash", mv: "mv_user_day",
      reads: [{ t: "flat", cols: ["event_date", "event_name", "user_pseudo_id"], days: 14, keys: ["first_open", "session_start"], bi: true }] },
    { id: "roas", label: "Campaign ROAS (daily)", sched: "daily", mv: "mv_campaign_daily",
      reads: [{ t: "installs", cols: ["appsflyer_id", "install_time", "media_source", "campaign"], days: 30 },
        { t: "cost", cols: ["date", "media_source", "campaign", "cost"], days: 30 },
        { t: "orders", cols: ["customer_id", "created_at", "value_gbp", "is_test"], days: 30 },
        { t: "customers", cols: ["customer_id", "appsflyer_id"] }] },
    { id: "flatten", label: "Nested event flatten (daily)", sched: "daily", mv: null,
      reads: [{ t: "raw", cols: ["event_date", "event_name", "user_pseudo_id", "event_params.key",
        "event_params.value.string_value", "event_params.value.int_value", "event_params.value.double_value"], days: 1, nested: true }] },
    { id: "join", label: "Customer join (daily)", sched: "daily", mv: null,
      reads: [{ t: "customer", cols: ["customer_id", "platform", "country", "media_source"] },
        { t: "flat", cols: ["event_date", "event_name", "user_id", "value_gbp"], days: 30, keys: ["purchase", "reorder_tapped"] }] },
    { id: "train", label: "Reorder model training (weekly)", sched: "weekly", mv: null, ml: true,
      reads: [{ t: "customer", cols: ["platform", "country", "media_source", "days_since_signup", "sessions",
        "brew_timer_starts", "reorder_taps", "orders_sept", "revenue_gbp_sept", "is_subscriber", "reordered_in_october"] }] }
  ];
  var DEFAULT = { months: 18, dash: "15min", pricing: "ondemand", longterm: "append", anti: false };
  var BREAKS = ["drop_part", "wrap_part", "nested_star"];

  function monthRows(S, t, m) { return S.tables[t].base_rows * Math.pow(G, m - 1); }
  function tableRows(S, t, months) { var s = 0; for (var m = 1; m <= months; m++) s += monthRows(S, t, m); return s; }
  function colBytes(S, t, cols) {
    var d = {}; S.tables[t].cols.forEach(function (c) { d[c[0]] = c[2]; });
    var s = 0; cols.forEach(function (c) { s += d[c]; }); return s;
  }
  function allCols(S, t) { return S.tables[t].cols.map(function (c) { return c[0]; }); }
  function clusterRowsPerDay(S, t, n, keys) {
    var shares = S.tables[t].cluster_shares, B = P.block_rows, start = 0.0, ranges = [];
    shares.forEach(function (ks) {
      if (keys.indexOf(ks[0]) >= 0) ranges.push([start * n, (start + ks[1]) * n]);
      start += ks[1];
    });
    var blocks = {};
    ranges.forEach(function (r) {
      var lo = Math.floor(r[0] / B), hi = Math.floor((r[1] - 1e-9) / B);
      for (var i = lo; i <= hi; i++) blocks[i] = 1;
    });
    var nb = Math.ceil(n / B), rows = 0.0;
    Object.keys(blocks).map(Number).sort(function (a, b) { return a - b; }).forEach(function (i) {
      rows += i < nb - 1 ? B : n - B * (nb - 1);
    });
    return rows;
  }
  function readBytes(S, rd, rung, st, brk) {
    var t = rd.t, months = st.months, tb = S.tables[t];
    var star = rung === "star" || (brk === "nested_star" && rd.nested);
    var cb = colBytes(S, t, star ? allCols(S, t) : rd.cols);
    var ri = RUNGS.indexOf(rung);
    var usePart = ri >= 2 && !!rd.days && brk !== "drop_part" && !(brk === "wrap_part" && rd.bi);
    var useClus = ri >= 3 && !!rd.keys && tb.cluster.length > 0;
    var rows;
    if (tb.cumulative) { rows = tableRows(S, t, months); return [rows * cb, rows]; }
    if (usePart) {
      var nDay = monthRows(S, t, months) / P.days;
      rows = useClus ? rd.days * clusterRowsPerDay(S, t, nDay, rd.keys) : rd.days * nDay;
      return [rows * cb, rows];
    }
    if (useClus) {
      rows = 0; for (var m = 1; m <= months; m++) rows += P.days * clusterRowsPerDay(S, t, monthRows(S, t, m) / P.days, rd.keys);
    } else rows = tableRows(S, t, months);
    return [rows * cb, rows];
  }
  function billed(list) {
    var s = 0; list.forEach(function (b) { s += Math.max(Math.ceil(b / MB), P.min_mb) * MB; });
    return Math.max(s, P.min_mb * MB);
  }
  function mvBytes(S, q, st) {
    var mv = S.mv[q.mv];
    var rows = mv.rows_per_day * (q.reads[0].days || 1) * (monthRows(S, mv.base, st.months) / monthRows(S, mv.base, 1));
    return rows * mv.row_bytes;
  }
  function mvRefreshMonth(S, q, st) {
    var mv = S.mv[q.mv];
    var perDay = monthRows(S, mv.base, st.months) / P.days * colBytes(S, mv.base, mv.base_cols);
    var n = Math.floor(24 * 60 / P.mv_refresh_min);
    var one = Math.max(Math.ceil(perDay / n / MB), P.min_mb) * MB;
    return one * n * P.days;
  }
  function affects(q, brk) {
    if (!brk) return false;
    var key = brk === "drop_part" ? "days" : (brk === "wrap_part" ? "bi" : "nested");
    return q.reads.some(function (rd) { return !!rd[key]; });
  }
  function query(S, q, rung, st, brk) {
    var eff = rung;
    if (rung === "mv" && !q.mv) eff = "clus";
    if (eff === "mv" && !affects(q, brk)) { var b = mvBytes(S, q, st); return { processed: b, billed: billed([b]), rows_read: null, mv: true }; }
    if (eff === "mv") eff = "clus";
    var parts = q.reads.map(function (rd) { return readBytes(S, rd, eff, st, brk || null); });
    var proc = 0, rr = 0; parts.forEach(function (p) { proc += p[0]; rr += p[1]; });
    return { processed: proc, billed: billed(parts.map(function (p) { return p[0]; })), rows_read: rr, mv: false };
  }
  function runs(q, st) { return { dash: RUNS[st.dash], daily: 30, weekly: 4 }[q.sched]; }
  function storageMonth(S, st) {
    var act = 0.0, lt = 0.0;
    Object.keys(S.tables).forEach(function (t) {
      var tb = S.tables[t], cb = colBytes(S, t, allCols(S, t));
      if (tb.cumulative) { act += tableRows(S, t, st.months) * cb; return; }
      for (var m = 1; m <= st.months; m++) {
        var b = monthRows(S, t, m) * cb;
        if (st.longterm === "append" && st.months - m >= 3) lt += b; else act += b;
      }
    });
    var ag = act / GIB, lg = lt / GIB;
    return [Math.max(ag - P.free_gib, 0) * P.active * P.hours + lg * P.longterm * P.hours, ag, lg];
  }
  function bill(S, rung, st, brk) {
    var rows = [], qT = 0.0, mlT = 0.0, mvT = 0.0;
    Q.forEach(function (q) {
      var r = query(S, q, rung, st, brk), n = runs(q, st);
      r.id = q.id; r.runs = n; r.usd_run = r.billed / TIB * (q.ml ? P.ml_tib : P.tib);
      r.month_tib = r.billed * n / TIB;
      if (q.ml) mlT += r.month_tib; else qT += r.month_tib;
      if (r.mv) mvT += mvRefreshMonth(S, q, st) / TIB;
      rows.push(r);
    });
    var sm = storageMonth(S, st);
    var odq = Math.max(qT + mvT - P.free_tib, 0) * P.tib, odm = mlT * P.ml_tib;
    var windows = RUNS[st.dash] + 30 + 4, sh = windows * P.slots / 60.0;
    var out = { queries: rows, query_tib: qT, mv_refresh_tib: mvT, ml_tib: mlT, ondemand_query_usd: odq,
      ondemand_ml_usd: odm, storage_usd: sm[0], storage_active_gib: sm[1], storage_longterm_gib: sm[2], slot_hours: sh,
      standard_usd: sh * P.slot.standard, enterprise_usd: sh * P.slot.enterprise };
    out.total_ondemand = odq + odm + sm[0];
    out.total_standard = out.standard_usd + sm[0];
    out.total_enterprise = out.enterprise_usd + sm[0];
    out.total = { ondemand: out.total_ondemand, standard: out.total_standard, enterprise: out.total_enterprise }[st.pricing];
    out.standard_blocked = Q.filter(function (q) { return q.ml; }).map(function (q) { return q.id; })
      .concat(rung === "mv" ? Q.filter(function (q) { return q.mv; }).map(function (q) { return q.id; }) : []);
    return out;
  }
  function clone(o) { return JSON.parse(JSON.stringify(o)); }
  function ext(a, b) { var o = clone(a); Object.keys(b).forEach(function (k) { o[k] = b[k]; }); return o; }
  function canon(S) {
    var st = clone(DEFAULT), c = { G: G, ladder: {}, breaks: {}, levers: {}, anti: {} };
    RUNGS.forEach(function (r) { c.ladder[r] = bill(S, r, st); });
    BREAKS.forEach(function (b) { c.breaks[b] = bill(S, "mv", st, b); });
    [1, 6, 12, 18].forEach(function (m) {
      var s2 = ext(st, { months: m }), o = {};
      ["star", "mv"].forEach(function (r) { o[r] = bill(S, r, s2); });
      c.levers["months_" + m] = o;
    });
    Object.keys(RUNS).forEach(function (d) {
      var s2 = ext(st, { dash: d }), o = {};
      ["star", "cols", "part", "mv"].forEach(function (r) { o[r] = bill(S, r, s2); });
      c.levers["dash_" + d] = o;
    });
    c.levers.rebuild = { mv: bill(S, "mv", ext(st, { longterm: "rebuild" })) };
    var a = query(S, Q[0], "cols", st);
    c.anti = { rows_returned: 10, billed: a.billed, processed: a.processed, usd_run: a.billed / TIB * P.tib };
    return c;
  }

  var ENGINE = { canon: canon, bill: bill, query: query, P: P, G: G, Q: Q, RUNGS: RUNGS, DEFAULT: DEFAULT };
  if (typeof module !== "undefined" && module.exports) { module.exports = ENGINE; return; }

  /* ------------------------------ browser UI ------------------------------ */
  var S = root.BIGQUERY_BENCH_DATA;
  if (!S) return;
  var READ = "Prices and limits read 2026-12-12 at cloud.google.com/bigquery/pricing (Iowa us-central1, the page's default region); re-verify before delivery.";
  var RAIL = "Tables are constructed for Kettle & Co and scaled up as shown. Byte sizes and prices follow BigQuery's published documentation as read on the date shown; real bytes billed depend on storage layout and block-level pruning that the console's dry run reports exactly.";
  var BREAK_LABEL = { drop_part: "Drop the partition filter", wrap_part: "Wrap the partition column in a function",
    nested_star: "SELECT * on the nested events table" };
  var BREAK_NOTE = {
    drop_part: "Every query loses its date filter: each day partition is read again, for all of history.",
    wrap_part: "The dashboard tool writes FORMAT_DATE('%Y-%m-%d', event_date) = '2028-02-14'. The docs show a FORMAT_DATE filter among predicates that do not prune partitions; the cluster filter still prunes blocks inside each day.",
    nested_star: "The daily flatten reads every leaf of the nested row (event_params, user_properties, device, geo, app_info and the rest) instead of the four params it unnests."
  };
  var SQL = {
    tile: "SELECT platform, SUM(value_gbp) AS revenue_gbp\nFROM `kettle-teaclub-prod.teaclub_mart.events_flat`\nWHERE event_date = DATE_SUB(CURRENT_DATE('Europe/London'), INTERVAL 1 DAY)\n  AND event_name = 'purchase'\nGROUP BY platform",
    cohort: "SELECT event_date, COUNT(DISTINCT user_pseudo_id) AS users\nFROM `kettle-teaclub-prod.teaclub_mart.events_flat`\nWHERE event_date >= DATE_SUB(CURRENT_DATE('Europe/London'), INTERVAL 14 DAY)\n  AND event_name IN ('first_open', 'session_start')\nGROUP BY event_date",
    roas: "Installs by campaign (appsflyer_raw.installs), joined through kettle_ops.customers to kettle_ops.orders, divided by appsflyer_raw.cost; last 30 days on every partitioned table.",
    flatten: "SELECT event_date, event_name, user_pseudo_id, p.key,\n  p.value.string_value, p.value.int_value, p.value.double_value\nFROM `kettle-teaclub-prod.analytics_412000042.events_*`, UNNEST(event_params) AS p\nWHERE _TABLE_SUFFIX = FORMAT_DATE('%Y%m%d', DATE_SUB(CURRENT_DATE('Europe/London'), INTERVAL 1 DAY))",
    join: "teaclub_mart.customer (four columns) joined to teaclub_mart.events_flat on user_id, last 30 days, event_name IN ('purchase', 'reorder_tapped').",
    train: "CREATE OR REPLACE MODEL `teaclub_mart.reorder_model`\nOPTIONS (model_type = 'LOGISTIC_REG', input_label_cols = ['reordered_in_october']) AS\nSELECT platform, country, media_source, ... , reordered_in_october\nFROM `kettle-teaclub-prod.teaclub_mart.customer`"
  };
  var PRICING_LABEL = { ondemand: "On-demand (per TiB)", standard: "Standard edition, autoscale 0 to 50", enterprise: "Enterprise edition, autoscale 0 to 50" };
  var DASH_LABEL = { "5min": "every 5 minutes", "15min": "every 15 minutes", hourly: "every hour", daily: "once a day" };

  function usd(v) { return "$" + v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
  function usd4(v) { return "$" + v.toFixed(4); }
  function bytes(b) {
    if (b >= TIB) return (b / TIB).toFixed(2) + " TiB";
    if (b >= GIB) return (b / GIB).toFixed(2) + " GiB";
    return Math.round(b / MB).toLocaleString("en-US") + " MB";
  }
  function tib(v) { return v.toFixed(3) + " TiB"; }
  function num(v) { return Math.round(v).toLocaleString("en-US"); }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }

  var benchEl = document.getElementById("bq-bench");
  var BASE = { rung: 4, months: 18, dash: "15min", pricing: "ondemand", longterm: "append", anti: false,
    drop_part: false, wrap_part: false, nested_star: false };
  var state = clone(BASE);
  function stObj() { return { months: state.months, dash: state.dash, pricing: state.pricing, longterm: state.longterm }; }
  function brk() { for (var i = 0; i < BREAKS.length; i++) if (state[BREAKS[i]]) return BREAKS[i]; return null; }

  function flatNums(o, out, pre) {
    out = out || {}; pre = pre || "";
    if (o && typeof o === "object") Object.keys(o).forEach(function (k) { flatNums(o[k], out, pre + "." + k); });
    else if (typeof o === "number") out[pre] = o;
    return out;
  }
  function changed(a, b) {
    var fa = flatNums(a.queries.map(function (q) { return { b: q.billed, u: q.usd_run, m: q.month_tib }; })), fb = flatNums(b.queries.map(function (q) { return { b: q.billed, u: q.usd_run, m: q.month_tib }; }));
    var n = 0; Object.keys(fa).forEach(function (k) { if (Math.abs(fa[k] - fb[k]) > 1e-12) n += 1; });
    ["total_ondemand", "total_standard", "total_enterprise", "query_tib"].forEach(function (k) { if (Math.abs(a[k] - b[k]) > 1e-12) n += 1; });
    return n;
  }

  function render() {
    if (!benchEl) return null;
    var st = stObj(), rung = RUNGS[state.rung], b = brk();
    var res = bill(S, rung, st, b);
    var html = '<div class="bq-scope">Six Tea Club queries on a warehouse grown to ' + state.months + " month" + (state.months > 1 ? "s" : "") +
      " of history (month 1 is the constructed September 2026; each month is the one before x " + G.toFixed(4) + ", so month 18 holds 2,000 x September). <span class=\"bq-dim\">" + READ + "</span></div>";
    html += '<div class="bq-row">';
    html += '<label>Months of history <select id="bq-months">' + [1, 3, 6, 12, 18].map(function (m) { return '<option value="' + m + '"' + (m === state.months ? " selected" : "") + ">" + m + "</option>"; }).join("") + "</select></label>";
    html += '<label>Dashboard refresh <select id="bq-dash">' + Object.keys(RUNS).map(function (d) { return '<option value="' + d + '"' + (d === state.dash ? " selected" : "") + ">" + DASH_LABEL[d] + "</option>"; }).join("") + "</select></label>";
    html += '<label>Pricing <select id="bq-pricing">' + Object.keys(PRICING_LABEL).map(function (d) { return '<option value="' + d + '"' + (d === state.pricing ? " selected" : "") + ">" + PRICING_LABEL[d] + "</option>"; }).join("") + "</select></label>";
    html += '<label>Storage <select id="bq-lt"><option value="append"' + (state.longterm === "append" ? " selected" : "") + '>append-only partitions (long-term after 90 days)</option><option value="rebuild"' + (state.longterm === "rebuild" ? " selected" : "") + ">full rebuild every night (always active)</option></select></label>";
    html += "</div>";

    html += '<h3 class="bq-h">The ladder: monthly bill at each rung</h3>';
    html += '<div class="bq-tablewrap"><table class="clean bq-costs" id="bq-ladder"><thead><tr><th>Rung</th><th class="num">Query TiB a month</th><th class="num">On-demand</th><th class="num">Standard</th><th class="num">Enterprise</th></tr></thead><tbody>';
    RUNGS.forEach(function (r, i) {
      var x = bill(S, r, st, b);
      html += '<tr data-rung="' + r + '"' + (state.rung === i ? ' class="bq-on"' : "") + "><td><b>" + (i + 1) + ". " + RUNG_LABEL[r] + '</b></td><td class="num">' + tib(x.query_tib + x.mv_refresh_tib) + '</td><td class="num">' + usd(x.total_ondemand) + '</td><td class="num">' + usd(x.total_standard) + '</td><td class="num">' + usd(x.total_enterprise) + "</td></tr>";
    });
    html += "</tbody></table></div>";
    html += '<p class="bq-note">Click a rung to select it; each rung keeps the fixes above it. On-demand: query bytes after the free 1 TiB x $6.25 per TiB, plus CREATE MODEL bytes x $312.50 per TiB, plus storage. Editions: our model, every scheduled batch holds 50 autoscaled slots for the 1-minute minimum, plus the same storage. Standard edition cannot run BigQuery ML or create materialized views, so its figure leaves the training job and the views unrun.</p>';

    html += '<div class="bq-row"><button type="button" class="btn bq-anti' + (state.anti ? " is-on" : "") + '" id="bq-anti">LIMIT 10 makes it cheap</button>';
    BREAKS.forEach(function (k) { html += '<button type="button" class="btn bq-break' + (state[k] ? " is-on" : "") + '" data-break="' + k + '">' + BREAK_LABEL[k] + "</button>"; });
    html += '<button type="button" class="btn" id="bq-reset">Reset</button></div>';

    var notes = [];
    if (b) {
      var base = bill(S, rung, st, null);
      notes.push("<b>" + BREAK_LABEL[b] + ":</b> " + esc(BREAK_NOTE[b]) + " " + changed(base, res) + " results change. On-demand " + usd(base.total_ondemand) + " becomes " + usd(res.total_ondemand) + "; query bytes a month " + tib(base.query_tib + base.mv_refresh_tib) + " become " + tib(res.query_tib + res.mv_refresh_tib) + ".");
    }
    if (state.anti) {
      var a = query(S, Q[0], "cols", st, null);
      notes.push("<b>LIMIT 10 on the revenue tile, selected columns, no partition filter:</b> 10 rows on screen, " + bytes(a.billed) + " billed per run (" + usd4(a.billed / TIB * P.tib) + "). The preview is tiny; the scan is not. The pricing page: charged \"even if you set an explicit LIMIT on the results\". The cost best-practices page adds that on a clustered table a LIMIT can reduce bytes scanned; this bench never credits it.");
    }
    if (notes.length) html += '<div class="bq-stamp" id="bq-notes">' + notes.join("<br>") + "</div>";

    html += '<div class="bq-two" id="bq-head">';
    if (state.anti) {
      var a2 = query(S, Q[0], "cols", st, null);
      html += '<div class="bq-big"><b>10</b><span>rows on screen with LIMIT 10</span></div>';
      html += '<div class="bq-big"><b>' + bytes(a2.billed) + "</b><span>billed for that one run</span></div>";
    }
    html += '<div class="bq-big"><b>' + usd(res.total) + "</b><span>a month, " + PRICING_LABEL[state.pricing] + "</span></div>";
    html += '<div class="bq-big"><b>' + tib(res.query_tib + res.mv_refresh_tib) + "</b><span>query bytes a month (1 TiB free on demand)</span></div>";
    html += '<div class="bq-big"><b>' + usd(res.storage_usd) + "</b><span>storage a month (" + res.storage_active_gib.toFixed(2) + " GiB active, " + res.storage_longterm_gib.toFixed(2) + " GiB long-term)</span></div>";
    html += "</div>";

    html += '<h3 class="bq-h">Per query, rung ' + (state.rung + 1) + ": " + RUNG_LABEL[rung] + (b ? " (break on)" : "") + "</h3>";
    html += '<div class="bq-tablewrap"><table class="clean bq-cases" id="bq-queries"><thead><tr><th>Query</th><th class="num">Billed per run</th><th class="num">Cost per run</th><th class="num">Runs a month</th><th class="num">TiB a month</th></tr></thead><tbody>';
    res.queries.forEach(function (r, i) {
      var q = Q[i], tag = r.mv ? "reads the materialized view" : (q.ml ? "CREATE MODEL, $312.50 per TiB" : (r.billed === P.min_mb * MB ? "10 MB minimum" : ""));
      html += '<tr data-q="' + q.id + '"><td>' + esc(q.label) + (tag ? '<span class="bq-doc">' + esc(tag) + "</span>" : "") + '</td><td class="num">' + bytes(r.billed) + '</td><td class="num">' + usd4(r.usd_run) + '</td><td class="num">' + num(r.runs) + '</td><td class="num">' + r.month_tib.toFixed(4) + "</td></tr>";
    });
    html += "</tbody></table></div>";
    if (res.mv_refresh_tib > 0) html += '<p class="bq-note">Materialized view refreshes (every 60 minutes, at least 10 MB each): ' + tib(res.mv_refresh_tib) + " a month, inside the query total above.</p>";
    html += '<details class="bq-pol"><summary>The SQL behind the six queries</summary>';
    Q.forEach(function (q) { html += "<p class=\"bq-note\"><b>" + esc(q.label) + "</b></p><pre class=\"bq-sql\">" + esc(SQL[q.id]) + "</pre>"; });
    html += "</details>";
    html += '<p class="bq-rail">' + RAIL + " Modelled, not measured: the growth curve, clustering as sorted 50,000-row blocks inside each day, 60-minute view refreshes and the editions slot time.</p>";
    benchEl.innerHTML = html;
    wire();
    return res;
  }
  function wire() {
    Array.prototype.forEach.call(benchEl.querySelectorAll("tr[data-rung]"), function (tr) {
      tr.addEventListener("click", function () { API.setRung(tr.getAttribute("data-rung")); });
    });
    Array.prototype.forEach.call(benchEl.querySelectorAll("[data-break]"), function (bt) {
      bt.addEventListener("click", function () { var k = bt.getAttribute("data-break"); API.setBreak(k, !state[k]); });
    });
    benchEl.querySelector("#bq-anti").addEventListener("click", function () { API.setAnti(!state.anti); });
    benchEl.querySelector("#bq-reset").addEventListener("click", function () { API.reset(); });
    benchEl.querySelector("#bq-months").addEventListener("change", function (e) { API.setLever("months", +e.target.value); });
    benchEl.querySelector("#bq-dash").addEventListener("change", function (e) { API.setLever("dash", e.target.value); });
    benchEl.querySelector("#bq-pricing").addEventListener("change", function (e) { API.setLever("pricing", e.target.value); });
    benchEl.querySelector("#bq-lt").addEventListener("change", function (e) { API.setLever("longterm", e.target.value); });
  }
  var API = {
    setRung: function (id) { var i = typeof id === "number" ? id : RUNGS.indexOf(id); if (i < 0) return null; state.rung = i; return render(); },
    setLever: function (name, value) {
      if (["months", "dash", "pricing", "longterm", "anti"].indexOf(name) < 0) return null;
      if (name === "anti") state.anti = !!value; else state[name] = value;
      return render();
    },
    setBreak: function (name, on) {
      if (BREAKS.indexOf(name) < 0) return null;
      BREAKS.forEach(function (k) { state[k] = false; });
      state[name] = !!on; return render();
    },
    setAnti: function (on) { state.anti = !!on; return render(); },
    reset: function () { state = clone(BASE); return render(); },
    state: function () { return clone(state); },
    bill: function (rung, st, b) { return bill(S, rung, ext(DEFAULT, st || {}), b || null); },
    canon: function () { return canon(S); }
  };
  root.BIGQUERY_BENCH = API;
  if (benchEl) render();

  /* ------------------------------ a2 mini bill ------------------------------ */
  var mini = document.getElementById("bq-mini");
  var mstate = { rung: "star" };
  function renderMini() {
    if (!mini) return null;
    var st = clone(DEFAULT), q = Q[0], r = query(S, q, mstate.rung, st, null);
    r.usd_run = r.billed / TIB * P.tib;
    var month = r.billed * RUNS["15min"] / TIB;
    var html = '<div class="bq-scope">The revenue tile on Kettle\'s dashboard, refreshed every 15 minutes (2,880 runs a month), on 18 months of constructed history. <span class="bq-dim">' + READ + "</span></div>";
    html += '<div class="bq-row">' + ["star", "cols", "part", "clus", "mv"].map(function (k, i) {
      return '<button type="button" class="btn bq-break' + (mstate.rung === k ? " is-on" : "") + '" data-mrung="' + k + '">' + (i + 1) + ". " + RUNG_LABEL[k] + "</button>";
    }).join("") + "</div>";
    html += '<div class="bq-two" id="bq-mini-head"><div class="bq-big"><b>' + bytes(r.billed) + '</b><span>billed per run</span></div><div class="bq-big"><b>' + usd4(r.usd_run) + '</b><span>per run, on demand</span></div><div class="bq-big"><b>' + month.toFixed(2) + " TiB</b><span>a month for this one tile</span></div></div>";
    html += '<p class="bq-note">Same engine as the Builder bench (b8). The tile alone: the free 1 TiB a month is shared by every query in the account, so this is not yet a bill.</p>';
    html += '<p class="bq-rail">' + RAIL + "</p>";
    mini.innerHTML = html;
    Array.prototype.forEach.call(mini.querySelectorAll("[data-mrung]"), function (bt) {
      bt.addEventListener("click", function () { BILL.set(bt.getAttribute("data-mrung")); });
    });
    return { billed: r.billed, usd_run: r.usd_run, month_tib: month };
  }
  var BILL = { set: function (k) { if (RUNGS.indexOf(k) < 0) return null; mstate.rung = k; return renderMini(); } };
  root.BIGQUERY_BILL = BILL;
  if (mini) renderMini();
})(typeof window !== "undefined" ? window : this);
