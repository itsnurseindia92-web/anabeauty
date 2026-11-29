# -*- coding: utf-8 -*-
"""
Générateur du site AnaBeauty (Python 3, sans dépendance).
    python3 build.py      ->  génère le site complet dans  public/
Ensuite, mettez en ligne le CONTENU du dossier public/ (Netlify, Hostinger, OVH, etc.).
"""
import json, os, shutil, glob, html, datetime
from urllib.parse import quote

from site_data import BUSINESS as B, SERVICES, REVIEWS
from content.blog_fr import POSTS as POSTS_FR
from content.blog_ar import POSTS as POSTS_AR

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "public")
TODAY = datetime.date.today().isoformat()
SITE = B["site_url"].rstrip("/")

# ------------------------------------------------------------------ helpers
LANG = "fr"
CUR = "index.html"          # chemin de la page en cours (pour les liens relatifs)

def t(fr, ar):
    return fr if LANG == "fr" else ar

def esc(s):
    return html.escape(str(s), quote=True)

def city():
    return B["city_fr"] if LANG == "fr" else B["city_ar"]

def full_path(lang, p):
    return p if lang == "fr" else "ar/" + p

def rel(target):
    """lien relatif depuis la page courante vers un fichier (chemin depuis la racine de public/)."""
    depth = CUR.count("/")
    r = "../" * depth + target
    if r.endswith("index.html"):
        r = r[: -len("index.html")] or "./"
    return r

def L(p):
    """lien vers une page dans la langue courante."""
    return rel(full_path(LANG, p))

def A(p):
    """lien vers un fichier statique (assets)."""
    return rel(p)

def wa(msg=None):
    if msg is None:
        msg = t("Bonjour AnaBeauty 👋 je souhaite prendre rendez-vous.",
                "السلام عليكم AnaBeauty 👋 بغيت ناخد موعد.")
    return "https://wa.me/%s?text=%s" % (B["whatsapp"], quote(msg))

def wa_service(s):
    price = ("%s %d DH" % (t("à partir de", "ابتداءً من"), s["price"])) if s["from"] else "%d DH" % s["price"]
    return wa(t("Bonjour AnaBeauty 👋 je souhaite réserver : %s (%s). Quelles sont vos disponibilités ?" % (s["fr"], price),
                "السلام عليكم AnaBeauty 👋 بغيت نحجز: %s (%s). شنو هي الأوقات المتاحة؟" % (s["ar"], price)))

def name(s):
    return s["fr"] if LANG == "fr" else s["ar"]

def desc(s):
    return s["d_fr"] if LANG == "fr" else s["d_ar"]

def price_html(s, tag="span"):
    pre = "<small>%s </small>" % t("dès", "من") if s["from"] else ""
    return "%s%d <small>DH</small>" % (pre, s["price"])

def svc(i):
    return next(s for s in SERVICES if s["id"] == i)

def find_files(folder, exts):
    out = []
    for e in exts:
        out += glob.glob(os.path.join(ROOT, folder, "*." + e))
        out += glob.glob(os.path.join(ROOT, folder, "*." + e.upper()))
    return sorted(set(out))

def asset_rel(abs_path):
    return os.path.relpath(abs_path, ROOT).replace(os.sep, "/")

def img(name_, alt, cls="", eager=False, w=1400, h=1050):
    return '<img src="%s" alt="%s" width="%d" height="%d"%s%s>' % (
        A("assets/img/stock/%s.jpg" % name_), esc(alt), w, h,
        ' class="%s"' % cls if cls else "",
        ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"')

LOGO = None
for ext in ("png", "svg", "webp", "jpg", "jpeg"):
    if os.path.exists(os.path.join(ROOT, "assets/img/logo." + ext)):
        LOGO = "assets/img/logo." + ext
        break
LOC_VIDEO = next(iter(find_files("assets/video", ["mp4", "webm", "mov"]) and
                      [f for f in find_files("assets/video", ["mp4", "webm", "mov"]) if os.path.basename(f).lower().startswith("localisation")]), None)
HERO_VIDEO = next(iter([f for f in find_files("assets/video", ["mp4", "webm"]) if os.path.basename(f).lower().startswith("hero")]), None)
GAL_VIDEOS = [f for f in find_files("assets/video", ["mp4", "webm", "mov"]) if f not in (LOC_VIDEO, HERO_VIDEO)]
GAL_IMAGES = find_files("assets/img/galerie", ["jpg", "jpeg", "png", "webp"])
REVIEW_SHOTS = find_files("assets/img/avis", ["jpg", "jpeg", "png", "webp"])

# ------------------------------------------------------------------ icônes
I = {
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.3-.6-.4zM12 2C6.5 2 2 6.5 2 12c0 1.8.5 3.5 1.3 4.9L2 22l5.2-1.4c1.4.8 3.1 1.2 4.8 1.2 5.5 0 10-4.5 10-10S17.5 2 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-3.1.8.8-3-.2-.3C4 15 3.6 13.5 3.6 12c0-4.6 3.8-8.4 8.4-8.4s8.4 3.8 8.4 8.4-3.8 8.2-8.4 8.2z"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
 "tag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8z"/><circle cx="7" cy="7" r="1.5"/></svg>',
 "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
 "spark": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3l1.9 5.8L20 10.7l-5.6 2.4L12 19l-2.4-5.9L4 10.7l6.1-1.9z"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/></svg>',
 "scissors": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.1 15.9M14.5 14.5 20 20M8.1 8.1 12 12"/></svg>',
 "calendar": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
 "heart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1L12 21l7.8-7.6 1-1a5.5 5.5 0 0 0 0-7.8z"/></svg>',
 "insta": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 "tiktok": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.6 5.8A4.3 4.3 0 0 1 15.5 3h-3.1v12.4a2.6 2.6 0 1 1-2.6-2.6c.3 0 .5 0 .8.1V9.7a5.7 5.7 0 1 0 4.9 5.7V9a7.4 7.4 0 0 0 4.3 1.4V7.3a4.3 4.3 0 0 1-3.2-1.5z"/></svg>',
 "fb": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 9V7c0-.8.5-1 1-1h2V2h-3c-3 0-4 2-4 4.5V9H7v4h3v9h4v-9h3l.5-4z"/></svg>',
 "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
 "map": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M1 6v16l7-4 8 4 7-4V2l-7 4-8-4-7 4z"/><path d="M8 2v16M16 6v16"/></svg>',
}

# ------------------------------------------------------------------ gabarit
NAV = [("index.html", "Accueil", "الرئيسية"), ("services.html", "Menu & Prix", "الخدمات والأسعار"),
       ("offres.html", "Offres", "العروض"), ("galerie.html", "Galerie", "معرض الصور"),
       ("avis.html", "Avis", "آراء الزبونات"), ("localisation.html", "Nous trouver", "موقعنا"),
       ("blog/index.html", "Blog", "المدونة")]

def logo_html():
    if LOGO:
        return '<img src="%s" alt="AnaBeauty" width="160" height="52">' % A(LOGO)
    return '<span class="logo-word">Ana<span>Beauty</span></span>'

def header(page):
    other = "ar" if LANG == "fr" else "fr"
    nav = "".join('<a href="%s"%s>%s</a>' % (L(p), ' class="active" aria-current="page"' if p == page else "", t(f, a))
                  for p, f, a in NAV)
    return f'''
<div class="topbar">{t("✨ Prix promo sur tous nos soins : brushing dès 40 DH, manucure 50 DH —", "✨ أسعار ترويجية على جميع الخدمات: براشينغ من 40 درهم، مانيكير 50 درهم —")} <a href="{wa()}" target="_blank" rel="noopener">{t("Réservez sur WhatsApp", "احجزي عبر واتساب")}</a></div>
<header class="header">
  <div class="container">
    <a class="logo" href="{L("index.html")}" aria-label="AnaBeauty – {t("accueil", "الرئيسية")}">{logo_html()}</a>
    <nav class="nav" id="nav" aria-label="{t("Navigation principale", "القائمة الرئيسية")}">{nav}</nav>
    <div class="header-cta">
      <a class="lang" href="{rel(full_path(other, page))}" hreflang="{other}" lang="{other}">{"العربية" if other == "ar" else "Français"}</a>
      <a class="btn btn-wa btn-sm" href="{wa()}" target="_blank" rel="noopener">{I["wa"]}{t("Réserver", "احجزي")}</a>
      <button class="burger" aria-label="Menu" aria-controls="nav" aria-expanded="false">{I["menu"]}</button>
    </div>
  </div>
</header>'''

def socials():
    out = ""
    if B["instagram"]: out += '<a href="%s" target="_blank" rel="noopener" aria-label="Instagram">%s</a>' % (B["instagram"], I["insta"])
    if B["tiktok"]: out += '<a href="%s" target="_blank" rel="noopener" aria-label="TikTok">%s</a>' % (B["tiktok"], I["tiktok"])
    if B["facebook"]: out += '<a href="%s" target="_blank" rel="noopener" aria-label="Facebook">%s</a>' % (B["facebook"], I["fb"])
    out += '<a href="%s" target="_blank" rel="noopener" aria-label="WhatsApp">%s</a>' % (wa(), I["wa"])
    return '<div class="socials">%s</div>' % out

def address_line():
    return t("%s, %s %s, Maroc" % (B["street"], B["postal"], B["city_fr"]),
             "%s، %s %s، المغرب" % (B["street_ar"], B["city_ar"], B["postal"]))

def footer():
    svc_links = "".join('<li><a href="%s">%s</a></li>' % (L(p), t(f, a)) for p, f, a in [
        ("coiffure.html", "Coiffure à %s" % B["city_fr"], "تصفيف الشعر في %s" % B["city_ar"]),
        ("ongles.html", "Onglerie & manucure", "الأظافر والمانيكير"),
        ("services.html", "Menu & tarifs", "قائمة الأسعار"),
        ("offres.html", "Offres du moment", "عروض الشهر")])
    info_links = "".join('<li><a href="%s">%s</a></li>' % (L(p), t(f, a)) for p, f, a in [
        ("a-propos.html", "À propos", "من نحن"), ("avis.html", "Avis clientes", "آراء الزبونات"),
        ("faq.html", "Questions fréquentes", "أسئلة شائعة"), ("blog/index.html", "Blog beauté", "مدونة الجمال"),
        ("localisation.html", "Accès & itinéraire", "الموقع والاتجاهات")])
    return f'''
<footer class="footer">
  <div class="container">
    <div class="cols">
      <div>
        <a class="logo" href="{L("index.html")}">{logo_html() if not LOGO else '<span class="logo-word">Ana<span>Beauty</span></span>'}</a>
        <p style="margin-top:14px">{t("Salon de coiffure & onglerie à %s. Brushing, wavy, balayage, soin protéine, BIAB, capsules, manucure et pédicure spa — à prix promo." % B["city_fr"],
                                       "صالون تصفيف الشعر والأظافر في %s. براشينغ، ويفي، بالاياج، بروتين، BIAB، كبسولات، مانيكير وباديكير سبا — بأسعار ترويجية." % B["city_ar"])}</p>
        {socials()}
      </div>
      <div><h4>{t("Prestations", "الخدمات")}</h4><ul>{svc_links}</ul></div>
      <div><h4>{t("Infos", "معلومات")}</h4><ul>{info_links}</ul></div>
      <div>
        <h4>{t("Contact", "اتصلي بنا")}</h4>
        <ul>
          <li><a href="{B["maps_url"]}" target="_blank" rel="noopener">{address_line()}</a></li>
          <li><a href="tel:{B["phone_tel"]}" dir="ltr">{B["phone_display"]}</a></li>
          <li><a href="{wa()}" target="_blank" rel="noopener">WhatsApp : <span dir="ltr">{B["phone_display"]}</span></a></li>
        </ul>
      </div>
    </div>
    <div class="copy"><span>© <span data-year>{datetime.date.today().year}</span> AnaBeauty — {city()}</span><span>{t("Réservation rapide sur WhatsApp", "الحجز السريع عبر واتساب")}</span></div>
  </div>
</footer>
<a class="wa-float" href="{wa()}" target="_blank" rel="noopener" aria-label="WhatsApp">{I["wa"]}<span class="bubble">{t("Une question ? Écrivez-nous 💬", "عندك سؤال؟ راسلينا 💬")}</span></a>
<nav class="mbar" aria-label="{t("Actions rapides", "إجراءات سريعة")}">
  <a href="tel:{B["phone_tel"]}">{I["phone"]}{t("Appeler", "اتصال")}</a>
  <a href="{B["maps_url"]}" target="_blank" rel="noopener">{I["pin"]}{t("Itinéraire", "الاتجاه")}</a>
  <a class="wa" href="{wa()}" target="_blank" rel="noopener">{I["wa"]}{t("Réserver", "احجزي الآن")}</a>
</nav>'''

def business_schema():
    offers = [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["fr"] if LANG == "fr" else s["ar"]},
               "price": s["price"], "priceCurrency": "MAD"} for s in SERVICES]
    d = {
        "@context": "https://schema.org", "@type": ["BeautySalon", "HairSalon", "NailSalon"],
        "@id": SITE + "/#salon", "name": "AnaBeauty", "url": SITE + "/",
        "image": SITE + "/assets/img/stock/salon-rose.jpg",
        "telephone": B["phone_tel"], "priceRange": "40 – 600 MAD", "currenciesAccepted": "MAD",
        "address": {"@type": "PostalAddress", "streetAddress": B["street"], "addressLocality": B["city_fr"],
                    "postalCode": B["postal"], "addressCountry": "MA"},
        "geo": {"@type": "GeoCoordinates", "latitude": B["lat"], "longitude": B["lng"]},
        "hasMap": B["maps_url"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": t("Menu & tarifs", "قائمة الأسعار"), "itemListElement": offers},
    }
    same = [x for x in (B["instagram"], B["tiktok"], B["facebook"]) if x]
    if same: d["sameAs"] = same
    if LOGO: d["logo"] = SITE + "/" + LOGO
    return d

def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + full_path(LANG, p).replace("index.html", "")}
        for i, (n, p) in enumerate(items)]}

def set_cur(path):
    global CUR
    CUR = full_path(LANG, path)

def page(path, title, description, body, schemas=None, og_img="salon-rose", nav_key=None, keywords=""):
    global CUR
    CUR = full_path(LANG, path)
    canon = SITE + "/" + CUR.replace("index.html", "")
    fr_url = SITE + "/" + full_path("fr", path).replace("index.html", "")
    ar_url = SITE + "/" + full_path("ar", path).replace("index.html", "")
    schemas = [business_schema()] + (schemas or [])
    ld = "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(s, ensure_ascii=False) for s in schemas)
    fonts = ("https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Jost:wght@400;500;600;700&display=swap"
             if LANG == "fr" else
             "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,600&family=El+Messiri:wght@500;600;700&family=Tajawal:wght@400;500;700&display=swap")
    favicon = A(LOGO) if LOGO else A("assets/img/favicon.svg")
    doc = f'''<!doctype html>
<html lang="{LANG}" dir="{"rtl" if LANG == "ar" else "ltr"}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
{'<meta name="keywords" content="%s">' % esc(keywords) if keywords else ""}
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="fr-MA" href="{fr_url}">
<link rel="alternate" hreflang="ar-MA" href="{ar_url}">
<link rel="alternate" hreflang="x-default" href="{fr_url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="geo.region" content="MA">
<meta name="geo.placename" content="{B["city_fr"]}">
<meta name="geo.position" content="{B["lat"]};{B["lng"]}">
<meta name="ICBM" content="{B["lat"]}, {B["lng"]}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AnaBeauty">
<meta property="og:locale" content="{"fr_MA" if LANG == "fr" else "ar_MA"}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/img/stock/{og_img}.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#22161b">
<link rel="icon" href="{favicon}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}">
<link rel="stylesheet" href="{A("assets/css/style.css")}">
{ld}
</head>
<body>
{header(nav_key or path)}
<main>
{body}
</main>
{footer()}
<script src="{A("assets/js/main.js")}" defer></script>
</body>
</html>'''
    dest = os.path.join(OUT, CUR)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(doc)
    SITEMAP.append((canon, fr_url, ar_url))

SITEMAP = []

# ------------------------------------------------------------------ blocs réutilisables
def hero_small(title_html, lead, crumbs, image="salon-rose"):
    cr = " / ".join(('<a href="%s">%s</a>' % (L(p), n)) if p else n for n, p in crumbs)
    return f'''
<section class="hero hero-small">
  <div class="hero-bg">{img(image, "", eager=True)}</div>
  <div class="container"><div class="hero-inner">
    <div class="breadcrumb">{cr}</div>
    <h1>{title_html}</h1>
    <p class="lead">{lead}</p>
    <div class="btn-row"><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{I["wa"]}{t("Réserver sur WhatsApp", "احجزي عبر واتساب")}</a>
    <a class="btn btn-light" href="tel:{B["phone_tel"]}">{I["phone"]}<span dir="ltr">{B["phone_display"]}</span></a></div>
  </div></div>
</section>'''

def service_card(s):
    return f'''
<article class="card reveal svc" data-cat="{s["cat"]}">
  <div class="card-img">{img(s["img"], name(s) + " – AnaBeauty " + city())}<span class="promo-flag">{t("Promo", "عرض")}</span><span class="price-tag">{price_html(s)}</span></div>
  <div class="card-body"><h3>{name(s)}</h3><p>{desc(s)}</p>
  <a class="btn btn-wa btn-sm" href="{wa_service(s)}" target="_blank" rel="noopener">{I["wa"]}{t("Réserver", "احجزي")}</a></div>
</article>'''

def services_grid(cat=None, tabs=True):
    items = [s for s in SERVICES if cat is None or s["cat"] == cat]
    tb = ""
    if tabs and cat is None:
        tb = f'''<div class="tabs" data-tabs=".svc" role="tablist">
<button class="tab active" data-filter="all" role="tab" aria-selected="true">{t("Tout", "الكل")}</button>
<button class="tab" data-filter="cheveux" role="tab" aria-selected="false">{t("Cheveux", "الشعر")}</button>
<button class="tab" data-filter="ongles" role="tab" aria-selected="false">{t("Ongles & soins", "الأظافر والعناية")}</button></div>'''
    return tb + '<div class="grid g-4">%s</div>' % "".join(service_card(s) for s in items)

def menu_block(cat):
    rows = "".join(f'''<div class="menu-row"><span class="n">{name(s)}<small>{desc(s)}</small></span><span class="dots"></span>
<span class="p">{price_html(s)}</span><a class="mini-wa" href="{wa_service(s)}" target="_blank" rel="noopener" aria-label="{t("Réserver", "احجزي")} {esc(name(s))}">{I["wa"]}</a></div>'''
                   for s in SERVICES if s["cat"] == cat)
    title = t("Cheveux", "الشعر") if cat == "cheveux" else t("Ongles & soins", "الأظافر والعناية")
    sub = (t("Brushing, wavy, balayage et soin protéine.", "براشينغ، ويفي، بالاياج وبروتين.") if cat == "cheveux"
           else t("Manucure, pédicure, BIAB, capsules et faux ongles.", "مانيكير، باديكير، BIAB، كبسولات وأظافر اصطناعية."))
    return f'<div class="menu-block reveal"><span class="eyebrow">{t("Menu", "القائمة")}</span><h3>{title}</h3><p>{sub}</p>{rows}</div>'

def trust_strip():
    items = [("tag", t("Prix promo", "أسعار ترويجية"), t("Brushing dès 40 DH", "براشينغ من 40 درهم")),
             ("wa", t("Réservation WhatsApp", "الحجز عبر واتساب"), t("Réponse rapide", "رد سريع")),
             ("shield", t("Hygiène soignée", "نظافة وعناية"), t("Matériel propre & désinfecté", "أدوات نظيفة ومعقمة")),
             ("spark", t("Cheveux + ongles", "الشعر + الأظافر"), t("Tout au même endroit", "كل شيء في مكان واحد"))]
    return '<section class="trust"><div class="container">%s</div></section>' % "".join(
        f'<div class="trust-item"><span class="ico">{I[i]}</span><div><strong>{a}</strong><span>{b}</span></div></div>' for i, a, b in items)

def steps_block():
    st = [("chat", t("Écrivez-nous sur WhatsApp", "راسلينا على واتساب"), t("Dites-nous la prestation souhaitée et le jour qui vous arrange. Le message est déjà pré-rempli.", "قولي لينا الخدمة اللي بغيتي والنهار اللي مناسب ليك. الرسالة مكتوبة مسبقاً.")),
          ("calendar", t("On confirme votre créneau", "كنأكدو ليك الموعد"), t("Nous vous proposons une heure et vous recevez la confirmation directement sur WhatsApp.", "كنقترحو عليك ساعة وكتوصلك رسالة التأكيد مباشرة فواتساب.")),
          ("heart", t("Venez vous faire chouchouter", "أجي ودلّلي راسك"), t("Suivez la vidéo d'accès ou le lien Google Maps, on s'occupe du reste.", "تبعي فيديو الموقع أو رابط Google Maps، والباقي علينا."))]
    cards = "".join(f'<div class="step reveal"><div class="ico">{I[i]}</div><h3>{a}</h3><p>{b}</p></div>' for i, a, b in st)
    return f'''
<section class="section">
  <div class="container">
    <div class="section-head reveal"><span class="eyebrow">{t("Réservation", "الحجز")}</span><h2>{t("Réserver en 30 secondes", "احجزي في 30 ثانية")}</h2>
    <p>{t("Pas d'application, pas de formulaire : un simple message WhatsApp suffit.", "بلا تطبيق وبلا استمارة: غير رسالة واتساب وصافي.")}</p></div>
    <div class="grid g-3 steps">{cards}</div>
    <div class="btn-row center"><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{I["wa"]}{t("Ouvrir WhatsApp", "افتحي واتساب")}</a></div>
  </div>
</section>'''

def offer_banner():
    picks = [svc("brushing"), svc("wavy"), svc("manucure"), svc("pedicure"), svc("biab"), svc("capsule-permanent")]
    ops = "".join(f'<div class="op"><b>{s["price"]} DH</b><span>{name(s)}</span></div>' for s in picks)
    return f'''
<div class="offer reveal">
  <div class="offer-text">
    <span class="eyebrow" style="color:var(--gold-l)">{t("Offres du moment", "عروض الوقت الحالي")}</span>
    <h2>{t("Des prix promo sur <em>tous</em> nos soins", "أسعار ترويجية على <em>جميع</em> خدماتنا")}</h2>
    <p>{t("Nos tarifs sont déjà remisés : vous payez le prix affiché, sans surprise. Profitez-en tant que l'offre est en cours !",
          "أسعارنا مخفّضة من الأصل: كتخلصي الثمن المكتوب بلا مفاجآت. استافدي قبل ما يسالي العرض!")}</p>
    <div class="offer-prices">{ops}</div>
    <div class="btn-row"><a class="btn btn-wa" href="{wa(t("Bonjour AnaBeauty 👋 je souhaite profiter de vos offres promo.", "السلام عليكم AnaBeauty 👋 بغيت نستافد من العروض ديالكم."))}" target="_blank" rel="noopener">{I["wa"]}{t("Profiter de l'offre", "استافدي من العرض")}</a>
    <a class="btn btn-light" href="{L("services.html")}">{t("Voir tout le menu", "شوفي القائمة كاملة")}</a></div>
  </div>
  <div class="offer-media">{img("ongles-capsules", t("Pose de capsules et vernis permanent", "كبسولات وفيرني دائم"))}</div>
</div>'''

def reviews_block(full=False):
    cards = ""
    for r in REVIEWS:
        stars = "★" * int(r.get("stars", 5)) + "☆" * (5 - int(r.get("stars", 5)))
        cards += f'''<div class="review reveal"><div class="stars" aria-label="{r.get("stars",5)}/5">{stars}</div><p>« {esc(r["text"])} »</p>
<div class="who"><span class="avatar">{esc(r["name"][:1])}</span><div><strong>{esc(r["name"])}</strong><small>{esc(r.get("service",""))} · {esc(r.get("source","Google"))}</small></div></div></div>'''
    shots = "".join('<img src="%s" alt="%s" loading="lazy">' % (A(asset_rel(p)), t("Avis d'une cliente AnaBeauty", "رأي زبونة AnaBeauty"))
                    for p in (REVIEW_SHOTS if full else REVIEW_SHOTS[:6]))
    out = ""
    if cards:
        out += '<div class="grid g-3">%s</div>' % cards
    if shots:
        out += '<div class="review-shots" style="margin-top:24px">%s</div>' % shots
    if not out:
        out = f'''<div class="review-cta reveal"><div class="stars" style="font-size:1.6rem">★★★★★</div>
<h3 style="margin:10px 0">{t("Vous êtes déjà venue chez AnaBeauty ?", "سبق ليك جيتي عند AnaBeauty؟")}</h3>
<p>{t("Votre avis aide d'autres femmes à nous découvrir. Laissez-nous quelques mots sur Google, ça prend 30 secondes 💕",
      "رأيك كيعاون نساء أخريات يتعرفو علينا. خلّي لينا كلمة على Google، كتاخد غير 30 ثانية 💕")}</p></div>'''
    return out + f'''<div class="btn-row center"><a class="btn btn-dark" href="{B["google_review_url"]}" target="_blank" rel="noopener">{I["star"] if "star" in I else ""}{t("Laisser un avis Google", "اكتبي رأيك على Google")}</a>
<a class="btn btn-ghost" href="{B["maps_url"]}" target="_blank" rel="noopener">{t("Voir nos avis sur Google Maps", "شوفي آراءنا على Google Maps")}</a></div>'''

def video_box():
    if LOC_VIDEO:
        return f'''<div class="video-box"><video controls playsinline preload="metadata" poster="{A("assets/img/stock/salon-rose.jpg")}">
<source src="{A(asset_rel(LOC_VIDEO))}" type="video/mp4">{t("Votre navigateur ne lit pas la vidéo.", "المتصفح ديالك ما كيقراش الفيديو.")}</video></div>'''
    return f'''<div class="video-box"><div class="video-ph">{img("salon-moderne", "")}<div>
<p style="color:#fff;font-size:1.2rem;font-weight:600">🎬 {t("Vidéo : comment venir chez AnaBeauty", "فيديو: كيفاش توصلي لـ AnaBeauty")}</p>
<p style="color:#eee;margin:8px 0 18px">{t("Ajoutez votre vidéo dans assets/video/localisation.mp4", "أضيفي الفيديو في assets/video/localisation.mp4")}</p>
<a class="btn btn-light btn-sm" href="{B["maps_url"]}" target="_blank" rel="noopener">{I["pin"]}{t("Ouvrir l'itinéraire", "افتحي الاتجاه")}</a></div></div></div>'''

def map_box():
    src = "https://maps.google.com/maps?q=%s,%s&z=16&hl=%s&output=embed" % (B["lat"], B["lng"], LANG)
    return f'<div class="map-box"><iframe src="{src}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="{t("Carte – AnaBeauty", "خريطة – AnaBeauty")}" allowfullscreen></iframe></div>'

def hours_html():
    if not B["hours"]:
        return t("Sur rendez-vous — écrivez-nous sur WhatsApp pour connaître les créneaux disponibles.",
                 "بالموعد — راسلينا على واتساب باش تعرفي الأوقات المتاحة.")
    rows = "".join("<tr><td>%s</td><td dir='ltr'>%s</td></tr>" % (d_fr if LANG == "fr" else d_ar, h) for d_fr, d_ar, h in B["hours"])
    return '<table class="hours">%s</table>' % rows

def location_block(heading=True):
    head = f'''<div class="section-head reveal"><span class="eyebrow">{t("Nous trouver", "موقعنا")}</span>
<h2>{t("Votre salon à %s" % B["city_fr"], "الصالون ديالك في %s" % B["city_ar"])}</h2>
<p>{t("Regardez la vidéo pour arriver sans vous perdre, ou ouvrez directement l'itinéraire Google Maps.", "شوفي الفيديو باش توصلي بلا ما تتلفي، أو افتحي الاتجاه مباشرة فـ Google Maps.")}</p></div>''' if heading else ""
    return f'''{head}
<div class="loc-grid">
  {video_box()}
  <div style="display:grid;gap:22px">
    {map_box()}
    <ul class="info-list" style="margin-top:0">
      <li><span class="ico">{I["pin"]}</span><div><strong>{t("Adresse", "العنوان")}</strong>{address_line()}</div></li>
      <li><span class="ico">{I["wa"]}</span><div><strong>WhatsApp & {t("téléphone", "الهاتف")}</strong><a href="tel:{B["phone_tel"]}" dir="ltr">{B["phone_display"]}</a></div></li>
      <li><span class="ico">{I["clock"]}</span><div style="flex:1"><strong>{t("Horaires", "أوقات العمل")}</strong>{hours_html()}</div></li>
    </ul>
    <div class="btn-row" style="margin-top:0"><a class="btn btn-dark" href="{B["maps_url"]}" target="_blank" rel="noopener">{I["map"]}{t("Itinéraire Google Maps", "الاتجاه عبر Google Maps")}</a>
    <a class="btn btn-wa" href="{wa(t("Bonjour AnaBeauty 👋 pouvez-vous m'envoyer la localisation du salon ?", "السلام عليكم AnaBeauty 👋 ممكن تصيفطو لي اللوكاليزاسيون ديال الصالون؟"))}" target="_blank" rel="noopener">{I["wa"]}{t("Recevoir la localisation", "توصلي باللوكاليزاسيون")}</a></div>
  </div>
</div>'''

def big_cta(title=None, text=None, image="salon-noir"):
    title = title or t("Prête à vous sentir belle ?", "واجدة تحسي براسك زوينة؟")
    text = text or t("Un message WhatsApp et votre rendez-vous est calé. Places limitées aux prix promo.", "رسالة واتساب وحدة والموعد ديالك واجد. الأماكن محدودة بأسعار العرض.")
    return f'''<section class="big-cta">{img(image, "")}<div class="container reveal"><h2>{title}</h2><p>{text}</p>
<div class="btn-row center"><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{I["wa"]}{t("Réserver sur WhatsApp", "احجزي عبر واتساب")}</a>
<a class="btn btn-light" href="tel:{B["phone_tel"]}">{I["phone"]}{t("Appeler", "اتصلي")}</a></div></div></section>'''

def gallery_items(limit=None):
    items = []
    for v in GAL_VIDEOS:
        items.append('<figure><video src="%s" controls playsinline preload="metadata" muted></video></figure>' % A(asset_rel(v)))
    for p in GAL_IMAGES:
        items.append('<figure><img src="%s" alt="%s" loading="lazy"></figure>' % (A(asset_rel(p)), t("Réalisation AnaBeauty %s" % B["city_fr"], "من أعمال AnaBeauty %s" % B["city_ar"])))
    if not items:
        stock = [("brushing", t("Brushing", "براشينغ")), ("ongles-capsules", t("Capsules", "كبسولات")), ("cheveux-wavy", "Wavy"),
                 ("salon-rose", t("Le salon", "الصالون")), ("ongles-biab", "BIAB"), ("balayage", t("Balayage", "بالاياج")),
                 ("manucure", t("Manucure", "مانيكير")), ("bac-shampoing", t("Soin au bac", "العناية بالشعر")), ("faux-ongles", t("Faux ongles", "أظافر اصطناعية")),
                 ("salon-moderne", t("Espace coiffure", "فضاء التصفيف")), ("spa", t("Soin spa", "عناية سبا")), ("cheveux-boucles", t("Cheveux bouclés", "شعر كيرلي"))]
        items = ['<figure>%s<figcaption>%s</figcaption></figure>' % (img(n, c), c) for n, c in stock]
    return '<div class="gallery">%s</div>' % "".join(items[:limit] if limit else items)

FAQ = [
    ("Faut-il prendre rendez-vous ?", "واش خاص نآخد موعد؟",
     "C'est fortement conseillé pour être servie sans attendre. Envoyez-nous simplement un message WhatsApp avec la prestation et le jour souhaités, nous vous confirmons un créneau.",
     "ننصحوك بزاف باش ما تتسنايش. صيفطي لينا غير رسالة واتساب فيها الخدمة والنهار اللي بغيتي، ونأكدو ليك الموعد."),
    ("Les prix affichés sont-ils les prix finaux ?", "واش الأثمنة المكتوبة هي الأثمنة النهائية؟",
     "Oui. Nos prix sont déjà en promotion et vous payez le prix affiché. Seul le balayage est « à partir de 600 DH », car le tarif dépend de la longueur et de l'épaisseur des cheveux.",
     "إيه. الأثمنة ديالنا مخفضة من الأصل وكتخلصي الثمن المكتوب. غير البالاياج اللي كيبدا من 600 درهم حيت الثمن كيتبدل حسب الطول وكثافة الشعر."),
    ("Combien de temps tient un vernis permanent ou des capsules ?", "شحال كيدوم الفيرني الدائم ولا الكبسولات؟",
     "En général autour de 3 semaines, selon la pousse de vos ongles et votre quotidien. Nous vous donnons nos conseils d'entretien après chaque pose.",
     "عادةً حوالي 3 أسابيع، حسب نمو أظافرك ونمط حياتك. كنعطيوك النصائح ديال العناية من بعد كل تركيب."),
    ("C'est quoi le BIAB ?", "شنو هو BIAB؟",
     "BIAB signifie « Builder In A Bottle » : un gel de renforcement appliqué sur l'ongle naturel. Il le rend plus solide, l'aide à pousser sans casser, avec un rendu naturel et brillant.",
     "BIAB معناه «Builder In A Bottle»: جل تقوية كيتحط على الظفر الطبيعي. كيخليه أقوى وكيعاونو يطول بلا ما يتكسر، بمظهر طبيعي ولامع."),
    ("Combien de temps dure un soin protéine ?", "شحال كيدوم البروتين؟",
     "Le résultat dure généralement plusieurs semaines (souvent 2 à 3 mois) selon le type de cheveux et l'entretien. Un shampoing sans sulfate prolonge l'effet.",
     "النتيجة كتدوم عادةً عدة أسابيع (غالباً من شهرين لـ 3 شهور) حسب نوع الشعر والعناية. الشامبوان بلا سولفات كيطوّل المفعول."),
    ("Où se trouve le salon ?", "فين كاين الصالون؟",
     "Au %s, %s. Une vidéo d'accès et l'itinéraire Google Maps sont disponibles sur notre page « Nous trouver »." % (B["street"], B["city_fr"]),
     "في %s، %s. كاين فيديو كيوضح الطريق ورابط Google Maps فصفحة «موقعنا»." % (B["street_ar"], B["city_ar"])),
    ("Puis-je venir avec mes amies ou pour une mariée ?", "واش نقدر نجي مع صاحباتي ولا لعروسة؟",
     "Avec plaisir ! Pour un groupe, une mariée ou une fête, écrivez-nous sur WhatsApp à l'avance pour organiser les créneaux ensemble.",
     "مرحبا بيكم! للمجموعة، العروسة ولا الحفلات، راسلينا فواتساب من قبل باش ننظمو المواعيد مع بعض."),
    ("Faites-vous la coiffure et les ongles le même jour ?", "واش كديرو الشعر والأظافر فنفس النهار؟",
     "Oui, c'est l'avantage d'AnaBeauty : brushing + manucure, wavy + pédicure… Dites-nous ce que vous voulez et on organise votre passage.",
     "إيه، هادي هي الميزة ديال AnaBeauty: براشينغ + مانيكير، ويفي + باديكير… قولي لينا شنو بغيتي ونرتبو ليك الزيارة."),
]

def faq_html(items=None):
    items = items or FAQ
    return '<div class="faq">%s</div>' % "".join(
        '<details class="reveal"><summary>%s</summary><p>%s</p></details>' % (t(qf, qa), t(rf, ra)) for qf, qa, rf, ra in items)

def faq_schema(items=None):
    items = items or FAQ
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": t(qf, qa), "acceptedAnswer": {"@type": "Answer", "text": t(rf, ra)}} for qf, qa, rf, ra in items]}

def posts():
    out = []
    for p in (POSTS_FR if LANG == "fr" else POSTS_AR):
        q = dict(p)
        for k in ("title", "seo_title", "desc"):
            q[k] = q[k].replace("[[CITY]]", city())
        out.append(q)
    return out

def post_cards(limit=None):
    ps = posts()[:limit] if limit else posts()
    return '<div class="grid g-3">%s</div>' % "".join(f'''
<a class="card post-card reveal" href="{L("blog/%s.html" % p["slug"])}">
  <div class="card-img">{img(p["img"], p["title"])}</div>
  <div class="card-body"><span class="meta">{p["cat"]} · {p["read"]} min</span><h3>{p["title"]}</h3><p>{p["desc"]}</p><span class="more">{t("Lire l'article →", "اقرئي المقال ←")}</span></div>
</a>''' for p in ps)

# ------------------------------------------------------------------ PAGES
def build_home():
    set_cur("index.html")
    if HERO_VIDEO:
        bg = '<video autoplay muted loop playsinline poster="%s"><source src="%s" type="video/mp4"></video>' % (A("assets/img/stock/salon-rose.jpg"), A(asset_rel(HERO_VIDEO)))
    else:
        bg = img("salon-rose", t("Salon de coiffure AnaBeauty à %s" % B["city_fr"], "صالون AnaBeauty في %s" % B["city_ar"]), eager=True)
    body = f'''
<section class="hero">
  <div class="hero-bg">{bg}</div>
  <div class="container"><div class="hero-inner">
    <span class="eyebrow" style="color:var(--gold-l)">{t("Salon de coiffure & onglerie · %s" % B["city_fr"], "صالون الشعر والأظافر · %s" % B["city_ar"])}</span>
    <h1>{t("Belle jusqu'au bout <em>des cheveux</em> et des ongles", "جمالك من <em>الشعر</em> حتى الأظافر")}</h1>
    <p class="lead">{t("Brushing, wavy, balayage, soin protéine, BIAB, capsules, manucure et pédicure spa — par une équipe passionnée, à des prix promo pensés pour vous.",
                        "براشينغ، ويفي، بالاياج، بروتين، BIAB، كبسولات، مانيكير وباديكير سبا — مع فريق شغوف، وبأسعار ترويجية مناسبة ليك.")}</p>
    <div class="hero-badges">
      <span class="pill">{t("Brushing", "براشينغ")} <b>40 DH</b></span><span class="pill">Wavy <b>50 DH</b></span>
      <span class="pill">{t("Manucure", "مانيكير")} <b>50 DH</b></span><span class="pill">BIAB <b>100 DH</b></span>
    </div>
    <div class="btn-row"><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{I["wa"]}{t("Réserver sur WhatsApp", "احجزي عبر واتساب")}</a>
    <a class="btn btn-light" href="{L("services.html")}">{t("Voir le menu & les prix", "شوفي الخدمات والأسعار")}</a></div>
  </div></div>
</section>
{trust_strip()}

<section class="section">
  <div class="container split">
    <div class="split-media reveal">{img("salon-moderne", t("Intérieur du salon de coiffure", "داخل صالون الحلاقة"))}
      <div class="float-card"><div class="big">{t("dès 40", "من 40")} DH</div><small>{t("Des soins pros à prix doux, sans surprise.", "خدمات احترافية بأثمنة مناسبة، بلا مفاجآت.")}</small></div></div>
    <div class="reveal">
      <span class="eyebrow">{t("Bienvenue chez AnaBeauty", "مرحبا بك في AnaBeauty")}</span>
      <h2>{t("Votre moment beauté, à %s" % B["city_fr"], "لحظة الجمال ديالك، في %s" % B["city_ar"])}</h2>
      <p style="margin-top:16px">{t("Chez AnaBeauty, on prend le temps de vous écouter. Que vous veniez pour un brushing express avant le travail, des ongles parfaits pour un mariage ou une vraie transformation avec un balayage, vous repartez avec le sourire — et un look qui vous ressemble.",
                                     "فـ AnaBeauty كناخدو الوقت باش نسمعو ليك. سواء جيتي لبراشينغ سريع قبل الخدمة، أظافر مثالية لعرس، أو تغيير حقيقي ببالاياج، غادي تخرجي فرحانة — وبلوك كيشبه ليك.")}</p>
      <ul class="checklist">
        <li>{t("Coiffure <b>et</b> onglerie au même endroit : gagnez du temps.", "الشعر <b>و</b>الأظافر فنفس البلاصة: ربحي الوقت.")}</li>
        <li>{t("Des prix déjà remisés, affichés clairement.", "أثمنة مخفضة ومكتوبة بوضوح.")}</li>
        <li>{t("Une équipe attentive, des conseils personnalisés.", "فريق منتبه ونصائح على حسابك.")}</li>
        <li>{t("Réservation en un message WhatsApp.", "الحجز برسالة واتساب وحدة.")}</li>
      </ul>
      <div class="btn-row"><a class="btn btn-dark" href="{L("a-propos.html")}">{t("Découvrir le salon", "اكتشفي الصالون")}</a></div>
    </div>
  </div>
</section>

<section class="section tint" id="services">
  <div class="container">
    <div class="section-head reveal"><span class="eyebrow">{t("Nos prestations", "خدماتنا")}</span><h2>{t("Menu & prix promo", "القائمة والأسعار الترويجية")}</h2>
    <p>{t("Cliquez sur « Réserver » : WhatsApp s'ouvre avec votre prestation déjà écrite.", "كليكي على «احجزي»: واتساب غادي يتحل والخدمة مكتوبة مسبقاً.")}</p></div>
    {services_grid()}
  </div>
</section>

<section class="section"><div class="container">{offer_banner()}</div></section>

{steps_block()}

<section class="section tint">
  <div class="container">
    <div class="section-head reveal"><span class="eyebrow">{t("Galerie", "المعرض")}</span><h2>{t("Nos réalisations", "من أعمالنا")}</h2></div>
    {gallery_items(6)}
    <div class="btn-row center"><a class="btn btn-ghost" href="{L("galerie.html")}">{t("Voir toute la galerie", "شوفي المعرض كامل")}</a></div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head reveal"><span class="eyebrow">{t("Avis clientes", "آراء الزبونات")}</span><h2>{t("Elles nous font confiance", "كيثيقو فينا")}</h2></div>
    {reviews_block()}
  </div>
</section>

<section class="section tint"><div class="container">{location_block()}</div></section>

<section class="section">
  <div class="container">
    <div class="section-head reveal"><span class="eyebrow">{t("Blog beauté", "مدونة الجمال")}</span><h2>{t("Conseils de pros", "نصائح المحترفات")}</h2></div>
    {post_cards(3)}
    <div class="btn-row center"><a class="btn btn-ghost" href="{L("blog/index.html")}">{t("Tous les articles", "جميع المقالات")}</a></div>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="section-head reveal"><span class="eyebrow">FAQ</span><h2>{t("Vos questions", "أسئلتكم")}</h2></div>
    {faq_html(FAQ[:5])}
  </div>
</section>
{big_cta()}'''
    page("index.html",
         t("AnaBeauty – Salon de coiffure & ongles à %s | Prix promo" % B["city_fr"], "AnaBeauty – صالون تصفيف الشعر والأظافر في %s | أسعار ترويجية" % B["city_ar"]),
         t("Salon de coiffure et onglerie à %s : brushing 40 DH, wavy 50 DH, balayage, soin protéine, BIAB, capsules, manucure & pédicure spa. Réservez sur WhatsApp." % B["city_fr"],
           "صالون تصفيف الشعر والأظافر في %s: براشينغ 40 درهم، ويفي 50 درهم، بالاياج، بروتين، BIAB، كبسولات، مانيكير وباديكير سبا. احجزي عبر واتساب." % B["city_ar"]),
         body, [faq_schema(FAQ[:5])],
         keywords=t("salon de coiffure %s, coiffeuse %s, onglerie %s, brushing %s, manucure %s, balayage %s" % ((B["city_fr"],) * 6),
                    "صالون حلاقة %s, صالون تجميل %s, أظافر %s, براشينغ %s, مانيكير %s" % ((B["city_ar"],) * 5)))

def build_services():
    set_cur("services.html")
    body = f'''
{hero_small(t("Menu & tarifs", "الخدمات والأسعار"), t("Tous nos prix sont déjà en promotion. Choisissez votre soin et réservez en un clic sur WhatsApp.", "جميع الأثمنة مخفضة من الأصل. اختاري الخدمة واحجزي بكليك وحدة فواتساب."),
            [(t("Accueil", "الرئيسية"), "index.html"), (t("Menu & prix", "الأسعار"), None)], "outils")}
<section class="section"><div class="container"><div class="menu-wrap">{menu_block("cheveux")}{menu_block("ongles")}</div>
<p class="note center" style="margin-top:20px">{t("Balayage : tarif selon longueur et épaisseur. Demandez un devis gratuit sur WhatsApp avec une photo de vos cheveux.", "البالاياج: الثمن حسب الطول والكثافة. طلبي تقدير مجاني فواتساب مع صورة ديال شعرك.")}</p></div></section>
<section class="section tint"><div class="container">
  <div class="section-head reveal"><span class="eyebrow">{t("En images", "بالصور")}</span><h2>{t("Choisissez votre soin", "اختاري الخدمة ديالك")}</h2></div>
  {services_grid()}
</div></section>
<section class="section"><div class="container split">
  <div class="reveal"><span class="eyebrow">{t("Envie de tout ?", "بغيتي كلشي؟")}</span><h2>{t("Combinez cheveux + ongles", "جمعي الشعر + الأظافر")}</h2>
  <p style="margin-top:14px">{t("Brushing + manucure, wavy + pédicure spa, BIAB + brushing avant une soirée… Dites-nous ce qui vous fait envie, on organise tout pour que vous ressortiez prête en une seule visite.",
                                "براشينغ + مانيكير، ويفي + باديكير سبا، BIAB + براشينغ قبل سهرة… قولي لينا شنو بغيتي ونرتبو كلشي باش تخرجي واجدة فزيارة وحدة.")}</p>
  <div class="btn-row"><a class="btn btn-wa" href="{wa(t("Bonjour AnaBeauty 👋 je voudrais combiner plusieurs prestations (cheveux + ongles).", "السلام عليكم AnaBeauty 👋 بغيت نجمع بزاف ديال الخدمات (الشعر + الأظافر)."))}" target="_blank" rel="noopener">{I["wa"]}{t("Composer mon rendez-vous", "رتبي الموعد ديالي")}</a></div></div>
  <div class="split-media reveal">{img("pose-ongles", t("Pose d'ongles en salon", "تركيب الأظافر فالصالون"))}</div>
</div></section>
{big_cta()}'''
    offers_list = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "item": {"@type": "Service", "name": name(s), "description": desc(s),
         "provider": {"@id": SITE + "/#salon"}, "areaServed": city(),
         "offers": {"@type": "Offer", "price": s["price"], "priceCurrency": "MAD"}}} for i, s in enumerate(SERVICES)]}
    page("services.html",
         t("Tarifs coiffure & ongles à %s – Menu AnaBeauty" % B["city_fr"], "أسعار الشعر والأظافر في %s – قائمة AnaBeauty" % B["city_ar"]),
         t("Prix AnaBeauty %s : brushing 40 DH, wavy 50 DH, balayage dès 600 DH, protéine 400 DH, BIAB 100 DH, capsules 120 DH, manucure 50 DH, pédicure 60 DH." % B["city_fr"],
           "أسعار AnaBeauty %s: براشينغ 40 درهم، ويفي 50، بالاياج من 600، بروتين 400، BIAB 100، كبسولات 120، مانيكير 50، باديكير 60 درهم." % B["city_ar"]),
         body, [offers_list, crumbs_schema([(t("Accueil", "الرئيسية"), "index.html"), (t("Menu & prix", "الأسعار"), "services.html")])], og_img="outils")

def build_category(cat):
    is_hair = cat == "cheveux"
    path = "coiffure.html" if is_hair else "ongles.html"
    set_cur(path)
    title_h = (t("Coiffure à %s : brushing, wavy, balayage & protéine" % B["city_fr"], "تصفيف الشعر في %s: براشينغ، ويفي، بالاياج وبروتين" % B["city_ar"]) if is_hair
               else t("Onglerie à %s : BIAB, capsules, manucure & pédicure" % B["city_fr"], "الأظافر في %s: BIAB، كبسولات، مانيكير وباديكير" % B["city_ar"]))
    lead = (t("Des cheveux lisses, ondulés ou lumineux : nos coiffeuses subliment votre chevelure à prix promo.", "شعر ناعم، متموج أو مشرق: كنزيّنو شعرك بأسعار ترويجية.") if is_hair
            else t("Des ongles solides, élégants et qui tiennent : BIAB, capsules, faux ongles, manucure et pédicure spa.", "أظافر قوية وأنيقة وكتدوم: BIAB، كبسولات، أظافر اصطناعية، مانيكير وباديكير سبا."))
    intro = (t(f"""Vous cherchez un <strong>salon de coiffure à {B["city_fr"]}</strong> qui allie savoir-faire et petits prix ? Chez AnaBeauty, chaque prestation commence par un diagnostic rapide : texture, longueur, état de la fibre et résultat souhaité. Ensuite, on adapte la technique — brushing lissant ou volumineux, ondulations wavy, balayage sur-mesure ou soin protéine réparateur.""",
               f"""كتقلبي على <strong>صالون تصفيف الشعر في {B["city_ar"]}</strong> كيجمع بين الحرفية والأثمنة المناسبة؟ فـ AnaBeauty كل خدمة كتبدا بتشخيص سريع: نوع الشعر، الطول، الحالة والنتيجة اللي بغيتي. من بعد كنختارو التقنية المناسبة — براشينغ ناعم أو بالحجم، تموجات ويفي، بالاياج على المقاس أو بروتين لإصلاح الشعر.""") if is_hair else
             t(f"""Une <strong>onglerie à {B["city_fr"]}</strong> où l'hygiène et la précision passent avant tout. Que vous vouliez renforcer vos ongles naturels avec le BIAB, allonger avec des capsules ou simplement chouchouter vos mains et vos pieds avec une manucure ou une pédicure spa, AnaBeauty vous propose un résultat net et durable, à prix promo.""",
               f"""<strong>صالون أظافر في {B["city_ar"]}</strong> فين النظافة والدقة قبل كلشي. سواء بغيتي تقوّي أظافرك الطبيعية بـ BIAB، تطوليهم بالكبسولات، أو غير تدلّلي يديك ورجليك بمانيكير أو باديكير سبا، AnaBeauty كتقدم ليك نتيجة نقية وكتدوم، بأسعار ترويجية."""))
    related = [p for p in posts() if p["topic"] == cat][:3]
    rel_html = '<div class="grid g-3">%s</div>' % "".join(f'''<a class="card post-card reveal" href="{L("blog/%s.html" % p["slug"])}"><div class="card-img">{img(p["img"], p["title"])}</div>
<div class="card-body"><span class="meta">{p["cat"]}</span><h3>{p["title"]}</h3><span class="more">{t("Lire →", "اقرئي ←")}</span></div></a>''' for p in related)
    faq_sel = [FAQ[i] for i in ((0, 1, 4, 7) if is_hair else (0, 2, 3, 7))]
    body = f'''
{hero_small(title_h, lead, [(t("Accueil", "الرئيسية"), "index.html"), (t("Coiffure", "الشعر") if is_hair else t("Ongles", "الأظافر"), None)], "brushing" if is_hair else "manucure")}
<section class="section"><div class="container split">
  <div class="reveal"><span class="eyebrow">{t("Notre savoir-faire", "الخبرة ديالنا")}</span><h2>{t("Pourquoi choisir AnaBeauty ?", "علاش تختاري AnaBeauty؟")}</h2>
  <p style="margin-top:14px">{intro}</p>
  <ul class="checklist">
    <li>{t("Prix promo affichés, sans surprise", "أسعار ترويجية مكتوبة، بلا مفاجآت")}</li>
    <li>{t("Conseils personnalisés avant chaque prestation", "نصائح على حسابك قبل كل خدمة")}</li>
    <li>{t("Réservation immédiate sur WhatsApp", "حجز فوري عبر واتساب")}</li>
  </ul></div>
  <div class="split-media reveal">{img("cheveux-wavy" if is_hair else "ongles-biab", title_h)}</div>
</div></section>
<section class="section tint"><div class="container">
  <div class="section-head reveal"><span class="eyebrow">{t("Prestations & prix", "الخدمات والأسعار")}</span><h2>{t("Nos soins", "خدماتنا")} {t("cheveux", "للشعر") if is_hair else t("ongles", "للأظافر")}</h2></div>
  {services_grid(cat)}
</div></section>
<section class="section"><div class="container">
  <div class="section-head reveal"><span class="eyebrow">{t("Conseils", "نصائح")}</span><h2>{t("À lire sur notre blog", "اقرئي فالمدونة ديالنا")}</h2></div>
  {rel_html}
</div></section>
<section class="section tint"><div class="container"><div class="section-head reveal"><h2>FAQ</h2></div>{faq_html(faq_sel)}</div></section>
<section class="section"><div class="container">{location_block()}</div></section>
{big_cta()}'''
    page(path,
         t(("Salon de coiffure %s – Brushing, Wavy, Balayage | AnaBeauty" if is_hair else "Onglerie %s – BIAB, Capsules, Manucure | AnaBeauty") % B["city_fr"],
           ("صالون الحلاقة %s – براشينغ، ويفي، بالاياج | AnaBeauty" if is_hair else "الأظافر %s – BIAB، كبسولات، مانيكير | AnaBeauty") % B["city_ar"]),
         (t("Salon de coiffure à %s : brushing 40 DH, wavy 50 DH, balayage dès 600 DH, soin protéine 400 DH. Réservation WhatsApp." % B["city_fr"],
            "صالون تصفيف الشعر في %s: براشينغ 40 درهم، ويفي 50، بالاياج من 600، بروتين 400 درهم. الحجز عبر واتساب." % B["city_ar"]) if is_hair else
          t("Onglerie à %s : BIAB 100 DH, capsules 120 DH, faux ongles 70 DH, manucure 50 DH, pédicure spa 180 DH. Réservation WhatsApp." % B["city_fr"],
            "الأظافر في %s: BIAB 100 درهم، كبسولات 120، أظافر اصطناعية 70، مانيكير 50، باديكير سبا 180 درهم. الحجز عبر واتساب." % B["city_ar"])),
         body, [faq_schema(faq_sel), crumbs_schema([(t("Accueil", "الرئيسية"), "index.html"), (title_h, path)])],
         og_img="brushing" if is_hair else "manucure", nav_key="services.html")

def build_offres():
    set_cur("offres.html")
    body = f'''
{hero_small(t("Offres & promotions", "العروض والتخفيضات"), t("Tous nos soins sont actuellement à prix promo. Réservez vite : les créneaux partent rapidement !", "جميع الخدمات حالياً بأسعار ترويجية. احجزي بالزربة: المواعيد كيتعمرو بسرعة!"),
            [(t("Accueil", "الرئيسية"), "index.html"), (t("Offres", "العروض"), None)], "ongles-capsules")}
<section class="section"><div class="container">{offer_banner()}</div></section>
<section class="section tint"><div class="container">
  <div class="section-head reveal"><span class="eyebrow">{t("Nos idées combo", "أفكار الكومبو")}</span><h2>{t("Les duos préférés de nos clientes", "الثنائيات المفضلة عند زبوناتنا")}</h2>
  <p>{t("Combinez deux prestations dans la même visite. Total calculé sur nos prix promo.", "جمعي جوج خدمات فنفس الزيارة. المجموع محسوب على أثمنة العرض.")}</p></div>
  <div class="grid g-3">{combo("brushing", "manucure", t("Express & soignée", "سريعة وأنيقة"))}{combo("wavy", "biab", t("Look soirée", "لوك السهرة"))}{combo("manucure-spa", "pedicure", t("Mains & pieds", "اليدين والرجلين"))}</div>
</div></section>
{steps_block()}
<section class="section tint"><div class="container"><div class="section-head reveal"><span class="eyebrow">{t("Tous les prix", "جميع الأثمنة")}</span><h2>{t("Le menu complet", "القائمة الكاملة")}</h2></div>
<div class="menu-wrap">{menu_block("cheveux")}{menu_block("ongles")}</div></div></section>
{big_cta(t("Les prix promo ne dureront pas toujours", "الأثمنة الترويجية ما غاديش تبقى ديما"), t("Réservez maintenant pour bloquer votre créneau au tarif actuel.", "احجزي دابا باش تضمني الموعد بالثمن الحالي."))}'''
    page("offres.html",
         t("Offres & promos beauté à %s – AnaBeauty" % B["city_fr"], "عروض وتخفيضات التجميل في %s – AnaBeauty" % B["city_ar"]),
         t("Promotions AnaBeauty %s : brushing 40 DH, wavy 50 DH, manucure 50 DH, pédicure 60 DH, BIAB 100 DH. Réservez sur WhatsApp." % B["city_fr"],
           "عروض AnaBeauty %s: براشينغ 40 درهم، ويفي 50، مانيكير 50، باديكير 60، BIAB 100 درهم. احجزي عبر واتساب." % B["city_ar"]),
         body, og_img="ongles-capsules")

def combo(a, b, label):
    sa, sb = svc(a), svc(b)
    total = sa["price"] + sb["price"]
    msg = t("Bonjour AnaBeauty 👋 je souhaite réserver le duo %s + %s (%d DH)." % (sa["fr"], sb["fr"], total),
            "السلام عليكم AnaBeauty 👋 بغيت نحجز الثنائي %s + %s (%d درهم)." % (sa["ar"], sb["ar"], total))
    return f'''<div class="card reveal"><div class="card-img">{img(sa["img"], name(sa))}<span class="price-tag">{total} <small>DH</small></span></div>
<div class="card-body"><span class="tag">{label}</span><h3>{name(sa)} + {name(sb)}</h3><p>{sa["price"]} DH + {sb["price"]} DH</p>
<a class="btn btn-wa btn-sm" href="{wa(msg)}" target="_blank" rel="noopener">{I["wa"]}{t("Réserver ce duo", "احجزي هاد الثنائي")}</a></div></div>'''

def build_galerie():
    set_cur("galerie.html")
    body = f'''
{hero_small(t("Galerie", "معرض الصور"), t("Brushings, wavy, balayages, ongles… découvrez nos réalisations en photos et vidéos.", "براشينغ، ويفي، بالاياج، أظافر… اكتشفي أعمالنا بالصور والفيديوهات."),
            [(t("Accueil", "الرئيسية"), "index.html"), (t("Galerie", "المعرض"), None)], "salon-moderne")}
<section class="section"><div class="container">{gallery_items()}
<div class="btn-row center"><a class="btn btn-wa" href="{wa(t("Bonjour AnaBeauty 👋 j'ai vu votre galerie, je voudrais le même résultat !", "السلام عليكم AnaBeauty 👋 شفت المعرض ديالكم وبغيت نفس النتيجة!"))}" target="_blank" rel="noopener">{I["wa"]}{t("Je veux le même résultat", "بغيت نفس النتيجة")}</a></div></div></section>
{big_cta()}'''
    page("galerie.html", t("Galerie photos & vidéos – AnaBeauty %s" % B["city_fr"], "معرض الصور والفيديو – AnaBeauty %s" % B["city_ar"]),
         t("Découvrez les réalisations d'AnaBeauty à %s : brushing, wavy, balayage, BIAB, capsules, manucure et pédicure." % B["city_fr"],
           "اكتشفي أعمال AnaBeauty في %s: براشينغ، ويفي، بالاياج، BIAB، كبسولات، مانيكير وباديكير." % B["city_ar"]), body, og_img="salon-moderne")

def build_avis():
    set_cur("avis.html")
    body = f'''
{hero_small(t("Avis de nos clientes", "آراء زبوناتنا"), t("Leur satisfaction est notre meilleure publicité. Merci pour votre confiance 💕", "رضاهم هو أحسن إشهار لينا. شكراً على الثقة ديالكم 💕"),
            [(t("Accueil", "الرئيسية"), "index.html"), (t("Avis", "الآراء"), None)], "equipe")}
<section class="section"><div class="container">{reviews_block(full=True)}</div></section>
<section class="section tint"><div class="container split">
  <div class="reveal"><h2>{t("Votre avis compte", "رأيك مهم")}</h2><p style="margin-top:14px">{t("Après votre passage, laissez-nous un avis sur Google : cela nous aide énormément et permet à d'autres femmes de nous trouver. Vous pouvez aussi nous envoyer une photo de votre résultat sur WhatsApp !",
     "من بعد الزيارة ديالك، خلي لينا رأي على Google: كيعاونا بزاف وكيخلي نساء أخريات يلقاونا. وتقدري تصيفطي لينا صورة النتيجة فواتساب!")}</p>
  <div class="btn-row"><a class="btn btn-dark" href="{B["google_review_url"]}" target="_blank" rel="noopener">{t("Laisser un avis Google", "اكتبي رأيك على Google")}</a>
  <a class="btn btn-wa" href="{wa(t("Bonjour AnaBeauty 👋 voici mon avis :", "السلام عليكم AnaBeauty 👋 هادا هو رأيي:"))}" target="_blank" rel="noopener">{I["wa"]}{t("Envoyer sur WhatsApp", "صيفطي فواتساب")}</a></div></div>
  <div class="split-media reveal">{img("equipe", t("L'équipe AnaBeauty", "فريق AnaBeauty"))}</div>
</div></section>
<section class="section"><div class="container">{location_block()}</div></section>
{big_cta()}'''
    page("avis.html", t("Avis clientes – AnaBeauty salon de coiffure %s" % B["city_fr"], "آراء الزبونات – صالون AnaBeauty %s" % B["city_ar"]),
         t("Lisez les avis de nos clientes sur AnaBeauty, salon de coiffure et onglerie à %s, et partagez votre expérience." % B["city_fr"],
           "اقرئي آراء زبوناتنا على AnaBeauty، صالون الشعر والأظافر في %s، وشاركي تجربتك." % B["city_ar"]), body, og_img="equipe")

def build_localisation():
    set_cur("localisation.html")
    body = f'''
{hero_small(t("Nous trouver à %s" % B["city_fr"], "موقعنا في %s" % B["city_ar"]), address_line(),
            [(t("Accueil", "الرئيسية"), "index.html"), (t("Nous trouver", "موقعنا"), None)], "salon-noir")}
<section class="section"><div class="container">{location_block()}</div></section>
<section class="section tint"><div class="container split">
  <div class="reveal"><span class="eyebrow">{t("Accès", "الوصول")}</span><h2>{t("Comment venir ?", "كيفاش توصلي؟")}</h2>
  <ul class="checklist">
    <li>{t("<b>En taxi / petit taxi</b> : indiquez « Avenue Mohammed V, Villa Atar » ou montrez le lien Google Maps au chauffeur.", "<b>بالطاكسي</b>: قولي «شارع محمد الخامس، فيلا أطار» أو وريه رابط Google Maps.")}</li>
    <li>{t("<b>En voiture</b> : lancez l'itinéraire Google Maps depuis le bouton ci-dessus.", "<b>بالطوموبيل</b>: افتحي الاتجاه فـ Google Maps من الزر الفوق.")}</li>
    <li>{t("<b>Perdue ?</b> Envoyez-nous un message WhatsApp, on vous guide en direct.", "<b>تلفتي؟</b> صيفطي لينا رسالة فواتساب ونوجّهوك مباشرة.")}</li>
  </ul>
  <div class="btn-row"><a class="btn btn-wa" href="{wa(t("Bonjour AnaBeauty 👋 je suis en route, pouvez-vous me guider ?", "السلام عليكم AnaBeauty 👋 أنا فالطريق، ممكن توجهوني؟"))}" target="_blank" rel="noopener">{I["wa"]}{t("Me guider sur WhatsApp", "وجّهوني فواتساب")}</a></div></div>
  <div class="split-media reveal">{img("salon-rose", t("Entrée du salon AnaBeauty", "مدخل صالون AnaBeauty"))}</div>
</div></section>
{big_cta()}'''
    page("localisation.html", t("Adresse & itinéraire – AnaBeauty %s" % B["city_fr"], "العنوان والاتجاه – AnaBeauty %s" % B["city_ar"]),
         t("AnaBeauty, %s, %s. Vidéo d'accès, carte Google Maps, téléphone et WhatsApp %s." % (B["street"], B["city_fr"], B["phone_display"]),
           "AnaBeauty، %s، %s. فيديو الطريق، خريطة Google Maps، الهاتف وواتساب %s." % (B["street_ar"], B["city_ar"], B["phone_display"])),
         body, og_img="salon-noir")

def build_apropos():
    set_cur("a-propos.html")
    body = f'''
{hero_small(t("À propos d'AnaBeauty", "من نحن"), t("Un salon pensé pour que chaque femme se sente belle, écoutée et bien accueillie.", "صالون مصمم باش كل مرا تحس براسها زوينة، مسموعة ومرحب بيها."),
            [(t("Accueil", "الرئيسية"), "index.html"), (t("À propos", "من نحن"), None)], "equipe")}
<section class="section"><div class="container split">
  <div class="split-media reveal">{img("salon-rose", t("Le salon AnaBeauty", "صالون AnaBeauty"))}</div>
  <div class="reveal"><span class="eyebrow">{t("Notre histoire", "قصتنا")}</span><h2>{t("La beauté accessible, sans compromis", "الجمال في متناول الجميع، بلا تنازلات")}</h2>
  <p style="margin-top:14px">{t("AnaBeauty est né d'une idée simple : offrir à %s un salon où l'on prend soin de vous comme d'une amie, avec un vrai savoir-faire et des prix justes. Cheveux et ongles réunis sous le même toit, pour que votre moment beauté soit simple, agréable et efficace." % B["city_fr"],
     "AnaBeauty تولد من فكرة بسيطة: نقدمو فـ %s صالون فين كنهتمو بيك بحال صاحبتنا، بحرفية حقيقية وأثمنة معقولة. الشعر والأظافر تحت سقف واحد، باش لحظة الجمال ديالك تكون ساهلة، زوينة وفعالة." % B["city_ar"])}</p>
  <div class="stats"><div><b>{len(SERVICES)}</b><span>{t("prestations", "خدمة")}</span></div><div><b>40 DH</b><span>{t("prix de départ", "ثمن البداية")}</span></div><div><b>1</b><span>{t("message pour réserver", "رسالة باش تحجزي")}</span></div></div></div>
</div></section>
<section class="section tint"><div class="container">
  <div class="section-head reveal"><span class="eyebrow">{t("Nos valeurs", "قيمنا")}</span><h2>{t("Ce qui nous engage", "اللي كنلتازمو بيه")}</h2></div>
  <div class="grid g-3">
    <div class="step reveal"><div class="ico">{I["shield"]}</div><h3>{t("Hygiène", "النظافة")}</h3><p>{t("Outils nettoyés et désinfectés, poste propre pour chaque cliente.", "أدوات منظفة ومعقمة، وبلاصة نقية لكل زبونة.")}</p></div>
    <div class="step reveal"><div class="ico">{I["heart"]}</div><h3>{t("Écoute", "الإنصات")}</h3><p>{t("On vous conseille honnêtement selon vos cheveux, vos ongles et votre style.", "كننصحوك بصراحة حسب شعرك، أظافرك والستيل ديالك.")}</p></div>
    <div class="step reveal"><div class="ico">{I["tag"]}</div><h3>{t("Transparence", "الشفافية")}</h3><p>{t("Des prix clairs, affichés, déjà remisés. Pas de mauvaise surprise.", "أثمنة واضحة ومكتوبة ومخفضة. بلا مفاجآت خايبة.")}</p></div>
  </div></div></section>
{big_cta()}'''
    page("a-propos.html", t("À propos – AnaBeauty, salon de coiffure à %s" % B["city_fr"], "من نحن – AnaBeauty، صالون الحلاقة في %s" % B["city_ar"]),
         t("Découvrez AnaBeauty, salon de coiffure et onglerie à %s : notre histoire, nos valeurs et notre engagement qualité." % B["city_fr"],
           "تعرفي على AnaBeauty، صالون الشعر والأظافر في %s: قصتنا، قيمنا والتزامنا بالجودة." % B["city_ar"]), body, og_img="equipe")

def build_faq():
    set_cur("faq.html")
    body = f'''
{hero_small(t("Questions fréquentes", "أسئلة شائعة"), t("Tout ce qu'il faut savoir avant votre rendez-vous chez AnaBeauty.", "كل ما خاصك تعرفي قبل الموعد ديالك فـ AnaBeauty."),
            [(t("Accueil", "الرئيسية"), "index.html"), ("FAQ", None)], "bac-shampoing")}
<section class="section"><div class="container">{faq_html()}
<div class="btn-row center"><a class="btn btn-wa" href="{wa(t("Bonjour AnaBeauty 👋 j'ai une question :", "السلام عليكم AnaBeauty 👋 عندي سؤال:"))}" target="_blank" rel="noopener">{I["wa"]}{t("Une autre question ? WhatsApp", "سؤال آخر؟ واتساب")}</a></div></div></section>
{big_cta()}'''
    page("faq.html", t("FAQ – Salon de coiffure & ongles AnaBeauty %s" % B["city_fr"], "أسئلة شائعة – AnaBeauty %s" % B["city_ar"]),
         t("Réservation, prix, durée du vernis permanent, BIAB, soin protéine, accès : toutes les réponses d'AnaBeauty %s." % B["city_fr"],
           "الحجز، الأثمنة، مدة الفيرني الدائم، BIAB، البروتين، الوصول: جميع أجوبة AnaBeauty %s." % B["city_ar"]),
         body, [faq_schema()], og_img="bac-shampoing")

def build_blog():
    set_cur("blog/index.html")
    body = f'''
{hero_small(t("Le blog beauté AnaBeauty", "مدونة الجمال AnaBeauty"), t("Conseils cheveux, ongles et soins par nos expertes à %s." % B["city_fr"], "نصائح للشعر والأظافر والعناية من خبيراتنا في %s." % B["city_ar"]),
            [(t("Accueil", "الرئيسية"), "index.html"), ("Blog", None)], "outils")}
<section class="section"><div class="container">{post_cards()}</div></section>
{big_cta()}'''
    page("blog/index.html", t("Blog beauté – conseils coiffure & ongles | AnaBeauty %s" % B["city_fr"], "مدونة الجمال – نصائح الشعر والأظافر | AnaBeauty %s" % B["city_ar"]),
         t("Conseils de pros : brushing, wavy, balayage, soin protéine, BIAB, capsules, manucure et pédicure à %s." % B["city_fr"],
           "نصائح احترافية: براشينغ، ويفي، بالاياج، بروتين، BIAB، كبسولات، مانيكير وباديكير في %s." % B["city_ar"]),
         body, nav_key="blog/index.html", og_img="outils")
    for p in posts():
        build_post(p)

def fill(text):
    """remplace les jetons dans les articles : [[CITY]] [[WA]] [[P:id]] [[L:page]]"""
    import re
    text = text.replace("[[CITY]]", city())
    text = text.replace("[[WA]]", wa())
    text = text.replace("[[PHONE]]", B["phone_display"])
    text = re.sub(r"\[\[P:([\w-]+)\]\]", lambda m: str(svc(m.group(1))["price"]), text)
    text = re.sub(r"\[\[WAS:([\w-]+)\]\]", lambda m: wa_service(svc(m.group(1))), text)
    text = re.sub(r"\[\[L:([\w./-]+)\]\]", lambda m: L(m.group(1)), text)
    return text

def build_post(p):
    import re
    set_cur("blog/%s.html" % p["slug"])
    content = fill(p["body"])
    heads = re.findall(r'<h2 id="([\w-]+)">(.*?)</h2>', content)
    toc = ('<nav class="toc"><strong>%s</strong><ol>%s</ol></nav>' % (t("Sommaire", "المحتوى"), "".join('<li><a href="#%s">%s</a></li>' % h for h in heads))) if heads else ""
    s = svc(p["service"])
    cta = f'''<div class="cta-box"><h3>{t("Envie de l'essayer ?", "بغيتي تجربي؟")}</h3><p>{name(s)} — {price_html(s)} {t("chez AnaBeauty, %s" % B["city_fr"], "عند AnaBeauty، %s" % B["city_ar"])}</p>
<div class="btn-row"><a class="btn btn-wa" href="{wa_service(s)}" target="_blank" rel="noopener">{I["wa"]}{t("Réserver sur WhatsApp", "احجزي عبر واتساب")}</a><a class="btn btn-light" href="{L("services.html")}">{t("Voir les prix", "شوفي الأثمنة")}</a></div></div>'''
    others = [o for o in posts() if o["slug"] != p["slug"]]
    others = sorted(others, key=lambda o: o["topic"] != p["topic"])[:3]
    more = '<div class="grid g-3">%s</div>' % "".join(f'''<a class="card post-card" href="{L("blog/%s.html" % o["slug"])}"><div class="card-img">{img(o["img"], o["title"])}</div>
<div class="card-body"><span class="meta">{o["cat"]}</span><h3>{o["title"]}</h3></div></a>''' for o in others)
    body = f'''
<section class="hero hero-small"><div class="hero-bg">{img(p["img"], "", eager=True)}</div><div class="container"><div class="hero-inner">
<div class="breadcrumb"><a href="{L("index.html")}">{t("Accueil", "الرئيسية")}</a> / <a href="{L("blog/index.html")}">Blog</a> / {p["cat"]}</div>
<h1>{p["title"]}</h1><p class="lead">{p["desc"]}</p>
<div class="article-meta"><span>{t("Par l'équipe AnaBeauty", "بقلم فريق AnaBeauty")}</span><span>· {p["read"]} {t("min de lecture", "دقائق قراءة")}</span><span>· {p["date"]}</span></div></div></div></section>
<section class="section"><article class="container article">
{toc}
{content}
{cta}
</article></section>
<section class="section tint"><div class="container"><div class="section-head"><h2>{t("À lire aussi", "اقرئي أيضاً")}</h2></div>{more}</div></section>'''
    schema = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"],
              "image": SITE + "/assets/img/stock/%s.jpg" % p["img"], "datePublished": p["date"], "dateModified": TODAY,
              "inLanguage": LANG, "author": {"@type": "Organization", "name": "AnaBeauty"},
              "publisher": {"@id": SITE + "/#salon"}, "mainEntityOfPage": SITE + "/" + full_path(LANG, "blog/%s.html" % p["slug"])}
    schemas = [schema, crumbs_schema([(t("Accueil", "الرئيسية"), "index.html"), ("Blog", "blog/index.html"), (p["title"], "blog/%s.html" % p["slug"])])]
    if p.get("faq"):
        schemas.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": fill(a)}} for q, a in p["faq"]]})
    page("blog/%s.html" % p["slug"], p["seo_title"], p["desc"], body, schemas, og_img=p["img"], nav_key="blog/index.html", keywords=p.get("kw", ""))

def build_404():
    set_cur("404.html")
    body = f'''<section class="section notfound"><div class="container"><h1>404</h1><p style="margin:14px 0 24px">{t("Oups, cette page n'existe pas.", "سمحي لينا، هاد الصفحة ما كايناش.")}</p>
<div class="btn-row center"><a class="btn btn-dark" href="{L("index.html")}">{t("Retour à l'accueil", "الرجوع للرئيسية")}</a><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{I["wa"]}WhatsApp</a></div></div></section>'''
    page("404.html", "404 – AnaBeauty", t("Page introuvable.", "الصفحة غير موجودة."), body)
    SITEMAP.pop()

# ------------------------------------------------------------------ build
def main():
    global LANG
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"))
    for LANG in ("fr", "ar"):
        globals()["LANG"] = LANG
        build_home(); build_services(); build_category("cheveux"); build_category("ongles")
        build_offres(); build_galerie(); build_avis(); build_localisation(); build_apropos(); build_faq(); build_blog(); build_404()
    # sitemap avec alternates
    urls = []
    seen = set()
    for canon, fr, ar in SITEMAP:
        if canon in seen: continue
        seen.add(canon)
        prio = "1.0" if canon.rstrip("/") in (SITE, SITE + "/ar") else ("0.7" if "/blog/" in canon else "0.8")
        urls.append(f'''  <url><loc>{canon}</loc><lastmod>{TODAY}</lastmod><priority>{prio}</priority>
    <xhtml:link rel="alternate" hreflang="fr-MA" href="{fr}"/><xhtml:link rel="alternate" hreflang="ar-MA" href="{ar}"/></url>''')
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n%s\n</urlset>\n' % "\n".join(urls))
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE)
    n = sum(len(fs) for _, _, fs in os.walk(OUT) if True)
    print("✅ Site généré dans public/  (%d pages HTML)" % len(seen))
    if not LOGO: print("ℹ️  Logo : ajoutez assets/img/logo.png pour remplacer le logo texte.")
    if not LOC_VIDEO: print("ℹ️  Vidéo : ajoutez assets/video/localisation.mp4 pour la vidéo d'accès.")
    if not GAL_IMAGES: print("ℹ️  Galerie : ajoutez vos photos dans assets/img/galerie/ (photos d'illustration utilisées en attendant).")
    if not REVIEWS and not REVIEW_SHOTS: print("ℹ️  Avis : ajoutez de vrais avis dans site_data.py (REVIEWS) ou des captures dans assets/img/avis/.")

if __name__ == "__main__":
    main()
