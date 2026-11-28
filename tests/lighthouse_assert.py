#!/usr/bin/env python3
"""Prueft Lighthouse-JSON-Berichte gegen den Messstand der Seite.
Aufruf:  python3 tests/lighthouse_assert.py bericht_mobil.json bericht_desktop.json
Schreibt eine Tabelle nach stdout (und in GITHUB_STEP_SUMMARY, falls gesetzt)."""
import json, os, sys

# Mindestwerte (Prozent) und Grenzwerte. Messstand der Seite: A11y 100, Best Practices 96, TBT 0 ms.
MIN = {"performance": 90, "accessibility": 100, "best-practices": 95, "seo": 95}
MAX = {"total-blocking-time": 100, "cumulative-layout-shift": 0.1}      # ms bzw. Score
MAX_LCP = {"mobile": 2500, "desktop": 1200}                              # ms

rows, failed = [], False
for path in sys.argv[1:]:
    d = json.load(open(path, encoding="utf-8"))
    form = d["configSettings"]["formFactor"]
    cells = []
    for cat, lo in MIN.items():
        v = round(d["categories"][cat]["score"] * 100)
        ok = v >= lo; failed |= not ok
        cells.append(f"{cat} {v} {'OK' if ok else f'FEHLER (min {lo})'}")
    for aud, hi in MAX.items():
        v = d["audits"][aud]["numericValue"]; ok = v <= hi; failed |= not ok
        cells.append(f"{aud} {v:.2f} {'OK' if ok else f'FEHLER (max {hi})'}")
    v = d["audits"]["largest-contentful-paint"]["numericValue"]; hi = MAX_LCP[form]
    ok = v <= hi; failed |= not ok
    cells.append(f"LCP {v/1000:.1f}s {'OK' if ok else f'FEHLER (max {hi/1000}s)'}")
    rows.append((form, cells))

out = ["| Messung | Ergebnis |", "|---|---|"] + [f"| {f} | " + "<br>".join(c) + " |" for f, c in rows]
text = "\n".join(out)
print(text)
if os.environ.get("GITHUB_STEP_SUMMARY"):
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
        fh.write("## Lighthouse\n" + text + "\n")
sys.exit(1 if failed else 0)
