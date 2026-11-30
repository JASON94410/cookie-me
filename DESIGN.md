---
name: COOKIE ME
description: Le comptoir d'une biscuiterie le matin. Fond crème, une police, un accent chocolat ; la couleur vient des photos de cookies.
colors:
  fond: "#F7F4EE"
  carte: "#FDFBF7"
  releve: "#EFE9DF"
  trait: "rgb(42 31 23 / .1)"
  texte: "#2A1F17"
  texte-2: "#5E554A"
  discret: "#6F665A"
  accent: "#60351F"
  accent-fonce: "#4A2817"
  sur-accent: "#FDFBF7"
  kraft: "#C8A379"
  erreur: "#A52A2A"
  recette-01: "#3B1E12"
  recette-02: "#8F4A1A"
  recette-03: "#9A2742"
  recette-04: "#56663A"
  recette-05: "#735A12"
  recette-06: "#7E5218"
  recette-07: "#522A2A"
  recette-08: "#874320"
  recette-09: "#3F3E73"
  recette-10: "#6B4A2B"
  sombre-fond: "#161513"
  sombre-carte: "#1C1A18"
  sombre-releve: "#262421"
  sombre-texte: "#EFE9DE"
  sombre-texte-2: "#AAA398"
  sombre-discret: "#8A847A"
typography:
  famille: "Figtree, system-ui, sans-serif"
  titre-accueil: { size: "64px (40px mobile)", weight: 500, lineHeight: 1.04, letterSpacing: "-0.03em" }
  titre-page: { size: "52px (36px mobile)", weight: 500, lineHeight: 1.08, letterSpacing: "-0.02em" }
  titre-section: { size: "32px", weight: 500, lineHeight: 1.15 }
  titre-carte: { size: "20px", weight: 500, lineHeight: 1.2 }
  intro: { size: "18px", weight: 400, lineHeight: 1.6 }
  lecture: { size: "18px", weight: 400, lineHeight: 1.7 }
  corps: { size: "16px", weight: 400, lineHeight: 1.6 }
  bouton: { size: "15px", weight: 500 }
  meta: { size: "13px", weight: 500, tabular: true }
spacing: [4, 8, 12, 16, 24, 32, 40, 64, 96]
rounded:
  petit: "8px"
  controle: "10px"
  photo: "12px"
  carte: "16px"
  panneau: "20px"
---

# COOKIE ME : design system

Mis à jour le 23 nov. 2026 après un nettoyage avec le skill unslop. La version précédente (planche d'étiquettes sur kraft) est abandonnée. Version en ligne : https://claude.ai/artifact/RuDAW9eLu4kiBtuYLBeNfL

## Direction
- **Produit** : une biscuiterie qui fait dix cookies épais. Le site les montre, aide à en choisir un et à composer une boîte.
- **Caractère** : gourmand, chaleureux, sans chichi.
- **Univers** : le comptoir d'une biscuiterie le matin : plan de travail clair, papier, boîte kraft.
- **Moments** : les photos de cookies en grand, et la boîte qu'on remplit. C'est là que va la couleur.
- **Signature** : le numéro de recette (01 à 10), petit, précédé d'une pastille de 8px dans la couleur de la recette.

## Couleurs
- Fond `fond`, cartes et panneaux `carte` avec un filet `trait` de 1px, survols `releve`.
- Trois niveaux de texte : `texte`, `texte-2`, `discret` (méta et notes seulement).
- Une seule couleur d'action, `accent` (chocolat) : bouton principal et sélection.
- `kraft` uniquement pour la boîte. Les couleurs `recette-NN` uniquement pour la pastille du numéro.
- Pas de dégradé, de lueur, de grain ni d'ombre colorée.
- **Mode sombre (chocolat)** : mêmes rôles, valeurs `sombre-*` ; le bouton principal devient crème (`#EFE9DE`) avec texte foncé. Défini, pas encore construit dans les pages.

## Typographie
- Figtree seule. 400 pour le texte, 500 pour les titres et boutons, 600 au maximum (nom du logo).
- Hiérarchie par la taille et la couleur. Pas de majuscules espacées, pas d'italique d'insistance.
- Pas de point final sur les titres, boutons, légendes et libellés.

## Formes et espaces
- Espacements multiples de 4. Peu d'espace dans un groupe, plus entre les groupes ; 96px entre sections.
- Arrondis selon la taille : 8 (petites pièces), 10 (boutons, champs), 16 (photos, cartes), 20 (panneaux). Une photo dans un panneau de 12px de marge : 20 − 8 = 12px.
- Des filets plutôt que des ombres. Seule la boîte kraft a une ombre (`0 12px 32px -16px rgb(42 31 23 / .35)`).

## Composants
- **Bouton** : 44px de haut (36px en liste), `controle`. Principal `accent`, secondaire `carte` + filet. Libellé à l'infinitif.
- **Choix** : options radio en boutons de 40px ; l'option choisie passe en `accent`.
- **Numero** : la signature (voir Direction).
- **Carte cookie** : panneau, photo 4:3, numéro, nom, description, boutons (vitrine de l'accueil, résultat du catalogue).
- **Onglets** : texte souligné de 2px en `accent` pour l'onglet actif (fiche cookie).
- **Champ** : 44px, filet, erreur en `erreur` avec un message qui dit quoi corriger.
- **Boîte** : fond `kraft`, fenêtre claire, cases rondes (photo ou numéro), 4, 6 ou 10 places.
- **Mentions** : `[à compléter]` sur fond `releve` ; « Photo de démonstration » sous les photos provisoires.

## Mouvement
- Survol : changement de couleur. Appui : léger enfoncement (scale .98). Rien ne se soulève, ne tourne ou ne bouge tout seul.

## Contenus
- Vouvoiement. Ton simple et chaleureux, phrases courtes, mots concrets.
- Noms des recettes en anglais avec leur numéro ; le reste en français.
- Rien d'inventé : prix, adresse, horaires, allergènes, durées et températures restent `[à compléter]`.

## Ne pas faire
- Revenir aux gadgets : tickets à encoches, ficelle, tampons, polaroïds scotchés, étiquettes inclinées ou qui se décollent, mots « en creux », grain de papier, pointillés décoratifs.
- Mettre les couleurs de recette ailleurs que sur la pastille du numéro.
- Teinter ou filtrer une photo.
