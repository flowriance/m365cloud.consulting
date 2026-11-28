#!/usr/bin/env python3
"""Passt Assets/Sites/Datenschutz.html an den tatsaechlichen Stand der Website an:
 - entfernt die Abschnitte "Webdesign Einleitung" und "Font Awesome" (nicht mehr im Einsatz)
 - entfernt die zwei von adsimple.at nachgeladenen Grafiken samt Einleitungssaetzen
 - ergaenzt einen Abschnitt "Calendly" (Terminbuchung, Laden erst nach Klick)
Aus dem Repo-Root ausfuehren:  python3 patch_datenschutz.py   (mehrfach ausfuehrbar)
Hinweis: Der Calendly-Text ist ein Vorschlag und keine Rechtsberatung."""
import pathlib, re, sys

p = pathlib.Path("Assets/Sites/Datenschutz.html")
if not p.exists():
    sys.exit("Datenschutz.html nicht gefunden - bitte aus dem Repo-Root starten")
t = p.read_text(encoding="utf-8")
if 'id="calendly"' in t:
    sys.exit("bereits angepasst, nichts zu tun")

n = len(t)
# 1) Abschnitte Webdesign + Font Awesome (von <h2 webdesign> bis vor <h2 schlusswort>)
t, c1 = re.subn(r'<h2 id="webdesign-einleitung".*?(?=<h2 id="schlusswort")', "@@CALENDLY@@\n", t, flags=re.S)
# 2) Grafiken von adsimple.at samt Einleitungssaetzen
t, c2 = re.subn(r'<p>Die folgende Grafik zeigt eine m[^\n]*</p>\s*<p>\s*<img[^>]*adsimple\.at[^>]*/>\s*</p>', "", t)
t, c3 = re.subn(r'<p>Ein Bild sagt mehr als tausend Worte[^\n]*</p>\s*<p>\s*<img[^>]*adsimple\.at[^>]*/>\s*</p>', "", t)
# 3) Inhaltsverzeichnis
t, c4 = re.subn(r'<a href="#webdesign-einleitung">Webdesign Einleitung</a>', '<a href="#calendly">Calendly</a>', t)
t, c5 = re.subn(r'\s*<li>\s*<a href="#font-awesome-datenschutzerklaerung">.*?</li>', "", t, flags=re.S)

CAL = """<h2 id="calendly" class="adsimple-312541852">Calendly</h2>
<!-- Textvorschlag, keine Rechtsberatung: bitte vor Veroeffentlichung pruefen (ggf. Datenschutzbeauftragte/r oder Anwalt) -->
<p>Auf unserer Website können Sie über den Button „Book a 30-minute call“ bzw. „Book a time slot“ einen Gesprächstermin buchen. Dafür verwenden wir den Terminplanungsdienst Calendly. Dienstanbieter ist Calendly LLC, USA (Anschrift siehe Datenschutzerklärung von Calendly).</p>
<p><strong>Wann werden Daten übertragen?</strong> Beim bloßen Aufruf unserer Website werden keine Daten an Calendly übertragen. Die Calendly-Dateien (Skript und Stylesheet von assets.calendly.com) werden erst nachgeladen, wenn Sie auf einen der Buchungs-Buttons klicken. Ab diesem Zeitpunkt wird Ihre IP-Adresse an Calendly übermittelt, und es können technische Daten wie Browsertyp, Gerät und Zeitpunkt des Zugriffs verarbeitet werden. Calendly kann dabei Cookies oder ähnliche Technologien einsetzen.</p>
<p><strong>Welche Daten verarbeitet Calendly bei einer Buchung?</strong> Wenn Sie einen Termin buchen, geben Sie selbst Daten ein, in der Regel Name, E-Mail-Adresse, den gewählten Termin und optional weitere Angaben. Diese Daten verwenden wir ausschließlich, um den Termin mit Ihnen zu vereinbaren und durchzuführen.</p>
<p><strong>Rechtsgrundlage:</strong> Die Verarbeitung bei einer Terminbuchung erfolgt zur Durchführung vorvertraglicher Maßnahmen auf Ihre Anfrage (Art. 6 Abs. 1 lit. b DSGVO) sowie aufgrund unseres berechtigten Interesses an einer einfachen Terminvereinbarung (Art. 6 Abs. 1 lit. f DSGVO). Soweit Cookies oder ähnliche Technologien auf Ihrem Endgerät gespeichert oder ausgelesen werden, geschieht dies nur nach Ihrem aktiven Klick auf den Buchungs-Button, also mit Ihrer Einwilligung (Art. 6 Abs. 1 lit. a DSGVO, § 25 TDDDG).</p>
<p><strong>Drittlandübermittlung:</strong> Calendly verarbeitet Daten auch in den USA. Soweit erforderlich, stützt sich die Übermittlung auf Standardvertragsklauseln (Art. 46 Abs. 2 DSGVO) bzw. auf einen Angemessenheitsbeschluss, sofern Calendly unter dem EU-US Data Privacy Framework zertifiziert ist. Es kann nicht ausgeschlossen werden, dass US-Behörden auf Daten zugreifen.</p>
<p><strong>Speicherdauer:</strong> Wir speichern Ihre Buchungsdaten nur so lange, wie es für die Terminvereinbarung und eine anschließende Kommunikation erforderlich ist. Für die Speicherdauer bei Calendly gilt deren Datenschutzerklärung.</p>
<p><strong>Alternative:</strong> Wenn Sie Calendly nicht nutzen möchten, schreiben Sie uns einfach eine E-Mail an <a href="mailto:florian.zimmermann@m365cloud.consulting">florian.zimmermann@m365cloud.consulting</a>.</p>
<p>Mehr Informationen finden Sie in der Datenschutzerklärung von Calendly unter <a href="https://calendly.com/privacy" target="_blank" rel="noopener noreferrer">https://calendly.com/privacy</a>.</p>
"""
t = t.replace("@@CALENDLY@@", CAL)
p.write_text(t, encoding="utf-8")
print(f"Abschnitte ersetzt: {c1}, Grafiken entfernt: {c2 + c3}/2, Inhaltsverzeichnis: {c4}+{c5}")
print(f"Datei: {n} -> {len(t)} Zeichen")
