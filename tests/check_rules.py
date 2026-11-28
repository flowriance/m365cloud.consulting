#!/usr/bin/env python3
"""Projektregeln fuer die Website pruefen (nur Python-Standardbibliothek).
Aufruf aus dem Repo-Root:  python3 tests/check_rules.py
Exit-Code 1 bei Verstoessen. Hinweise (WARN) lassen den Lauf bestehen."""
import json, pathlib, re, sys, urllib.parse, xml.etree.ElementTree as ET
from html.parser import HTMLParser

ROOT = pathlib.Path(".").resolve()
STRICT = ["index.html", "de/index.html", "404.html"]            # volle Regeln
LEGAL = sorted(str(p) for p in pathlib.Path("Assets/Sites").glob("*.html"))
SITE = "https://www.m365cloud.consulting"
errors, warns = [], []


def err(f, m): errors.append(f"{f}: {m}")
def warn(f, m): warns.append(f"{f}: {m}")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags, self.ids, self.refs, self.imgs = [], set(), [], []
        self.ldjson, self._ld, self.title = [], False, ""
        self._in_title = False
        self.html_attrs, self.meta = {}, {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append(tag)
        if "id" in a: self.ids.add(a["id"])
        if tag == "html": self.html_attrs = a
        if tag == "meta" and a.get("name"): self.meta[a["name"]] = a.get("content", "")
        if tag == "title": self._in_title = True
        if tag == "script" and a.get("type") == "application/ld+json": self._ld = True
        if tag == "img": self.imgs.append(a)
        # Ressourcen, die beim Laden angefordert werden
        if tag == "script" and a.get("src"): self.refs.append(("load", a["src"]))
        if tag == "link" and a.get("href") and a.get("rel", "") not in ("canonical", "alternate", "me"):
            self.refs.append(("load", a["href"]))
        if tag in ("img", "source", "iframe", "video", "audio") and (a.get("src") or a.get("srcset")):
            for u in re.split(r"\s*,\s*", a.get("src") or a.get("srcset")):
                self.refs.append(("load", u.split()[0]))
        if tag == "a" and a.get("href"): self.refs.append(("link", a["href"]))

    def handle_endtag(self, tag):
        if tag == "title": self._in_title = False
        if tag == "script": self._ld = False

    def handle_data(self, data):
        if self._in_title: self.title += data
        if self._ld: self.ldjson.append(data)


def resolve(base, ref):
    ref = ref.split("#")[0].split("?")[0]
    if not ref: return None
    ref = urllib.parse.unquote(ref)
    p = (ROOT / ref.lstrip("/")) if ref.startswith("/") else (base.parent / ref)
    return p


def check(path, strict):
    p = pathlib.Path(path)
    if not p.exists():
        return err(path, "Datei fehlt")
    page = Page(); page.feed(p.read_text(encoding="utf-8"))
    n = page.tags.count
    if page.html_attrs.get("lang") is None: err(path, "html ohne lang")
    if not page.title.strip(): err(path, "kein <title>")
    if "viewport" not in page.meta: err(path, "kein viewport-Meta")
    if n("main") != 1: err(path, f"{n('main')}x <main> (erwartet: 1)")
    h1 = n("h1")
    if strict and h1 != 1: err(path, f"{h1}x <h1> (erwartet: genau 1)")
    if not strict and h1 < 1: err(path, "kein <h1>")
    if not strict and h1 > 1: warn(path, f"{h1}x <h1> (Rechtstext, Ueberschriftenebenen spaeter pruefen)")
    for blk in page.ldjson:
        try: json.loads(blk)
        except ValueError as e: err(path, f"JSON-LD ungueltig: {e}")
    for img in page.imgs:
        if "alt" not in img: err(path, f"img ohne alt: {img.get('src')}")
        if strict and not (img.get("width") and img.get("height")):
            err(path, f"img ohne width/height: {img.get('src')}")
    for kind, ref in page.refs:
        if re.match(r"^(https?:)?//", ref):
            if kind == "load": err(path, f"externe Ressource beim Laden: {ref}")
            continue
        if re.match(r"^(mailto:|tel:|javascript:|data:)", ref): continue
        if ref.startswith("#"):
            if ref[1:] and ref[1:] not in page.ids: err(path, f"Anker fehlt: {ref}")
            continue
        t = resolve(p, ref)
        if t is not None and not t.exists(): err(path, f"Ziel nicht gefunden: {ref}")


for f in STRICT: check(f, True)
for f in LEGAL: check(f, False)

# CSS: nur die tatsaechlich eingebundenen Dateien (main.css, legal.css) pruefen
for css in [pathlib.Path("Assets/Styles/main.css"), pathlib.Path("Assets/Styles/legal.css")]:
    if not css.exists(): continue
    txt = css.read_text(encoding="utf-8")
    if re.search(r"@import\s+(url\()?['\"]?https?:", txt) or re.search(r"url\(['\"]?https?:", txt):
        err(str(css), "externe URL in CSS (Import oder Schrift)")

# Sitemap zeigt nur auf vorhandene Seiten
sm = pathlib.Path("sitemap.xml")
if sm.exists():
    for loc in ET.parse(sm).getroot().iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc"):
        path = loc.text.strip().replace(SITE, "")
        t = ROOT / (path.lstrip("/") or "index.html")
        if path.endswith("/"): t = ROOT / path.lstrip("/") / "index.html"
        if not t.exists(): err("sitemap.xml", f"Eintrag ohne Datei: {loc.text}")
else:
    err("sitemap.xml", "fehlt")

rb = pathlib.Path("robots.txt")
if not rb.exists(): err("robots.txt", "fehlt")
elif "sitemap" not in rb.read_text().lower(): warn("robots.txt", "kein Sitemap-Eintrag")

for w in warns: print("WARN ", w)
for e in errors: print("FEHLER", e)
print(f"\n{len(errors)} Fehler, {len(warns)} Hinweise")
sys.exit(1 if errors else 0)
