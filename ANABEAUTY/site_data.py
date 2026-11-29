# -*- coding: utf-8 -*-
"""
=====================================================================
  ANABEAUTY — FICHIER DE CONFIGURATION (modifiez ici, puis lancez :
      python3 build.py
  Le site complet est régénéré dans le dossier  public/
=====================================================================
"""

# ---------------------------------------------------------------
# 1) INFOS DU SALON  (à vérifier !)
# ---------------------------------------------------------------
BUSINESS = {
    "name": "AnaBeauty",
    "tagline_fr": "Salon de coiffure & onglerie",
    "tagline_ar": "صالون الحلاقة والتجميل والأظافر",

    # Nom de domaine final du site (sert au SEO : sitemap, canonical, partages)
    "site_url": "https://www.anabeauty.ma",

    # Téléphone affiché + numéro WhatsApp au format international (sans + ni espaces)
    # ⚠️ Le numéro reçu "06781212660" a 11 chiffres : vérifiez-le.
    "phone_display": "06 78 12 12 66",
    "phone_tel": "+212678121266",
    "whatsapp": "212678121266",

    # Adresse
    "street": "1 Villa Atar, Avenue Mohammed V",
    "city_fr": "Marrakech",
    "city_ar": "مراكش",
    "postal": "40000",
    "street_ar": "1 فيلا أطار، شارع محمد الخامس",

    # Google Maps : lien de l'itinéraire + coordonnées GPS du point
    "maps_url": "https://maps.app.goo.gl/CxCcK6cnivqqdkgi6",
    "lat": 31.5712256,
    "lng": -8.0593407,
    # Lien direct pour laisser un avis Google (Google Business Profile > "Demander des avis")
    "google_review_url": "https://maps.app.goo.gl/CxCcK6cnivqqdkgi6",

    # Réseaux sociaux (laisser "" pour masquer l'icône)
    "instagram": "",
    "tiktok": "",
    "facebook": "",

    # Horaires — laisser [] si non définis (le site affichera "sur rendez-vous via WhatsApp")
    # Exemple : [("Lundi – Samedi", "الإثنين – السبت", "10:00 – 20:00"), ("Dimanche", "الأحد", "Fermé / مغلق")]
    "hours": [],
}

# ---------------------------------------------------------------
# 2) MENU & PRIX  (prix en DH — déjà en promotion)
#    cat : "cheveux" ou "ongles"
#    img : image dans assets/img/stock/ (ou remplacez par vos photos)
# ---------------------------------------------------------------
SERVICES = [
    # ---------- CHEVEUX ----------
    {"id": "wavy", "cat": "cheveux", "price": 50, "from": False, "img": "cheveux-wavy",
     "fr": "Wavy", "ar": "تمويج الشعر (Wavy)",
     "d_fr": "Des ondulations souples et naturelles, effet « beach waves », qui tiennent toute la journée.",
     "d_ar": "تموجات ناعمة وطبيعية بمظهر الشاطئ تدوم طوال اليوم."},
    {"id": "brushing", "cat": "cheveux", "price": 40, "from": False, "img": "brushing",
     "fr": "Brushing", "ar": "براشينغ",
     "d_fr": "Cheveux lisses, brillants et pleins de volume. Le brushing pro qui change tout.",
     "d_ar": "شعر ناعم ولامع ومليء بالحيوية. براشينغ احترافي يغيّر كل شيء."},
    {"id": "balayage", "cat": "cheveux", "price": 600, "from": True, "img": "balayage",
     "fr": "Balayage", "ar": "بالاياج",
     "d_fr": "Un éclaircissement lumineux et dégradé, sur-mesure selon votre teint et votre longueur.",
     "d_ar": "إضاءة متدرجة ومشرقة للشعر، حسب لون بشرتك وطول شعرك."},
    {"id": "proteine", "cat": "cheveux", "price": 400, "from": False, "img": "soin-proteine",
     "fr": "Soin protéine", "ar": "علاج البروتين",
     "d_fr": "Lisse, répare et discipline les cheveux abîmés ou frisottants. Brillance miroir.",
     "d_ar": "يملّس ويصلح الشعر التالف والمجعد، ويمنحه لمعاناً كالمرآة."},
    # ---------- ONGLES ----------
    {"id": "capsule-permanent", "cat": "ongles", "price": 120, "from": False, "img": "ongles-capsules",
     "fr": "Capsules + vernis permanent", "ar": "كبسولات + فيرني دائم",
     "d_fr": "Ongles allongés et parfaits, avec un vernis semi-permanent qui tient sans s'écailler.",
     "d_ar": "أظافر طويلة ومثالية مع طلاء شبه دائم لا يتقشر."},
    # ⚠️ "capsule brab" reçu : interprété comme "Capsules BIAB" — corrigez si besoin
    {"id": "capsule-biab", "cat": "ongles", "price": 130, "from": False, "img": "pose-ongles",
     "fr": "Capsules BIAB", "ar": "كبسولات BIAB",
     "d_fr": "La longueur des capsules + la solidité du gel BIAB : résistance maximale.",
     "d_ar": "طول الكبسولات مع صلابة جل BIAB: مقاومة قصوى."},
    {"id": "biab", "cat": "ongles", "price": 100, "from": False, "img": "ongles-biab",
     "fr": "BIAB renforcement", "ar": "تقوية الأظافر BIAB",
     "d_fr": "Renforce vos ongles naturels, les aide à pousser sans casser. Rendu naturel et élégant.",
     "d_ar": "يقوّي أظافرك الطبيعية ويساعدها على النمو دون تكسر. مظهر طبيعي وأنيق."},
    {"id": "faux-ongles", "cat": "ongles", "price": 70, "from": False, "img": "faux-ongles",
     "fr": "Faux ongles", "ar": "أظافر اصطناعية",
     "d_fr": "Pose rapide pour une soirée, un mariage ou simplement pour se faire plaisir.",
     "d_ar": "تركيب سريع لسهرة أو عرس أو فقط لتدليل نفسك."},
    {"id": "manucure", "cat": "ongles", "price": 50, "from": False, "img": "manucure",
     "fr": "Manucure", "ar": "مانيكير",
     "d_fr": "Limage, cuticules, soin et finition : des mains nettes et soignées.",
     "d_ar": "برد الأظافر، العناية بالجلد المحيط واللمسة النهائية: أيدٍ نظيفة وأنيقة."},
    {"id": "manucure-spa", "cat": "ongles", "price": 80, "from": False, "img": "manucure",
     "fr": "Manucure spa", "ar": "مانيكير سبا",
     "d_fr": "Manucure complète + bain, gommage, masque et massage hydratant des mains.",
     "d_ar": "مانيكير كامل + حمام، تقشير، ماسك وتدليك مرطب لليدين."},
    {"id": "pedicure", "cat": "ongles", "price": 60, "from": False, "img": "spa",
     "fr": "Pédicure", "ar": "باديكير",
     "d_fr": "Des pieds nets et jolis : coupe, limage, cuticules et finition.",
     "d_ar": "أقدام نظيفة وجميلة: قص، برد، العناية بالجلد واللمسة النهائية."},
    {"id": "pedicure-spa", "cat": "ongles", "price": 180, "from": False, "img": "spa",
     "fr": "Pédicure spa", "ar": "باديكير سبا",
     "d_fr": "Le soin complet : bain relaxant, gommage, callosités, masque et massage des pieds.",
     "d_ar": "العناية الكاملة: حمام مريح، تقشير، إزالة الجلد الميت، ماسك وتدليك القدمين."},
]

# ---------------------------------------------------------------
# 3) AVIS CLIENTS — ⚠️ mettez uniquement de VRAIS avis (Google, WhatsApp, Instagram)
#    Exemple :
#    {"name": "Salma B.", "stars": 5, "text": "Brushing parfait, équipe adorable !", "service": "Brushing", "source": "Google"},
#    Vous pouvez aussi déposer des captures d'écran d'avis dans  assets/img/avis/
# ---------------------------------------------------------------
REVIEWS = [
]
