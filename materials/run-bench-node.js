// Runs assets/bigquery-bench.js on materials/warehouse-stats.json in node and prints the whole canon as JSON
// (compare with: python3 bench_ref.py --json). Used by compare-canon.py.
const path = require("path");
const E = require(path.join(__dirname, "..", "assets", "bigquery-bench.js"));
const S = require(path.join(__dirname, "warehouse-stats.json"));
console.log(JSON.stringify(E.canon(S)));
