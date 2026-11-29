# Optimierungs-Log m365cloud.consulting

Neueste Version oben. Ältere Läufe je eine Zeile.

```
LAUF 5 – 2026-11-29
PRs: #15 jekyll-exclude gemergt; #16 impressum-struktur gemergt (Auto-Merge)
Erledigt:
- _config.yml: exclude docs/, tests/, README.md, patch_datenschutz.py, wrap_legal.py; Titel "Florian Zimmermann" statt Octocat
  -> live geprüft: Log, Tests und Skripte liefern 404; Seiten, Sitemap und CV-PDF 200
- Impressum: genau 1 H1, Abschnitte als H2, Text in <p>, Meta-Description; Rechtstext unverändert; sitemap lastmod
Messwerte: Startseiten unverändert (100/100/100/100); Impressum mobil 99/100/100/100 (SEO vorher 92)
check_rules: 0 Fehler, 0 Hinweise (bisherige Warnung ist weg)
Seitenumfang: 6 Abschnitte, 3 Hero-Buttons (unverändert)
Entscheidungen, die weiter gelten:
- Interne Dateien nie ausliefern; neue interne Ordner sofort in exclude aufnehmen
- CV je Sprache: DE mit Foto, EN ohne; PDFs je 2 Seiten, Metadaten nur Florian Zimmermann
- Calendly nur als Link (neuer Tab); Kundennamen nur mit Freigabe; Telefonnummer nirgends
- Zertifikate mit Gültigkeitszeitraum; Timeline neueste zuerst; EN = x-default; EN/DE synchron
Verworfen: Calendly-Popup/Widget; Hover-Timeline; Sprachumleitung; Rechtstexte inhaltlich selbst umschreiben
Offene [NEED]:
- N5 Microsoft-Zertifikate: Florian erneuert sie -> nach Bestätigung Daten auf EN/DE, JSON-LD und CV anpassen
- N14 Alte Branches löschen (Florian, GitHub-Oberfläche; Connector kann keine Branches löschen) – freigegeben
Nachtrag 29.11. (#18): Impressum-Satz "statistische Auswertung" gestrichen (N12, Freigabe);
  patch_datenschutz.py + wrap_legal.py gelöscht (N13, Freigabe); Log bleibt im öffentlichen Repo (N11: Nein)
Fallstricke: Connector schreibt keine Binärdateien/Workflows; rubygems gesperrt (kein lokaler Jekyll-Build, deshalb live prüfen); große Dateien (Datenschutz ~50 KB) nur bei Bedarf pushen
Top-3-Backlog nächster Lauf:
1. Meta-Description für Datenschutz.html (Text liegt vor)
2. Inline-CSS (Sprachlink, Footer) nach main.css
3. OG-Bild 1200x630 (braucht Upload von Florian), sonst Ruhelauf
```

LAUF 4 – 2026-11-28: #12 CV-Buttons auf neue PDFs, EnBW-Text (eSignature, ShareFlex); #13 altes Portfolio-PDF gelöscht, Jahre 5+/8+.
LAUF 3 – 2026-11-28: #10 Calendly als Link statt Popup (Flackern), Zertifikatsdaten laut Verlängerungen, CV DE/EN als Docs + PDFs.
LAUF 2 – 2026-11-28: #8 Telefonnummer entfernt, Aufsichtsbehörde aktualisiert; #9 Zertifizierungen, PMP im Hero, neue Calendly-URL.
LAUF 1 – 2026-11-28: #6 Timeline vertikal/neueste zuerst, Entra ID; #7 /de/ mit hreflang, Sprachlink, Footer-Überlauf 360 px behoben. Lighthouse 100/100/100/100.
