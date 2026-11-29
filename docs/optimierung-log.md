# Optimierungs-Log m365cloud.consulting

Neueste Version oben. Ältere Läufe je eine Zeile.

```
LAUF 7 – 2026-11-29 – Design-Feinschliff (Auftrag Florian)
PRs: #24 design-feinschliff, #25 abschluss-footer, #26 zertifikat-badges gemergt; keine offenen PRs
Erledigt (#24 nur main.css; #25 main.css + Termin/Footer-Markup EN/DE):
- Leistungs-Kacheln ohne Hover/Zeiger (wirkten klickbar); Raster mit gleich hohen Kacheln, Text volle Breite
- Alle Abschnitte bündig an derselben linken Kante (Qualifikationen/Technologien vorher 10 px versetzt)
- Berufserfahrung volle Inhaltsbreite statt 760 px zentriert; Karten-Schatten/Abstände wie übrige Karten
- LinkedIn-Button ruhig wie CV-Button (vorher LinkedIn-Blau, konkurrierte mit dem einzigen Primär-Button)
- Name im Hero exakt zentriert (vorher 40 px Rand rechts); Termin-Abschnitt linksbündig wie der Rest
- Mobil: Inhalte linksbündig statt zentriert, Logo neben Titel, Firmenzeile kleiner als Rollentitel
- #25: Termin-Abschnitt als leicht getöntes Abschluss-Panel (+ Verfügbarkeit, E-Mail-Alternative, Link teal-700 5,88:1);
  Footer einzeilig: Name/Rolle/Ort links, E-Mail · LinkedIn · Datenschutz · Impressum rechts, mobil gestapelt
- #26: offizielle Badges (Credly-PNG von Florian -> WebP 128 px, je ~6 KB, Assets/Pictures/Badges/) statt Jahreszahl;
  abgelaufene in Graustufen + Hinweis "expired/abgelaufen" (4,94:1); Badges dekorativ (alt="")
Messwerte: /, /de/, Impressum, Datenschutz mobil + desktop 100/100/100/100, TBT 0 (Ausreißer = Messrauschen)
check_rules 0/0; CSS valide; 390/1280 px ohne Querscroll
Umfang: 6 Abschnitte, 3 Hero-Buttons (unverändert)
Gilt weiter:
- Nicht klickbare Elemente ohne Hover-Effekt; genau ein farbiger Primär-Button je Bildschirm
- Alle Abschnitte gleiche Breite und linke Kante; Inhalte linksbündig (Ausnahme: Hero)
- Zertifikats-Badges nur lokal (kein Credly-Einbau); abgelaufene grau mit Hinweis
- Zertifikatsdaten nur aus Microsoft Learn; aktive zuerst; hasCredential nur gültige
- Inline-CSS bleibt im <head>; interne Dateien nie ausliefern; Log bleibt im Repo
- CV DE mit Foto/EN ohne; Calendly nur Link; keine Kundennamen; keine Telefonnummer
Verworfen: Inline-CSS nach main.css; Calendly-Popup; Hover-Timeline; Sprachumleitung;
  Hover-Effekt auf Info-Kacheln; LinkedIn-Markenblau im Hero
Offene [NEED]: keine
Fallstricke: Connector löscht keine Branches, schreibt keine Binärdateien; rubygems gesperrt;
  große Dateien (main.css ~28 KB, Datenschutz ~38 KB) nur gebündelt pushen
Backlog:
1. Ab 09/2027: M365 Admin Expert zu "abgelaufen", aus hasCredential nehmen
2. main.css aufräumen (doppelte Regeln, !important-Blöcke) – nur bei nächstem CSS-Anlass
3. Sonst Ruhelauf; nächster Lauf nach neuen Fakten (Referenzen, Selbstständigkeit, USt-ID)
```

LAUF 6 – 2026-11-29: Ruhelauf; #20/#21 Datenschutz gekürzt (TDDDG, Telefon/Formulare, Auswertung); #22 Zertifikate laut Microsoft Learn, neue CV-PDFs.
LAUF 5 – 2026-11-29: #15 interne Dateien per exclude nicht ausgeliefert; #16 Impressum 1 H1; #18 Statistik-Satz gestrichen, Hilfsskripte gelöscht.
LAUF 4 – 2026-11-28: #12 CV-Buttons auf neue PDFs, EnBW-Text (eSignature, ShareFlex); #13 altes Portfolio-PDF gelöscht, Jahre 5+/8+.
LAUF 3 – 2026-11-28: #10 Calendly als Link statt Popup (Flackern), Zertifikatsdaten laut Verlängerungen, CV DE/EN als Docs + PDFs.
LAUF 2 – 2026-11-28: #8 Telefonnummer entfernt, Aufsichtsbehörde aktualisiert; #9 Zertifizierungen, PMP im Hero, neue Calendly-URL.
LAUF 1 – 2026-11-28: #6 Timeline vertikal/neueste zuerst, Entra ID; #7 /de/ mit hreflang, Sprachlink, Footer-Überlauf 360 px behoben. Lighthouse 100/100/100/100.
