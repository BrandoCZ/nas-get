#!/usr/bin/env python3
"""Erzeugt die HTML-Seiten in docs/ aus den Texten in texte_de.py und texte_en.py."""
import html
import json
import pathlib

import texte_de
import texte_en

ROOT = pathlib.Path(__file__).resolve().parent.parent / "docs"
BASE = "https://brandocz.github.io/nas-get/"
REPO = "https://github.com/BrandoCZ/nas-get"
NAME = "NAS Get"
LANGS = {"de": texte_de, "en": texte_en}
ORDER = ["index", "connect", "add", "dsget", "support", "releases", "upcoming", "privacy", "legal"]

CHEVRON = ('<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" '
           'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>')
CHECK = ('<svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><path d="M4.5 10.5l3.5 3.5 7.5-8" '
         'fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
MENU = ('<svg class="iconopen" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
        '<svg class="iconclose" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>')


def path(lang, key):
    """Pfad einer Seite relativ zu docs/."""
    name = LANGS[lang].SLUGS[key]
    return name if lang == "de" else f"{lang}/{name}"


def url(lang, key):
    target = path(lang, key)
    return BASE + ("" if target == "index.html" else target)


def rel(from_lang, to):
    return to if from_lang == "de" else "../" + to


def attr(text):
    return html.escape(text, quote=True)


def head(lang, key, page, jsonld):
    t = LANGS[lang]
    title, desc = attr(page["title"]), attr(page["description"])
    alternates = "".join(f'<link rel="alternate" hreflang="{code}" href="{url(code, key)}">' for code in LANGS)
    alternates += f'<link rel="alternate" hreflang="x-default" href="{url("en", key)}">'
    data = "".join(f'<script type="application/ld+json">{json.dumps(item, ensure_ascii=False)}</script>' for item in jsonld)
    preload = (f'<link rel="preload" as="image" href="{rel(lang, f"screens/{lang}/iphone-downloads.jpg")}" '
               'fetchpriority="high">') if key == "index" else ""
    return (
        f'<!doctype html>\n<html lang="{t.CODE}"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
        '<meta name="theme-color" content="#0c7387">\n'
        f'<title>{title}</title><link rel="stylesheet" href="{rel(lang, "style.css")}">'
        f'<link rel="icon" type="image/png" href="{rel(lang, "favicon.png")}">'
        f'<link rel="apple-touch-icon" href="{rel(lang, "apple-touch-icon.png")}">'
        f'<link rel="canonical" href="{url(lang, key)}">{alternates}'
        f'<meta name="description" content="{desc}">'
        f'<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">'
        f'<meta property="og:type" content="website"><meta property="og:url" content="{url(lang, key)}">'
        f'<meta property="og:site_name" content="{NAME}"><meta property="og:image" content="{BASE}share-{lang}.jpg">'
        '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="514">'
        f'<meta name="twitter:card" content="summary_large_image">{data}{preload}</head>\n'
    )


def header(lang, key):
    t = LANGS[lang]
    own = lambda k: pathlib.PurePosixPath(t.SLUGS[k]).name
    links = [(own(k), t.NAV[k]) for k in ("support", "privacy", "legal", "releases", "upcoming")]

    def lang_links(long=False):
        out = ""
        for code, other in LANGS.items():
            current = ' aria-current="true"' if code == lang else ""
            label = f'{other.LANGNAME}<span class="code">{code.upper()}</span>' if long else code.upper()
            out += f'<li><a href="{rel(lang, path(code, key))}" hreflang="{code}" lang="{code}"{current}>{label}</a></li>'
        return out

    nav = "".join(f'<li><a href="{href}">{label}</a></li>' for href, label in links)
    popup = "".join(f'<li><a href="{href}">{label}{CHEVRON}</a></li>' for href, label in links)
    return (
        f'<header class="sitehead"><a class="brand" href="{own("index")}">'
        f'<img src="{rel(lang, "apple-touch-icon.png")}" width="40" height="40" alt=""><span>{NAME}</span></a>\n'
        f'<nav class="mainnav" aria-label="{t.UI["mainmenu"]}"><ul class="navlinks">{nav}</ul>'
        f'<ul class="lang-inline" aria-label="{t.UI["language"]}">{lang_links()}</ul>'
        f'<details class="lang-pop"><summary aria-label="{t.UI["choose"]}">{lang.upper()}</summary>'
        f'<ul>{lang_links(long=True)}</ul></details>'
        f'<details class="menu-pop"><summary aria-label="{t.UI["openmenu"]}">{MENU}</summary>'
        f'<div class="menu-panel"><ul class="links">{popup}</ul><p class="langhead">{t.UI["language"].upper()}</p>'
        f'<ul class="chips">{lang_links()}</ul></div></details></nav></header>'
    )


def footer(lang):
    t = LANGS[lang]
    groups = ""
    for title, keys in zip(t.UI["footgroups"], (("index", "connect", "add", "dsget"),
                                                ("support", "releases", "upcoming"), ("privacy", "legal"))):
        items = "".join(f'<li><a href="{t.SLUGS[k].split("/")[-1]}">{t.NAV[k]}</a></li>' for k in keys)
        groups += f'<details class="fg" open><summary>{title}</summary><ul>{items}</ul></details>'
    return (
        f'<footer class="sitefoot"><div class="foot-top"><div class="foot-in">{groups}</div></div>'
        f'<div class="foot-bottom"><div class="foot-in"><div class="foot-row"><span>© 2026 {NAME}</span>'
        f'<span class="foot-icons"><a href="{REPO}/issues/new/choose">GitHub Issues</a></span></div><hr>'
        f'<p class="foot-legal">{t.UI["trademarks"]}</p></div></div></footer>'
        f'<script src="{rel(lang, "nav.js")}" defer></script></body></html>\n'
    )


def home(lang):
    t = LANGS[lang]
    h = t.HOME
    shot = lambda name, w, hgt, alt, extra="": (
        f'<img src="{rel(lang, f"screens/{lang}/{name}.jpg")}" width="{w}" height="{hgt}" alt="{attr(alt)}" {extra}>')
    pills = "".join(f"<li>{CHECK}{p}</li>" for p in h["pills"])
    cards = ""
    for card in h["cards"]:
        device = card["device"]
        size = (300, 650) if device == "iphone" else (750, 1000)
        images = "".join(shot(name, *size, alt, 'loading="lazy"') for name, alt in card["shots"])
        cards += (f'<article class="devcard"><div class="devtext"><span class="devlabel">{device.upper()}</span>'
                  f'<h3>{card["title"]}</h3><p>{card["text"]}</p></div><div class="shots shots-{device}">{images}'
                  '</div></article>')
    steps = "".join(f'<li><span class="num">{i}</span><h3>{title}</h3><p>{text}</p></li>'
                    for i, (title, text) in enumerate(h["steps"], 1))
    features = "".join(f"<li>{f}</li>" for f in h["features"])
    guides = "".join(f'<li><a href="{t.SLUGS[k].split("/")[-1]}">{t.PAGES[k]["h1"]}</a></li>'
                     for k in ("connect", "add", "dsget"))
    return (
        f'<body><div class="heroband homeA"><div class="hero-inner">\n{header(lang, "index")}\n'
        '<section class="herogrid" aria-labelledby="hero-title"><div class="herotext" style="--chars:17">'
        f'<h1 id="hero-title">{h["h1"]}</h1><p class="lead">{h["lead"]}</p>'
        f'<p class="getit"><span class="soon">{h["soon"]}</span><span class="note">{h["note"]}</span></p></div>'
        f'<div class="heroshots">{shot("iphone-downloads", 600, 1300, h["alt1"], "fetchpriority=\"high\" decoding=\"async\"")}'
        f'{shot("iphone-add", 600, 1300, h["alt2"], "decoding=\"async\"")}</div></section></div>\n'
        f'<div class="herostrip"><ul class="pills">{pills}</ul></div></div>\n<main class="home">\n'
        f'<section class="threescreens" id="features"><h2>{h["screens_title"]}</h2><p class="sub">{h["screens_sub"]}</p>'
        f'{cards}</section>\n<section class="steps"><h2>{h["steps_title"]}</h2><ol>{steps}</ol>'
        f'<p class="req">{h["requirement"]}</p></section>\n'
        f'<section class="desc"><div><h2>{h["features_title"]}</h2><ul class="featlist">{features}</ul></div>'
        f'<div><h2>{h["guides_title"]}</h2><ul class="guidelist">{guides}</ul><h2>{h["questions_title"]}</h2>'
        f'<p>{h["questions"]}</p></div></section>\n</main>'
    )


def app_data(lang):
    page = LANGS[lang].PAGES["index"]
    return {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": NAME,
            "applicationCategory": "UtilitiesApplication", "operatingSystem": "iOS, iPadOS",
            "description": page["description"], "inLanguage": lang, "url": url(lang, "index"),
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}}


def faq_data(lang):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in LANGS[lang].FAQ]}


def render(lang, key):
    t = LANGS[lang]
    page = t.PAGES[key]
    if key == "index":
        return head(lang, key, page, [app_data(lang)]) + home(lang) + footer(lang)
    body = page.get("body", "")
    jsonld = []
    if key == "support":
        body += "".join(f"<h3>{q}</h3>\n<p>{a}</p>\n" for q, a in t.FAQ)
        jsonld = [faq_data(lang)]
    return (
        head(lang, key, page, jsonld)
        + f'<body><div class="heroband slim"><div class="hero-inner">\n{header(lang, key)}\n</div></div>\n'
        + f'<main>\n<h1>{page["h1"]}</h1>\n{body}</main>\n' + footer(lang)
    )


def not_found():
    return (
        '<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>404 – {NAME}</title><meta name="description" content="Page not found. Go to the start page of {NAME}, '
        'the app for Synology Download Station on iPhone and iPad."><meta name="robots" content="noindex">'
        '<link rel="stylesheet" href="/nas-get/style.css"><link rel="icon" type="image/png" href="/nas-get/favicon.png">'
        '</head>\n<body><main>\n<h1>404</h1>\n<p>This page does not exist. · Diese Seite gibt es nicht.</p>\n'
        '<p><a href="/nas-get/en/index.html">English</a> · <a href="/nas-get/index.html">Deutsch</a></p>\n'
        '</main></body></html>\n'
    )


def main():
    urls = []
    for lang in LANGS:
        for key in ORDER:
            target = ROOT / path(lang, key)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(render(lang, key), encoding="utf-8")
            urls.append(url(lang, key))
    (ROOT / "404.html").write_text(not_found(), encoding="utf-8")
    entries = "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{entries}</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8")
    print(f"{len(urls)} Seiten erzeugt.")


if __name__ == "__main__":
    main()
