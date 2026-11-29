# Optimierungs-Log m365cloud.consulting

Neueste Version oben. Ältere Läufe je eine Zeile.

```
LAUF 8 – 2026-11-29 – Portfolio rund: Website = Lebenslauf (Auftrag Florian)
PRs: #27 portfolio-rund, #28 logos-entfernen, #29 icons-vorschaubild gemergt; keine offenen PRs
Erledigt (EN/DE):
- Fakten an freigegebenen CV angeglichen: MHP "(Senior) Consultant Digital Workplace" (statt Specialist,
  "Led the transformation" entfernt); B.Sc. Applied Computer Science / Angewandte Informatik; Exam 70-339
- Erfahrung je Station 3-4 belegte Punkte aus CV (EnBW, BR inkl. Referenz "sehr gut" bis "gut" + Folgeauftrag, MHP)
- Leistungs-Kacheln mit konkretem Beleg je Kachel ("zum Beispiel ...")
- Abschnitt Qualifikationen/Technologien entfernt; Jahre als Zeile im Hero: 7+ Beratung (vorher 5+), 8+ IT-Entwicklung
- #29: Linien-Icons (Inline-SVG, Türkis auf getönter Kachel) in den 6 Leistungs-Kacheln; Vorschaubild für geteilte
  Links 1200x630 EN/DE (JPG ~60 KB, Assets/Pictures/Social/), og:image:* + twitter summary_large_image
Messwerte: / und /de/ mobil + desktop 100/100/100/100, TBT 0; check_rules 0/0; HTML/CSS valide
Umfang: 5 Abschnitte (vorher 6), 3 Hero-Buttons; Wörter über Falz EN 66/81
Vorschaubild bei Textänderung (z. B. Verfügbarkeit) neu erzeugen; Florian lädt die JPGs hoch
Gilt weiter:
- Website-Fakten nur aus dem freigegebenen CV; jede CV-Änderung auch auf EN/DE nachziehen
- Nicht klickbare Elemente ohne Hover; genau ein farbiger Primär-Button je Bildschirm
- Alle Abschnitte gleiche Breite und Kante; linksbündig (Ausnahme: Hero)
- Zertifikats-Badges lokal; abgelaufene grau mit Hinweis; Daten nur aus Microsoft Learn
- Inline-CSS bleibt im <head>; interne Dateien nie ausliefern; Log bleibt im Repo
- CV DE mit Foto/EN ohne; Calendly nur Link; keine Kundennamen; keine Telefonnummer
Verworfen: Inline-CSS nach main.css; Calendly-Popup; Hover-Timeline; Sprachumleitung;
  Hover auf Info-Kacheln; LinkedIn-Markenblau; eigener Technologien-Abschnitt (zu allgemein);
  Firmenlogos (fremde Marken), Icons an Überschriften/Stichpunkten, Stockfotos
Offene [NEED]:
- N19 Ungenutzte Logos löschen – Ja (Florian) -> gelöscht (#28)
Neue Fakten von Florian: Beratung 7+ Jahre (seit 10/2019)
Fallstricke: Connector löscht keine Branches, schreibt keine Binärdateien; rubygems gesperrt;
  große Dateien (main.css ~30 KB, Datenschutz ~38 KB) nur gebündelt pushen
Backlog:
1. Ab 09/2027: M365 Admin Expert zu "abgelaufen" (Badge grau), aus hasCredential nehmen
2. main.css aufräumen (doppelte Regeln, !important-Blöcke) – nur bei nächstem CSS-Anlass
3. Sonst Ruhelauf; nächster Lauf nach neuen Fakten (Referenzen, Selbstständigkeit, USt-ID)
```

LAUF 7 – 2026-11-29: Design-Feinschliff #24 (Kacheln ohne Hover, einheitliche Kante, LinkedIn ruhig); #25 Termin-Panel + Footer; #26 Zertifikats-Badges.
LAUF 6 – 2026-11-29: Ruhelauf; #20/#21 Datenschutz gekürzt (TDDDG, Telefon/Formulare, Auswertung); #22 Zertifikate laut Microsoft Learn, neue CV-PDFs.
LAUF 5 – 2026-11-29: #15 interne Dateien per exclude nicht ausgeliefert; #16 Impressum 1 H1; #18 Statistik-Satz gestrichen, Hilfsskripte gelöscht.
LAUF 4 – 2026-11-28: #12 CV-Buttons auf neue PDFs, EnBW-Text (eSignature, ShareFlex); #13 altes Portfolio-PDF gelöscht, Jahre 5+/8+.
LAUF 3 – 2026-11-28: #10 Calendly als Link statt Popup (Flackern), Zertifikatsdaten laut Verlängerungen, CV DE/EN als Docs + PDFs.
LAUF 2 – 2026-11-28: #8 Telefonnummer entfernt, Aufsichtsbehörde aktualisiert; #9 Zertifizierungen, PMP im Hero, neue Calendly-URL.
LAUF 1 – 2026-11-28: #6 Timeline vertikal/neueste zuerst, Entra ID; #7 /de/ mit hreflang, Sprachlink, Footer-Überlauf 360 px behoben. Lighthouse 100/100/100/100.
