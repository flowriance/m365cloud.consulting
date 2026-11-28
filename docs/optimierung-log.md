# Optimierungs-Log m365cloud.consulting

Neueste Version oben. Ältere Läufe je eine Zeile.

```
LAUF 1 – 2026-11-28
PRs: #4, #5 gemergt (vor Lauf 1). #6 erfahrung-sichtbar gemergt. #7 deutsch gemergt
Erledigt:
- Timeline auf allen Breiten vertikal, neueste Station zuerst (vorher Desktop: Inhalte nur per Hover)
- Timeline: tabindex an <li>, Dauer-Pulse, Füll-Labels, Inline-Styles entfernt; main.css -4 KB
- "Azure Active Directory" -> "Microsoft Entra ID (formerly Azure AD)"; twitter:card summary
- /de/ (deutsche Startseite) + hreflang en/de/x-default + Sitemap-Alternates + Sprachlink oben rechts
- Footer-E-Mail lief bei 360 px über (11 px) -> overflow-wrap (inline im <head>)
- .gitignore: Eintrag index.html entfernt; tests/check_rules.py prüft de/index.html streng
Messwerte lokal (Lighthouse 12.8.2), / und /de/: mobil 100/100/100/100, desktop 100/100/100/100, TBT 0, CLS 0
Rollen (1-10) vorher->nachher: Vermittler 6->8, IT-Leiter 6->6, SEO/KI 7->8, UX/A11y 8->9, Texter 6->7, Datenschutz 8->8
Seitenumfang: 5 Abschnitte, 3 Hero-Buttons, Wörter über Falz EN 49/59, DE 36/46 (390/1280 px)
Entscheidungen, die weiter gelten:
- Timeline vertikal, neueste zuerst; keine Hover-only-Inhalte; keine Endlos-Animationen
- Hero-Reihenfolge per CSS: Gespräch (primär), CV, LinkedIn
- DE-Buttons kurz ("Gespräch buchen", "Lebenslauf (PDF, EN)", "LinkedIn-Profil"), einzeilig ab 360 px
- Sprachlink statt Sprachweiche: kein Redirect, kein JS, EN bleibt x-default
- Sprachlink-/Footer-CSS inline im <head>; beim nächsten main.css-Paket dorthin verschieben
- EN- und DE-Seite inhaltlich synchron halten (jede Textänderung in beiden Dateien)
Verworfen (nicht erneut vorschlagen):
- Horizontale Timeline mit Hover-Popups (verbirgt Inhalte)
- Automatische Sprachumleitung per Browser-Sprache (JS/Redirect, schlecht für Crawler)
Offene [NEED]:
- N1 CV-PDF nennt 3 Microsoft-Zertifikate, Vorgabe sagt "keine Zertifikate" – offen
- N2 CV-PDF veraltet (ohne EnBW, ohne Verfügbarkeit) – offen
- N3 Calendly-URL enthält alten Namen "florian-christof" – offen
- N4 Telefonnummer in Datenschutz.html (tel-Link ungültig); Nummer öffentlich gewollt? – offen
Neue Fakten von Florian: keine
Fallstricke:
- GitHub-Connector kann keine Workflow-Dateien schreiben (tests/qualitaet.yml liegt nicht in .github/workflows)
- git push aus der Sitzung nicht möglich (GitHub-Konto nicht verknüpft); Schreiben nur über Connector
- Große Dateien über Connector: Prüfsumme (git blob sha) nach Push vergleichen
Top-3-Backlog nächster Lauf:
1. Nach Antwort zu N1/N2: CV-PDF aktualisieren bzw. Zertifikate als Vertrauenssignal zeigen
2. Datenschutz.html: tel-Link korrigieren (nach N4); Impressum 5x H1 ordnen
3. OG-Bild 1200x630 (EN/DE); danach Ruhelauf
```
