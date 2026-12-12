"""Fetch official BigQuery / Google Cloud docs pages as the docs' own markdown export (read 2026-12-12).
Usage: python3 fetch_docs.py name=url [name=url ...]
docs.cloud.google.com and firebase.google.com serve <page>.md.txt; anything else falls back to curl + bs4."""
import sys, subprocess, os, re
H = os.path.dirname(os.path.abspath(__file__))
def curl(u):
    return subprocess.check_output(["curl", "-sSL", "--max-time", "40", "-A", "Mozilla/5.0", u]).decode("utf-8", "replace")
for arg in sys.argv[1:]:
    name, url = arg.split("=", 1)
    base = url.split("?")[0].split("#")[0]
    if "/docs" in base or "cloud.google.com" in base:
        try:
            md = curl(base + ".md.txt")
        except subprocess.CalledProcessError:
            md = ""
        if len(md) > 500 and not md.lstrip().startswith("<"):
            with open(os.path.join(H, name + ".txt"), "w") as f:
                f.write("SOURCE: %s\nFETCHED AS: %s.md.txt (the docs' own markdown export)\nREAD: 2026-12-12\n\n%s" % (url, base, md))
            print("%-24s %7d chars  md export  %s" % (name, len(md), md.splitlines()[0][:70])); continue
    try:
        from bs4 import BeautifulSoup
        html = curl(url)
    except Exception as e:
        print("FAIL", name, e); continue
    s = BeautifulSoup(html, "html.parser")
    for t in s(["script", "style", "nav", "header", "footer"]):
        t.decompose()
    main = s.find("article") or s.find("main") or s.body or s
    txt = re.sub(r"\n\s*\n+", "\n\n", main.get_text("\n"))
    title = s.title.get_text().strip() if s.title else name
    with open(os.path.join(H, name + ".txt"), "w") as f:
        f.write("SOURCE: %s\nTITLE: %s\nREAD: 2026-12-12 (curl + bs4)\n\n%s" % (url, title, txt))
    print("%-24s %7d chars  html       %s" % (name, len(txt), title[:70]))
