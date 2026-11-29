# Optimierungs-Log m365cloud.consulting

Neueste Version oben. Ältere Läufe je eine Zeile.

```
LAUF 6 – 2026-11-29 – Ruhelauf Startseiten; Nachtrag Datenschutz (N15)
PRs: #19 Log, #20 datenschutz-kuerzen gemergt; alte Branches von Florian gelöscht (N14 erledigt)
Geprüft:
- Repo = Live; check_rules 0 Fehler/0 Hinweise; Log/Tests 404; keine Cookies, kein Storage, kein Drittanbieter-Code
- Lighthouse / und /de/: mobil 100/100/100/100, desktop 100/100/100/100, TBT 0 (einmal 27 ms Messrauschen, Wiederholung 0)
- Layout 390/1280 px ohne Querscroll; Wörter über Falz EN 57/67
Rollen (1-10): Vermittler 9, IT-Leiter 7, SEO/KI 8, UX/A11y 9, Texter 7, Datenschutz 8
  Schwächen: IT-Leiter ohne belegbare Fallbeispiele (Fakten fehlen); Datenschutz.html veraltet (§ 15 TMG, Cookies, Telefon, Formulare)
Umfang: 6 Abschnitte, 3 Hero-Buttons (unverändert); Weglassen: Startseite nichts, Datenschutz ~12 KB unzutreffender Text (Vorschlag N15)
Entscheidungen, die weiter gelten:
- Inline-CSS (Skip-Link, Sprachlink, Footer) bleibt im <head>: kein Besuchernutzen, inline ist schneller
- Interne Dateien nie ausliefern; Log bleibt im Repo; CV DE mit Foto/EN ohne; Calendly nur Link
- Keine Kundennamen ohne Freigabe; keine Telefonnummer; Zertifikate mit Gültigkeitszeitraum
Verworfen: Inline-CSS nach main.css verschieben (s. o.); Calendly-Popup/Widget; Hover-Timeline;
  Sprachumleitung; Rechtstexte ohne Freigabe umschreiben
Offene [NEED]:
- N5 Zertifikate werden erneuert -> neue Gültigkeitsdaten von Florian abwarten
- N15 Datenschutz kürzen – Ja (Florian) -> #20: Cookie-Teil = Kurztext § 25 TDDDG, Telefon/Formulare raus,
  Kommunikation nur E-Mail, Meta-Description; 49 -> 38 KB; Lighthouse 100/100/100/100
- N16 Datenschutz/Webhosting: "Anonyme Auswertung des Zugriffsverhaltens" streichen (keine eigene Statistik, wie N12)? – Vorschlag
Fallstricke: Connector kann keine Branches löschen und keine Binärdateien schreiben; rubygems gesperrt -> live prüfen;
  Datenschutz.html ~38 KB nur gebündelt pushen
Top-3-Backlog nächster Lauf:
1. Nach N5: Zertifikatsdaten EN/DE, JSON-LD, CV
2. OG-Bild 1200x630, falls Florian eines hochlädt
3. Sonst Ruhelauf; nächster Lauf frühestens nach Zertifikatsbestätigung
```

LAUF 5 – 2026-11-29: #15 interne Dateien per exclude nicht ausgeliefert; #16 Impressum 1 H1; #18 Statistik-Satz gestrichen, Hilfsskripte gelöscht.
LAUF 4 – 2026-11-28: #12 CV-Buttons auf neue PDFs, EnBW-Text (eSignature, ShareFlex); #13 altes Portfolio-PDF gelöscht, Jahre 5+/8+.
LAUF 3 – 2026-11-28: #10 Calendly als Link statt Popup (Flackern), Zertifikatsdaten laut Verlängerungen, CV DE/EN als Docs + PDFs.
LAUF 2 – 2026-11-28: #8 Telefonnummer entfernt, Aufsichtsbehörde aktualisiert; #9 Zertifizierungen, PMP im Hero, neue Calendly-URL.
LAUF 1 – 2026-11-28: #6 Timeline vertikal/neueste zuerst, Entra ID; #7 /de/ mit hreflang, Sprachlink, Footer-Überlauf 360 px behoben. Lighthouse 100/100/100/100.
