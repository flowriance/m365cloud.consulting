# Optimierungs-Log m365cloud.consulting

Neueste Version oben. Ältere Läufe je eine Zeile.

```
LAUF 4 – 2026-11-28
PRs: #12 cv-enbw gemergt; #13 aufraeumen-jahre gemergt (Auto-Merge)
Erledigt:
- EN-Button "Download CV (PDF)" -> Florian-Zimmermann-CV-EN.pdf; DE-Button "Lebenslauf (PDF)" -> Florian-Zimmermann-Lebenslauf-DE.pdf
- EnBW-Text (EN/DE) korrigiert: Betrieb eSignature-Service (Adobe Sign, D-Trust sign-me), ShareFlex-Einführung, Abstimmung mit Portal Systems
- JSON-LD knowsAbout: ShareFlex
- Altes "Florian Zimmermann - Portfolio EN.pdf" gelöscht (Freigabe Florian)
- Qualifikationen: + 5 Jahre Beratung, + 8 Jahre IT-Entwicklung (Florian bestätigt)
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
- N5 Microsoft-Zertifikate erneuern? – offen
- N10 CV.odp im Repo-Root (alte CV-Vorlage, nicht verlinkt; alter Name nur in den Metadaten, keine Telefonnummer) entfernen? – Vorschlag
Neue Fakten von Florian (Lauf 3/4): EnBW = Betrieb eSignature (Adobe Sign + D-Trust sign-me), Einführung ShareFlex (Portal Systems); BR nur M365; MHP-Intranetprojekt bei Hausgerätehersteller (Name nicht nennen); Englisch verhandlungssicher; 5+ Jahre Beratung, 8+ Jahre IT-Entwicklung
Fallstricke: Connector schreibt keine Binärdateien/Workflows (PDF lädt Florian hoch); Calendly aus Arbeitsumgebung gesperrt
Top-3-Backlog nächster Lauf:
1. Inline-CSS (Sprachlink, Footer) nach main.css; Impressum 5x H1 ordnen
2. OG-Bild 1200x630 (EN/DE)
3. Danach Ruhelauf
```

LAUF 3 – 2026-11-28: #10 Calendly als Link statt Popup (Flackern), Zertifikatsdaten laut Verlängerungen, CV DE/EN als Docs + PDFs.
LAUF 2 – 2026-11-28: #8 Telefonnummer entfernt, Aufsichtsbehörde aktualisiert; #9 Zertifizierungen, PMP im Hero, neue Calendly-URL.
LAUF 1 – 2026-11-28: #6 Timeline vertikal/neueste zuerst, Entra ID; #7 /de/ mit hreflang, Sprachlink, Footer-Überlauf 360 px behoben. Lighthouse 100/100/100/100.
