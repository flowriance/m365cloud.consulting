# Optimierungs-Log m365cloud.consulting

Neueste Version oben. Ältere Läufe je eine Zeile.

```
LAUF 3 – 2026-11-28
PRs: #10 calendly-link gemergt (Auto-Merge)
Erledigt:
- Calendly-Popup flackerte (inneres Scrollen im eingebetteten Fenster) -> Popup-Skript entfernt, Buttons öffnen calendly.com im neuen Tab
- Kein Drittanbieter-Code mehr auf der Seite; Datenschutz-Abschnitt Calendly angepasst
- Zertifikatsdaten korrigiert laut Verlängerungsbestätigungen: Azure Solutions Architect Expert bis 02/2026, M365 Administrator Expert bis 08/2026
- Neuer CV als Docs-Entwurf (DE + EN), ATS-tauglich, ohne Telefonnummer
Messwerte lokal (Lighthouse 12.8.2), / und /de/: mobil 100/100/100/100, desktop 100/100/100/100, TBT 0, CLS 0
Seitenumfang: 6 Abschnitte, 3 Hero-Buttons (unverändert)
Entscheidungen, die weiter gelten:
- Calendly nur als Link (neuer Tab, sr-only-Hinweis), kein Popup, kein Skript
- Timeline vertikal, neueste zuerst; keine Hover-only-Inhalte; keine Endlos-Animationen
- Hero-Reihenfolge: Gespräch (primär), CV, LinkedIn; DE-Buttons kurz
- Sprachlink statt Sprachweiche; EN = x-default; EN und DE synchron halten
- Zertifikate ehrlich mit Gültigkeitszeitraum; hasCredential nur für Gültiges (PMP)
- Telefonnummer nicht veröffentlichen, auch nicht im CV
- Inline-CSS (Sprachlink, Footer) beim nächsten main.css-Paket nach main.css
Verworfen (nicht erneut vorschlagen):
- Horizontale Timeline mit Hover-Popups; automatische Sprachumleitung
- Abgelaufene Zertifikate weglassen oder ohne Datum zeigen
- Calendly-Popup/Inline-Widget (Flackern, Drittanbieter-Code)
Offene [NEED]:
- N2 CV: Entwürfe DE/EN liegen als Docs vor; Freigabe durch Florian, dann PDF exportieren und Assets/Documents ersetzen – offen
- N5 Microsoft-Zertifikate erneuern geplant? – offen
- N6 Englischniveau im CV ("verhandlungssicher") bestätigen – offen
Neue Fakten von Florian (Lauf 3, aus seinen Dateien):
- Verlängerungen: Azure Solutions Architect Expert bis 28.02.2026; M365 Administrator Expert bis 23.08.2026
- Projektreferenz BR (Projektleitung M365): "sehr gut" bis "gut", Folgeauftrag beim BR
- MHP: 10/2019 – 02/2023, zuletzt Senior Consultant; Zertifikatsnachweise auf Geburtsnamen Christof
Fallstricke:
- GitHub-Connector schreibt keine Workflow-Dateien und keine Binärdateien (PDF muss Florian hochladen)
- git push aus der Sitzung nicht möglich; Schreiben nur über Connector; Prüfsumme nach Push vergleichen
- Calendly ist aus der Arbeitsumgebung gesperrt; Test nur im Browser von Florian
Korrektur offen (Florian, Kommentar im CV 2026-11-28): EnBW = Betrieb des eSignature-Services (Adobe Sign war schon eingeführt) + Einführung ShareFlex (Portal Systems) in mehreren Abteilungen (Datenmigration, Metadaten, Stammdatenlisten); KEIN eigener Aufbau eines SharePoint-DMS -> EnBW-Text auf / und /de/ anpassen
Top-3-Backlog nächster Lauf:
0. EnBW-Text auf Website korrigieren (siehe oben), vor allem anderen
1. Nach CV-Freigabe: PDF (DE + EN) in Assets/Documents, Hero-Link je Sprache anpassen
2. Qualifikationen "+4/+7 Jahre" aktualisieren (seit 2019 = 7+ Jahre Beratung) passend zum neuen CV
3. Inline-CSS nach main.css; OG-Bild 1200x630; danach Ruhelauf
```

LAUF 2 – 2026-11-28: #8 Telefonnummer entfernt, Aufsichtsbehörde aktualisiert; #9 Zertifizierungen, PMP im Hero, neue Calendly-URL.
LAUF 1 – 2026-11-28: #6 Timeline vertikal/neueste zuerst, Entra ID; #7 /de/ mit hreflang, Sprachlink, Footer-Überlauf 360 px behoben. Lighthouse 100/100/100/100.
