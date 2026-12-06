#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Jana laman Mr Absorber: index.html, artikel/, 404.html, llms.txt, sitemap.xml, robots.txt,
site.webmanifest — semuanya daripada tools/data.py & tools/articles.py.

    python3 tools/build.py
"""
import json, os, re, sys
from html import escape as E
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(__file__))
from data import *          # noqa
from articles import ARTICLES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = "assets/img/"
DIMS = {  # lebar 960 → tinggi (diukur selepas optimumkan)
    "hero": 720, "pasukan-pasir-mas": 720, "cawangan-kota-bharu": 1280, "axia-proexpert": 1280,
    "chassis-road-simulator": 1280, "axia-suspension-set": 1280, "booth-expo": 719, "cawangan-nns-autocare": 407,
    # Snapshot daripada video (resolusi asal video; fail "-960" = saiz asal, tidak dibesarkan)
    "cawangan-pengkalan-chepa": (576, 675), "chassis-simulator-pengkalan-chepa": (464, 832),
    "dinding-pameran-absorber": (576, 1024), "full-checking-bawah-kereta": (464, 832),
    "juruteknik-bay-2": (576, 1024), "perbandingan-absorber": (576, 686), "roda-atas-simulator": (576, 675),
    "semakan-enjin": (464, 832), "pemilik-mohd-nazri": 1280, "servis-aircond-mesin": (576, 984), "set-proexpert-myvi": (576, 1024),
}
def dim(n):  # (lebar, tinggi) fail "-960"
    v = DIMS[n]; return v if isinstance(v, tuple) else (960, v)
def dim480(n):  # (lebar, tinggi) fail "-480"
    w, h = dim(n); return (480, round(h * 480 / w)) if w > 480 else (w, h)
def srcset(n, prefix="", big=False):
    w, _ = dim(n)
    s = (f"{prefix}{IMG}{n}-480.webp 480w, " if w > 480 else "") + f"{prefix}{IMG}{n}-960.webp {w}w"
    return s + (f", {prefix}{IMG}{n}-1600.webp 1600w" if big else "")
def figure(n, cap, prefix):  # gambar dalam artikel
    w, h = dim(n)
    return (f'<figure class="fig"><img src="{prefix}{IMG}{n}-960.webp" width="{w}" height="{h}" alt="{E(cap)}" loading="lazy">'
            f'<figcaption>{E(cap)}</figcaption></figure>')

def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)
    print("  ✓", rel, f"({len(text.encode()) // 1024} KB)")

def tel(num):  # "60177947866" -> "+60177947866"
    return "+" + num

def wa(num, msg=DEFAULT_MSG):
    return f"https://wa.me/{num}?text={quote(msg)}"

def maps(q): return "https://www.google.com/maps/search/?api=1&query=" + quote(q)
def maps_embed(q): return "https://www.google.com/maps?q=" + quote(q) + "&z=15&output=embed"
def waze(q): return "https://waze.com/ul?q=" + quote(q) + "&navigate=yes"

def ld(obj):
    s = json.dumps(obj, ensure_ascii=False, indent=1)
    json.loads(s)
    return s.replace("</", "<\\/")

# ---------------------------------------------------------------- ikon
ICONS = """<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="i-wa" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.8-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></symbol>
  <symbol id="i-pin" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7Zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5Z"/></symbol>
  <symbol id="i-phone" viewBox="0 0 24 24"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1Z"/></symbol>
  <symbol id="i-shock" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" d="M12 2v3M9 5h6M10 5v5h4V5M8 10h8v4H8zM12 14v2M9 16l6 1.2M9 18.4l6 1.2M9 20.8 12 21.4M12 21.4V22"/></symbol>
  <symbol id="i-gear" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" d="M12 8.5a3.5 3.5 0 1 0 0 7 3.5 3.5 0 0 0 0-7Zm7.4 5 1.6 1.2-2 3.4-1.9-.7a7.6 7.6 0 0 1-2 1.2L14.8 21h-4l-.3-2a7.6 7.6 0 0 1-2-1.2l-1.9.7-2-3.4 1.6-1.2a7.6 7.6 0 0 1 0-2.4L4.6 9.3l2-3.4 1.9.7a7.6 7.6 0 0 1 2-1.2l.3-2.4h4l.3 2.4a7.6 7.6 0 0 1 2 1.2l1.9-.7 2 3.4-1.6 1.2a7.6 7.6 0 0 1 0 2.4Z"/></symbol>
  <symbol id="i-oil" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round" d="M3 9h3l2-2h5l2 2h3l3-2v2l-4 7H5a2 2 0 0 1-2-2V9Zm3-2V5m0 0H4m2 0h2M20 18.5a1.5 1.5 0 1 1-3 0c0-1 1.5-3 1.5-3s1.5 2 1.5 3Z"/></symbol>
  <symbol id="i-snow" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" d="M12 2v20M4.2 6.5l15.6 11M4.2 17.5l15.6-11M9.5 3.5 12 5.5l2.5-2M9.5 20.5 12 18.5l2.5 2"/></symbol>
  <symbol id="i-scan" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" d="M3 8V5a2 2 0 0 1 2-2h3m8 0h3a2 2 0 0 1 2 2v3m0 8v3a2 2 0 0 1-2 2h-3M8 21H5a2 2 0 0 1-2-2v-3m4-4h2l1.5-3 3 6 1.5-3h2"/></symbol>
  <symbol id="i-fb" viewBox="0 0 24 24"><path fill="currentColor" d="M13.5 21.9v-7.4h2.5l.4-2.9h-2.9V9.8c0-.8.2-1.4 1.4-1.4h1.6V5.8a20 20 0 0 0-2.3-.1c-2.2 0-3.8 1.4-3.8 3.9v2H8v2.9h2.4v7.4a10 10 0 1 1 3.1 0Z"/></symbol>
  <symbol id="i-ig" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.8" d="M7.5 2.9h9a4.6 4.6 0 0 1 4.6 4.6v9a4.6 4.6 0 0 1-4.6 4.6h-9a4.6 4.6 0 0 1-4.6-4.6v-9a4.6 4.6 0 0 1 4.6-4.6Z"/><circle cx="12" cy="12" r="4.1" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.4" cy="6.6" r="1.2" fill="currentColor"/></symbol>
  <symbol id="i-tt" viewBox="0 0 24 24"><path fill="currentColor" d="M16.6 2h-3.3v13.4a2.9 2.9 0 1 1-2.9-2.9c.3 0 .6 0 .9.1V9.2a6.3 6.3 0 1 0 5.3 6.2V8.6a8 8 0 0 0 4.7 1.5V6.8a4.7 4.7 0 0 1-4.7-4.8Z"/></symbol>
  <symbol id="i-box" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" d="m12 2 9 5v10l-9 5-9-5V7l9-5Zm0 10 9-5M12 12v10M12 12 3 7m4.5-2.5 9 5"/></symbol>
</svg>"""

FONTS = "https://fonts.googleapis.com/css2?family=Exo+2:wght@600;700;800&family=Manrope:wght@400;500;600;700;800&family=Rajdhani:wght@600;700&display=swap"

def head(title, desc, path, prefix, og_img="assets/img/og-image.jpg", og_type="website", jsonld="", extra="", preload=""):
    url = SITE + path
    return f"""<!doctype html>
<html lang="ms">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#0b1730">
<meta name="robots" content="index, follow, max-image-preview:large">
<script>document.documentElement.classList.add('js');try{{if(location.hash||/[?&]nocover/.test(location.search)||sessionStorage.getItem('ma-cover'))document.documentElement.classList.add('cover-seen')}}catch(e){{document.documentElement.classList.add('cover-seen')}}</script>
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ms-MY" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="geo.region" content="MY-03">
<meta name="geo.placename" content="Kota Bharu, Pasir Mas, Pengkalan Chepa, Kelantan">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="ms_MY">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{og_img}">
<meta property="og:image:alt" content="{E(NAME)} — pakar servis kereta Kelantan">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{SITE}/{og_img}">
{extra}<link rel="icon" href="{prefix}favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png">
<link rel="manifest" href="{prefix}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="{FONTS}" onload="this.onload=null;this.rel='stylesheet'">
<noscript><link rel="stylesheet" href="{FONTS}"></noscript>
{preload}<link rel="stylesheet" href="{prefix}css/style.css?v={VERSION}">
<script type="application/ld+json">
{jsonld}
</script>
</head>
<body>
<a class="skip" href="#kandungan">Langkau ke kandungan</a>
"""

NAV_ITEMS = [("servis", "Servis"), ("produk", "Produk"), ("cawangan", "Cawangan"), ("galeri", "Galeri"), ("artikel", "Artikel"), ("soalan", "Soalan Lazim")]

def nav(prefix, home):
    h = "" if home else prefix
    items = "\n".join(f'      <a href="{h}#{i}">{t}</a>' for i, t in NAV_ITEMS)
    return f"""<header class="nav" id="nav">
  <div class="wrap nav__in">
    <a class="brand" href="{h}#utama" aria-label="{NAME} — laman utama">
      <img class="brand__logo" src="{prefix}{IMG}logo-320.webp" width="320" height="102" alt="Logo {NAME}">
      <span class="brand__txt">Pakar Servis Kereta<small>Pasir Mas · Kota Bharu · Pengkalan Chepa</small></span>
    </a>
    <nav class="menu" id="menu" aria-label="Menu utama">
{items}
      <a class="btn btn--green menu__cta" href="{h}#cawangan" data-pick>WhatsApp Cawangan</a>
    </nav>
    <a class="btn btn--green nav__cta" href="{h}#cawangan" data-pick><svg class="ico" aria-hidden="true"><use href="#i-wa"/></svg> WhatsApp</a>
    <button class="burger" id="burger" aria-label="Buka menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
  </div>
</header>
"""

def pick_modal():
    brs = []
    for b in BRANCHES:
        links = "".join(f'<a href="{wa(n)}" target="_blank" rel="noopener" data-phone="{n}"><svg class="ico" aria-hidden="true"><use href="#i-wa"/></svg> {E(p)}</a>' for p, n, _ in b["people"])
        brs.append(f'<div class="pick__br"><strong>{E(b["name"])}</strong><small>{E(b["full"])}</small><div class="pick__row">{links}</div></div>')
    return f"""<div class="modal" id="pick" role="dialog" aria-modal="true" aria-labelledby="pickTitle" hidden>
  <div class="modal__box">
    <button class="modal__x" type="button" data-close aria-label="Tutup">×</button>
    <span class="eyebrow"><span class="dot"></span>WhatsApp {NAME}</span>
    <h2 id="pickTitle">Pilih Cawangan Terdekat</h2>
    <p>Tekan nama staf untuk terus ke WhatsApp. Mesej akan diisi automatik — tambah model &amp; tahun kereta anda.</p>
    <div class="pick">{''.join(brs)}</div>
  </div>
</div>
"""

def social_links(cls="soc"):
    return f'<div class="{cls}">' + "".join(
        f'<a href="{u}" target="_blank" rel="noopener me" aria-label="{n} {E(lbl)}"><svg class="ico" aria-hidden="true"><use href="#{ic}"/></svg><span>{n}</span></a>'
        for n, u, ic, lbl in SOCIAL) + "</div>"

def footer(prefix, home):
    h = "" if home else prefix
    brs = "".join(
        f'<div><strong>{E(b["name"])}</strong>{E(b["full"])}<br>'
        + " · ".join(f'<a href="tel:{tel(n)}">{E(p)} {d}</a>' for p, n, d in b["people"]) + "</div>"
        for b in BRANCHES)
    arts = "".join(f'<a href="{prefix}artikel/{a["slug"]}/">{E(a["title"].split(":")[0].split("—")[0].split("?")[0].strip())}</a>' for a in ARTICLES)
    return f"""<footer class="foot">
  <div class="wrap foot__in">
    <div class="foot__brand"><img src="{prefix}{IMG}logo-320.webp" width="320" height="102" alt="{NAME}" loading="lazy"><p>Pakar servis kereta Kelantan sejak {SINCE}. {SLOGAN}. Dimiliki oleh {LEGAL}</p>{social_links()}</div>
    <nav class="foot__nav" aria-label="Pautan footer">
      <a href="{h}#servis">Servis</a><a href="{h}#produk">Produk Suspension</a><a href="{h}#cawangan">Cawangan &amp; Lokasi</a><a href="{h}#galeri">Galeri</a><a href="{h}#pemilik">Kenali Pemilik</a><a href="{prefix}artikel/">Artikel</a><a href="{h}#soalan">Soalan Lazim</a>{arts}
    </nav>
    <div class="foot__brs">{brs}</div>
  </div>
  <div class="wrap foot__copy">© <span id="yr">2026</span> {NAME} · {LEGAL} (No. SSM {SSM}) · {KEYWORD} — Pasir Mas, Kota Bharu &amp; Pengkalan Chepa</div>
</footer>

<audio id="song" src="{prefix}assets/audio/mr-absorber-kelantan.mp3" preload="none"></audio>
<button class="music" id="music" type="button" aria-pressed="false" aria-label="Main lagu Mr Absorber Kelantan" title="Lagu Mr Absorber Kelantan"><span class="eq" aria-hidden="true"><i></i><i></i><i></i></span><svg class="ico music__play" aria-hidden="true" viewBox="0 0 24 24"><path fill="currentColor" d="M12 3v10.6A4 4 0 1 0 14 17V7h4V3h-6Z"/></svg><span class="music__txt">Lagu</span></button>
<nav class="srail" aria-label="Media sosial {NAME}">{"".join(f'<a class="srail__{n.lower()}" href="{u}" target="_blank" rel="noopener me" aria-label="{n} {E(lbl)}"><svg class="ico" aria-hidden="true"><use href="#{ic}"/></svg><span>{n}</span></a>' for n, u, ic, lbl in SOCIAL)}</nav>
<a class="fab" href="{h}#cawangan" data-pick aria-label="WhatsApp {NAME}"><svg class="ico" aria-hidden="true"><use href="#i-wa"/></svg><span>WhatsApp Kami</span></a>
<a class="totop" href="#nav" aria-label="Kembali ke atas">↑</a>
"""

def tail(prefix):
    return f"""{ICONS}
<script src="{prefix}js/main.js?v={VERSION}" defer></script>
</body>
</html>
"""

def pic(n, alt, sizes, lazy=True, big=False, cls="", w=960):
    w, h = dim(n)
    return (f'<img{" class=%s" % cls if cls else ""} src="{IMG}{n}-960.webp" srcset="{srcset(n, big=big)}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{E(alt)}"' + (' loading="lazy"' if lazy else ' fetchpriority="high"') + ">")

# ---------------------------------------------------------------- JSON-LD
ORG_ID = SITE + "/#org"
def org_node():
    return {
        "@type": "Organization", "@id": ORG_ID, "name": NAME, "alternateName": ALT_NAMES, "legalName": LEGAL,
        "url": SITE + "/", "logo": SITE + "/" + IMG + "logo.jpg", "image": SITE + "/" + IMG + "og-image.jpg",
        "slogan": f"{SLOGAN} — {TAGLINE}", "foundingDate": SINCE,
        "description": "Pakar servis kereta Kelantan sejak 2013 — servis bengkel, checking absorber, aircond dan diagnose kereta — dengan 3 cawangan: Pasir Mas, Kota Bharu dan Pengkalan Chepa.",
        "areaServed": {"@type": "State", "name": "Kelantan", "containedInPlace": {"@type": "Country", "name": "Malaysia"}},
        "knowsAbout": ["servis kereta", "absorber kereta", "suspension kereta", "aircond kereta", "diagnose kereta", "coilover", "spring kereta"],
        "brand": [{"@type": "Brand", "name": b} for b in BRANDS],
        "sameAs": [u for _, u, _, _ in SOCIAL],
        "identifier": [{"@type": "PropertyValue", "propertyID": "SSM (No. Pendaftaran Syarikat)", "value": SSM_NEW},
                       {"@type": "PropertyValue", "propertyID": "SSM (No. Lama)", "value": SSM_OLD}],
        "taxID": SSM_NEW,
        "founder": {"@type": "Person", "@id": SITE + "/#pemilik", "name": OWNER["name"], "jobTitle": OWNER["role"],
                    "image": f"{SITE}/{IMG}{OWNER['img']}-960.webp", "url": SITE + "/#pemilik",
                    "alumniOf": {"@type": "CollegeOrUniversity", "name": "Universiti Malaya"},
                    "award": OWNER["award"], "worksFor": {"@id": ORG_ID}, "knowsAbout": ["automotif", "servis kereta", "suspension kereta", "alat ganti kereta"]},
        "subOrganization": [{"@id": f'{SITE}/#{b["id"]}'} for b in BRANCHES],
        "contactPoint": [{"@type": "ContactPoint", "telephone": tel(n), "contactType": "customer service", "name": f'{p} ({b["area"]})',
                          "areaServed": "MY", "availableLanguage": ["ms", "en"]} for b in BRANCHES for p, n, _ in b["people"]],
    }

def services_catalog():
    return {"@type": "OfferCatalog", "name": "Servis Mr Absorber",
            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["title"], "description": s["desc"],
                                 "serviceType": s["title"], "areaServed": "Kelantan"}} for s in SERVICES]}

def branch_node(b):
    addr = {"@type": "PostalAddress", "streetAddress": b["street"], "addressLocality": b["locality"],
            "addressRegion": "Kelantan", "addressCountry": "MY"}
    if b["postal"]: addr["postalCode"] = b["postal"]
    n = {
        "@type": ["AutoRepair", "AutoPartsStore"], "@id": f'{SITE}/#{b["id"]}', "name": b["name"],
        "parentOrganization": {"@id": ORG_ID}, "url": f'{SITE}/#cawangan', "image": f'{SITE}/{IMG}{b["img"]}-960.webp',
        "logo": SITE + "/" + IMG + "logo.jpg", "address": addr, "hasMap": maps(b["name"] + ", " + b["full"]),
        "telephone": tel(b["people"][0][1]),
        "contactPoint": [{"@type": "ContactPoint", "telephone": tel(n_), "name": p, "contactType": "customer service"} for p, n_, _ in b["people"]],
        "areaServed": ["Kelantan", b["area"]], "currenciesAccepted": "MYR",
        "brand": [{"@type": "Brand", "name": x} for x in BRANDS],
        "hasOfferCatalog": services_catalog(),
        "potentialAction": {"@type": "CommunicateAction", "name": "WhatsApp " + b["name"],
                            "target": {"@type": "EntryPoint", "urlTemplate": f'https://wa.me/{b["people"][0][1]}'}},
    }
    if b.get("hours_spec"):
        n["openingHoursSpecification"] = [{"@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], **b["hours_spec"]}]
    return n

def faq_node(items, id_):
    return {"@type": "FAQPage", "@id": id_, "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def website_node():
    return {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": NAME, "inLanguage": "ms-MY", "publisher": {"@id": ORG_ID}}

# ---------------------------------------------------------------- HOME
def svc_card(s, i):
    kind = {"feature": " svc--feature", "wide": " svc--wide"}.get(s["kind"], "")
    red = " svc--red" if s["red"] else ""
    media = ""
    if s.get("img"):
        sizes = "(min-width: 1024px) 40vw, (min-width: 700px) 50vw, 100vw"
        badge = f'<span class="badge badge--{"red" if s["red"] else "green"}">{E(s["badge"])}</span>' if s.get("badge") else ""
        media = (f'<div class="svc__media" data-zoom="{IMG}{s["img"]}-960.webp" data-cap="{E(s["img_alt"])}">'
                 + pic(s["img"], s["img_alt"], sizes).replace("<img ", f'<img style="object-position:{s["pos"]}" ' if s.get("pos") else "<img ", 1) + badge + "</div>")
    ico = "" if s.get("img") else f'<span class="svc__ico"><svg class="ico" aria-hidden="true"><use href="#{s["icon"]}"/></svg></span>'
    items = "".join(f"<li>{E(x)}</li>" for x in s["items"])
    more = f'<a class="btn btn--line" href="{s["more"][0]}">{s["more"][1]}</a>' if s.get("more") else ""
    btn = "btn--red" if s["red"] else "btn--green"
    return f"""    <article class="svc{kind}{red} reveal" id="{s['id']}" style="--d:{(i % 3) * .06:.2f}s">
      {media}
      <div class="svc__body">
        {ico}<span class="tag">{E(s['tag'])}</span>
        <h3>{E(s['title'])}</h3>
        <p>{E(s['desc'])}</p>
        <ul class="fac">{items}</ul>
        <div class="svc__foot">
          <a class="btn {btn}" href="#cawangan" data-pick data-msg="{E(s['msg'])}" data-title="{E(s['title'])}"><svg class="ico" aria-hidden="true"><use href="#i-wa"/></svg> {E(s['cta'])}</a>{more}
        </div>
      </div>
    </article>
"""

def branch_card(b, i):
    ppl = "".join(f"""<li><span class="who"><b>{E(p)}</b><a href="tel:{tel(n)}">{d}</a></span>
            <a class="ic-btn ic-btn--call" href="tel:{tel(n)}" aria-label="Telefon {E(p)} — {E(b['name'])}"><svg class="ico" aria-hidden="true"><use href="#i-phone"/></svg></a>
            <a class="ic-btn ic-btn--wa" href="{wa(n)}" target="_blank" rel="noopener" aria-label="WhatsApp {E(p)} — {E(b['name'])}"><svg class="ico" aria-hidden="true"><use href="#i-wa"/></svg></a></li>"""
                  for p, n, d in b["people"])
    hrs = f'<p class="br__hrs"><b>Waktu operasi:</b> {E(b["hours"])}</p>' if b["hours"] else '<p class="br__hrs"><b>Waktu operasi:</b> hubungi cawangan</p>'
    q = b["name"] + ", " + b["full"]
    return f"""    <article class="br reveal" id="br-{b['id']}" style="--d:{i * .08:.2f}s">
      <div class="br__media" data-zoom="{IMG}{b['img']}-960.webp" data-cap="{E(b['name'])}">{pic(b['img'], b['img_alt'], "(min-width: 1024px) 30vw, (min-width: 700px) 50vw, 100vw").replace('<img ', f'<img style="object-position:{b.get("pos", "50% 50%")}" ')}<span class="badge badge--{'red' if i == 1 else 'green'}">Cawangan {E(b['area'])}</span></div>
      <div class="br__body">
        <span class="eyebrow"><svg class="ico" aria-hidden="true"><use href="#i-pin"/></svg> {E(b['area'])}, Kelantan</span>
        <h3>{E(b['name'])}</h3>
        <address>{E(b['full'])}</address>
        {hrs}
        <ul class="ppl">{ppl}</ul>
        <p class="br__extra">{E(b['extra'])}</p>
        <div class="br__btns">
          <a class="btn btn--green btn--sm" href="{maps(q)}" target="_blank" rel="noopener"><svg class="ico" aria-hidden="true"><use href="#i-pin"/></svg> Google Maps</a>
          <a class="btn btn--ghost btn--sm" href="{waze(b['full'])}" target="_blank" rel="noopener">Waze ↗</a>
        </div>
      </div>
    </article>
"""

def art_card(a, prefix, i=0):
    return f"""    <a class="art reveal" href="{prefix}artikel/{a['slug']}/" style="--d:{i * .08:.2f}s">
      <div class="art__media"><img src="{prefix}{IMG}{a['img']}-480.webp" width="{dim480(a['img'])[0]}" height="{dim480(a['img'])[1]}" alt="{E(a['img_alt'])}" loading="lazy"></div>
      <div class="art__body"><span class="tag">Panduan · {a['minutes']} min baca</span><h3>{E(a['title'])}</h3><p>{E(a['desc'])}</p><span class="art__more">Baca artikel →</span></div>
    </a>
"""


def cover_html():
    brs = "".join(f"<li>{E(b['area'])}</li>" for b in BRANCHES)
    brands = "".join(f"<li>{E(x)}</li>" for x in BRANDS[:8])
    return f"""<!-- ============ COVER / INTRO (sekali setiap sesi; ?nocover untuk langkau) ============ -->
<div class="cover" id="cover" role="dialog" aria-modal="true" aria-labelledby="coverTitle">
  <div class="cover__bg" aria-hidden="true"><span class="cover__glow cover__glow--r"></span><span class="cover__glow cover__glow--g"></span><span class="cover__beam"></span><div class="cover__floor"></div></div>
  <div class="cover__frame" aria-hidden="true"></div>
  <button class="cover__skip" type="button" data-enter>Langkau</button>
  <div class="cover__in">
    <span class="cover__eyebrow">Since {SINCE} · Kelantan</span>
    <div class="cover__logo"><img src="{IMG}logo-clear-960.webp" srcset="{IMG}logo-clear-480.webp 480w, {IMG}logo-clear-960.webp 960w" sizes="(min-width: 900px) 760px, 88vw" width="960" height="300" alt="{NAME}" fetchpriority="high"><span class="cover__shine" aria-hidden="true"></span></div>
    <div class="cover__shadow" aria-hidden="true"></div>
    <div class="cover__rule" aria-hidden="true"><span></span><b>◆</b><span></span></div>
    <p class="cover__tag" id="coverTitle">{TAGLINE}</p>
    <p class="cover__sub">Servis Bengkel · Absorber · Aircond · Diagnose — <b>{SLOGAN}</b></p>
    <ul class="cover__brs" aria-label="Cawangan">{brs}</ul>
    <div class="cover__act">
      <div class="cover__load" aria-hidden="true"><span></span></div>
      <button class="btn btn--green btn--lg cover__go" id="coverGo" type="button" data-enter>Masuk Website <span class="arr" aria-hidden="true">→</span></button>
    </div>
    <p class="cover__song" aria-hidden="true"><span class="eq"><i></i><i></i><i></i></span> Masuk bersama lagu tema “Mr Absorber Kelantan”</p>
  </div>
  <ul class="cover__brands" aria-hidden="true">{brands}</ul>
</div>
"""

def build_home():
    graph = [website_node(),
             {"@type": "WebPage", "@id": SITE + "/#webpage", "url": SITE + "/", "name": f"{NAME} | {KEYWORD}",
              "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": ORG_ID}, "inLanguage": "ms-MY", "dateModified": UPDATED,
              "primaryImageOfPage": SITE + "/" + IMG + "og-image.jpg",
              "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".about__lead", "#soalan"]}},
             org_node()] + [branch_node(b) for b in BRANCHES] + [
             faq_node(FAQ, SITE + "/#faq"),
             {"@type": "Blog", "@id": SITE + "/artikel/#blog", "name": "Artikel Mr Absorber", "url": SITE + "/artikel/",
              "blogPost": [{"@id": f'{SITE}/artikel/{a["slug"]}/#article'} for a in ARTICLES]}]
    jsonld = ld({"@context": "https://schema.org", "@graph": graph})
    title = f"{NAME} | Pakar {KEYWORD} — Pasir Mas, Kota Bharu & Pengkalan Chepa"
    desc = (f"{KEYWORD} di {NAME}: servis bengkel, checking absorber & suspension, aircond dan diagnose kereta. "
            "Sejak 2013, 70+ model kereta, 3 cawangan. WhatsApp sekarang.")
    pre = ('<link rel="preload" as="image" href="assets/img/logo-clear-960.webp">\n'
           '<link rel="preload" as="image" href="assets/img/hero-960.webp" imagesrcset="assets/img/hero-480.webp 480w, '
           'assets/img/hero-960.webp 960w, assets/img/hero-1600.webp 1600w" imagesizes="(min-width: 1024px) 58vw, 100vw">\n')
    out = head(title, desc, "/", "", jsonld=jsonld, preload=pre) + cover_html() + nav("", True)
    marquee = "".join(f"<li>{E(x)}</li>" for x in BRANDS + ["Mannol"])
    out += f"""
<main id="kandungan">

<!-- ============ HERO ============ -->
<section class="hero wrap" id="utama">
  <div class="hero__grid">
    <article class="tile tile--hero reveal">
      <div class="tile__bg">{pic("hero", "Pasukan juruteknik Mr Absorber di hadapan bengkel suspension dan servis kereta di Pasir Mas, Kelantan", "(min-width: 1024px) 58vw, 100vw", lazy=False, big=True)}</div>
      <div class="tile__shade"></div>
      <div class="hero__copy">
        <span class="eyebrow"><span class="dot"></span>Servis · Absorber · Aircond · Diagnose</span>
        <h1><span class="h1-kicker">{NAME} · Pakar {KEYWORD} — Pasir Mas, Kota Bharu &amp; Pengkalan Chepa</span>Pandu Kereta Lama<br><em>Seakan Baru</em></h1>
        <p class="lead">Pakar servis kereta Kelantan sejak {SINCE}. Servis bengkel, checking absorber, aircond dan diagnose masalah kereta di <strong>3 cawangan Kelantan</strong>.</p>
        <div class="hero__actions">
          <a class="btn btn--green btn--lg" href="#cawangan" data-pick><svg class="ico" aria-hidden="true"><use href="#i-wa"/></svg> WhatsApp Cawangan Terdekat</a>
          <a class="btn btn--ghost btn--lg" href="#servis">Lihat Servis ↓</a>
        </div>
      </div>
    </article>

    <article class="tile tile--logo reveal" style="--d:.08s">
      <img src="{IMG}logo-720.webp" srcset="{IMG}logo-320.webp 320w, {IMG}logo-720.webp 720w" sizes="(min-width: 1024px) 34vw, 90vw" width="720" height="230" alt="{NAME} — {TAGLINE}">
    </article>

    <article class="tile tile--photo reveal" style="--d:.14s" data-zoom="{IMG}axia-proexpert-960.webp" data-cap="Bay 1 Mr Absorber — Pandu Kereta Lama Seakan Baru">
      {pic("axia-proexpert", "Perodua Axia di Bay 1 Mr Absorber dengan banner Pandu Kereta Lama Seakan Baru, sejak 2013, lebih 70 model kereta", "(min-width: 1024px) 34vw, 100vw")}
      <div class="tile__cap"><span class="eyebrow">Bay Pemasangan</span><strong>Sejak 2013 · 70+ Model Kereta</strong></div>
    </article>

    <a class="tile tile--loc reveal" style="--d:.2s" href="#cawangan">
      <svg class="ico ico--xl" aria-hidden="true"><use href="#i-pin"/></svg>
      <div><span class="eyebrow eyebrow--red">3 Cawangan Kelantan</span><strong>Pasir Mas · Kota Bharu · Pengkalan Chepa</strong><small>Alamat, peta &amp; nombor telefon setiap cawangan</small></div>
      <span class="arrow" aria-hidden="true">→</span>
    </a>

    <article class="tile tile--stats reveal" style="--d:.26s">
      <div class="stat"><b>{SINCE}</b><span>Beroperasi sejak</span></div>
      <div class="stat"><b>70+</b><span>Model kereta dikendalikan</span></div>
      <div class="stat"><b>3</b><span>Cawangan di Kelantan</span></div>
      <div class="stat"><b>{len(BRANDS)}</b><span>Jenama alat ganti</span></div>
    </article>
  </div>

  <div class="marquee" aria-label="Jenama yang dijual &amp; dipasang">
    <ul class="marquee__track" id="marquee">{marquee}</ul>
  </div>
</section>

<!-- ============ SERVIS ============ -->
<section class="section wrap" id="servis" aria-labelledby="servis-h">
  <div class="head reveal">
    <div>
      <span class="eyebrow"><span class="dot"></span>Servis Kami</span>
      <h2 id="servis-h">Pakar Servis Kereta<br><em>Kelantan</em></h2>
      <p class="sub">Enam servis utama di semua cawangan Mr Absorber. Tekan butang pada setiap servis — mesej WhatsApp akan diisi automatik.</p>
    </div>
  </div>
  <div class="svcs">
{''.join(svc_card(s, i) for i, s in enumerate(SERVICES))}  </div>
</section>

<!-- ============ CARA TEMPAH ============ -->
<section class="section wrap" aria-labelledby="steps-h">
  <div class="steps reveal">
    <div><span class="eyebrow eyebrow--red">Mudah &amp; Pantas</span><h2 id="steps-h">Tempah Dalam <em>3 Langkah</em></h2></div>
    <ol class="steps__list">
      <li><b>01</b><div><strong>Pilih cawangan terdekat</strong><span>Pasir Mas, Kota Bharu atau Pengkalan Chepa.</span></div></li>
      <li><b>02</b><div><strong>WhatsApp model &amp; masalah</strong><span>Beritahu model, tahun kereta &amp; simptom — boleh hantar video bunyi.</span></div></li>
      <li><b>03</b><div><strong>Datang ikut masa dijanji</strong><span>Juruteknik periksa, terangkan &amp; baiki kereta anda.</span></div></li>
    </ol>
    <a class="btn btn--green btn--lg" href="#cawangan" data-pick><svg class="ico" aria-hidden="true"><use href="#i-wa"/></svg> WhatsApp Sekarang</a>
  </div>
</section>

<!-- ============ PRODUK ============ -->
<section class="section wrap" id="produk" aria-labelledby="produk-h">
  <div class="head reveal">
    <div>
      <span class="eyebrow"><span class="dot"></span>Pusat Servis &amp; Pengedar Alat Ganti</span>
      <h2 id="produk-h">Semua Komponen<br><em class="red">Suspension</em> Ada</h2>
      <p class="sub">Absorber, spring, coilover hingga mounting — untuk lebih 70 model kereta. Tanya stok untuk kereta anda melalui WhatsApp.</p>
    </div>
  </div>
  <div class="prod">
    <div class="prod__img reveal" data-zoom="{IMG}booth-expo-960.webp" data-cap="Booth Mr Absorber di pameran automotif">
      {pic("booth-expo", "Pameran absorber, strut dan coilover di booth Mr Absorber", "(min-width: 1024px) 40vw, 100vw")}
    </div>
    <div class="reveal" style="--d:.08s">
      <div class="prod__list">
{''.join(f'        <div class="part"><strong>{E(t)}</strong><span>{E(d)}</span></div>' + chr(10) for t, d in PARTS)}      </div>
      <ul class="brands" aria-label="Jenama">{''.join(f'<li>{E(b)}</li>' for b in BRANDS)}<li>Mannol</li><li>& lain-lain</li></ul>
    </div>
  </div>
  <ul class="cars reveal" aria-label="Jenama kereta">{''.join(f'<li>{c}</li>' for c in CARS)}<li>70+ model kereta</li></ul>
  <div class="hero__actions reveal" style="margin-top:20px"><a class="btn btn--red btn--lg" href="#cawangan" data-pick data-msg="Salam Mr Absorber, saya nak tanya stok komponen suspension. Kereta saya: " data-title="Tanya Stok Suspension"><svg class="ico" aria-hidden="true"><use href="#i-wa"/></svg> Tanya Stok &amp; Harga</a></div>
</section>

<!-- ============ CAWANGAN ============ -->
<section class="section wrap" id="cawangan" aria-labelledby="cawangan-h">
  <div class="head reveal">
    <div>
      <span class="eyebrow"><span class="dot"></span>Lokasi</span>
      <h2 id="cawangan-h">3 Cawangan<br><em>Bengkel Kereta Kelantan</em></h2>
      <p class="sub">Telefon atau WhatsApp terus staf di cawangan terdekat dengan anda.</p>
    </div>
  </div>
  <div class="brs">
{''.join(branch_card(b, i) for i, b in enumerate(BRANCHES))}  </div>
  <div class="map reveal">
    <div class="map__tabs" role="group" aria-label="Pilih peta cawangan">
{''.join(f'      <button type="button" class="{"is-on" if i == 0 else ""}" aria-pressed="{"true" if i == 0 else "false"}" data-src="{E(maps_embed(b["full"]))}">{E(b["area"])}</button>' + chr(10) for i, b in enumerate(BRANCHES))}    </div>
    <iframe id="mapFrame" title="Peta lokasi {E(BRANCHES[0]['name'])}" data-src="{E(maps_embed(BRANCHES[0]['full']))}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
  </div>
</section>

<!-- ============ GALERI ============ -->
<section class="section wrap" id="galeri" aria-labelledby="gal-h">
  <div class="head reveal"><div><span class="eyebrow"><span class="dot"></span>Galeri</span><h2 id="gal-h">Kerja &amp; <em>Bengkel Kami</em></h2><p class="sub">Gambar sebenar cawangan dan kerja Mr Absorber — tekan untuk paparan penuh.</p></div></div>
  <div class="gallery reveal" id="gallery">
{''.join(f'    <button type="button" data-full="{IMG}{n}-960.webp" data-cap="{E(c)}"><img src="{IMG}{n}-480.webp" width="{dim480(n)[0]}" height="{dim480(n)[1]}" alt="{E(c)} — {NAME}" loading="lazy"></button>' + chr(10) for n, c in GALLERY)}  </div>
  <div class="follow reveal">
    <p><b>Tonton video kerja kami</b> — tips kereta, checking absorber &amp; promosi terkini di TikTok, Facebook &amp; Instagram.</p>
    {social_links("soc soc--big")}
  </div>
</section>

<!-- ============ ARTIKEL ============ -->
<section class="section wrap" id="artikel" aria-labelledby="art-h">
  <div class="head reveal">
    <div><span class="eyebrow"><span class="dot"></span>Artikel &amp; Panduan</span><h2 id="art-h">Tips {KEYWORD}</h2><p class="sub">Panduan ringkas daripada juruteknik kami — supaya anda tahu bila kereta perlu dibawa ke bengkel.</p></div>
    <a class="btn btn--line" href="artikel/">Semua Artikel →</a>
  </div>
  <div class="arts">
{''.join(art_card(a, "", i) for i, a in enumerate(ARTICLES))}  </div>
</section>

<!-- ============ KENALI PEMILIK ============ -->
<section class="section wrap" id="pemilik" aria-labelledby="owner-h">
  <div class="owner">
    <figure class="owner__photo reveal">{pic(OWNER["img"], OWNER["img_alt"], "(min-width: 1024px) 34vw, (min-width: 700px) 45vw, 100vw")}
      <figcaption><b>{E(OWNER["name"])}</b><span>{E(OWNER["role"])}</span></figcaption>
      <span class="badge badge--red owner__award">🏆 {E(OWNER["badge"])}</span>
    </figure>
    <div class="owner__body reveal" style="--d:.08s">
      <span class="eyebrow"><span class="dot"></span>Kenali Pemilik</span>
      <h2 id="owner-h">Di Sebalik <em>{NAME}</em></h2>
      <p class="owner__lead"><strong>{E(OWNER["name"])}</strong> ialah pemilik dan pengasas {NAME} Kelantan. Lulusan Ijazah Sarjana Muda Universiti Malaya dan penerima <strong>{E(OWNER["award"])}</strong>, beliau membina {NAME} daripada pengalaman lebih 10 tahun dalam dunia automotif.</p>
      <ul class="owner__creds">{"".join(f'<li><span>{E(k)}</span><b>{E(v)}</b></li>' for k, v in OWNER["creds"])}</ul>
      <h3 class="owner__h3">Perjalanan Kerjaya</h3>
      <ol class="owner__path">{"".join(f'<li>{E(x)}</li>' for x in OWNER["path"])}</ol>
      <p class="owner__note">Bermula dari kaunter alat ganti dan bilik pameran kereta, beliau faham apa yang pelanggan perlukan — harga jujur, alat ganti yang betul dan kerja yang kemas. Itulah asas {NAME}: <strong>{SLOGAN}</strong>.</p>
    </div>
  </div>
</section>

<!-- ============ TENTANG ============ -->
<section class="section wrap" id="tentang" aria-labelledby="about-h">
  <div class="about">
    <div class="reveal">
      <span class="eyebrow"><span class="dot"></span>Tentang Kami</span>
      <h2 id="about-h">Tentang <em>{NAME}</em></h2>
      <p class="about__lead">{NAME} ialah pakar servis kereta Kelantan yang beroperasi sejak {SINCE}, dengan tiga cawangan di Pasir Mas (Kampung Kasa, Jalan Pasir Pekan), Kota Bharu (Tunjong, Jalan Kuala Krai Batu 4) dan Pengkalan Chepa (Bangunan Koperasi Guru, Padang Bongor). Kami menyediakan servis bengkel, checking absorber, checking komponen suspension, semakan masalah aircond, diagnosis masalah kereta serta jualan semua komponen suspension untuk lebih 70 model kereta.</p>
      <p>Slogan kami — <strong>{SLOGAN}</strong> — datang daripada apa yang pelanggan rasa selepas kereta diservis dan dibaiki: lebih stabil, senyap dan selesa. {NAME} dimiliki oleh {LEGAL} dan turut menyertai pameran automotif.</p>
      <p>Kami menjual dan memasang jenama seperti {", ".join(BRANDS[:-1])} dan {BRANDS[-1]}, serta menggunakan pelincir Mannol untuk servis minyak hitam.</p>
    </div>
    <aside class="about__facts reveal" style="--d:.08s" aria-labelledby="facts-h">
      <h3 id="facts-h">Fakta Ringkas</h3>
      <dl class="facts">
        <div><dt>Nama</dt><dd>{NAME} ({LEGAL})</dd></div>
        <div><dt>No. SSM</dt><dd>{SSM}</dd></div>
        <div><dt>Jenis</dt><dd>Pakar servis kereta Kelantan — bengkel kereta &amp; pengedar alat ganti</dd></div>
        <div><dt>Pemilik</dt><dd><a href="#pemilik">{E(OWNER["name"])}</a> — {E(OWNER["award"])}</dd></div>
        <div><dt>Sejak</dt><dd>{SINCE}</dd></div>
        <div><dt>Cawangan</dt><dd>Pasir Mas · Kota Bharu (Tunjong, Batu 4 Jalan Kuala Krai) · Pengkalan Chepa</dd></div>
        <div><dt>Servis</dt><dd>Servis bengkel &amp; minyak hitam, checking absorber, checking komponen suspension, masalah aircond, diagnose kereta, jualan komponen suspension</dd></div>
        <div><dt>Jenama</dt><dd>{", ".join(BRANDS)}</dd></div>
        <div><dt>Kereta</dt><dd>70+ model — {", ".join(CARS)}</dd></div>
        <div><dt>Waktu</dt><dd>Kota Bharu: setiap hari 9:30 pagi – 6:00 petang. Cawangan lain: hubungi cawangan</dd></div>
        <div><dt>Tempahan</dt><dd>WhatsApp / telefon cawangan</dd></div>
        <div><dt>Dikemas kini</dt><dd><time datetime="{UPDATED}">{UPDATED_MS}</time></dd></div>
      </dl>
    </aside>
  </div>
</section>

<!-- ============ SOALAN LAZIM (sama dengan FAQPage JSON-LD) ============ -->
<section class="section wrap" id="soalan" aria-labelledby="faq-h">
  <div class="head reveal"><div><span class="eyebrow"><span class="dot"></span>FAQ</span><h2 id="faq-h">Soalan <em>Lazim</em></h2></div></div>
  <div class="faq reveal">
{''.join(f'    <details{" open" if i == 0 else ""}><summary>{E(q)}</summary><p>{E(a)}</p></details>' + chr(10) for i, (q, a) in enumerate(FAQ))}  </div>
</section>

<!-- ============ CTA ============ -->
<section class="wrap">
  <div class="cta reveal">
    <div><span class="eyebrow"><span class="dot"></span>Jom Check Kereta Anda</span><h2>Kereta Bunyi, Melantun<br>Atau <em>Aircond Tak Sejuk?</em></h2><p><svg class="ico" aria-hidden="true"><use href="#i-pin"/></svg> Pasir Mas · Kota Bharu · Pengkalan Chepa, Kelantan</p></div>
    <a class="btn btn--green btn--lg" href="#cawangan" data-pick><svg class="ico" aria-hidden="true"><use href="#i-wa"/></svg> WhatsApp Sekarang</a>
  </div>
</section>
</main>

""" + footer("", True) + pick_modal() + """
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Paparan gambar" hidden>
  <button class="modal__x" type="button" data-close aria-label="Tutup">×</button>
  <button class="nav-btn nav-btn--prev" type="button" id="lbPrev" aria-label="Gambar sebelumnya">‹</button>
  <figure><img id="lbImg" alt=""><figcaption id="lbCap"></figcaption></figure>
  <button class="nav-btn nav-btn--next" type="button" id="lbNext" aria-label="Gambar seterusnya">›</button>
</div>
""" + tail("")
    write("index.html", out)

# ---------------------------------------------------------------- ARTIKEL
def build_article(a):
    prefix = "../../"
    path = f"/artikel/{a['slug']}/"
    url = SITE + path
    body = a["body"].replace("{HOME}", prefix).replace("{ART}", prefix + "artikel/")
    body = re.sub(r'<\?fig ([\w-]+) \| (.+?)\?>', lambda m: figure(m.group(1), m.group(2), prefix), body)
    toc = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    graph = [website_node(), org_node(),
             {"@type": "BlogPosting", "@id": url + "#article", "headline": a["title"], "description": a["desc"],
              "image": [f"{SITE}/{IMG}{a['img']}-960.webp"], "datePublished": UPDATED, "dateModified": UPDATED,
              "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}, "mainEntityOfPage": url, "inLanguage": "ms-MY",
              "keywords": ", ".join(a["keywords"]), "wordCount": words, "articleSection": "Panduan Servis Kereta",
              "about": [{"@type": "Thing", "name": KEYWORD}], "isPartOf": {"@id": SITE + "/artikel/#blog"},
              "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".tldr", ".post__head h1"]}},
             {"@type": "BreadcrumbList", "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Laman Utama", "item": SITE + "/"},
                 {"@type": "ListItem", "position": 2, "name": "Artikel", "item": SITE + "/artikel/"},
                 {"@type": "ListItem", "position": 3, "name": a["title"], "item": url}]},
             faq_node(a["faq"], url + "#faq")]
    extra = (f'<meta property="article:published_time" content="{UPDATED}">\n<meta property="article:modified_time" content="{UPDATED}">\n'
             f'<meta property="article:section" content="Servis Kereta">\n<meta name="keywords" content="{E(", ".join(a["keywords"]))}">\n')
    out = head(a["seo_title"], a["desc"], path, prefix, og_img=f"{IMG}{a['img']}-960.webp", og_type="article", jsonld=ld({"@context": "https://schema.org", "@graph": graph}), extra=extra)
    out += nav(prefix, False)
    toc_html = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    faq_html = "".join(f"<details><summary>{E(q)}</summary><p>{E(ans)}</p></details>" for q, ans in a["faq"])
    others = [x for x in ARTICLES if x["slug"] != a["slug"]]
    ss = srcset(a['img'], prefix)
    out += f"""
<main id="kandungan" class="wrap">
  <article class="post">
    <ol class="crumbs" aria-label="Breadcrumb"><li><a href="{prefix}">Laman Utama</a></li><li><a href="{prefix}artikel/">Artikel</a></li><li aria-current="page">{E(a['title'].split(':')[0].split('—')[0].split('?')[0].strip())}</li></ol>
    <header class="post__head">
      <span class="eyebrow"><span class="dot"></span>Panduan {KEYWORD}</span>
      <h1>{E(a['title'])}</h1>
      <div class="post__meta"><span>Oleh <strong>{NAME}</strong></span><span><time datetime="{UPDATED}">{UPDATED_MS}</time></span><span>{a['minutes']} min baca</span></div>
    </header>
    <figure class="post__hero"><img style="object-position:{a.get('pos', '50% 50%')}" src="{prefix}{IMG}{a['img']}-960.webp" srcset="{ss}" sizes="(min-width: 860px) 820px, 100vw" width="{dim(a['img'])[0]}" height="{dim(a['img'])[1]}" alt="{E(a['img_alt'])}" fetchpriority="high"></figure>
    <p class="post__cap">{E(a['cap'])}</p>
    <div class="tldr"><strong>Ringkasan</strong><p>{E(a['tldr'])}</p></div>
    <nav class="toc" aria-label="Isi kandungan"><strong>Isi Kandungan</strong><ol>{toc_html}<li><a href="#soalan-artikel">Soalan lazim</a></li></ol></nav>
    <div class="prose">
{body}
      <div class="callout">
        <p><strong>Perlukan servis kereta di Kelantan?</strong> WhatsApp cawangan Mr Absorber terdekat — Pasir Mas, Kota Bharu atau Pengkalan Chepa. Beritahu model kereta &amp; masalahnya.</p>
        <a class="btn btn--green" href="{prefix}#cawangan" data-pick><svg class="ico" aria-hidden="true"><use href="#i-wa"/></svg> WhatsApp Mr Absorber</a>
      </div>
      <h2 id="soalan-artikel">Soalan lazim</h2>
    </div>
    <div class="faq">{faq_html}</div>
    <section class="related" aria-labelledby="rel-h">
      <h2 id="rel-h">Baca Juga</h2>
      <div class="arts">
{''.join(art_card(x, prefix, i) for i, x in enumerate(others))}      </div>
    </section>
  </article>
</main>

""" + footer(prefix, False) + pick_modal() + tail(prefix)
    write(f"artikel/{a['slug']}/index.html", out)

def build_article_index():
    prefix = "../"
    graph = [website_node(), org_node(),
             {"@type": "Blog", "@id": SITE + "/artikel/#blog", "name": "Artikel & Panduan Servis Kereta Kelantan — Mr Absorber",
              "url": SITE + "/artikel/", "inLanguage": "ms-MY", "publisher": {"@id": ORG_ID},
              "blogPost": [{"@type": "BlogPosting", "@id": f'{SITE}/artikel/{a["slug"]}/#article', "headline": a["title"],
                            "url": f'{SITE}/artikel/{a["slug"]}/', "datePublished": UPDATED} for a in ARTICLES]},
             {"@type": "BreadcrumbList", "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Laman Utama", "item": SITE + "/"},
                 {"@type": "ListItem", "position": 2, "name": "Artikel", "item": SITE + "/artikel/"}]}]
    out = head(f"Artikel {KEYWORD} — Panduan Absorber, Aircond & Servis | {NAME}",
               f"Panduan {KEYWORD.lower()} daripada Mr Absorber: jadual servis, tanda absorber rosak dan punca aircond kereta tak sejuk.",
               "/artikel/", prefix, jsonld=ld({"@context": "https://schema.org", "@graph": graph}))
    out += nav(prefix, False) + f"""
<main id="kandungan" class="wrap">
  <ol class="crumbs" aria-label="Breadcrumb"><li><a href="{prefix}">Laman Utama</a></li><li aria-current="page">Artikel</li></ol>
  <section class="section" style="padding-top:26px" aria-labelledby="h">
    <div class="head"><div><span class="eyebrow"><span class="dot"></span>Artikel &amp; Panduan</span><h1 id="h" style="font-size:clamp(32px,6vw,54px);font-weight:800;text-transform:uppercase;margin-top:12px">Panduan <em>{KEYWORD}</em></h1>
    <p class="sub">Tips daripada juruteknik Mr Absorber — pakar servis kereta Kelantan di Pasir Mas, Kota Bharu dan Pengkalan Chepa sejak {SINCE}.</p></div></div>
    <div class="arts">
{''.join(art_card(a, prefix, i) for i, a in enumerate(ARTICLES))}    </div>
  </section>
</main>

""" + footer(prefix, False) + pick_modal() + tail(prefix)
    write("artikel/index.html", out)

def build_404():
    out = head(f"Halaman tidak dijumpai | {NAME}", "Halaman ini tidak wujud. Kembali ke laman utama Mr Absorber — servis kereta Kelantan.", "/404.html", "/",
               jsonld=ld({"@context": "https://schema.org", "@graph": [website_node()]}))
    out = out.replace('content="index, follow, max-image-preview:large"', 'content="noindex"')
    out += nav("/", False) + f"""
<main id="kandungan" class="wrap" style="min-height:60vh;display:grid;place-items:center;text-align:center">
  <div><span class="eyebrow"><span class="dot"></span>Ralat 404</span><h1 style="font-size:clamp(40px,9vw,80px);font-weight:800;margin:14px 0">Alamak, <em>tersasar!</em></h1>
  <p class="sub" style="margin-inline:auto">Halaman yang anda cari tidak wujud. Jom kembali ke laman utama atau terus WhatsApp kami.</p>
  <div class="hero__actions" style="justify-content:center;margin-top:20px"><a class="btn btn--green btn--lg" href="/">Laman Utama</a><a class="btn btn--ghost btn--lg" href="/#cawangan" data-pick>WhatsApp</a></div></div>
</main>
""" + footer("/", False) + pick_modal() + tail("/")
    write("404.html", out)

# ---------------------------------------------------------------- fail GEO/SEO
def build_meta_files():
    lines = [f"# {NAME} — {KEYWORD}", "",
             f"> {NAME} ialah pakar servis kereta Kelantan, Malaysia, sejak {SINCE}. "
             "Tiga cawangan: Pasir Mas, Kota Bharu (Tunjong, Jalan Kuala Krai Batu 4) dan Pengkalan Chepa. "
             "Servis bengkel & minyak hitam, checking absorber, checking komponen suspension, masalah aircond, diagnose kereta dan jualan semua komponen suspension.", "",
             "## Fakta", f"- Nama: {NAME} (dimiliki {LEGAL}, No. SSM {SSM})", f"- Slogan: {SLOGAN} · {TAGLINE}", f"- Sejak: {SINCE}", f"- Pemilik: {OWNER['name']} — {OWNER['edu']}; {OWNER['award']}; lebih 10 tahun dalam automotif; Lesen Kewangan (MOF) untuk tender agensi kerajaan. Kerjaya: " + " → ".join(OWNER['path']),
             "- Kereta: lebih 70 model — " + ", ".join(CARS), "- Jenama suspension: " + ", ".join(BRANDS), "- Minyak hitam: Mannol",
             "- Tempahan: WhatsApp atau telefon cawangan", f"- Dikemas kini: {UPDATED}", "", "## Cawangan"]
    for b in BRANCHES:
        lines.append(f"### {b['name']}")
        lines.append(f"- Alamat: {b['full']}")
        for p, n, d in b["people"]:
            lines.append(f"- {p}: {tel(n)} (WhatsApp https://wa.me/{n})")
        lines.append(f"- Waktu operasi: {b['hours'] or 'hubungi cawangan'}")
        lines.append(f"- Peta: {maps(b['name'] + ', ' + b['full'])}")
        lines.append("")
    lines += ["## Servis"] + [f"- {s['title']}: {s['desc']}" for s in SERVICES] + ["", "## Soalan lazim"]
    for q, a in FAQ:
        lines += [f"**{q}**", a, ""]
    lines += ["## Artikel"] + [f"- [{a['title']}]({SITE}/artikel/{a['slug']}/): {a['desc']}" for a in ARTICLES]
    lines += ["", "## Pautan", f"- Laman utama: {SITE}/", f"- Servis: {SITE}/#servis", f"- Cawangan: {SITE}/#cawangan", f"- Soalan lazim: {SITE}/#soalan"] + [f"- {n}: {u}" for n, u, _, _ in SOCIAL] + [""]
    write("llms.txt", "\n".join(lines))

    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User",
            "Google-Extended", "Applebot-Extended", "Bingbot", "Googlebot", "CCBot", "meta-externalagent"]
    robots = "User-agent: *\nAllow: /\nDisallow: /tools/\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"Sitemap: {SITE}/sitemap.xml\n"
    write("robots.txt", robots)

    def img(n, cap): return f"    <image:image><image:loc>{SITE}/{IMG}{n}-960.webp</image:loc><image:caption>{E(cap)}</image:caption></image:image>\n"
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n')
    sm += f"  <url>\n    <loc>{SITE}/</loc>\n    <lastmod>{UPDATED}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>1.0</priority>\n" + "".join(img(n, c) for n, c in GALLERY) + "  </url>\n"
    sm += f"  <url>\n    <loc>{SITE}/artikel/</loc>\n    <lastmod>{UPDATED}</lastmod>\n    <priority>0.7</priority>\n  </url>\n"
    for a in ARTICLES:
        sm += f"  <url>\n    <loc>{SITE}/artikel/{a['slug']}/</loc>\n    <lastmod>{UPDATED}</lastmod>\n    <priority>0.8</priority>\n" + img(a["img"], a["img_alt"]) + "  </url>\n"
    sm += "</urlset>\n"
    write("sitemap.xml", sm)

    write("site.webmanifest", json.dumps({
        "name": f"{NAME} — {KEYWORD}", "short_name": NAME, "lang": "ms", "start_url": "/", "display": "standalone",
        "background_color": "#050b16", "theme_color": "#0b1730",
        "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]
    }, ensure_ascii=False, indent=2) + "\n")

if __name__ == "__main__":
    print("Membina laman", NAME, "→", ROOT)
    build_home()
    for a in ARTICLES:
        build_article(a)
    build_article_index()
    build_404()
    build_meta_files()
    print("Siap.")
