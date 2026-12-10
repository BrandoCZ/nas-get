"""Deutsche Texte (Quellsprache). Impressum und Datenschutz in dieser Sprache sind verbindlich."""

CODE = "de"
LANGNAME = "Deutsch"
MAIL = "mobile_bumbles_6z@icloud.com"
ISSUES = "https://github.com/BrandoCZ/nas-get/issues"
CONTACT = (f'Telefon: <a href="tel:+4915678518844">+49 1567 8518844</a><br>'
           f'E-Mail: <a href="mailto:{MAIL}">{MAIL}</a>')
ADDRESS = "Dominik Kunze<br>Straßburger Str. 6<br>10405 Berlin<br>Deutschland"

SLUGS = {
    "index": "index.html", "connect": "synology-verbinden.html", "add": "torrent-magnet-zum-nas.html",
    "dsget": "ds-get-alternative.html", "support": "support.html", "releases": "versionen.html",
    "upcoming": "demnaechst.html", "privacy": "datenschutz.html", "legal": "impressum.html",
}
NAV = {
    "index": "Start", "connect": "NAS verbinden", "add": "Torrent und Magnet", "dsget": "DS get Alternative",
    "support": "Support", "releases": "Versionen", "upcoming": "Demnächst", "privacy": "Datenschutz",
    "legal": "Impressum",
}
UI = {
    "mainmenu": "Hauptmenü", "language": "Sprache", "choose": "Sprache wählen: Deutsch", "openmenu": "Menü öffnen",
    "footgroups": ("App", "Hilfe", "Rechtliches"),
    "trademarks": "NAS Get ist eine unabhängige App und steht in keiner Verbindung zu Synology. Synology, "
                  "DiskStation, Download Station und QuickConnect sind Marken der Synology Inc. Apple, iPhone, iPad "
                  "und App Store sind Marken der Apple Inc., eingetragen in den USA und weiteren Ländern.",
}

HOME = {
    "h1": "Deine Downloads.<br>Auf deinem NAS.",
    "lead": "Steuere die Download Station deines Synology-NAS vom iPhone und iPad: Downloads ansehen, Links und "
            "Torrents hinzufügen, Dateien holen. Kostenlos, ohne Werbung, ohne Tracking.",
    "soon": "Bald im App Store", "note": "Kostenlos · ohne Werbung",
    "alt1": "Downloadliste mit Fortschritt, Tempo und Restzeit auf dem iPhone",
    "alt2": "Neuen Download per Link oder Magnet hinzufügen",
    "pills": ["Kostenlos", "Ohne Werbung", "Ohne Tracking", "Mit QuickConnect", "iPhone und iPad"],
    "screens_title": "Eine App für iPhone und iPad",
    "screens_sub": "Dein NAS lädt, du behältst den Überblick, zu Hause und unterwegs.",
    "cards": [
        {"device": "iphone", "title": "Alles auf einen Blick",
         "text": "Fortschritt, Tempo und Restzeit. Pausieren, fortsetzen und entfernen mit einem Wisch.",
         "shots": [("iphone-downloads", "Downloadliste auf dem iPhone"),
                   ("iphone-add", "Link oder Magnet hinzufügen und Zielordner wählen"),
                   ("iphone-files", "Freigaben des NAS in der Dateiansicht")]},
        {"device": "ipad", "title": "Auf dem iPad als Tabelle",
         "text": "Downloads über die volle Breite mit festen Spalten, Dateien mit Ordnerspalte daneben.",
         "shots": [("ipad-downloads", "Downloads als Tabelle auf dem iPad"),
                   ("ipad-files", "Dateien des NAS auf dem iPad")]},
    ],
    "steps_title": "In drei Schritten loslegen",
    "steps": [
        ("NAS verbinden", "Per QuickConnect-ID, Adresse oder Suche im Heimnetz. "
                          '<a href="synology-verbinden.html">Anleitung</a>'),
        ("Download hinzufügen", "Link, Magnet oder .torrent-Datei, direkt aus Safari über „Teilen“. "
                                '<a href="torrent-magnet-zum-nas.html">So geht es</a>'),
        ("Dateien holen", "Fertiges auf dem NAS ansehen und aufs iPhone oder iPad laden."),
    ],
    "requirement": "Du brauchst ein Synology-NAS mit DSM 7 und dem Paket Download Station. Ohne NAS kannst du die App "
                   "mit Beispieldaten ausprobieren.",
    "features_title": "Das kann die App",
    "features": [
        "Downloads ansehen, filtern, sortieren, pausieren, fortsetzen und entfernen",
        "Hinzufügen per Web-Link, Magnet-Link oder .torrent-Datei",
        "Teilen-Erweiterung für Safari und Dateien, auf dem iPad auch Ziehen und Ablegen",
        "Suche mit den Suchmodulen deiner Download Station",
        "Dateien auf dem NAS ansehen und herunterladen",
        "Verbindung per QuickConnect, DDNS oder im Heimnetz, immer verschlüsselt",
        "Zwei-Faktor-Anmeldung",
        "Demo mit Beispieldaten, ganz ohne NAS",
        "Deutsch und Englisch",
    ],
    "guides_title": "Anleitungen",
    "questions_title": "Fragen und Feedback",
    "questions": 'Antworten findest du im <a href="support.html">Support</a>.',
}

FAQ = [
    ("Was brauche ich, um NAS Get zu nutzen?",
     "Ein Synology-NAS mit DSM 7 und dem Paket Download Station sowie ein Benutzerkonto, das die Download Station "
     "verwenden darf. Für die Dateiansicht braucht das Konto auch Zugriff auf File Station."),
    ("Funktioniert die App mit QuickConnect?",
     "Ja. Gib statt der Adresse deine QuickConnect-ID ein. Die App sucht zuerst den Weg im Heimnetz, dann den "
     "direkten und zuletzt das Relay von Synology."),
    ("Kann ich die App ohne NAS ausprobieren?",
     "Ja, mit „Ohne NAS ausprobieren“ auf dem Anmeldebildschirm. Du siehst dann Beispieldaten, es wird nichts "
     "verbunden."),
    ("Werden meine Zugangsdaten irgendwohin gesendet?",
     "Nur an dein eigenes NAS. Sie liegen im Schlüsselbund deines Geräts. Der Entwickler erhält keine Daten."),
    ("Warum erscheint eine Warnung zum Zertifikat?",
     "Dein NAS nutzt dann ein selbst signiertes Zertifikat. Vergleiche den Fingerabdruck und bestätige ihn nur, wenn "
     "es dein NAS ist. Besser ist ein gültiges Zertifikat, das DSM kostenlos über Let’s Encrypt einrichtet."),
    ("Liefert die App Torrents oder Suchquellen mit?",
     "Nein. NAS Get steuert nur die Download Station auf deinem NAS. Welche Suchmodule dort aktiv sind, legst du "
     "selbst fest. Lade nur, was du laden darfst."),
    ("Was kostet die App?", "NAS Get ist kostenlos und ohne Werbung."),
]

PAGES = {
    "index": {
        "title": "NAS Get – Synology Download Station auf iPhone und iPad",
        "description": "App für die Synology Download Station: Downloads steuern, Torrent und Magnet hinzufügen, "
                       "mit QuickConnect. Kostenlos, ohne Werbung und Tracking.",
        "h1": "NAS Get",
    },
    "connect": {
        "title": "Synology mit iPhone verbinden: QuickConnect, DDNS, Heimnetz",
        "description": "So verbindest du die Download Station deines Synology-NAS mit iPhone und iPad: per "
                       "QuickConnect-ID, DDNS-Adresse oder im Heimnetz.",
        "h1": "Synology-NAS mit iPhone und iPad verbinden",
        "body": """<p>NAS Get verbindet sich auf drei Wegen mit deinem NAS. Alle sind verschlüsselt (HTTPS).</p>
<h2>1. QuickConnect: der einfachste Weg</h2>
<ol>
<li>Öffne in DSM die Systemsteuerung, dann „Externer Zugriff“ und „QuickConnect“.</li>
<li>Schalte QuickConnect ein und merke dir die ID.</li>
<li>Trage in der App nur die ID ein, dazu Benutzername und Passwort.</li>
</ol>
<p>Ist die Verbindung nur über das Relay von Synology möglich, kann das Laden großer Dateien langsam sein.</p>
<h2>2. Eigene Adresse (DDNS)</h2>
<p>Hast du eine Adresse wie meinenas.synology.me, trage sie ein, bei Bedarf mit Port (Standard ist 5001). Der Port
muss von außen erreichbar sein.</p>
<h2>3. Im Heimnetz</h2>
<p>Die App sucht dein NAS im WLAN und schlägt die Adresse vor. iOS fragt dabei nach dem Zugriff auf das lokale
Netzwerk. Ein Name im Heimnetz endet auf .local, zum Beispiel meinenas.local.</p>
<h2>Wenn es nicht klappt</h2>
<ul>
<li>Ist das Paket Download Station installiert und darf dein Benutzer es verwenden?</li>
<li>Bei Zwei-Faktor-Anmeldung fragt die App nach dem Code.</li>
<li>Nach mehreren falschen Passwörtern sperrt DSM die Adresse für eine Weile.</li>
</ul>
<p><a href="torrent-magnet-zum-nas.html">Weiter: Torrent und Magnet-Link ans NAS senden</a></p>
""",
    },
    "add": {
        "title": "Torrent und Magnet-Link vom iPhone ans Synology-NAS senden",
        "description": "Magnet-Link, .torrent-Datei oder Web-Link vom iPhone und iPad an die Synology Download Station "
                       "senden, auch direkt aus Safari über Teilen.",
        "h1": "Torrent und Magnet-Link vom iPhone ans NAS senden",
        "body": """<p>Dein NAS lädt selbst, das iPhone gibt nur den Auftrag. Du musst nicht im selben WLAN sein.</p>
<h2>Aus Safari oder einer anderen App</h2>
<ol>
<li>Halte den Link gedrückt und wähle „Teilen“.</li>
<li>Wähle NAS Get.</li>
<li>Prüfe den Zielordner und tippe auf „Hinzufügen“.</li>
</ol>
<h2>.torrent-Datei</h2>
<p>Öffne die Datei in der App Dateien, teile sie an NAS Get oder wähle „Öffnen mit“. Auf dem iPad kannst du sie auch
in die App ziehen.</p>
<h2>In der App</h2>
<p>Tippe auf das Plus, füge einen oder mehrere Links ein (ein Link pro Zeile) und wähle den Zielordner. Unterstützt
werden http, https, ftp und Magnet-Links.</p>
<p>Lade nur Inhalte, die du laden darfst, zum Beispiel Linux-Abbilder oder eigene Dateien.</p>
<p><a href="synology-verbinden.html">Noch nicht verbunden? So verbindest du dein NAS</a></p>
""",
    },
    "dsget": {
        "title": "DS get Alternative für iPhone und iPad – NAS Get",
        "description": "DS get ist nicht im App Store zu finden. NAS Get steuert die Download Station deines "
                       "Synology-NAS auf aktuellem iPhone und iPad.",
        "h1": "Eine Alternative zu DS get",
        "body": """<p>Viele suchen nach „DS get“, Synologys früherer App für die Download Station. Im App Store ist sie
nicht zu finden (Stand Dezember 2026). NAS Get ist eine unabhängige App für dieselbe Aufgabe, neu gebaut für aktuelle
iPhones und iPads.</p>
<h2>Was du damit erledigst</h2>
<ul>
<li>Downloads ansehen, pausieren, fortsetzen und entfernen</li>
<li>Links, Magnet-Links und .torrent-Dateien hinzufügen, auch über „Teilen“</li>
<li>Mit den Suchmodulen deiner Download Station suchen</li>
<li>Fertige Dateien vom NAS laden</li>
<li>Von unterwegs per QuickConnect oder DDNS verbinden</li>
</ul>
<h2>Was du brauchst</h2>
<p>DSM 7 und das Paket Download Station. Am NAS selbst musst du nichts Zusätzliches installieren.</p>
<p><a href="synology-verbinden.html">So verbindest du dein NAS</a></p>
""",
    },
    "support": {
        "title": "Support und häufige Fragen – NAS Get",
        "description": "Hilfe zu NAS Get: häufige Fragen zu QuickConnect, Zertifikaten und Download Station, Fehler "
                       "melden und Wünsche vorschlagen.",
        "h1": "Support und Feedback",
        "body": f"""<h2>Fehler melden oder etwas vorschlagen</h2>
<p>Am schnellsten geht es über <a href="{ISSUES}/new/choose">GitHub Issues</a> (dafür brauchst du ein kostenloses
GitHub-Konto). Bitte schreibe dort <strong>keine Passwörter, keine Adresse oder QuickConnect-ID deines NAS und keine
persönlichen Daten</strong>, denn Issues sind öffentlich.</p>
<p>Oder schreibe eine E-Mail an <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<h2>Häufige Fragen</h2>
""",
    },
    "releases": {
        "title": "Versionen und Neuerungen – NAS Get",
        "description": "Was jede Version von NAS Get für die Synology Download Station auf iPhone und iPad "
                       "gebracht hat.",
        "h1": "Versionen",
        "body": """<h2>Version 1.0 (in Vorbereitung)</h2>
<ul>
<li>Downloads ansehen und steuern, auf dem iPad als Tabelle</li>
<li>Links, Magnet-Links und .torrent-Dateien hinzufügen, Teilen-Erweiterung</li>
<li>Suche, Dateien vom NAS laden</li>
<li>QuickConnect, DDNS und Heimnetz, Zwei-Faktor-Anmeldung</li>
<li>Demo ohne NAS</li>
</ul>
""",
    },
    "upcoming": {
        "title": "Was als Nächstes geplant ist – NAS Get",
        "description": "Ideen für kommende Versionen von NAS Get. Wünsche kannst du direkt vorschlagen, "
                       "ohne feste Termine.",
        "h1": "Demnächst",
        "body": f"""<p>Ideen, ohne Zusage und ohne Termin:</p>
<ul>
<li>Widgets für den Home-Bildschirm</li>
<li>Hinweis, wenn ein Download fertig ist</li>
<li>Mehrere NAS in einer App</li>
</ul>
<p>Fehlt dir etwas? <a href="{ISSUES}/new/choose">Schlage es vor</a>.</p>
""",
    },
    "privacy": {
        "title": "Datenschutzerklärung – NAS Get",
        "description": "NAS Get erhebt keine Daten und hat keinen eigenen Server. Was die App speichert und wann sie "
                       "bei Synology anfragt.",
        "h1": "Datenschutzerklärung",
        "body": f"""<p>Stand: 10. Dezember 2026</p>
<h2>Kurz gesagt</h2>
<p>NAS Get erhebt <strong>keine personenbezogenen Daten</strong> und sendet <strong>nichts an den Entwickler</strong>.
Die App verbindet sich nur mit dem NAS, das du selbst angibst. Nur wenn du <strong>QuickConnect</strong> nutzt, fragt
sie dafür bei Synology an. Es gibt keine Werbung, kein Tracking, keine Statistik und keine fremden
Programmbibliotheken.</p>
<h2>1. Verantwortlicher</h2>
<p>{ADDRESS}<br>{CONTACT}</p>
<h2>2. Was die App auf deinem Gerät speichert</h2>
<ul>
<li><strong>Im Schlüsselbund:</strong> Adresse, Benutzername und Passwort deines NAS, bei Zwei-Faktor-Anmeldung das
Gerätemerkmal von DSM, bei selbst signiertem Zertifikat dessen Fingerabdruck, bei QuickConnect der zuletzt gefundene
Weg und eine Kennung, an der die App dein NAS wiedererkennt.</li>
<li><strong>In der App:</strong> Einstellungen wie Standardordner und Sortierung und der Suchverlauf.</li>
<li><strong>Heruntergeladene Dateien</strong> im Ordner der App, sichtbar in der App Dateien.</li>
</ul>
<p>Beim Abmelden in den Einstellungen werden die Zugangsdaten entfernt. Melde dich ab, bevor du die App löschst, denn
iOS kann Einträge im Schlüsselbund auch nach dem Löschen behalten.</p>
<h2>3. Verbindung zu deinem NAS</h2>
<p>Die App spricht verschlüsselt (HTTPS) mit deinem NAS. Dabei gehen Benutzername, Passwort, gegebenenfalls der
Zwei-Faktor-Code sowie deine Aufträge (Links, Dateien, Suchbegriffe) an <em>dein</em> NAS. Suchbegriffe gibt die
Download Station an die Suchmodule weiter, die du auf dem NAS aktiviert hast. Für dein NAS bist du bzw. dessen
Betreiber verantwortlich; der Entwickler hat darauf keinen Zugriff.</p>
<h3>QuickConnect</h3>
<p>Gibst du eine QuickConnect-ID ein, fragt die App bei Synology (Server unter quickconnect.to) nach dem Weg zu deinem
NAS. Synology erhält die ID und sieht deine IP-Adresse und die bei Internetanfragen üblichen technischen Angaben. Die
Anfrage enthält weder Benutzername noch Passwort. Je nach Netz läuft die verschlüsselte Verbindung über Server von
Synology (Relay). Es gilt die <a href="https://www.synology.com/de-de/company/legal/privacy">Datenschutzerklärung von
Synology</a>. Ohne QuickConnect-ID fragt die App nichts bei Synology an.</p>
<h3>Suche im Heimnetz</h3>
<p>Auf dem Anmeldebildschirm sucht die App im lokalen Netzwerk (Bonjour) nach deinem NAS und fragt gefundene Geräte
ohne Anmeldedaten nach ihrer Adresse. Dabei wird nichts an den Entwickler oder an Dritte gesendet.</p>
<h2>4. Demo</h2>
<p>In der Demo zeigt die App Beispieldaten. Es findet keine Verbindung zu einem NAS statt.</p>
<h2>5. Apple (App Store, TestFlight)</h2>
<p>Beim Herunterladen über den App Store oder TestFlight und bei Absturzberichten, die du mit Apple teilst, verarbeitet
Apple Daten in eigener Verantwortung. Wenn du in iOS der Weitergabe an App-Entwickler zugestimmt hast, erhält der
Entwickler von Apple zusammengefasste Statistiken und Absturzberichte ohne Namen und Kontaktdaten, um Fehler zu finden
(Art. 6 Abs. 1 lit. f DSGVO).</p>
<h2>6. Diese Webseite, GitHub und E-Mail</h2>
<p>Diese Seiten werden über <strong>GitHub Pages</strong> bereitgestellt (GitHub Inc., Microsoft). Beim Aufruf
verarbeitet GitHub technisch notwendige Daten wie deine IP-Adresse (Art. 6 Abs. 1 lit. f DSGVO). GitHub verarbeitet
Daten auch in den USA; die Übermittlung stützt sich auf das EU-US Data Privacy Framework (Art. 45 DSGVO). Mehr in der
<a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement">Datenschutzerklärung
von GitHub</a>.</p>
<p>Beiträge auf <a href="{ISSUES}">GitHub Issues</a> sind samt Benutzername öffentlich. Bitte schreibe dort keine
persönlichen Daten oder Zugangsdaten.</p>
<p>Schreibst du eine E-Mail oder rufst an, nutze ich deine Angaben nur, um dein Anliegen zu klären, und lösche sie
danach (Art. 6 Abs. 1 lit. f DSGVO). E-Mails werden über iCloud Mail von Apple empfangen und gespeichert.</p>
<h2>7. Deine Rechte</h2>
<p>Du hast das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung, Datenübertragbarkeit und
<strong>Widerspruch</strong>, soweit Daten auf Grundlage berechtigter Interessen verarbeitet werden (Art. 21 DSGVO).
Eine formlose Nachricht an die E-Mail-Adresse oben genügt. Du kannst dich außerdem bei einer Aufsichtsbehörde
beschweren, zum Beispiel bei der Berliner Beauftragten für Datenschutz und Informationsfreiheit.</p>
""",
    },
    "legal": {
        "title": "Impressum – NAS Get",
        "description": "Impressum von NAS Get: Anbieter und Kontakt zur App für die Synology Download Station auf "
                       "iPhone und iPad.",
        "h1": "Impressum",
        "body": f"""<p>Angaben gemäß § 5 DDG</p>
<p>{ADDRESS}</p>
<h2>Kontakt</h2>
<p>{CONTACT}<br>Feedback und Fehler: <a href="{ISSUES}/new/choose">GitHub Issues</a></p>
<h2>Haftung für Inhalte und Links</h2>
<p>Die Inhalte dieser Seiten werden mit Sorgfalt erstellt. Für Richtigkeit, Vollständigkeit und Aktualität kann jedoch
keine Gewähr übernommen werden. Für Inhalte verlinkter Seiten sind ausschließlich deren Betreiber verantwortlich.</p>
<h2>Hinweis zu Marken</h2>
<p>NAS Get ist eine unabhängige App und wird weder von Synology Inc. hergestellt noch unterstützt oder geprüft.
Synology, DiskStation, Download Station und QuickConnect sind Marken der Synology Inc.</p>
""",
    },
}
