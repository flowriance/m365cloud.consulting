#!/usr/bin/env python3
"""Wraps Impressum.html and Datenschutz.html in a valid HTML document.
The legal text itself is not changed. Run it from the repository root:  python3 wrap_legal.py
Safe to run twice: files that already start with <!DOCTYPE are skipped."""
import pathlib

PAGES = {
    "Impressum.html": "Impressum | Florian Zimmermann",
    "Datenschutz.html": "Datenschutzerklärung | Florian Zimmermann",
}
HEAD = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<title>{title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="canonical" href="https://www.m365cloud.consulting/Assets/Sites/{name}">
<link rel="stylesheet" href="/Assets/Styles/main.css">
<link rel="stylesheet" href="/Assets/Styles/legal.css">
<link type="image/png" href="/Assets/Pictures/Logo/LogoFavicon.png" rel="icon">
</head>
<body>
<main class="legal" id="main">
<p><a href="/">&larr; Startseite / Back to homepage</a></p>
"""
FOOT = """
</main>
</body>
</html>
"""

for name, title in PAGES.items():
    path = pathlib.Path("Assets/Sites") / name
    if not path.exists():
        print(f"{name}: not found at {path}, skipped (run from the repository root)")
        continue
    text = path.read_text(encoding="utf-8")
    if text.lstrip().lower().startswith("<!doctype"):
        print(f"{name}: already wrapped, skipped")
        continue
    path.write_text(HEAD.format(title=title, name=name) + text.strip() + FOOT, encoding="utf-8")
    print(f"{name}: wrapped")
