"""English texts. For legal notice and privacy policy the German version is binding."""

CODE = "en"
LANGNAME = "English"
MAIL = "mobile_bumbles_6z@icloud.com"
ISSUES = "https://github.com/BrandoCZ/nas-get/issues"
CONTACT = (f'Phone: <a href="tel:+4915678518844">+49 1567 8518844</a><br>'
           f'Email: <a href="mailto:{MAIL}">{MAIL}</a>')
ADDRESS = "Dominik Kunze<br>Straßburger Str. 6<br>10405 Berlin<br>Germany"

SLUGS = {
    "index": "index.html", "connect": "connect-synology.html", "add": "send-torrent-magnet-to-nas.html",
    "dsget": "ds-get-alternative.html", "support": "support.html", "releases": "releases.html",
    "upcoming": "upcoming.html", "privacy": "privacy.html", "legal": "legal.html",
}
NAV = {
    "index": "Home", "connect": "Connect your NAS", "add": "Torrent and magnet", "dsget": "DS get alternative",
    "support": "Support", "releases": "Releases", "upcoming": "Upcoming", "privacy": "Privacy",
    "legal": "Legal notice",
}
UI = {
    "mainmenu": "Main menu", "language": "Language", "choose": "Choose language: English", "openmenu": "Open menu",
    "footgroups": ("App", "Help", "Legal"),
    "trademarks": "NAS Get is an independent app and is not affiliated with Synology. Synology, DiskStation, Download "
                  "Station and QuickConnect are trademarks of Synology Inc. Apple, iPhone, iPad and App Store are "
                  "trademarks of Apple Inc., registered in the U.S. and other countries.",
}

HOME = {
    "h1": "Your downloads.<br>On your NAS.",
    "lead": "Control the Download Station on your Synology NAS from iPhone and iPad: watch downloads, add links and "
            "torrents, fetch files. Free, no ads, no tracking.",
    "soon": "Coming soon to the App Store", "note": "Free · no ads",
    "alt1": "Download list with progress, speed and time left on iPhone",
    "alt2": "Adding a new download by link or magnet",
    "pills": ["Free", "No ads", "No tracking", "QuickConnect", "iPhone and iPad"],
    "screens_title": "One app for iPhone and iPad",
    "screens_sub": "Your NAS does the downloading, you keep an eye on it, at home and away.",
    "cards": [
        {"device": "iphone", "title": "Everything at a glance",
         "text": "Progress, speed and time left. Pause, resume and remove with a swipe.",
         "shots": [("iphone-downloads", "Download list on iPhone"),
                   ("iphone-add", "Add a link or magnet and choose the folder"),
                   ("iphone-files", "Shared folders of the NAS")]},
        {"device": "ipad", "title": "A table on iPad",
         "text": "Downloads across the full width with fixed columns, files with a folder column beside them.",
         "shots": [("ipad-downloads", "Downloads as a table on iPad"), ("ipad-files", "Files of the NAS on iPad")]},
    ],
    "steps_title": "Get started in three steps",
    "steps": [
        ("Connect your NAS", "With your QuickConnect ID, an address or the search on your home network. "
                             '<a href="connect-synology.html">Guide</a>'),
        ("Add a download", "Link, magnet or .torrent file, straight from Safari via Share. "
                           '<a href="send-torrent-magnet-to-nas.html">How it works</a>'),
        ("Fetch your files", "Browse finished files on the NAS and load them to your iPhone or iPad."),
    ],
    "requirement": "You need a Synology NAS with DSM 7 and the Download Station package. Without a NAS you can try the "
                   "app with sample data.",
    "features_title": "What the app does",
    "features": [
        "View, filter, sort, pause, resume and remove downloads",
        "Add by web link, magnet link or .torrent file",
        "Share extension for Safari and Files, drag and drop on iPad",
        "Search with the search modules of your Download Station",
        "Browse and download files on the NAS",
        "Connect via QuickConnect, DDNS or on your home network, always encrypted",
        "Two-factor sign-in",
        "Demo with sample data, no NAS needed",
        "English and German",
    ],
    "guides_title": "Guides",
    "questions_title": "Questions and feedback",
    "questions": 'Find answers on the <a href="support.html">support page</a>.',
}

FAQ = [
    ("What do I need to use NAS Get?",
     "A Synology NAS with DSM 7 and the Download Station package, and a user account that may use Download Station. "
     "For browsing files the account also needs access to File Station."),
    ("Does the app work with QuickConnect?",
     "Yes. Enter your QuickConnect ID instead of an address. The app tries your home network first, then a direct "
     "connection, and finally Synology’s relay."),
    ("Can I try the app without a NAS?",
     "Yes, with “Try without a NAS” on the sign-in screen. You see sample data and nothing is connected."),
    ("Are my credentials sent anywhere?",
     "Only to your own NAS. They are stored in your device’s Keychain. The developer receives no data."),
    ("Why do I see a certificate warning?",
     "Your NAS uses a self-signed certificate. Compare the fingerprint and confirm it only if it is your NAS. A valid "
     "certificate is better; DSM can set one up for free with Let’s Encrypt."),
    ("Does the app come with torrents or search sources?",
     "No. NAS Get only controls the Download Station on your NAS. You decide which search modules are active there. "
     "Only download what you are allowed to."),
    ("What does the app cost?", "NAS Get is free and has no ads."),
]

PAGES = {
    "index": {
        "title": "NAS Get – Synology Download Station for iPhone and iPad",
        "description": "App for Synology Download Station: manage downloads, add torrents and magnet links, with "
                       "QuickConnect. Free, no ads, no tracking.",
        "h1": "NAS Get",
    },
    "connect": {
        "title": "Connect iPhone to Synology: QuickConnect, DDNS, local network",
        "description": "How to connect your Synology Download Station to iPhone and iPad with a QuickConnect ID, a "
                       "DDNS address or on your home network.",
        "h1": "Connect your Synology NAS to iPhone and iPad",
        "body": """<p>NAS Get connects to your NAS in three ways. All of them are encrypted (HTTPS).</p>
<h2>1. QuickConnect: the easiest way</h2>
<ol>
<li>In DSM open Control Panel, then External Access and QuickConnect.</li>
<li>Turn on QuickConnect and note your ID.</li>
<li>In the app enter just the ID, plus user name and password.</li>
</ol>
<p>If only Synology’s relay can reach your NAS, loading large files can be slow.</p>
<h2>2. Your own address (DDNS)</h2>
<p>If you have an address such as mynas.synology.me, enter it, with a port if needed (the default is 5001). The port
must be reachable from outside.</p>
<h2>3. On your home network</h2>
<p>The app searches your Wi-Fi for the NAS and suggests the address. iOS asks for access to the local network. A name
on your home network ends in .local, for example mynas.local.</p>
<h2>If it does not work</h2>
<ul>
<li>Is the Download Station package installed, and may your user use it?</li>
<li>With two-factor sign-in the app asks for the code.</li>
<li>After several wrong passwords DSM blocks your address for a while.</li>
</ul>
<p><a href="send-torrent-magnet-to-nas.html">Next: send a torrent or magnet link to your NAS</a></p>
""",
    },
    "add": {
        "title": "Send a torrent or magnet link from iPhone to Synology NAS",
        "description": "Send magnet links, .torrent files or web links from iPhone and iPad to Synology Download "
                       "Station, straight from Safari via Share.",
        "h1": "Send a torrent or magnet link from iPhone to your NAS",
        "body": """<p>Your NAS does the downloading, the iPhone only hands over the job. You do not need to be on the
same Wi-Fi.</p>
<h2>From Safari or another app</h2>
<ol>
<li>Touch and hold the link and choose Share.</li>
<li>Choose NAS Get.</li>
<li>Check the destination folder and tap Add.</li>
</ol>
<h2>.torrent file</h2>
<p>In the Files app share the file to NAS Get or choose Open With. On iPad you can also drag it into the app.</p>
<h2>In the app</h2>
<p>Tap the plus, paste one or more links (one per line) and choose the folder. Supported are http, https, ftp and
magnet links.</p>
<p>Only download content you are allowed to, for example Linux images or your own files.</p>
<p><a href="connect-synology.html">Not connected yet? Connect your NAS</a></p>
""",
    },
    "dsget": {
        "title": "DS get alternative for iPhone and iPad – NAS Get",
        "description": "DS get cannot be found in the App Store. NAS Get controls your Synology Download Station on "
                       "current iPhones and iPads.",
        "h1": "An alternative to DS get",
        "body": """<p>Many people look for “DS get”, Synology’s former app for Download Station. It cannot be found in
the App Store (as of December 2026). NAS Get is an independent app for the same job, newly built for current iPhones
and iPads.</p>
<h2>What you can do</h2>
<ul>
<li>View, pause, resume and remove downloads</li>
<li>Add links, magnet links and .torrent files, also via Share</li>
<li>Search with the search modules of your Download Station</li>
<li>Load finished files from the NAS</li>
<li>Connect from anywhere with QuickConnect or DDNS</li>
</ul>
<h2>What you need</h2>
<p>DSM 7 and the Download Station package. Nothing extra has to be installed on the NAS.</p>
<p><a href="connect-synology.html">How to connect your NAS</a></p>
""",
    },
    "support": {
        "title": "Support and frequently asked questions – NAS Get",
        "description": "Help for NAS Get: questions about QuickConnect, certificates and Download Station, report bugs "
                       "and suggest features.",
        "h1": "Support and feedback",
        "body": f"""<h2>Report a bug or suggest something</h2>
<p>The quickest way is <a href="{ISSUES}/new/choose">GitHub Issues</a> (you need a free GitHub account). Please do
<strong>not post passwords, your NAS address or QuickConnect ID, or personal data</strong> there, because issues are
public.</p>
<p>Or send an email to <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<h2>Frequently asked questions</h2>
""",
    },
    "releases": {
        "title": "Releases and what is new – NAS Get",
        "description": "What each version of NAS Get for Synology Download Station on iPhone and iPad has brought.",
        "h1": "Releases",
        "body": """<h2>Version 1.0 (in preparation)</h2>
<ul>
<li>View and control downloads, as a table on iPad</li>
<li>Add links, magnet links and .torrent files, share extension</li>
<li>Search, load files from the NAS</li>
<li>QuickConnect, DDNS and home network, two-factor sign-in</li>
<li>Demo without a NAS</li>
</ul>
""",
    },
    "upcoming": {
        "title": "What is planned next – NAS Get",
        "description": "Ideas for coming versions of NAS Get, without fixed dates. You can suggest features "
                       "directly.",
        "h1": "Upcoming",
        "body": f"""<p>Ideas, without promise or date:</p>
<ul>
<li>Home Screen widgets</li>
<li>A notice when a download finishes</li>
<li>Several NAS in one app</li>
</ul>
<p>Missing something? <a href="{ISSUES}/new/choose">Suggest it</a>.</p>
""",
    },
    "privacy": {
        "title": "Privacy policy – NAS Get",
        "description": "NAS Get collects no data and has no server of its own. What the app stores and when it asks "
                       "Synology.",
        "h1": "Privacy policy",
        "body": f"""<p>Last updated: December 10, 2026. This is a courtesy translation; the German version is the legally
binding text.</p>
<h2>In short</h2>
<p>NAS Get collects <strong>no personal data</strong> and sends <strong>nothing to the developer</strong>. The app only
connects to the NAS you name. Only if you use <strong>QuickConnect</strong> does it send a request to Synology for
this. There is no advertising, tracking, analytics or third-party library.</p>
<h2>1. Controller</h2>
<p>{ADDRESS}<br>{CONTACT}</p>
<h2>2. What the app stores on your device</h2>
<ul>
<li><strong>In the Keychain:</strong> address, user name and password of your NAS; with two-factor sign-in the device
token from DSM; with a self-signed certificate its fingerprint; with QuickConnect the route found last and an
identifier by which the app recognizes your NAS.</li>
<li><strong>In the app:</strong> settings such as default folder and sorting, and the search history.</li>
<li><strong>Downloaded files</strong> in the app’s folder, visible in the Files app.</li>
</ul>
<p>Signing out in Settings removes the credentials. Sign out before deleting the app, because iOS may keep Keychain
entries after deletion.</p>
<h2>3. Connection to your NAS</h2>
<p>The app talks to your NAS over an encrypted connection (HTTPS). User name, password, the two-factor code if any, and
your requests (links, files, search terms) go to <em>your</em> NAS. Download Station passes search terms on to the
search modules you have enabled on the NAS. You, or the operator of your NAS, are responsible for it; the developer has
no access.</p>
<h3>QuickConnect</h3>
<p>If you enter a QuickConnect ID, the app asks Synology (servers under quickconnect.to) for the route to your NAS.
Synology receives the ID and sees your IP address and the technical details that come with any internet request. The
request contains neither user name nor password. Depending on the network, the encrypted connection runs through
Synology’s servers (relay). <a href="https://www.synology.com/en-global/company/legal/privacy">Synology’s privacy
statement</a> applies. Without a QuickConnect ID the app requests nothing from Synology.</p>
<h3>Search on the home network</h3>
<p>On the sign-in screen the app looks for your NAS in the local network (Bonjour) and asks the devices found for their
address without any sign-in data. Nothing is sent to the developer or third parties.</p>
<h2>4. Demo</h2>
<p>In the demo the app shows sample data. No connection to a NAS is made.</p>
<h2>5. Apple (App Store, TestFlight)</h2>
<p>When you download via the App Store or TestFlight, and for crash reports you share with Apple, Apple processes data
under its own responsibility. If you have agreed in iOS to share data with app developers, the developer receives
aggregated statistics and crash reports from Apple without names or contact details, to find errors (Art. 6(1)(f)
GDPR).</p>
<h2>6. This website, GitHub and email</h2>
<p>These pages are provided through <strong>GitHub Pages</strong> (GitHub Inc., Microsoft). When you visit them GitHub
processes technically necessary data such as your IP address (Art. 6(1)(f) GDPR). GitHub also processes data in the
USA; the transfer relies on the EU-US Data Privacy Framework (Art. 45 GDPR). See
<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub’s privacy
statement</a>.</p>
<p>Posts on <a href="{ISSUES}">GitHub Issues</a> are public, including your user name. Please post no personal data or
credentials there.</p>
<p>If you email or call, I use your details only to settle your request and delete them afterwards (Art. 6(1)(f)
GDPR). Email is received and stored through Apple iCloud Mail.</p>
<h2>7. Your rights</h2>
<p>You have the right of access, rectification, erasure, restriction, data portability and
<strong>objection</strong> where data is processed on the basis of legitimate interests (Art. 21 GDPR). An informal
message to the email address above is enough. You may also complain to a supervisory authority, for example the Berlin
Commissioner for Data Protection and Freedom of Information.</p>
""",
    },
    "legal": {
        "title": "Legal notice – NAS Get",
        "description": "Legal notice of NAS Get: provider and contact for the app for Synology Download Station on "
                       "iPhone and iPad.",
        "h1": "Legal notice",
        "body": f"""<p>Information pursuant to § 5 DDG (German Digital Services Act). The German version is the legally
binding text.</p>
<p>{ADDRESS}</p>
<h2>Contact</h2>
<p>{CONTACT}<br>Feedback and bugs: <a href="{ISSUES}/new/choose">GitHub Issues</a></p>
<h2>Liability for content and links</h2>
<p>The contents of these pages are created with care. However, no guarantee can be given for accuracy, completeness or
timeliness. The operators of linked sites are solely responsible for their content.</p>
<h2>Trademarks</h2>
<p>NAS Get is an independent app and is neither made, supported nor reviewed by Synology Inc. Synology, DiskStation,
Download Station and QuickConnect are trademarks of Synology Inc.</p>
""",
    },
}
