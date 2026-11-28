# Optimierungs-Log m365cloud.consulting

Neueste Version oben. Ältere Läufe je eine Zeile.

```
LAUF 4 – 2026-11-28
PRs: #12 cv-enbw gemergt (Auto-Merge); Florian hat Assets/Documents/Florian-Zimmermann-CV-EN.pdf und -Lebenslauf-DE.pdf hochgeladen (Prüfsumme = gelieferte Dateien)
Erledigt:
- EN-Button "Download CV (PDF)" -> Florian-Zimmermann-CV-EN.pdf; DE-Button "Lebenslauf (PDF)" -> Florian-Zimmermann-Lebenslauf-DE.pdf
- EnBW-Text (EN/DE) korrigiert: Betrieb eSignature-Service (Adobe Sign, D-Trust sign-me), ShareFlex-Einführung, Abstimmung mit Portal Systems
- JSON-LD knowsAbout: ShareFlex
Messwerte lokal (Lighthouse 12.8.2): mobil 100/100/100/100, desktop 100/100/100/100, TBT 0, CLS 0
Seitenumfang: 6 Abschnitte, 3 Hero-Buttons (unverändert)
Entscheidungen, die weiter gelten:
- CV je Sprache: DE mit Foto, EN ohne Foto; PDFs je 2 Seiten, Metadaten Autor/Creator/Producer = Florian Zimmermann, keine Werkzeugspuren
- Docs-CV = Langfassung, PDF = 2-Seiten-Fassung
- Calendly nur als Link (neuer Tab), kein Popup, kein Skript
- Kundennamen nur mit Freigabe (Hausgerätehersteller anonym)
- Zertifikate ehrlich mit Gültigkeitszeitraum; Telefonnummer nirgends veröffentlichen
- Timeline vertikal, neueste zuerst; Sprachlink statt Weiche; EN = x-default; EN/DE synchron
Verworfen: Calendly-Popup/Inline-Widget; Hover-Timeline; Sprachumleitung; abgelaufene Zertifikate ohne Datum
Offene [NEED]:
- N8 Altes "Assets/Documents/Florian Zimmermann - Portfolio EN.pdf" wird nicht mehr verlinkt: löschen? (Freigabe nötig) – offen
- N5 Microsoft-Zertifikate erneuern? – offen
- N9 Qualifikationen "+4/+7 Jahre" veraltet (alter CV 06/2025: 5+/8+); aktuelle Werte von Florian – offen
Neue Fakten von Florian (Lauf 3/4): EnBW = Betrieb eSignature (Adobe Sign + D-Trust sign-me), Einführung ShareFlex (Portal Systems); BR nur M365; MHP-Intranetprojekt bei Hausgerätehersteller (Name nicht nennen); Englisch verhandlungssicher
Fallstricke: Connector schreibt keine Binärdateien/Workflows (PDF lädt Florian hoch); Calendly aus Arbeitsumgebung gesperrt
Top-3-Backlog nächster Lauf:
1. Nach Antwort N8: altes Portfolio-PDF entfernen; nach N9: Qualifikationsjahre aktualisieren
2. Inline-CSS (Sprachlink, Footer) nach main.css; Impressum 5x H1 ordnen
3. OG-Bild 1200x630 (EN/DE); danach Ruhelauf
```

LAUF 3 – 2026-11-28: #10 Calendly als Link statt Popup (Flackern), Zertifikatsdaten laut Verlängerungen, CV DE/EN als Docs + PDFs.
LAUF 2 – 2026-11-28: #8 Telefonnummer entfernt, Aufsichtsbehörde aktualisiert; #9 Zertifizierungen, PMP im Hero, neue Calendly-URL.
LAUF 1 – 2026-11-28: #6 Timeline vertikal/neueste zuerst, Entra ID; #7 /de/ mit hreflang, Sprachlink, Footer-Überlauf 360 px behoben. Lighthouse 100/100/100/100.
