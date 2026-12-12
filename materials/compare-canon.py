"""Compare the python and node canon BY VALUE (five ladder rungs x six queries, three break buttons, the months and
dashboard levers, the storage rebuild lever, the anti-lever). Exit 1 on any difference.
Self-test: --plant perturbs one node number (the revenue tile's billed bytes on rung 2) by 0.1% and must fail.
Also checks that the browser data file holds the same object as warehouse-stats.json."""
import json, subprocess, sys, os, re
H = os.path.dirname(os.path.abspath(__file__))
def sh(cmd): return json.loads(subprocess.check_output(cmd, cwd=H))
tmp = os.path.join(H, ".canon-py.json")
subprocess.check_call([sys.executable, "bench_ref.py", "--json", tmp], cwd=H, stdout=subprocess.DEVNULL)
py = json.load(open(tmp)); os.remove(tmp)
js = sh(["node", "run-bench-node.js"])
if "--plant" in sys.argv:
    js["ladder"]["cols"]["queries"][0]["billed"] *= 1.001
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
src = open(os.path.join(H, "..", "assets", "bigquery-bench-data.js")).read()
blob = re.search(r"var BQD = (\{.*\});\nif \(typeof module", src, re.S).group(1)
same = json.loads(blob) == json.load(open(os.path.join(H, "warehouse-stats.json")))
if not same: bad.append(("browser data file differs from warehouse-stats.json",))
for r in ("star", "cols", "part", "clus", "mv"):
    b = py["ladder"][r]
    print("%-5s query+mv %.3f TiB  on-demand $%.2f  standard $%.2f  enterprise $%.2f" % (
        r, b["query_tib"] + b["mv_refresh_tib"], b["total_ondemand"], b["total_standard"], b["total_enterprise"]))
print("values compared:", n[0], "| browser data == json:", same)
print("DIFFERENCES:", bad[:10] if bad else "none")
sys.exit(1 if bad else 0)
