# Optimierungs-Log m365cloud.consulting

Neueste Version oben. Ältere Läufe je eine Zeile.

```
LAUF 2 – 2026-11-28
PRs: #8 rechtstexte-kontakt gemergt, #9 zertifikate gemergt (Auto-Merge)
Erledigt:
- Mobilnummer aus Impressum und Datenschutz entfernt (Wunsch); Datenschutz.html dadurch HTML-valide
- Datenschutz: Aufsichtsbehörde BW aktualisiert (Prof. Dr. Tobias Keber, Lautenschlagerstraße 20)
- Calendly-URL neu: calendly.com/florian-zimmermann-m365cloud/30min (EN, DE)
- Neuer Abschnitt "Certifications"/"Zertifizierungen" (EN, DE) nach Experience; PMP im Hero; JSON-LD hasCredential (nur PMP)
Messwerte lokal (Lighthouse 12.8.2), / und /de/: mobil 100/100/100/100, desktop 100/100/100/100, TBT 0, CLS 0
Rollen (1-10) vorher->nachher: Vermittler 8->9, IT-Leiter 6->7, SEO/KI 8->8, UX/A11y 9->9, Texter 7->7, Datenschutz 8->9
Seitenumfang: 6 Abschnitte, 3 Hero-Buttons, Wörter über Falz EN 52/62, DE 39/47 (390/1280 px)
Entscheidungen, die weiter gelten:
- Timeline vertikal, neueste zuerst; keine Hover-only-Inhalte; keine Endlos-Animationen
- Hero-Reihenfolge per CSS: Gespräch (primär), CV, LinkedIn; DE-Buttons kurz (einzeilig ab 360 px)
- Sprachlink statt Sprachweiche; EN = x-default; EN und DE inhaltlich synchron halten
- Sprachlink-/Footer-CSS inline im <head>; beim nächsten main.css-Paket dorthin verschieben
- Zertifikate ehrlich mit Gültigkeitszeitraum; abgelaufene Microsoft-Zertifikate sichtbar, nicht als aktuell markiert
- JSON-LD hasCredential nur für gültige Zertifikate
- Telefonnummer nicht veröffentlichen (Kontakt per E-Mail und Calendly)
Verworfen (nicht erneut vorschlagen):
- Horizontale Timeline mit Hover-Popups; automatische Sprachumleitung
- Abgelaufene Zertifikate weglassen oder ohne Datum zeigen (unehrlich bzw. wertvoller Beleg geht verloren)
Offene [NEED]:
- N1 Zertifikate – erledigt (LinkedIn-Liste von Florian, 2026-11-28)
- N2 CV-PDF veraltet (ohne EnBW, ohne Verfügbarkeit) – offen, Florian liefert neuen CV; bis dahin alter CV
- N3 Calendly-URL – erledigt
- N4 Telefonnummer – erledigt (entfernt); bleibt in Git-Historie sichtbar
- N5 Microsoft-Zertifikate erneuern geplant? – offen
Neue Fakten von Florian:
- PMP (PMI) Jan 2026, gültig bis Jan 2029
- Azure Solutions Architect Expert Feb 2022 – März 2025; M365 Enterprise Administrator Expert und Security Administrator Associate Jan 2021 – Aug 2025
- Prüfungen: AZ-303 (2021), AZ-304 (2022), MS-100 (2020), MS-101 (2021), Exam 339 SharePoint Server 2016 (2020)
- Neue Calendly-URL: https://calendly.com/florian-zimmermann-m365cloud/30min
Fallstricke:
- GitHub-Connector kann keine Workflow-Dateien schreiben (tests/qualitaet.yml liegt nicht in .github/workflows)
- git push aus der Sitzung nicht möglich (GitHub-Konto nicht verknüpft); Schreiben nur über Connector
- Große Dateien über Connector: Prüfsumme (git blob sha) nach Push vergleichen; Datenschutz.html ~50 KB
- Alter CV-PDF nennt drei Microsoft-Zertifikate ohne Datum
Top-3-Backlog nächster Lauf:
1. Neuer CV von Florian: PDF ersetzen (Dateiname gleich lassen oder Links anpassen)
2. Inline-CSS (Sprachlink, Footer) nach main.css; Impressum 5x H1 ordnen
3. OG-Bild 1200x630 (EN/DE); danach Ruhelauf
```

LAUF 1 – 2026-11-28: #6 Timeline vertikal/neueste zuerst, Entra ID; #7 /de/ mit hreflang, Sprachlink, Footer-Überlauf 360 px behoben. Lighthouse 100/100/100/100.
