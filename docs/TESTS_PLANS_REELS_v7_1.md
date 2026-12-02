# Retest de la v7.1 sur les 5 vrais plans de boutique (action 14)

Date : 2026-12-02. Page testée : `app/index.html` (v7.1, branche de la PR 2), sans modification du code.
Mêmes plans et même méthode que le test de la v7 ([TESTS_PLANS_REELS_v7.md](TESTS_PLANS_REELS_v7.md)).

## En bref

Les correctifs A à D font ce qu'ils promettent. La page ne laisse plus croire à un bon résultat sur un plan mal lu :
« Lancer » reste bloqué avec la raison, le sol hors d'atteinte est hachuré avec sa surface, et les plans corrigés survivent au rechargement.
L'entrée proposée est juste sur **2 plans sur 5** (0 sur 5 en v7).

La lecture elle-même ne progresse pas : murs justes 1 sur 5, caisse jamais reconnue, textes et cotes toujours pris pour des présentoirs.
Ce sont les correctifs F et G, pas encore décidés.

Deux points nouveaux sont à corriger :

1. **Le retrait automatique du cadre** n'a marché que sur 1 feuille entière sur 4. Il faut tracer la zone sur l'écran de cadrage, ce qui fonctionne.
2. **La sauvegarde** prend 0,3 à 1,5 Mo par plan réel. Dans un navigateur limité à environ 5 Mo par site, seuls quelques plans tiennent ; au-delà, plus rien n'est enregistré (le message le dit et l'export `.json` reste possible).

| Point vérifié | v7 | v7.1 |
|---|---|---|
| Entrée proposée au bon endroit | 0 sur 5 | **2 sur 5** (Holly Store, Charleston Sofa) |
| « Lancer » sur un plan sans présentoir accessible | 0 s et 100 % « envie de rester » | **Bloqué, avec la raison** (5 sur 5) |
| Sol non relié à l'entrée signalé | Non | **Oui**, hachuré et chiffré en m² (5 sur 5) |
| Entrée à confirmer avant de lancer | Non | **Oui** (5 sur 5) |
| Poser une entrée remplace l'ancienne | Non (l'ancienne restait, ignorée) | **Oui** |
| Plan corrigé conservé après rechargement | Non | **Oui**, avec l'image d'origine |
| Export puis import `.json` | Absent | **Oui**, plan identique (fichier de 380 Ko) |
| Largeur de 45 m | Acceptée puis refusée plus loin | **Refusée tout de suite**, avec la raison |
| Cadre de la feuille retiré sans cadrage | 0 sur 5 | 1 sur 4 feuilles lues |
| Murs lus correctement | 1 sur 5 | 1 sur 5 (inchangé) |
| Caisse reconnue | 0 sur 5 | 0 sur 5 (inchangé) |
| Textes et cotes pris pour des présentoirs | 4 sur 5 | 4 sur 5 (inchangé) |

## Méthode

- Les 5 plans du test de la v7 (Wikimedia Commons, domaine public), en JPG de 1 920 px de large.
- Chaque plan est passé par le vrai chemin de la page : écran de cadrage, zone tracée (ou aucune zone pour la feuille entière), puis « Lire cette zone ».
- Option « Meubles dessinés → présentoirs » cochée, 250 personas, affluence moyenne.
- L'entrée proposée a été reportée sur l'image d'origine pour juger si elle tombe sur une vraie porte.
- Test mené dans le navigateur intégré de Claude. Les chiffres de simulation sont des sorties du modèle, pas des mesures en magasin.

**Correction d'une donnée du test v7.** Pour le Holly Store, la zone recadrée en v7 coupait l'extrémité droite du bâtiment, et la largeur (30 m) était estimée.
La cote du plan se lit : 130'-1½", soit **39,7 m**. Le retest utilise une zone qui prend tout le rez-de-chaussée et cette largeur.

## Résultats plan par plan

### 1. Houghton-Colter General Store (16,5 m)

- **Feuille entière** : aucun cadre retiré, le plan est toujours lu à 16,5 × 13 m au lieu de 16,5 × 7,5 m.
- **Cadré** : 16,5 × 7,5 m, comme en v7. L'entrée est proposée en haut à gauche, dans la maçonnerie dessinée, hors de la pièce : **fausse**. Les vraies portes sont en bas (marches) et à gauche.
- Messages affichés ensemble : entrée à vérifier, pas de caisse, 8 présentoirs inaccessibles sur 11, 34 m² de sol non reliés à l'entrée.
- **Entrée posée à la main sur la porte du bas** : l'ancienne entrée disparaît, la demande de confirmation aussi. « Lancer » reste bloqué : « Aucun présentoir n'est accessible depuis l'entrée ». Les lames de plancher sont toujours lues comme des murs (faille 21, correctif F).

### 2. Holly Store (39,7 m, meilleur cas)

- **Feuille entière** : le cadre de la feuille est retiré (seul cas sur 4), mais l'étage est aussi dans la zone (30 × 20,5 m) et aucune entrée n'est trouvée. La page le dit et sélectionne l'outil « Entrée ».
- **Cadré sur le rez-de-chaussée** : 39,7 × 14 m. L'entrée est proposée dans le porche de la boutique du bas, sur la façade de gauche : **juste**.
  Ce porche est fermé côté boutique par un trait du plan : 0 présentoir accessible, 248 m² de sol non reliés, « Lancer » bloqué avec la raison.
- **Après correction à la main** (2 cases « Sol » pour ouvrir la porte du porche, 1 case « Caisse », « Garder l'entrée proposée ») : « Lancer » se débloque.
  250 personas : 38 passent en caisse et achètent, aucun abandon, 15 % ont envie de partir, durée médiane 1 min 16.
  Un seul présentoir est accessible, car les cotes prises pour des présentoirs sont dans l'autre boutique. La boutique du haut reste hors d'atteinte : il faudrait une deuxième entrée (correctif E).
  Ces chiffres ne se comparent pas à ceux de la v7 (autre zone, autre largeur).

### 3. Charleston Sofa Super Store (44 m)

- **Feuille entière** : refusée (90 × 103 cases). L'écran de cadrage reste ouvert pour tracer une zone.
- **45 m** : refusé dès la saisie, avec la raison ; l'écran de cadrage reste ouvert.
- **Cadré, 44 m** : 44 × 25 m. L'entrée est proposée sur les « Front Doors » : **juste** (en v7 elle était au milieu de la salle).
  11 présentoirs inaccessibles sur 42, 316 m² de sol non reliés.
- **Simulation avec l'entrée proposée** : « Lancer » bloqué avant la confirmation, débloqué après. 32 % ont envie de partir, durée médiane 4 min 10, aucun achat (pas de caisse). En v7 : 31 %, 5 min 07.

### 4. Sears, Roebuck, Spokane (40 m)

- **Feuille entière** : aucune entrée trouvée, la page le dit.
- **Cadré** : 40 × 33,5 m. L'entrée est proposée à l'arrière, côté jardin, hors du mur : **fausse**. Les vraies entrées sont à droite (« Main Entrance ») et en haut (« Store Entrance »).
  129 présentoirs inaccessibles sur 130, 556 m² de sol non reliés : les axes des poteaux découpent toujours la surface de vente (faille 21).

### 5. Commissary Store (44 m)

- **Feuille entière** : 190 présentoirs inaccessibles sur 192, 620 m² de sol non reliés, tout est signalé.
- **Cadré** : 44 × 29,5 m. L'entrée est proposée au milieu de la réserve : **fausse**. La vraie entrée (« Entrance ») est à gauche, près des caisses.
  130 présentoirs inaccessibles sur 132, 134 m² de sol non reliés. Les caisses dessinées ne sont toujours pas reconnues (faille 17).

## Sauvegarde

- **Rechargement** : les 11 plans importés pendant le test reviennent, avec leurs corrections. Le Holly Store corrigé garde son passage, sa caisse et son entrée confirmée, et son image d'origine (« Relancer la détection » reste possible).
- **Export et import `.json`** : un fichier de 380 Ko ; le plan réimporté a la même grille, l'entrée confirmée et « Lancer » actif.
- **Taille** : chaque plan réel occupe 0,3 à 1,5 Mo, dont 60 % pour le calque enregistré en PNG.
  Les 11 plans font 8,1 millions de caractères : le navigateur du test les a acceptés, mais un navigateur courant s'arrête vers 5 Mo par site.
  En simulant cette limite, l'enregistrement échoue même sans les images d'origine, et la page affiche « Ce navigateur n'a pas pu enregistrer les plans… Exporte le plan en .json ». Les plans déjà enregistrés restent, les nouveaux sont perdus au rechargement.

## Ce qui reste à faire

| Point | Correctif | Effort |
|---|---|---|
| Sauvegarde trop lourde (nouvelle faille 26) | Enregistrer le calque en JPEG, ou le recalculer depuis l'image d'origine ; prévenir avant d'atteindre la limite | Faible |
| Retrait automatique du cadre 1 fois sur 4 (faille 20) | Assouplir la règle du cadre, ou simplement inviter à tracer la zone quand la feuille paraît plus grande que le bâtiment | Faible |
| Entrée fausse 3 fois sur 5 | Viendra surtout avec F (hachures et maçonnerie lues comme des murs créent de fausses ouvertures) | Avec F |
| Murs, textes, caisse | Correctifs F et G, à décider | Moyen à élevé |
| Boutiques à deux entrées | Correctif E, à décider | Moyen |

Aucun de ces points ne bloque la PR 2 : ils ne cassent rien de ce qui marchait en v7.
