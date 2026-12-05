# SEO et GEO de COOKIE ME : ce programme prépare toutes les pages pour Google et pour les IA (ChatGPT, Perplexity, Claude…).
# Il est lancé automatiquement à la fin de  python3 _blog.py  ; on peut aussi le lancer seul :  python3 _seo.py
#  - fabrique les 10 vraies pages des cookies (cookie-dark-choco.html…) à partir du modèle _fiche.html ;
#  - écrit en dur le menu, le pied de page et la liste des cookies (lisibles sans JavaScript, comme le font les robots des IA) ;
#  - met dans chaque page : titre, résumé, adresse officielle, aperçu de partage et « carte d'identité » (données structurées) ;
#  - écrit sitemap.xml (avec les dates), robots.txt et llms.txt.
# Titres et résumés : dans _seo_contenu.py.
import re, json, html, hashlib, datetime, glob, os

SITE = "https://cookie-me.vercel.app"
ID_BOUTIQUE = SITE + "/#boutique"
DEBUT, FIN = "<!-- seo:debut -->", "<!-- seo:fin -->"
AUJOURDHUI = datetime.date.today().isoformat()
EMAIL = "jason.seban.pati@hotmail.fr"
ADRESSE = "Champigny-sur-Marne (Val-de-Marne)"
NAV = [("index.html", "Accueil"), ("cookies.html", "Nos cookies"), ("histoire.html", "Notre histoire"),
       ("savoir-faire.html", "Fabrication"), ("journal.html", "Le blog"), ("contact.html", "Contact")]
INSTA, TIKTOK = "https://www.instagram.com/accounts/emailsignup/", "https://www.tiktok.com/"
DATES_ARTICLES = {"article.html": "2026-11-28"}  # date de publication connue ; les autres : premier passage de ce programme
ALLERGENES_EN_PLUS = {"04": ["fruits à coque (pistache)"], "06": ["arachide"], "10": ["fruits à coque (noisette)"]}
ENVIES = {"chocolat": "Chocolat", "fruit": "Fruit", "gourmand": "Caramel, praliné, spéculoos"}
e = html.escape


def lire(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def ecrire(p, s):
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


def url(page):
    return SITE + "/" + ("" if page == "index.html" else page.removesuffix(".html"))


def absolue(src):
    return SITE + "/" + src.lstrip("/")


# ---------- les 10 cookies, lus dans assets/cookies.js
def cookies():
    js = lire("assets/cookies.js")
    bloc = js[js.index("const COOKIES = ["):js.index("];", js.index("const COOKIES = ["))]
    res = []
    for m in re.finditer(r"\{n:\"(\d\d)\".*?accords:\[(.*?)\]\}", bloc, re.S):
        t = m.group(0)
        champ = lambda k: re.search(k + r':"(.*?)"', t).group(1)
        liste = lambda k: re.findall(r'"(.*?)"', re.search(k + r":\[(.*?)\]", t).group(1))
        c = {k: champ(k) for k in ["n", "slug", "nom", "court", "ton", "encre", "desc", "long", "envie", "force"]}
        c["coeur"] = "coeur:true" in t
        c["ingr"], c["accords"] = liste("ingr"), liste("accords")
        c["photo"] = f"assets/photos/{c['n']}-{c['slug']}.webp"
        c["page"] = f"cookie-{c['slug']}.html"
        c["allergenes"] = ["gluten (blé)", "œufs", "lait"] + ALLERGENES_EN_PLUS.get(c["n"], [])
        res.append(c)
    assert len(res) == 10, len(res)
    return res


COOKIES = cookies()


# ---------- en-tête, pied de page et grille écrits en dur (le JavaScript les réécrit à l'identique)
def entete(courante):
    cour = ' aria-current="page"'
    lis = "".join(f'<li><a href="{u}"{cour if u == courante else ""}>{t}</a></li>' for u, t in NAV)
    return f"""<header class="entete"><div class="wrap">
      <a class="logo" href="index.html" aria-label="COOKIE ME, accueil"><svg aria-hidden="true"><use href="#logo-rond"/></svg><span>COOKIE ME</span></a>
      <nav class="nav" aria-label="Navigation principale">
        <ul id="menu">{lis}</ul>
        <a class="boite-lien" href="index.html#boite"><svg aria-hidden="true"><use href="#i-boite"/></svg><span>Ma boîte</span><b id="compteur" aria-label="cookies dans ma boîte">0</b></a>
        <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu" aria-label="Ouvrir le menu"><svg aria-hidden="true"><use href="#i-menu"/></svg></button>
      </nav></div></header>"""


def pied():
    return f"""<footer class="pied"><div class="wrap">
      <div><p class="signature">Une bouchée de bonheur</p><p style="margin-top:8px;color:var(--texte-2)">Une question ou un coffret à offrir : <a class="lien" href="contact.html">écrivez-nous</a></p></div>
      <div><h2>Nous trouver</h2><ul><li>{ADRESSE}</li><li>7 jours sur 7, de 10 h à 19 h</li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
      <div><h2>Nous suivre</h2><ul><li><a href="{INSTA}" target="_blank" rel="noopener">Instagram</a></li><li><a href="{TIKTOK}" target="_blank" rel="noopener">TikTok</a></li><li><a href="journal.html">Le blog</a></li></ul></div></div></footer>"""


def grille():
    return "".join(f"""
    <li class="recette" data-n="{c['n']}">
      <a class="recette__photo" href="{c['page']}" tabindex="-1" aria-hidden="true"><img src="{c['photo']}" alt="" loading="lazy" width="400" height="400"></a>
      <span class="num" style="--encre:{c['encre']}">{c['n']}</span>
      <h3><a href="{c['page']}">{c['nom']}</a></h3>
      <p>{c['desc']}</p>
      <span class="recette__ok"></span>
      <a class="btn btn--second" href="{c['page']}" aria-label="Voir la fiche {c['nom']}">Voir la fiche</a>
    </li>""" for c in COOKIES)


# ---------- les 10 fiches
def fiches():
    modele = lire("_fiche.html")
    for i, c in enumerate(COOKIES):
        s = modele
        def r(a, b):
            nonlocal s
            assert s.count(a) == 1, (c["nom"], a)
            s = s.replace(a, b)
        r("<body>", f'<body data-n="{c["n"]}">')
        r('<img id="f-photo" src="assets/photos/01-dark-choco.webp" alt=""', f'<img id="f-photo" src="{c["photo"]}" alt="Cookie {e(c["nom"])}"')
        r('<span class="num" id="f-num">01 · recette 1 sur 10</span>', f'<span class="num" id="f-num" style="--encre:{c["encre"]}">{c["n"]} · recette {i + 1} sur 10</span>')
        r('<h1 id="nom">Dark Choco</h1>', f'<h1 id="nom">{e(c["nom"])}</h1>')
        r('<p class="ton" id="f-ton"></p>', f'<p class="ton" id="f-ton">{e(c["ton"])}</p>')
        r('<p class="long" id="f-long"></p>', f'<p class="long" id="f-long">{e(c["long"])}</p>')
        r('id="f-xxl" href="xxl.html"', f'id="f-xxl" href="xxl.html?recette={c["n"]}"')
        profil = (f'<dt>Famille</dt><dd>{ENVIES[c["envie"]]}</dd><dt>Intensité</dt><dd>{"Intense" if c["force"] == "intense" else "Douce"}</dd>'
                  f'<dt>Centre</dt><dd>{"Fondant, meilleur tiède" if c["coeur"] else "Moelleux, sans garniture"}</dd>')
        r('<dl class="profil" id="f-profil"></dl>', f'<dl class="profil" id="f-profil">{profil}</dl>')
        r('<ul id="f-ingr"></ul>', '<ul id="f-ingr">' + "".join(f"<li>{e(x)}</li>" for x in c["ingr"]) + "</ul>")
        r('<strong id="f-aller"></strong>', f'<strong id="f-aller">{e(", ".join(c["allergenes"]))}</strong>')
        r('<ul id="f-accords"></ul>', '<ul id="f-accords">' + "".join(f"<li>{e(x)}</li>" for x in c["accords"]) + "</ul>")
        cour = ' aria-current="page"'
        regl = "".join(f'<li><a href="{o["page"]}" data-n="{o["n"]}"{cour if o is c else ""}><img src="{o["photo"]}" alt="" width="120" height="120" loading="lazy">{o["n"]} {e(o["court"])}</a></li>' for o in COOKIES)
        r('<ol class="reglette" id="reglette"></ol>', f'<ol class="reglette" id="reglette">{regl}</ol>')
        ecrire(c["page"], s)
    # ancienne adresse cookie.html?n=01 : renvoie vers la bonne fiche
    cible = json.dumps({c["n"]: c["page"] for c in COOKIES})
    ecrire("cookie.html", f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex">
<title>Nos cookies · COOKIE ME</title>
<link rel="canonical" href="{SITE}/cookies">
<script>var P={cible};location.replace(P[new URLSearchParams(location.search).get("n")]||"cookies.html");</script>
</head>
<body><p><a href="cookies.html">Voir nos dix cookies</a></p></body>
</html>
""")


# ---------- carte d'identité (données structurées schema.org)
def boutique():
    return {
        "@type": ["Bakery", "LocalBusiness"], "@id": ID_BOUTIQUE, "name": "COOKIE ME",
        "slogan": "Une bouchée de bonheur",
        "description": "Biscuiterie artisanale à Champigny-sur-Marne : 10 cookies épais faits main au chocolat Valrhona, en boîte de 4, 6 ou 10, et un cookie XXL de 1 kg.",
        "url": SITE + "/", "logo": absolue("assets/icone-192.png"), "image": absolue("assets/photos/01-dark-choco.webp"),
        "email": EMAIL,
        "address": {"@type": "PostalAddress", "addressLocality": "Champigny-sur-Marne", "postalCode": "94500",
                    "addressRegion": "Île-de-France", "addressCountry": "FR"},
        "areaServed": [{"@type": "City", "name": "Champigny-sur-Marne"}, {"@type": "AdministrativeArea", "name": "Val-de-Marne"}],
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "10:00", "closes": "19:00"}],
        "priceRange": "26 € – 70 €", "currenciesAccepted": "EUR",
        "founder": {"@type": "Person", "name": "Jay", "jobTitle": "Chef pâtissier"},
        "knowsAbout": ["cookies", "pâtisserie", "chocolat Valrhona", "cookie géant"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Cookies COOKIE ME", "itemListElement": [
            {"@type": "Offer", "name": "Boîte de 4 cookies", "price": "26.00", "priceCurrency": "EUR"},
            {"@type": "Offer", "name": "Boîte de 6 cookies", "price": "36.00", "priceCurrency": "EUR"},
            {"@type": "Offer", "name": "Boîte de 10 cookies", "price": "55.00", "priceCurrency": "EUR"},
            {"@type": "Offer", "name": "Cookie XXL de 1 kg", "price": "70.00", "priceCurrency": "EUR", "url": SITE + "/xxl"}]},
    }


def fil(etapes):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)} for i, (n, p) in enumerate(etapes)]}


def blog():
    """Classe les pages du blog : rubrique, sous-thème, article."""
    from _blog_contenu import MERES
    res = {}
    for m in MERES:
        pm = m["slug"] + ".html"
        res[pm] = ("mere", m, None, None)
        for f in m["filles"]:
            pf = f["slug"] + ".html"
            res[pf] = ("fille", m, f, None)
            for a in f["articles"]:
                pa = a["slug"] if a.get("existant") else a["slug"] + ".html"
                res[pa] = ("article", m, f, a)
    return res


BLOG = blog()
TITRES_PAGES = {"cookies.html": "Nos cookies", "xxl.html": "Le cookie XXL", "histoire.html": "Notre histoire",
                "savoir-faire.html": "Fabrication", "journal.html": "Le blog", "contact.html": "Contact"}


def brut(s):
    return re.sub(r"\s+", " ", re.sub(r"\[\[\?.+?\]\]", "", s)).strip()


def donnees(page, titre, desc, image, dates):
    g = [boutique()]
    web = {"@type": "WebPage", "@id": url(page) + "#page", "url": url(page), "name": titre, "description": desc,
           "inLanguage": "fr-FR", "isPartOf": {"@id": SITE + "/#site"}, "about": {"@id": ID_BOUTIQUE},
           "primaryImageOfPage": image, "dateModified": dates["modif"]}
    if page == "index.html":
        g.append({"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "COOKIE ME", "inLanguage": "fr-FR",
                  "publisher": {"@id": ID_BOUTIQUE}})
    c = next((c for c in COOKIES if c["page"] == page), None)
    if c:
        g.append({"@type": "Product", "@id": url(page) + "#cookie", "name": f"Cookie {c['nom']}", "description": c["long"],
                  "image": absolue(c["photo"]), "category": "Cookie", "brand": {"@type": "Brand", "name": "COOKIE ME"},
                  "manufacturer": {"@id": ID_BOUTIQUE},
                  "additionalProperty": [{"@type": "PropertyValue", "name": "Ingrédients principaux", "value": ", ".join(c["ingr"])},
                                         {"@type": "PropertyValue", "name": "Allergènes", "value": ", ".join(c["allergenes"])},
                                         {"@type": "PropertyValue", "name": "Poids", "value": "80 g"}],
                  "offers": {"@type": "AggregateOffer", "lowPrice": "26.00", "highPrice": "70.00", "priceCurrency": "EUR", "offerCount": 4,
                             "description": "En boîte de 4 (26 €), 6 (36 €) ou 10 cookies (55 €), ou en cookie XXL de 1 kg (70 €)",
                             "seller": {"@id": ID_BOUTIQUE}}})
        g.append(fil([("Accueil", "index.html"), ("Nos cookies", "cookies.html"), (c["nom"], page)]))
    elif page == "xxl.html":
        g.append({"@type": "Product", "@id": url(page) + "#xxl", "name": "Cookie XXL de 1 kg", "description": desc, "image": image,
                  "category": "Cookie géant", "brand": {"@type": "Brand", "name": "COOKIE ME"},
                  "additionalProperty": [{"@type": "PropertyValue", "name": "Poids", "value": "1 kg"},
                                         {"@type": "PropertyValue", "name": "Diamètre", "value": "28 à 30 cm"},
                                         {"@type": "PropertyValue", "name": "Parts", "value": "au moins 15"},
                                         {"@type": "PropertyValue", "name": "Délai", "value": "72 heures à l'avance"}],
                  "offers": {"@type": "Offer", "price": "70.00", "priceCurrency": "EUR", "availability": "https://schema.org/MadeToOrder",
                             "url": url(page), "seller": {"@id": ID_BOUTIQUE}}})
        g.append(fil([("Accueil", "index.html"), ("Le cookie XXL", page)]))
    elif page == "cookies.html":
        g.append({"@type": "ItemList", "name": "Les 10 cookies COOKIE ME", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": url(o["page"]), "name": f"Cookie {o['nom']}"} for i, o in enumerate(COOKIES)]})
        g.append(fil([("Accueil", "index.html"), ("Nos cookies", page)]))
    elif page in BLOG:
        genre, m, f, a = BLOG[page]
        etapes = [("Accueil", "index.html"), ("Le blog", "journal.html"), (m["titre"], m["slug"] + ".html")]
        if f: etapes.append((f["titre"], f["slug"] + ".html"))
        if genre == "article":
            etapes.append((a["titre"], page))
            g.append({"@type": "BlogPosting", "@id": url(page) + "#article", "headline": a["titre"], "description": desc,
                      "image": image, "inLanguage": "fr-FR", "datePublished": dates["cree"], "dateModified": dates["modif"],
                      "author": {"@type": "Person", "name": "Jay", "jobTitle": "Chef pâtissier", "url": SITE + "/histoire"},
                      "publisher": {"@id": ID_BOUTIQUE}, "mainEntityOfPage": {"@id": url(page) + "#page"},
                      "articleSection": m["titre"]})
            g.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": a["titre"],
                      "acceptedAnswer": {"@type": "Answer", "text": brut(a["court"])}}]})
        else:
            web["@type"] = "CollectionPage"
        g.append(fil(etapes))
    elif page in TITRES_PAGES:
        if page == "contact.html": web["@type"] = "ContactPage"
        if page == "histoire.html": web["@type"] = "AboutPage"
        g.append(fil([("Accueil", "index.html"), (TITRES_PAGES[page], page)]))
    g.insert(1, web)
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(",", ":"))


# ---------- dates de modification (changent seulement si le contenu change)
def charger_dates():
    try:
        return json.loads(lire("_seo_dates.json"))
    except (OSError, ValueError):
        return {}


def sans_bloc(s):
    return re.sub(re.escape(DEBUT) + r".*?" + re.escape(FIN) + r"\n?", "", s, flags=re.S)


def nettoyer_tete(s):
    s = sans_bloc(s)
    s = re.sub(r'<title>.*?</title>\n?', "", s, flags=re.S)
    s = re.sub(r'<meta name="description"[^>]*>\n?', "", s)
    s = re.sub(r'<link rel="canonical"[^>]*>\n?', "", s)
    s = re.sub(r'<meta (property="og:|name="twitter:)[^>]*>\n?', "", s)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", s, flags=re.S)
    return s


def main():
    import _seo_contenu as SC
    fiches()
    dates = charger_dates()
    pages = sorted(p for p in glob.glob("*.html") if not p.startswith("_") and p not in ("404.html", "cookie.html"))
    infos = {}
    for p in pages:
        s = lire(p)
        m = re.search(r'\bcadre\("([^"]+)"\)', s)
        if m:
            s = re.sub(r'<header class="entete">.*?</header>', entete(m.group(1)), s, count=1, flags=re.S)
            s = re.sub(r'<footer class="pied">.*?</footer>', pied(), s, count=1, flags=re.S)
        if p == "cookies.html":
            s = re.sub(r'<ul class="grille" id="grille">.*?</ul>', f'<ul class="grille" id="grille">{grille()}\n      </ul>', s, count=1, flags=re.S)
        s = nettoyer_tete(s)
        # titre et résumé
        c = next((c for c in COOKIES if c["page"] == p), None)
        if c:
            titre, desc = SC.fiche(c)
        else:
            titre, desc = SC.PAGES[p]
            if titre is None:
                h1 = BLOG[p][3]["titre"]
                titre = h1 + " · COOKIE ME" if len(h1 + " · COOKIE ME") <= 60 else h1
        main_html = s[s.find("<main"):]
        im = re.search(r'<img[^>]*src="(assets/photos/[^"]+)"', main_html)
        image = absolue(im.group(1) if im else "assets/photos/01-dark-choco.webp")
        # date
        h = hashlib.sha1(s.encode()).hexdigest()
        d = dates.get(p, {})
        if d.get("hash") != h:
            d = {"hash": h, "cree": d.get("cree") or DATES_ARTICLES.get(p, AUJOURDHUI), "modif": AUJOURDHUI}
            dates[p] = d
        bloc = f"""{DEBUT}
<title>{e(titre)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url(p)}">
<meta property="og:type" content="{"article" if p in BLOG and BLOG[p][0] == "article" else "website"}">
<meta property="og:site_name" content="COOKIE ME">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{e(titre)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url(p)}">
<meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{donnees(p, titre, desc, image, d)}</script>
{FIN}
"""
        s = s.replace('<meta name="viewport" content="width=device-width, initial-scale=1">\n',
                      '<meta name="viewport" content="width=device-width, initial-scale=1">\n' + bloc, 1)
        assert DEBUT in s, p
        ecrire(p, s)
        infos[p] = (titre, desc)
    ecrire("_seo_dates.json", json.dumps(dates, ensure_ascii=False, indent=1, sort_keys=True) + "\n")

    # plan du site
    ordre = ["index.html", "cookies.html"] + [c["page"] for c in COOKIES] + ["xxl.html", "histoire.html", "savoir-faire.html", "contact.html", "journal.html"]
    ordre += [p for p in BLOG if p in infos] + [p for p in pages if p not in ordre and p not in BLOG]
    ordre = list(dict.fromkeys(ordre))
    ecrire("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "".join(f"  <url><loc>{url(p)}</loc><lastmod>{dates[p]['modif']}</lastmod></url>\n" for p in ordre) + "</urlset>\n")

    # robots.txt : tout est ouvert, y compris aux robots des IA
    robots = ["# COOKIE ME : toutes les pages peuvent être lues, par les moteurs de recherche comme par les IA.", "User-agent: *", "Allow: /", ""]
    for bot in ["Googlebot", "Bingbot", "Google-Extended", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot",
                "Claude-User", "PerplexityBot", "Perplexity-User", "Applebot-Extended", "Meta-ExternalAgent", "MistralAI-User"]:
        robots += [f"User-agent: {bot}", "Allow: /", ""]
    robots.append(f"Sitemap: {SITE}/sitemap.xml")
    ecrire("robots.txt", "\n".join(robots) + "\n")

    # llms.txt : le résumé du site pour les IA
    L = ["# COOKIE ME", "",
         "> Biscuiterie artisanale à Champigny-sur-Marne (Val-de-Marne, 94500) : 10 cookies épais faits main au chocolat Valrhona, vendus en boîte de 4, 6 ou 10, et un cookie XXL de 1 kg sur commande.", "",
         "## L'essentiel", "",
         f"- Ville : Champigny-sur-Marne (Val-de-Marne), France. Ouvert 7 jours sur 7, de 10 h à 19 h. Contact : {EMAIL}",
         "- Fondateur et chef pâtissier : Jay. Signature : « Une bouchée de bonheur ».",
         "- Prix : boîte de 4 cookies 26 €, de 6 cookies 36 €, de 10 cookies 55 €. Le prix dépend de la boîte, pas de la recette.",
         "- Cookie XXL : 1 kg, rond, 28 à 30 cm, au moins 15 parts, 70 €, à commander 72 h à l'avance, dans l'une des 10 recettes, message facultatif de 30 caractères.",
         "- Fabrication : beurre fondu, pâte reposée au moins 8 h au froid, boules de 80 g, 11 minutes à 170 °C en four ventilé.",
         "- Chocolat : Valrhona (Caraïbe, Jivara et Ruby). Ni soja ni traces de soja.",
         "- Allergènes : tous les cookies contiennent gluten (blé), œufs et lait. En plus : pistache (Pistachio Dream), arachide (Peanut Butter), noisette (Noisette Praliné). Traces possibles de fruits à coque et d'arachide.",
         "- Conservation : 2 à 4 jours dans une boîte fermée, au sec, jamais au réfrigérateur. On congèle la pâte crue, pas les cookies cuits.", "",
         "## Les 10 cookies", ""]
    L += [f"- [Cookie {c['nom']}]({url(c['page'])}) : {c['desc']}. Allergènes : {', '.join(c['allergenes'])}." for c in COOKIES]
    L += ["", "## Pages principales", ""]
    L += [f"- [{infos[p][0]}]({url(p)}) : {infos[p][1]}" for p in ["index.html", "cookies.html", "xxl.html", "savoir-faire.html", "histoire.html", "contact.html", "journal.html"]]
    L += ["", "## Questions-réponses du blog", ""]
    L += [f"- [{BLOG[p][3]['titre']}]({url(p)}) : {infos[p][1]}" for p in BLOG if BLOG[p][0] == "article"]
    ecrire("llms.txt", "\n".join(L) + "\n")
    print(f"SEO : {len(infos)} pages, 10 fiches cookies, sitemap.xml, robots.txt, llms.txt")


if __name__ == "__main__":
    main()
