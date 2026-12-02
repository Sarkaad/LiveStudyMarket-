# Test de la v7 sur de vrais plans de boutique (action 11)

Date : 2026-12-02. Page testée : `app/index.html` (v7), sans modification du code.

## En bref

La lecture automatique ne donne un plan utilisable sur **aucun des 5 plans réels** sans correction à la main.
Le meilleur cas (Holly Store, recadré) lit bien les murs, mais place l'entrée au mauvais endroit.
Une fois l'entrée et une caisse posées à la main, la simulation tourne correctement sur ce plan (78 passages en caisse sur 250 personas).

| Point vérifié | Résultat sur 5 plans |
|---|---|
| Murs et cloisons lus correctement | 1 sur 5 (Holly Store, après recadrage) |
| Échelle juste | 2 sur 5 après recadrage ; 0 sur 5 sur la feuille entière (le cadre de la feuille est pris pour le bâtiment) |
| Entrée au bon endroit | 0 sur 5 |
| Caisse reconnue (faille 17) | 0 sur 5, y compris le supermarché qui dessine ses caisses |
| Textes et cotes pris pour des présentoirs (faille 17) | 4 sur 5 |
| Plan corrigé conservé après rechargement (faille 15) | Non : tous les plans importés et corrigés disparaissent |
| Plusieurs entrées (faille 12) | Non : une seule case « Entrée » est utilisée, les autres sont ignorées sans message |

## Les plans testés

Tous viennent de Wikimedia Commons et sont dans le **domaine public** (œuvres du gouvernement des États-Unis).
Les images ont été lues en 1 920 px de large (la page les réduit de toute façon à 1 400 px).

| N° | Plan | Type | Source | Largeur saisie |
|---|---|---|---|---|
| 1 | Houghton-Colter General Store, South Pass City (Wyoming), relevé HABS 1973 | Magasin général, une pièce et une réserve | [Commons](https://commons.wikimedia.org/wiki/File:Plan_-_Houghton-Colter_General_Store,_South_Pass_Avenue,_South_Pass_City,_Fremont_County,_WY_HABS_WYO,7-SOPAC,11-_(sheet_1_of_2).tif) · HABS, Library of Congress | 16,5 m (cote du plan : 54'-0") |
| 2 | Holly Store, Portsmouth (Ohio), relevé HABS | Deux boutiques mitoyennes sur rue | [Commons](https://commons.wikimedia.org/wiki/File:PLANS-_GROUND_FLOOR,_FIRST_FLOOR_-_Holly_Store,_Chillicothe_and_Fourth_Streets,_Portsmouth,_Scioto_County,_OH_HABS_OHIO,73-PORT,10-1.tif) · HABS | 30 m (estimée, cote illisible) |
| 3 | Charleston Sofa Super Store (Caroline du Sud), plan du NIST, 2010 | Magasin de meubles, trois salles d'exposition | [Commons](https://commons.wikimedia.org/wiki/File:NIST_Floor_Plan_of_Charleston_Sofa_Super_Store_2010-10-28.jpg) · NIST | 44 m (maximum possible, le bâtiment est plus large) |
| 4 | Sears, Roebuck, Spokane (Washington), plan du rez-de-chaussée | Grand magasin, photo d'un tirage d'architecte | [Commons](https://commons.wikimedia.org/wiki/File:Photocopy_of_First_Floor_Plan_(Sheet_2)._-_Sears,_Roebuck_Department_Store,_West_906_Main_Avenue,_Spokane,_Spokane_County,_WA_HABS_WASH,32-SPOK,4-16.tif) · HABS | 40 m (estimée) |
| 5 | Commissary Store, Building 680 (Garde côtière, New York), plan de 1986 | Supermarché avec rayons et caisses | [Commons](https://commons.wikimedia.org/wiki/File:Building_680_Commissary_Store_Expansion_Floor_Plan_-_DPLA_-_a9eedda8ed43776f7c2f727a3f92bd0a.tiff) · U.S. Coast Guard via DPLA | 44 m (l'échelle graphique donne environ 54 m) |

Chaque plan a été lu deux fois : la feuille entière, comme un utilisateur la déposerait, puis recadrée sur le bâtiment
(recadrage fait dans le navigateur, avant l'import). Option « Meubles dessinés → présentoirs » cochée, 250 personas, affluence par défaut.

## Résultats plan par plan

### 1. Houghton-Colter General Store

- **Feuille entière** : le cadre de la feuille est pris pour l'emprise du bâtiment. Le plan est lu à 16,5 × 13 m au lieu de 16,5 × 7,2 m, avec 17 m² de circulation.
- **Recadré** : les dimensions deviennent justes (16,5 × 7,5 m), mais le plancher dessiné en lames (hachures parallèles) et les murs en pierre sont lus comme des murs : il reste 19 m² de circulation sur environ 110 m² réels. L'entrée est placée au milieu de la pièce. Les 3 présentoirs sont inaccessibles.
- **Simulation** : les 250 personas entrent et ressortent en 0 s, et la page affiche « 0 % ont envie de partir », ce qui laisse croire à un excellent résultat.

### 2. Holly Store (meilleur cas)

- **Feuille entière** : le plan de l'étage et le cadre sont inclus ; 31 présentoirs sur 31 inaccessibles.
- **Recadré sur le rez-de-chaussée** : les murs et les cloisons des deux boutiques sont bien lus. En revanche, les vitrines en façade sont lues comme des murs, l'entrée est placée au fond à droite, et les cotes écrites le long du mur du haut deviennent 12 présentoirs (tous inaccessibles). Seules 46 cases de sol sur 609 sont reliées à l'entrée, sans aucun message.
- **Simulation brute** : 47 % ont envie de partir, durée médiane 1 min 09, aucun achat (pas de caisse).
- **Après correction à la main** (entrée posée en façade, une caisse ajoutée) : 244 cases accessibles, 78 personas passent en caisse et 22 abandonnent la file, 58 % ont envie de partir, durée médiane 1 min 49. La deuxième boutique reste inaccessible : il faudrait une deuxième entrée (faille 12).
- **Caisse posée avant l'entrée** : la caisse est dans une zone non reliée à l'entrée ; la page dit alors « Ce plan n'a pas de caisse », ce qui est trompeur.
- **Deux entrées** : l'ancienne case « Entrée » reste dessinée mais n'est plus utilisée ; la page prend la première dans l'ordre de lecture (en haut à gauche), sans le dire.

### 3. Charleston Sofa Super Store

- **Feuille entière** : refusée, la grille ferait 92 × 105 cases (maximum 90 × 90).
- **Salles d'exposition recadrées, 45 m** : refusé aussi (92 × 53 cases), alors que le champ accepte 45 m. Il faut descendre à 44 m.
- **À 44 m** : 617 m² de circulation, 26 ouvertures vers l'extérieur. Les textes en gras (« Main Showroom ») forment une barre de mur au milieu de la salle ; « Roll-Up Fire Door » et « Windows » deviennent des présentoirs. L'entrée est placée au milieu de la salle principale au lieu des portes en façade. 13 présentoirs sur 49 inaccessibles.
- **Simulation** : 31 % ont envie de partir, durée médiane 5 min 07, aucun achat. Seule la salle principale est parcourue.

### 4. Sears, Roebuck, Spokane

- **Feuille entière** (photo d'un tirage) : entrée non trouvée, plus de 1 000 cases de présentoirs.
- **Recadré** : les axes des poteaux (lignes fines de la trame) sont lus comme des murs et découpent la surface de vente en boîtes fermées. 130 présentoirs sur 131 inaccessibles, les annotations deviennent des présentoirs.
- **Simulation** : 18 % ont envie de partir, durée médiane 36 s : chiffres sans valeur, presque rien n'est visitable.

### 5. Commissary Store (supermarché)

- **Feuille entière** : 190 présentoirs sur 192 inaccessibles ; le cartouche et les notes sont dans l'emprise.
- **Recadré** : 245 m² de circulation, 163 présentoirs sur 175 inaccessibles. Les caisses (« check out », « cashier's room »), pourtant dessinées, ne sont pas reconnues. Les annotations et les flèches deviennent des présentoirs.
- **Simulation** : 39 % ont envie de partir, durée médiane 2 min 32, aucun achat.
- **Échelle** : l'échelle graphique du plan donne environ 54 m de large ; la page ne peut pas aller au-delà de 44 m.

## Ce qui marche

- Le chargement d'image, l'échelle par largeur réelle (quand l'image est recadrée sur le bâtiment) et la grille de 50 cm.
- Les murs nets et épais d'un relevé propre (Holly Store).
- L'édition à la main : poser une entrée et une caisse suffit à rendre un plan simulable, et la simulation avec caisse et file fonctionne.
- Les messages « pas d'entrée » et « présentoirs inaccessibles ».

## Ce qui casse, par ordre d'importance

1. **L'entrée** n'est jamais au bon endroit (5 sur 5). Toute la simulation en dépend.
2. **Les textes, cotes, flèches et annotations** deviennent des présentoirs ou des murs (4 sur 5) (faille 17).
3. **Les hachures et trames** (lames de plancher, maçonnerie, axes de poteaux) sont lues comme des murs (3 sur 5).
4. **Le cadre et le cartouche de la feuille** faussent l'échelle si l'image n'est pas recadrée (4 sur 5).
5. **La caisse** n'est jamais reconnue (faille 17), même dessinée et nommée.
6. **Aucune sauvegarde** : recharger la page efface tous les plans importés et leurs corrections, pas seulement les corrections (faille 15). Le code ne contient aucun enregistrement local ni export.
7. **Une seule entrée** est utilisée, sans avertissement (faille 12). Les boutiques à deux portes ou mitoyennes ne sont pas simulables en entier.
8. **Les zones non reliées à l'entrée ne sont pas signalées**, et une simulation sans aucun présentoir accessible affiche 100 % « envie de rester » en 0 s.
9. **Taille** : la largeur maximale réelle est 44 m (le champ accepte 45 m mais la marge de 2 cases fait dépasser 90), et les grands magasins ne rentrent pas.

## Correctifs proposés

**Suite (2026-12-02) :** avec l'accord de Sarkaad, A, B, C et D sont appliqués dans la v7.1 (décision 17 du classeur de suivi). E à H restent à décider. Le retest de la v7.1 sur ces 5 plans est dans [TESTS_PLANS_REELS_v7_1.md](TESTS_PLANS_REELS_v7_1.md) : entrée juste 2 fois sur 5 au lieu de 0, et la largeur du Holly Store corrigée à 39,7 m d'après la cote du plan.

Classés du plus rentable au plus coûteux.

| N° | Correctif | Failles visées | Effort |
|---|---|---|---|
| A | **Recadrage à l'import** : un rectangle à tracer sur l'image avant la lecture, et retrait automatique d'un cadre fin qui touche les bords de la feuille | nouvelle (cadre) | Faible |
| B | **Entrée à confirmer** : après l'import, toujours demander de cliquer la porte (l'entrée détectée n'est qu'une suggestion), et proposer en priorité une ouverture sur la façade la plus longue | nouvelle (entrée) | Faible |
| C | **Garde-fous** : colorer les zones non reliées à l'entrée, dire « caisse inaccessible » plutôt que « pas de caisse », bloquer « Lancer » quand aucun présentoir n'est accessible, et ramener le maximum du champ à 44 m | nouvelles | Faible |
| D | **Sauvegarde** : enregistrer chaque plan corrigé dans le navigateur (grille, nom, image réduite), avec export et import d'un fichier `.json` pour le partager | 15 | Moyen |
| E | **Plusieurs entrées** : calculer les distances depuis toutes les cases « Entrée » et répartir les arrivées entre elles | 12 | Moyen |
| F | **Filtre des textes et des trames** : écarter les petits ensembles de traits serrés et alignés (lettres, chiffres), les lignes pointillées ou en trait-point (axes) et les traits parallèles réguliers (hachures) avant de chercher murs et meubles | 16, 17 | Moyen à élevé |
| G | **Caisse** : la reconnaissance par la forme est peu fiable ; proposer une caisse près de l'entrée, à confirmer d'un clic. Option plus lourde : lire les mots du plan (Tesseract.js) pour repérer « caisse », « checkout », « cash » | 17 | Faible (suggestion) / Élevé (lecture des mots) |
| H | **Grands magasins** : passer à des cases plus grandes au-delà de 44 m, ou relever le plafond de 90 × 90 après mesure des performances | nouvelle (taille) | Moyen |

Recommandation : faire A, B et C ensemble (petite version v7.1), puis D. Ce sont ces quatre points qui rendent la page utilisable sur un vrai plan aujourd'hui ; F et G améliorent la lecture mais demandent plus de travail.

## Comment refaire le test

1. Télécharger chaque plan depuis Commons, en JPG de 1 920 px de large (les originaux TIFF ne s'ouvrent pas dans un navigateur).
2. Pour la version recadrée, couper l'image autour du bâtiment seul (sans cadre, cartouche, légende ni second plan).
3. Déposer l'image dans la page, saisir la largeur du tableau ci-dessus, garder « Meubles → présentoirs » coché.
4. Noter la description lue, le message sous le plan, puis lancer avec 250 personas.

Le test a été mené dans le navigateur intégré de Claude ; les chiffres de simulation sont des sorties du modèle, pas des mesures en magasin.
