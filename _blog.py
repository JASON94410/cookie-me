# Fabrique les pages du blog COOKIE ME à partir de _blog_contenu.py.
# Lancer depuis le dossier du site :  python3 _blog.py
import re, html
from _blog_contenu import MERES

PHOTOS = {"01": "dark-choco", "02": "salted-caramel", "03": "raspberry-fleur-de-sel", "04": "pistachio-dream",
          "05": "lemon-cloud", "06": "peanut-butter", "07": "triple-choco", "08": "speculoos-crunch",
          "09": "blueberry-white", "10": "noisette-praline"}
NOMS = {"01": "Dark Choco", "02": "Salted Caramel", "03": "Raspberry Fleur de Sel", "04": "Pistachio Dream", "05": "Lemon Cloud",
        "06": "Peanut Butter", "07": "Triple Choco", "08": "Speculoos Crunch", "09": "Blueberry White", "10": "Noisette Praliné"}
CTA = {"cookies": ("cookies.html", "Voir nos dix cookies"), "boite": ("index.html#boite", "Composer ma boîte"),
       "xxl": ("xxl.html", "Commander un cookie XXL"), "contact": ("contact.html", "Nous écrire")}
SITE = "https://cookie-me.vercel.app"
QUESTIONS = []

def photo(p):
    if p == "xxl":
        return "assets/photos/xxl-1kg-v2.webp", 1536, 1024, "Un cookie XXL rond de 1 kilo, avec des morceaux de chocolat"
    return f"assets/photos/{p}-{PHOTOS[p]}.webp", 1200, 1200, f"Cookie {NOMS[p]}"

def txt(s, page=None):
    """Remplace [[?question]] par une étiquette « à compléter » et note la question."""
    def rep(m):
        if page is not None:
            QUESTIONS.append((page, m.group(1)))
        return '<em class="a-completer">à compléter</em>'
    return re.sub(r"\[\[\?(.+?)\]\]", rep, s)

def brut(s):
    return re.sub(r"\[\[\?.+?\]\]", "", s).strip()

def lien(a):
    return a["slug"] if a.get("existant") else a["slug"] + ".html"

def lecture(a):
    mots = len(" ".join([a["court"]] + [p for _, ps in a.get("sections", []) for p in ps]).split())
    return max(2, round(mots / 180))

def page(titre, desc, corps, url):
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titre)} · COOKIE ME</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}/{url.removesuffix('.html')}">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" href="assets/icone-32.png" type="image/png">
<link rel="apple-touch-icon" href="assets/icone-apple.png">
<link rel="stylesheet" href="assets/site.css?v=5">
<link rel="stylesheet" href="assets/blog.css?v=1">
</head>
<body>
<header class="entete"></header>
<main class="blogp">
  <div class="wrap">
{corps}
  </div>
</main>
<footer class="pied"></footer>
<script src="assets/cookies.js?v=4"></script>
<script>CM.cadre("journal.html");</script>
</body>
</html>
"""

def ariane(*etapes):
    items = [f'<li><a href="journal.html">Le blog</a></li>']
    for t, u in etapes:
        items.append(f'<li><a href="{u}">{html.escape(t)}</a></li>')
    return f'    <nav class="ariane" aria-label="Fil d\'Ariane"><ol>{"".join(items)}</ol></nav>'

def figure(p, ratio="large"):
    src, w, h, alt = photo(p)
    return f'<img class="{ratio}" src="{src}" alt="{alt}" width="{w}" height="{h}">'

def carte_article(a, page_id):
    src, w, h, _ = photo(a["photo"])
    return f"""<li><a class="q" href="{lien(a)}"><img src="{src}" alt="" width="{w}" height="{h}" loading="lazy"><span><strong>{html.escape(a['titre'])}</strong><span>{txt(a['court'])}</span></span></a></li>"""

fichiers = []
for m in MERES:
    # ----- page mère
    blocs = []
    for f in m["filles"]:
        qs = "".join(f'<li><a href="{lien(a)}">{html.escape(a["titre"])}</a></li>' for a in f["articles"])
        src, w, h, _ = photo(f["photo"])
        blocs.append(f"""      <section class="fille">
        <a class="fille__img" href="{f['slug']}.html"><img src="{src}" alt="" width="{w}" height="{h}" loading="lazy"></a>
        <div>
          <h2><a href="{f['slug']}.html">{html.escape(f['titre'])}</a></h2>
          <p>{f['intro']}</p>
          <ul class="questions">{qs}</ul>
        </div>
      </section>""")
    corps = f"""{ariane()}
    <header class="tete-mere">
      <div>
        <p class="meta">Rubrique · {sum(len(f['articles']) for f in m['filles'])} questions</p>
        <h1 class="titre-page">{html.escape(m['titre'])}</h1>
        <p class="intro">{m['intro']}</p>
      </div>
      {figure(m['photo'])}
    </header>
    <div class="filles">
{chr(10).join(blocs)}
    </div>"""
    fichiers.append((m["slug"] + ".html", page(m["titre"], brut(m["intro"]), corps, m["slug"] + ".html")))

    for f in m["filles"]:
        # ----- page fille
        cartes = "\n".join("        " + carte_article(a, f["slug"]) for a in f["articles"])
        autres = "".join(f'<li><a href="{o["slug"]}.html">{html.escape(o["titre"])}</a></li>' for o in m["filles"] if o is not f)
        corps = f"""{ariane((m['titre'], m['slug'] + '.html'))}
    <header class="tete-fille">
      <p class="meta">{html.escape(m['titre'])}</p>
      <h1 class="titre-page">{html.escape(f['titre'])}</h1>
      <p class="intro">{f['intro']}</p>
    </header>
    <ul class="liste-q">
{cartes}
    </ul>
    <div class="voisins"><p class="meta">Dans la même rubrique</p><ul>{autres}</ul></div>"""
        fichiers.append((f["slug"] + ".html", page(f"{f['titre']} · {m['titre']}", brut(f["intro"]), corps, f["slug"] + ".html")))

        for a in f["articles"]:
            if a.get("existant"):
                continue
            pid = lien(a)
            secs = "\n".join(f"        <h2>{html.escape(t)}</h2>\n" + "\n".join(f"        <p>{txt(p, a['titre'])}</p>" for p in ps) for t, ps in a["sections"])
            bref = "".join(f"<li>{html.escape(b)}</li>" for b in a["bref"])
            cook = "".join(f'<li><a href="cookie.html?n={n}"><img src="{photo(n)[0]}" alt="" width="40" height="40" loading="lazy"><span>{NOMS[n]}</span></a></li>' for n in a["cookies"])
            freres = "".join(f'<li><a href="{lien(o)}">{html.escape(o["titre"])}</a></li>' for o in f["articles"] if o is not a)
            cu, ct = CTA[a["cta"]]
            aside_cook = f'<div><h2>Les cookies de cet article</h2><ul class="mini">{cook}</ul></div>' if cook else ""
            court = txt(a["court"], a["titre"])
            corps = f"""{ariane((m['titre'], m['slug'] + '.html'), (f['titre'], f['slug'] + '.html'))}
    <header class="tete">
      <p class="meta">{html.escape(f['titre'])} · {lecture(a)} min de lecture</p>
      <h1>{html.escape(a['titre'])}</h1>
      <p class="reponse">{court}</p>
    </header>
    {figure(a['photo'], 'photo-q')}
    <div class="page">
      <article class="texte">
{secs}
      </article>
      <aside aria-label="À retenir">
        <div><h2>En bref</h2><ul class="bref">{bref}</ul></div>
        {aside_cook}
        <div><h2>Dans « {html.escape(f['titre'])} »</h2><ul class="freres">{freres}</ul></div>
      </aside>
    </div>
    <div class="suite">
      <a class="retour" href="{f['slug']}.html"><svg aria-hidden="true"><use href="#i-retour"/></svg>Toutes les questions sur {html.escape(f['titre'].lower())}</a>
      <a class="btn" href="{cu}">{ct}</a>
    </div>"""
            desc = brut(a["court"]) or brut(f["intro"])
            fichiers.append((pid, page(a["titre"], desc, corps, pid)))

for nom, contenu in fichiers:
    with open(nom, "w", encoding="utf-8") as fh:
        fh.write(contenu)

# Questions pour Jay
lignes = ["# Questions pour le blog COOKIE ME", "", "Répondez à côté de chaque question : Claude remplacera les « à compléter » sur le site.", ""]
vu = set()
for p, q in QUESTIONS:
    if (p, q) in vu:
        continue
    vu.add((p, q))
    lignes.append(f"- **{p}** : {q}\n  - Réponse : ")
with open("blog-questions.md", "w", encoding="utf-8") as fh:
    fh.write("\n".join(lignes) + "\n")

# Plan du site pour Google
urls = ["", "cookies", "xxl", "histoire", "savoir-faire", "journal", "contact", "article"] + [n.removesuffix(".html") for n, _ in fichiers]
with open("sitemap.xml", "w", encoding="utf-8") as fh:
    fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    fh.write("".join(f"  <url><loc>{SITE}/{u}</loc></url>\n" for u in urls))
    fh.write("</urlset>\n")
print(len(fichiers), "pages,", len(vu), "questions")
