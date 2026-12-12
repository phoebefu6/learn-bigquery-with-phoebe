"""Compare the python and node canon BY VALUE (validate checks, the first_open gap, six ladder rungs with platform,
source and A/B blocks, three break buttons, the anti-lever). Exit 1 on any difference.
Self-test: --plant perturbs one node number (revenue on the dedup rung) by 0.1% and must fail.
Also checks that the browser data file holds the same object as teaclub-export.json."""
import json, subprocess, sys, os, re
H = os.path.dirname(os.path.abspath(__file__))
def sh(cmd): return json.loads(subprocess.check_output(cmd, cwd=H))
py, js = sh([sys.executable, "bench_ref.py", "--json"]), sh(["node", "run-bench-node.js"])
if "--plant" in sys.argv:
    js["ladder"][1]["head"]["revenue"] *= 1.001
bad, n = [], [0]
def walk(a, b, where):
    if isinstance(a, dict):
        if not isinstance(b, dict) or set(a) != set(b): bad.append((where, "keys")); return
        for k in a: walk(a[k], b[k], where + "." + k)
    elif isinstance(a, list):
        if not isinstance(b, list) or len(a) != len(b): bad.append((where, "len")); return
        for i, (x, y) in enumerate(zip(a, b)): walk(x, y, where + "[%d]" % i)
    elif isinstance(a, bool) or isinstance(b, bool) or a is None or b is None:
        n[0] += 1
        if a != b: bad.append((where, a, b))
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)):
        n[0] += 1
        if abs(a - b) > 1e-9 * max(1.0, abs(a)): bad.append((where, a, b))
    else:
        n[0] += 1
        if a != b: bad.append((where, a, b))
walk(py, js, "canon")
src = open(os.path.join(H, "..", "assets", "firebase-bench-data.js")).read()
blob = re.search(r"var D = (\{.*\}); if \(typeof module", src, re.S).group(1)
same = json.loads(blob) == json.load(open(os.path.join(H, "teaclub-export.json")))
if not same: bad.append(("browser data file differs from kettle-rows.json",))
for r in py["ladder"]:
    h, a = r["head"], r["ab"]
    print("%-9s rows %5d new %4d D1 %.1f D7 %.1f conv %.1f revenue %.2f ARPU %.2f | A/B %+.1f pts p %.3f" % (
        r["rung"], h["rows"], h["new_users"], h["ret1"], h["ret7"], h["conversion"], h["revenue"] / 100, h["arpu"], a["diff"], a["p"]))
print("values compared:", n[0], "| browser data == json:", same)
print("DIFFERENCES:", bad[:10] if bad else "none")
sys.exit(1 if bad else 0)
