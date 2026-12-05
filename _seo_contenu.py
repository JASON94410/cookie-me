# Titres (onglet et résultat Google) et résumés (texte gris sous le titre dans Google) de chaque page.
# Règles : titre de 60 caractères au plus, la question ou ce que l'on cherche en premier ;
#          résumé de 140 à 160 caractères, avec la réponse et une raison de cliquer.
# Après une modification : lancer  python3 _blog.py  (il relance aussi _seo.py).

VILLE = "Champigny-sur-Marne"

PAGES = {
 # ---- pages principales
 "index.html": ("Cookies artisanaux à Champigny-sur-Marne · COOKIE ME",
   "Biscuiterie artisanale à Champigny-sur-Marne : 10 cookies épais au chocolat Valrhona, en boîte de 4, 6 ou 10, et un cookie XXL de 1 kg à commander."),
 "cookies.html": ("Nos 10 cookies artisanaux · COOKIE ME",
   "Dark Choco, Salted Caramel, Pistachio Dream… Les 10 cookies épais de COOKIE ME, faits main à Champigny-sur-Marne. Trouvez le vôtre en trois questions."),
 "xxl.html": ("Cookie géant de 1 kg à commander · COOKIE ME",
   "Un cookie rond de 1 kilo, 28 à 30 cm, au moins 15 parts, dans la recette de votre choix. 70 €, à commander 72 h à l'avance, avec un message de 30 caractères."),
 "histoire.html": ("Notre histoire : la biscuiterie COOKIE ME",
   "Qui fait les cookies COOKIE ME à Champigny-sur-Marne, et pourquoi dix recettes aussi différentes, du chocolat noir intense au citron tout léger."),
 "savoir-faire.html": ("Fabrication artisanale de nos cookies · COOKIE ME",
   "Beurre fondu, pâte reposée 8 h au froid, boules de 80 g, 11 minutes à 170 °C : comment nous faisons nos cookies, de la pâte jusqu'à la mise en boîte."),
 "journal.html": ("Blog cookies : réussir, choisir, offrir · COOKIE ME",
   "27 questions sur les cookies et des réponses simples de notre atelier : réussir la pâte et la cuisson, choisir les saveurs, offrir une boîte ou un XXL."),
 "contact.html": ("Contact et commande de cookies · COOKIE ME",
   "Écrivez à COOKIE ME pour une boîte de cookies, un cookie XXL ou un événement. Atelier à Champigny-sur-Marne, ouvert 7 jours sur 7, de 10 h à 19 h."),
 "article.html": ("Comment réussir un cookie au cœur fondant ?",
   "Pâte reposée 8 h au froid, boules hautes, garniture congelée, cuisson courte à 170 °C : les six gestes de notre atelier pour un cookie au cœur qui coule."),

 # ---- rubriques (pages mères)
 "reussir-ses-cookies.html": ("Réussir ses cookies maison : pâte, cuisson, conservation",
   "Repos de la pâte, beurre fondu, cuisson à 170 °C, conservation : 9 questions pour réussir vos cookies maison, avec les gestes de notre atelier."),
 "saveurs-du-cookie.html": ("Saveurs du cookie : chocolat, fruits, allergies",
   "Quel chocolat choisir, comment mettre des fruits, quels allergènes surveiller : 9 questions pour bien choisir son cookie, ou le faire soi-même."),
 "offrir-des-cookies.html": ("Offrir des cookies : boîte cadeau, XXL, occasions",
   "Cookie géant d'anniversaire, boîte cadeau, goûter, pot de départ ou Noël : 9 questions pour offrir et partager des cookies, et en prévoir assez."),

 # ---- sous-thèmes (pages filles)
 "cookies-la-pate.html": ("Pâte à cookies : beurre, sucre et repos · COOKIE ME",
   "Beurre fondu ou mou, vergeoise, repos au froid : ce qui décide de la texture d'un cookie, épais ou plat, moelleux ou sec. Trois questions, trois réponses."),
 "cookies-la-cuisson.html": ("Cuisson des cookies : temps, four, astuces",
   "Pourquoi les cookies s'étalent, comment savoir s'ils sont cuits, comment garder un cœur fondant : la cuisson des cookies expliquée par notre atelier."),
 "cookies-la-conservation.html": ("Conserver ses cookies : durée, boîte, congélation",
   "Combien de temps se garde un cookie, comment le garder moelleux, faut-il congeler la pâte ou les cookies cuits : nos réponses simples et précises."),
 "cookies-le-chocolat.html": ("Cookies au chocolat : choisir et doser · COOKIE ME",
   "Quel chocolat choisir, pépites ou chocolat haché, pourquoi de la fleur de sel : tout sur le chocolat dans les cookies, avec les choix de notre atelier."),
 "cookies-fruits-et-fruits-secs.html": ("Cookies aux fruits et fruits secs · COOKIE ME",
   "Fruits frais sans cookie mou, fruits secs qui vont avec le chocolat, duo framboise et chocolat blanc : nos réponses pour réussir les cookies fruités."),
 "cookies-allergies-et-envies.html": ("Cookies et allergies : œufs, sucre, fruits à coque",
   "Quels allergènes dans un cookie, peut-on le faire sans œufs, lequel choisir quand on n'aime pas le très sucré : nos réponses claires, recette par recette."),
 "le-cookie-geant.html": ("Cookie géant : recette, parts, anniversaire",
   "Comment faire un cookie géant, combien de parts dans 1 kg, cookie ou gâteau d'anniversaire : tout savoir avant de commander ou de cuire un cookie XXL."),
 "la-boite-cadeau.html": ("Boîte de cookies à offrir : tailles et idées",
   "Quelle boîte de cookies offrir et pour combien de personnes, comment la composer, quoi écrire sur un cookie : nos conseils pour un cadeau qui fait plaisir."),
 "les-occasions.html": ("Cookies pour Noël, goûter ou pot de départ",
   "Goûter d'enfants, pot de départ, réunion ou Noël : quels cookies choisir et combien en prévoir par personne, avec les repères de notre atelier."),

 # ---- articles (questions)
 "faut-il-laisser-reposer-la-pate-a-cookies.html": (None,
   "Oui : au froid, la pâte se raffermit et la farine s'hydrate. Le cookie s'étale moins et garde un centre moelleux. Chez nous, au moins 8 heures de repos."),
 "beurre-fondu-ou-beurre-mou-cookies.html": ("Beurre fondu ou beurre mou pour des cookies ?",
   "Les deux marchent, mais pas pour le même cookie. Chez COOKIE ME, c'est le beurre fondu : il donne un cookie plus dense et plus fondant. On vous explique."),
 "pourquoi-mettre-de-la-vergeoise-dans-des-cookies.html": (None,
   "La vergeoise, sucre roux très humide, garde le cookie moelleux et lui donne un goût de caramel. Pourquoi elle change tout, et le rôle du sucre blanc."),
 "pourquoi-mes-cookies-s-etalent-a-la-cuisson.html": (None,
   "Pâte trop chaude, beurre trop mou, four pas assez chaud : les 4 causes d'un cookie qui s'étale, et comment les corriger pour garder des cookies épais."),
 "comment-savoir-si-un-cookie-est-cuit.html": (None,
   "Quand les bords sont dorés et que le centre paraît encore un peu cru : le cookie finit de cuire sur la plaque. Nos repères : 80 g, 11 minutes à 170 °C."),
 "combien-de-temps-se-conserve-un-cookie.html": (None,
   "Un cookie se garde 2 à 4 jours dans une boîte bien fermée, dans un endroit sec, jamais au réfrigérateur. Nos conseils pour le garder bon jusqu'au bout."),
 "comment-garder-des-cookies-moelleux.html": (None,
   "Dans une boîte bien fermée, dans un endroit sec, surtout pas au réfrigérateur : le beurre fige et le cookie durcit. Les bons gestes pour un cookie tendre."),
 "peut-on-congeler-des-cookies.html": ("Peut-on congeler des cookies ou la pâte ?",
   "Le mieux : congeler la pâte crue, pas les cookies cuits, puis cuire au fur et à mesure. Comment congeler la pâte, et pourquoi éviter les cookies cuits."),
 "quel-chocolat-choisir-pour-des-cookies.html": (None,
   "Celui que vous aimez, pourvu que ce soit un bon chocolat de pâtisserie. Chez COOKIE ME, nous travaillons le Valrhona : Caraïbe, Jivara et Ruby."),
 "pepites-ou-chocolat-hache-cookies.html": (None,
   "Les pépites gardent leur forme à la cuisson ; le chocolat haché fond en flaques et en éclats. C'est lui qui fait les cookies qui coulent. Lequel choisir ?"),
 "pourquoi-de-la-fleur-de-sel-dans-un-cookie.html": ("Pourquoi de la fleur de sel dans un cookie au chocolat ?",
   "Le sel fait ressortir le goût du chocolat et adoucit son amertume. Quelques cristaux suffisent : pourquoi sur le dessus, et avec quels autres cookies."),
 "mettre-des-fruits-frais-dans-un-cookie.html": ("Mettre des fruits frais dans un cookie sans le rendre mou",
   "Congelez-les avant : des fruits frais congelés s'incorporent sans s'écraser et restent entiers dans le cookie. La méthode de notre atelier, pas à pas."),
 "fruits-secs-et-chocolat-accords.html": ("Quels fruits secs avec le chocolat dans un cookie ?",
   "Noisette, pistache et cacahuète sont les plus faciles. Torréfiées, elles ont plus de goût et restent croquantes. Nos accords préférés avec le chocolat."),
 "framboise-et-chocolat-blanc.html": (None,
   "L'acidité de la framboise équilibre le sucre du chocolat blanc, et une pointe de fleur de sel relie les deux. Pourquoi ce duo marche si bien en cookie."),
 "allergenes-dans-un-cookie.html": (None,
   "Presque toujours gluten, œufs et lait (beurre) ; selon la recette, fruits à coque ou arachide. La liste claire des allergènes, cookie par cookie."),
 "cookie-sans-oeufs.html": (None,
   "Oui, en recette maison : on remplace l'œuf par un autre liant, et la texture change un peu. Par quoi le remplacer, et ce qu'il faut savoir sur nos cookies."),
 "cookie-moins-sucre.html": ("Quel cookie choisir si on n'aime pas le très sucré ?",
   "Le plus simple : un cookie au chocolat noir, dont l'amertume équilibre le sucre. Nos autres pistes pour un cookie moins sucré, sans perdre en gourmandise."),
 "faire-un-cookie-geant-pour-un-anniversaire.html": ("Comment faire un cookie géant d'anniversaire ?",
   "Une pâte à cookie classique dans un grand moule rond, 15 à 17 minutes à 170 °C, et un message posé dessus. La méthode pas à pas pour un cookie géant."),
 "combien-de-parts-cookie-1-kg.html": (None,
   "Comptez au moins 15 parts dans un cookie de 1 kg : notre XXL vaut plus d'une douzaine de cookies de 80 g. Comment le couper, sa taille, le commander."),
 "cookie-geant-ou-gateau-d-anniversaire.html": ("Cookie géant ou gâteau d'anniversaire ?",
   "Le cookie géant se transporte facilement, se garde mieux et plaît aux enfants comme aux adultes. Le gâteau reste le choix des grandes occasions formelles."),
 "quelle-boite-de-cookies-offrir.html": ("Quelle boîte de cookies offrir, et pour combien ?",
   "Comptez au moins 2 cookies par personne : la boîte de 4 pour 2 personnes, de 6 pour 3, de 10 pour 5. Nos repères pour choisir la bonne taille à offrir."),
 "composer-une-boite-de-cookies.html": (None,
   "En mélangeant les familles : un chocolaté, un fruité, un gourmand fourré. Chacun trouve son préféré. Nos idées pour composer une boîte de cookies variée."),
 "quoi-ecrire-sur-un-cookie-personnalise.html": (None,
   "Un message court et lisible : un prénom, un âge, un merci. Sur notre cookie XXL, vous avez 30 caractères. Quelques idées de messages, et comment il est écrit."),
 "cookies-pour-un-gouter-d-enfants.html": (None,
   "Des cookies doux et chocolatés plaisent presque toujours. Vérifiez avant les allergies aux fruits à coque et à l'arachide. Et l'idée du cookie géant."),
 "cookies-pot-de-depart-reunion.html": ("Cookies pour un pot de départ : combien en prévoir ?",
   "Comptez 2 à 3 cookies par personne : pour 20 personnes, 40 à 60 cookies. Les bonnes quantités, varier les goûts, passer une grande commande."),
 "cookies-pour-noel.html": (None,
   "Les saveurs épicées et pralinées sont les plus festives : spéculoos et noisette praliné en tête. Quels cookies offrir à Noël, en cadeau ou pour les fêtes."),
}

# Fiches des 10 cookies : titre et résumé fabriqués à partir des données de assets/cookies.js
def fiche(c):
    t = f"Cookie {c['nom']} : {c['ton'][0].lower()}{c['ton'][1:]} · COOKIE ME"
    if len(t) > 60: t = t.removesuffix(" · COOKIE ME")
    if len(t) > 60: t = f"Cookie {c['nom']} · COOKIE ME"
    d = f"Cookie {c['nom']} : {c['desc'][0].lower()}{c['desc'][1:]}. Fait main à Champigny-sur-Marne, en boîte de 4, 6 ou 10, ou en XXL de 1 kg."
    if len(d) > 160: d = f"Cookie {c['nom']} : {c['desc'][0].lower()}{c['desc'][1:]}. Fait main à Champigny-sur-Marne, en boîte ou en XXL de 1 kg."
    if len(d) > 160: d = f"Cookie {c['nom']} : {c['desc'][0].lower()}{c['desc'][1:]}. Fait main à Champigny-sur-Marne."
    if len(d) < 140:
        for fin in [" Ingrédients et allergènes sur la fiche.", " Ingrédients et allergènes.", " Allergènes détaillés."]:
            if 140 <= len(d + fin) <= 160:
                d += fin
                break
    return t, d
