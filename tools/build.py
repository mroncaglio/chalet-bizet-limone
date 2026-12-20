# -*- coding: utf-8 -*-
import sys, os, json, html
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i18n import T, REVIEWS, MONTHS, ALT
from terms_i18n import TERMS
import hashlib

FLAG = {
 "en": '<svg viewBox="0 0 30 20" width="26" height="17" aria-hidden="true"><clipPath id="fuk"><rect width="30" height="20" rx="2"/></clipPath><g clip-path="url(#fuk)"><rect width="30" height="20" fill="#012169"/><path d="M0,0 30,20M30,0 0,20" stroke="#fff" stroke-width="4"/><path d="M0,0 30,20M30,0 0,20" stroke="#C8102E" stroke-width="1.5"/><path d="M15,0v20M0,10h30" stroke="#fff" stroke-width="6"/><path d="M15,0v20M0,10h30" stroke="#C8102E" stroke-width="3.4"/></g></svg>',
 "it": '<svg viewBox="0 0 30 20" width="26" height="17" aria-hidden="true"><rect width="10" height="20" fill="#009246"/><rect x="10" width="10" height="20" fill="#fff"/><rect x="20" width="10" height="20" fill="#CE2B37"/></svg>',
 "fr": '<svg viewBox="0 0 30 20" width="26" height="17" aria-hidden="true"><rect width="10" height="20" fill="#0055A4"/><rect x="10" width="10" height="20" fill="#fff"/><rect x="20" width="10" height="20" fill="#EF4135"/></svg>',
 "es": '<svg viewBox="0 0 30 20" width="26" height="17" aria-hidden="true"><rect width="30" height="20" fill="#AA151B"/><rect y="5" width="30" height="10" fill="#F1BF00"/></svg>',
 "nl": '<svg viewBox="0 0 30 20" width="26" height="17" aria-hidden="true"><rect width="30" height="7" fill="#AE1C28"/><rect y="7" width="30" height="6" fill="#fff"/><rect y="13" width="30" height="7" fill="#21468B"/></svg>',
}
LNAME = {"en":"English","it":"Italiano","fr":"Français","es":"Español","nl":"Nederlands"}
def lang_links(lang, href):
    return "".join(f'<a href="{href(l)}" hreflang="{l}" lang="{l}"' + (' aria-current="page"' if l==lang else '') + f'><span class="flag">{FLAG[l]}</span>{LNAME[l]}</a>' for l in LANGS)
def lang_pick(lang, href):
    return f'<details class="lp"><summary aria-label="Language: {LNAME[lang]}"><span class="flag">{FLAG[lang]}</span><span class="caret" aria-hidden="true">▾</span></summary><div class="lp-menu">{lang_links(lang, href)}</div></details>'
_ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def _v(f): return hashlib.md5(open(os.path.join(_ROOT,'assets',f),'rb').read()).hexdigest()[:8]
CSSV,JSV=_v('style.css'),_v('site.js')
OUT = sys.argv[1]
DOMAIN = "https://www.chalet-bizet-limone-piemonte.com"
LANGS = ["en","it","fr","es","nl"]
PATH = {"en":"/","it":"/it/","fr":"/fr/","es":"/es/","nl":"/nl/"}
HERO = ['43','46','01','66','06','03','31']
HERO_POS = {'01':'center 40%','66':'center 60%'}
GAL = ['01', '46', '06', '02', '03', '43', '14', '26', '04', '24', '07', '15', '31', '38', '35', '20', '29', '05', '33', '30', '25', '37', '36', '16', '12', '13', '08', '11', 'icon', '10', '65', '66', '67', '68', '76', '64']
LAT, LNG = 44.1675625, 7.5679375
EMAIL = os.environ.get("SITE_EMAIL","")   # contact address, set by the owner
WA = "31610577479"
AIRBNB = "https://www.airbnb.com/rooms/39750964"
BOOKING = "https://www.booking.com/hotel/it/chalet-bizet-limone-1400.html"
SMOOBU_IFRAME = "https://login.smoobu.com/{lang}/booking-tool/iframe/826921/2116271"  # Limone only (apartment 2116271)
e = html.escape
def alt(lang, n): return ALT["en"].get(n, "Chalet Bizet")

BADGE_T = {
 "en": ("Guest<br>favourite","One of the most loved homes on Airbnb, according to guests","Reviews","Rated by verified guests who stayed at Chalet Bizet"),
 "it": ("Amato dagli<br>ospiti","Uno degli alloggi più amati su Airbnb, secondo gli ospiti","Recensioni","Valutato da ospiti verificati che hanno soggiornato allo Chalet Bizet"),
 "fr": ("Coup de cœur<br>voyageurs","L’un des logements préférés sur Airbnb, d’après les voyageurs","Commentaires","Noté par des voyageurs vérifiés ayant séjourné au Chalet Bizet"),
 "es": ("Favorito entre<br>huéspedes","Uno de los alojamientos más queridos en Airbnb según los huéspedes","Reseñas","Valorado por huéspedes verificados que se alojaron en Chalet Bizet"),
 "nl": ("Favoriet bij<br>gasten","Een van de meest geliefde woningen op Airbnb, volgens gasten","Beoordelingen","Beoordeeld door geverifieerde gasten die in Chalet Bizet verbleven"),
}
_LAUREL = '<svg viewBox="0 0 12 24" fill="#fff" aria-hidden="true"{st}><path d="M9 23C4 20 2 15 3 9" stroke="#fff" stroke-width="1.2" fill="none"/><ellipse cx="2.6" cy="7.5" rx="1.6" ry="3" transform="rotate(-20 2.6 7.5)"/><ellipse cx="2.4" cy="12.5" rx="1.6" ry="3" transform="rotate(-40 2.4 12.5)"/><ellipse cx="3.8" cy="17" rx="1.6" ry="3" transform="rotate(-60 3.8 17)"/><ellipse cx="6.5" cy="20.5" rx="1.5" ry="2.8" transform="rotate(-75 6.5 20.5)"/></svg>'
def badges_html(lang):
    gf, loved, rw, bkt = BADGE_T[lang]; t = T[lang]
    l1 = _LAUREL.replace("{st}",""); l2 = _LAUREL.replace("{st}",' style="transform:scaleX(-1)"')
    return (f'<div class="badges">'
      f'<a class="badge" href="{AIRBNB}" target="_blank" rel="noopener"><span class="b-brand air">Airbnb</span><span class="b-label">{l1}<span>{gf}</span>{l2}</span><span class="b-text">{loved}</span><span class="b-num"><b>5.0</b><i>★★★★★</i></span><span class="b-rev"><b>5</b><span>{rw}</span></span></a>'
      f'<a class="badge" href="{BOOKING}" target="_blank" rel="noopener"><span class="b-brand bk">Booking.com</span><span class="b-label"><span>{t["exceptional"]}</span></span><span class="b-text">{bkt}</span><span class="b-num"><b>9.6</b></span><span class="b-rev"><b>8</b><span>{rw}</span></span></a>'
      f'</div>')

def page(lang):
    t = T[lang]; p = "" if lang=="en" else "../"
    canon = DOMAIN + PATH[lang]
    hreflang = "".join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN+PATH[l]}">' for l in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}/">'
    ld = {"@context":"https://schema.org","@type":"VacationRental","name":"Chalet Bizet – Limone 1400","description":t["desc"],
      "url":canon,"identifier":"IT004110C2U82G2MDH","inLanguage":t["htmllang"],
      "image":[f"{DOMAIN}/img/chalet-bizet-{n}-xl.jpg" for n in ['01','46','06','03','14','31','04','12']],
      "address":{"@type":"PostalAddress","streetAddress":"Panice Soprana, Limone 1400","addressLocality":"Limone Piemonte","postalCode":"12015","addressRegion":"CN","addressCountry":"IT"},
      "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},
      "checkinTime":"16:00","checkoutTime":"10:00","petsAllowed":True,"knowsLanguage":["en","it","fr","es"],
      "containsPlace":{"@type":"Accommodation","additionalType":"EntirePlace","numberOfBedrooms":3,"numberOfBathroomsTotal":2,
        "occupancy":{"@type":"QuantitativeValue","value":8},
        "bed":[{"@type":"BedDetails","numberOfBeds":2,"typeOfBed":"Double"},{"@type":"BedDetails","numberOfBeds":4,"typeOfBed":"Single"}],
        "amenityFeature":[{"@type":"LocationFeatureSpecification","name":a,"value":True} for a in ["ski-in/ski-out","wifiAvailable","parking","evCharger","kitchen","washerDryer","bbq","balcony","petsAllowed","tv"]]},
      "sameAs":[AIRBNB,BOOKING],"logo":f"{DOMAIN}/img/icon-512.png"}
    faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in t["faq"]]}
    nav = "".join(f'<a href="#{i}">{e(n)}</a>' for i,n in zip(["chalet","photos","reviews","location","book"],t["nav"]))
    def lhref(l): return ("./" if lang=="en" else "../") + ("" if l=="en" else l+"/")
    langsw = lang_links(lang, lhref)
    langpick = lang_pick(lang, lhref)
    slides = "".join(f'<div class="slide{" on" if i==0 else ""}" data-bg="{p}img/chalet-bizet-{n}-xl.jpg"' + f' style="background-position:{HERO_POS.get(n,"center")}' + (f';background-image:url({p}img/chalet-bizet-{n}-xl.jpg)' if i==0 else '') + f'" role="img" aria-label="{e(alt(lang,n))}"></div>' for i,n in enumerate(HERO))
    dots = "".join(f'<button class="dot{" on" if i==0 else ""}" aria-label="{i+1}" data-i="{i}"></button>' for i in range(len(HERO)))
    facts = "".join(f'<li><strong>{e(a)}</strong><span>{e(b)}</span></li>' for a,b in t["facts"])
    about = "".join(f"<p>{e(x)}</p>" for x in t["about"])
    rooms = "".join(f'<li><strong>{e(a)}</strong><span>{e(b)}</span></li>' for a,b in t["rooms"])
    amen = "".join(f"<li>{e(a)}</li>" for a in t["amen"])
    gal = "".join(f'<a class="g" href="{p}img/chalet-bizet-{n}-xl.jpg" data-i="{i}"><img src="{p}img/chalet-bizet-{n}-s.jpg" alt="{e(alt(lang,n))}" loading="lazy" decoding="async"></a>' for i,n in enumerate(GAL))
    def rv(r):
        name,src,d,score,txt = r; y,m = d.split("-"); date = f'{MONTHS[lang][int(m)-1]} {y}'
        badge = f'<span class="score">{score}</span>' if src=="booking" else '<span class="stars" aria-label="5/5">★★★★★</span>'
        srcname = "Booking.com" if src=="booking" else "Airbnb"
        return f'<figure class="rv"><div class="rv-top">{badge}<span class="src {src}">{srcname}</span></div><blockquote>“{e(txt[lang])}”</blockquote><figcaption><strong>{e(name)}</strong> · {date}</figcaption></figure>'
    revs = "".join(rv(r) for r in REVIEWS)
    dist = "".join(f'<li><span>{e(a)}</span><strong>{e(b)}</strong></li>' for a,b in t["dist"])
    info = "".join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in t["info"])
    faqh = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in t["faq"])
    bbox = f"{LNG-0.02},{LAT-0.012},{LNG+0.02},{LAT+0.012}"
    wa_msg = {"en":"Hello Marco, I'd like to book Chalet Bizet from … to … for … guests.","it":"Ciao Marco, vorrei prenotare Chalet Bizet dal … al … per … persone.","fr":"Bonjour Marco, je souhaite réserver Chalet Bizet du … au … pour … personnes.","es":"Hola Marco, me gustaría reservar Chalet Bizet del … al … para … personas.","nl":"Hallo Marco, ik wil Chalet Bizet graag boeken van … tot … voor … gasten."}[lang]
    booking_block = (f'<div id="smoobu" data-src="{e(SMOOBU_IFRAME.format(lang=lang))}"></div>' if SMOOBU_IFRAME else f'<p class="fallback">{e(t["book_fallback"])}</p>')
    mail_btn = f'<a class="btn ghost" href="mailto:{EMAIL}?subject=Chalet%20Bizet">{e(t["contact_mail"])}</a>' if EMAIL else ''
    mail_foot = f'<a href="mailto:{EMAIL}">{e(EMAIL)}</a> · ' if EMAIL else ''
    return f'''<!DOCTYPE html>
<html lang="{t["htmllang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{canon}">
{hreflang}
<meta property="og:type" content="website"><meta property="og:title" content="{e(t["title"])}"><meta property="og:description" content="{e(t["desc"])}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{DOMAIN}/img/chalet-bizet-01-xl.jpg"><meta property="og:locale" content="{t["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2b2118">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="{p}img/favicon.svg" type="image/svg+xml"><link rel="icon" href="{p}img/icon-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="{p}img/apple-touch-icon.png">
<link rel="stylesheet" href="{p}assets/style.css?v={CSSV}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faq, ensure_ascii=False)}</script>
</head>
<body>
<header class="top">
 <a class="brand" href="#top"><img src="{p}img/logo-icon-160.png?v=2" width="60" height="60" alt=""><span class="bt">CHALET BIZET<small>LIMONE PIEMONTE 1400</small></span></a>
 <nav class="menu" aria-label="Menu">{nav}<div class="langs menu-langs">{langsw}</div></nav>
 <div class="langs">{langpick}</div>
 <button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
</header>

<section class="hero" id="top" aria-label="Chalet Bizet">
 <div class="slides">{slides}</div>
 <button class="arrow prev" aria-label="{e(t["prev"])}">‹</button><button class="arrow next" aria-label="{e(t["next"])}">›</button>
 <div class="hero-text">
  <p class="kicker">{e(t["kicker"])}</p>
  <h1><span class="name">CHALET BIZET</span><span class="tag">{e(t["tagline"])}</span></h1>
  <a class="btn" href="#book">{e(t["cta"])}</a>
 </div>
 {badges_html(lang)}
 <div class="dots">{dots}</div>
</section>

<main>
<section id="chalet" class="wrap intro">
 <ul class="facts">{facts}</ul>
 <h2>{e(t["about_h"])}</h2>
 {about}
</section>

<section class="wrap two">
 <div><h2>{e(t["rooms_h"])}</h2><ul class="rooms">{rooms}</ul></div>
 <div><h2>{e(t["amen_h"])}</h2><ul class="amen">{amen}</ul></div>
</section>

<section id="photos" class="gallery-sec">
 <div class="wrap"><h2>{e(t["gallery_h"])}</h2><p class="muted">{e(t["gallery_more"])}</p></div>
 <div class="gallery">{gal}</div>
</section>

<section class="wrap seasons">
 <h2>{e(t["seasons_h"])}</h2>
 <div class="cards">
  <article class="card"><img src="{p}img/chalet-bizet-65-l.jpg" alt="{e(alt(lang,"65"))}" loading="lazy"><div><h3>{e(t["winter_h"])}</h3><p>{e(t["winter"])}</p></div></article>
  <article class="card"><img src="{p}img/chalet-bizet-06-l.jpg" alt="{e(alt(lang,"06"))}" loading="lazy"><div><h3>{e(t["summer_h"])}</h3><p>{e(t["summer"])}</p></div></article>
 </div>
</section>

<section id="reviews" class="reviews-sec">
 <div class="wrap">
  <h2>{e(t["reviews_h"])}</h2><p class="muted">{e(t["reviews_sub"])}</p>
  <div class="rv-wrap">
   <button class="rv-arrow prev" aria-label="{e(t["prev"])}">‹</button>
   <div class="rv-viewport"><div class="rv-track">{revs}</div></div>
   <button class="rv-arrow next" aria-label="{e(t["next"])}">›</button>
  </div>
  <div class="rv-dots"></div>
 </div>
</section>

<section id="location" class="wrap two loc">
 <div>
  <h2>{e(t["loc_h"])}</h2><p>{e(t["loc"])}</p>
  <ul class="dist">{dist}</ul>
  <a class="link" href="https://www.google.com/maps/search/?api=1&amp;query={LAT},{LNG}" target="_blank" rel="noopener">{e(t["openmap"])} →</a>
 </div>
 <div class="map"><iframe title="Map" loading="lazy" src="https://www.openstreetmap.org/export/embed.html?bbox={bbox}&amp;layer=mapnik&amp;marker={LAT},{LNG}"></iframe></div>
</section>

<section id="book" class="book-sec">
 <div class="wrap">
  <h2>{e(t["book_h"])}</h2><p>{e(t["book_sub"])}</p>
  <p class="terms-note"><a href="terms/">{e(TERMS[lang]["accept"])}</a></p>
  {booking_block}
  <div class="contact-btns">
   <a class="btn" href="https://wa.me/{WA}?text={quote(wa_msg)}" target="_blank" rel="noopener">{e(t["contact_wa"])}</a>
   {mail_btn}
   <a class="btn ghost" href="{AIRBNB}" target="_blank" rel="noopener">Airbnb</a>
   <a class="btn ghost" href="{BOOKING}" target="_blank" rel="noopener">Booking.com</a>
  </div>
 </div>
</section>

<section class="wrap two">
 <div><h2>{e(t["info_h"])}</h2><dl class="info">{info}</dl></div>
 <div><h2>{e(t["faq_h"])}</h2><div class="faq">{faqh}</div></div>
</section>

<section class="wrap hosts">
 <img class="hosts-photo" src="{p}img/hosts-marco-astrid.jpg" srcset="{p}img/hosts-marco-astrid.jpg 480w, {p}img/hosts-marco-astrid-l.jpg 760w" sizes="(max-width:600px) 80vw, 320px" width="480" height="360" alt="Marco &amp; Astrid" loading="lazy" decoding="async">
 <div><h2>{e(t["hosts_h"])}</h2><p>{e(t["hosts"])}</p></div>
</section>
</main>

<footer class="foot">
 <div class="wrap">
  <p><strong>Chalet Bizet · Limone 1400</strong><br>Panice Soprana, 12015 Limone Piemonte (CN), Italia</p>
  <p>{mail_foot}<a href="https://wa.me/{WA}">WhatsApp +31 6 10577479</a></p>
  <p class="muted">{e(t["footer_lic"])} · © <span class="yr">2026</span> Chalet Bizet. {e(t["rights"])}</p>
  <p><a href="terms/">{e(TERMS[lang]["link"])}</a></p>
  <p class="langs foot-langs">{langsw}</p>
 </div>
</footer>

<div class="lb" hidden><button class="lb-x" aria-label="{e(t["close"])}">×</button><button class="lb-p" aria-label="{e(t["prev"])}">‹</button><img alt=""><button class="lb-n" aria-label="{e(t["next"])}">›</button></div>
<script src="{p}assets/site.js?v={JSV}" defer></script>
</body>
</html>'''

def terms_page(lang):
    t = T[lang]; tm = TERMS[lang]; p = "../" if lang=="en" else "../../"
    url = DOMAIN + PATH[lang] + "terms/"
    hl = "".join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN+PATH[l]}terms/">' for l in LANGS)
    _th = lambda l: f'{p}{"" if l=="en" else l+"/"}terms/'
    langsw = lang_links(lang, _th)
    langpick = lang_pick(lang, _th)
    body = "".join(f'<h2>{e(h)}</h2>' + "".join(f'<p>{e(x)}</p>' for x in ps) for h,ps in tm["s"])
    home = p + ("" if lang=="en" else lang+"/")
    return f'''<!DOCTYPE html>
<html lang="{t["htmllang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(tm["page_title"])}</title>
<link rel="canonical" href="{url}">
{hl}
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="{p}img/favicon.svg" type="image/svg+xml"><link rel="icon" href="{p}img/icon-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="{p}img/apple-touch-icon.png">
<link rel="stylesheet" href="{p}assets/style.css?v={CSSV}">
</head>
<body class="legal">
<header class="top solid">
 <a class="brand" href="{home}"><img src="{p}img/logo-icon-160.png?v=2" width="60" height="60" alt=""><span class="bt">CHALET BIZET<small>LIMONE PIEMONTE 1400</small></span></a>
 <div class="langs" style="margin-left:auto">{langpick}</div>
</header>
<main class="wrap legal-text">
 <p><a href="{home}">← {e(tm["back"])}</a></p>
 <h1>{e(tm["title"])}</h1>
 <p class="muted">{e(tm["updated"])}</p>
 <p>{e(tm["intro"])}</p>
 {body}
</main>
<footer class="foot"><div class="wrap"><p><strong>Chalet Bizet · Limone 1400</strong><br>Panice Soprana, 12015 Limone Piemonte (CN), Italia</p><p><a href="https://wa.me/{WA}">WhatsApp +31 6 10577479</a></p><p class="muted">{e(t["footer_lic"])}</p></div></footer>
</body>
</html>'''

for l in LANGS:
    d = OUT if l=="en" else os.path.join(OUT,l)
    os.makedirs(os.path.join(d,"terms"), exist_ok=True)
    open(os.path.join(d,"terms","index.html"),"w",encoding="utf-8").write(terms_page(l))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d,"index.html"),"w",encoding="utf-8").write(page(l))
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
for l in LANGS:
    sm += f'<url><loc>{DOMAIN+PATH[l]}</loc>' + "".join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{DOMAIN+PATH[k]}"/>' for k in LANGS) + '</url>\n'
for l in LANGS:
    sm += f'<url><loc>{DOMAIN+PATH[l]}terms/</loc>' + "".join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{DOMAIN+PATH[k]}terms/"/>' for k in LANGS) + '</url>\n'
open(os.path.join(OUT,"sitemap.xml"),"w").write(sm + '</urlset>\n')
open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
open(os.path.join(OUT,"CNAME"),"w").write("www.chalet-bizet-limone-piemonte.com\n")
print("built")
