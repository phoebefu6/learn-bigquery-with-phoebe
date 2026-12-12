"""Palette check for learn-firebase-with-phoebe (2026-12-12).
Brand colours were read on 2026-12-12 from https://firebase.google.com/brand-guidelines (logo primaries
#FFC400, #FF9100, #DD2C00, "the initial three being the primary colors within the logo") and confirmed in the
site stylesheet (devsite firebase/css/app.css carries #ff9100 and #ffc400). Firebase Orange #FF9100 is the course
identity as band, wash, chip and figure fill (ink text only); it cannot carry white text, so --indigo is a deeper
same-hue amber for white-text fills and links. Cool contrast: a blue from the same brand palette (#4285F4 family).
Prints WCAG contrast for every text-on-fill pair the stylesheet and figures use, and CIEDE2000 Delta E of
--indigo, the brand orange and --indigo-deep against every sibling course's --indigo.
Run: python3 materials/palette_check.py   (exit 1 if any required pair is under its floor)"""
import glob, os, re, sys
import numpy as np
from skimage.color import rgb2lab, deltaE_ciede2000

P = {
    "sky": "#FF9100",        # Firebase Orange (--cyan): masthead band, chips, washes, figure fills. Ink text only.
    "sun": "#FFC400",        # Firebase Yellow (--sun): figure fills only, ink text only.
    "indigo": "#994F00",     # --indigo: same hue, deeper: fills that carry white text, links
    "deep": "#5C3000",       # --indigo-deep: accent TEXT on white and tints
    "mid": "#E07800",        # --indigo-mid: borders and figure strokes only
    "soft": "#FFC98A",       # --indigo-soft: soft fills with ink text
    "t50": "#FFF7EC",        # --indigo-50 tint
    "sky50": "#FFEBD1",      # --cyan-50: brand wash
    "ink": "#22180E",
    "muted": "#5C5045",
    "faint": "#CDBFAE",
    "hair": "#F0E6D8",
    "warm": "#8AB4F8",       # COOL contrast (--amber/--clay slot): Google-blue family FILL with ink text only
    "warmink": "#1A4FA8",    # cool TEXT
    "warm50": "#EAF1FE",
    "white": "#FFFFFF",
}

def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def cr(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)

PAIRS = [  # (text, fill, floor, where)
    ("white", "indigo", 4.5, "masthead, buttons, verdict pill, prompt-box label"),
    ("white", "deep", 4.5, "agenda a1, deep fills in figures"),
    ("ink", "sky", 4.5, "agenda a4, sky fills in figures, chips"),
    ("ink", "warm", 4.5, "agenda a3, the cool highlighted thing in a figure"),
    ("ink", "soft", 4.5, "soft fills"),
    ("ink", "t50", 4.5, "agenda a2, tints"),
    ("ink", "white", 4.5, "body"),
    ("muted", "white", 4.5, "muted text"),
    ("muted", "t50", 4.5, "muted on tint"),
    ("muted", "sky50", 4.5, "muted on sky wash"),
    ("deep", "white", 4.5, "accent text"),
    ("deep", "t50", 4.5, "accent text on tint"),
    ("deep", "sky50", 4.5, "accent text on sky wash"),
    ("deep", "warm50", 4.5, "accent text on warm tint"),
    ("indigo", "white", 4.5, "links / --indigo text on white"),
    ("indigo", "t50", 4.5, "--indigo text on tint"),
    ("warmink", "white", 4.5, "warm text"),
    ("warmink", "warm50", 4.5, "warm text on warm tint"),
    ("ink", "warm50", 4.5, "ink on warm tint"),
    ("ink", "sky50", 4.5, "ink on sky wash"),
    ("white", "sky", 4.5, "FORBIDDEN pair, printed for the record"),
    ("ink", "sun", 4.5, "sun (Firebase yellow) fills in figures"),
    ("deep", "sky50", 4.5, "accent text on brand wash"),
    ("ink", "mid", 4.5, "ink on mid (if ever used as a fill)"),
    ("white", "mid", 4.5, "FORBIDDEN pair, printed for the record"),
    ("sky", "white", 3.0, "FORBIDDEN as text on white: brand orange is a fill, wash or band beside ink"),
    ("mid", "white", 3.0, "mid as a figure stroke on white (non-text 3:1)"),
]

def lab(h):
    a = np.array([[[int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]]])
    return rgb2lab(a)[0, 0]

def siblings():
    out = {}
    for f in glob.glob(os.path.expanduser("~/Documents/Claude_Work/github_repo/learn-*/assets/style.css")):
        name = f.split("/")[-3]
        if name == "learn-firebase-with-phoebe":
            continue
        m = re.search(r"--indigo:\s*(#[0-9A-Fa-f]{6})", open(f, encoding="utf-8", errors="ignore").read())
        if m:
            out[name] = m.group(1).upper()
    return out

def main():
    bad = 0
    print("CONTRAST (text on fill)")
    for t, f, floor, where in PAIRS:
        v = cr(P[t], P[f])
        forbidden = where.startswith("FORBIDDEN")
        ok = v >= floor
        flag = "forbidden" if forbidden else ("ok" if ok else "FAIL")
        if not ok and not forbidden:
            bad += 1
        print(f"  {t:8s} on {f:7s} {P[t]} / {P[f]}  {v:5.2f}  {flag:9s} {where}")
    sib = siblings()
    print(f"\nCIEDE2000 vs {len(sib)} sibling --indigo values")
    for key in ("indigo", "sky", "deep"):
        L = lab(P[key])
        d = sorted((float(deltaE_ciede2000(L, lab(h))), n, h) for n, h in sib.items())
        print(f"  {key} {P[key]}: nearest " + "; ".join(f"{n} {h} {de:.1f}" for de, n, h in d[:4]))
    for n in ("learn-appsflyer-with-phoebe", "learn-gcp-with-phoebe", "learn-ai-office-with-phoebe", "learn-customer-retention-with-phoebe"):
        if n in sib:
            print(f"  named sibling {n} {sib[n]}: indigo {float(deltaE_ciede2000(lab(P['indigo']), lab(sib[n]))):.1f}, "
                  f"sky {float(deltaE_ciede2000(lab(P['sky']), lab(sib[n]))):.1f}, deep {float(deltaE_ciede2000(lab(P['deep']), lab(sib[n]))):.1f}")
    print("\nREQUIRED PAIRS FAILING:", bad)
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
