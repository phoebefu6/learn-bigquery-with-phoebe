// Runs assets/firebase-bench.js on materials/teaclub-export.json in node and prints the whole canon as JSON
// (compare with: python3 bench_ref.py --json). Used by compare-canon.py.
const path = require("path");
const E = require(path.join(__dirname, "..", "assets", "firebase-bench.js"));
const D = require(path.join(__dirname, "teaclub-export.json"));
console.log(JSON.stringify(E.canon(D)));
