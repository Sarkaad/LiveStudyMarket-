# La page LSM (`index.html`)

LSM est un **prototype exploratoire** : les profils sont réels, leur comportement en boutique est simulé à partir d'hypothèses,
et les zones du cerveau sont illustratives. La page sert à comparer des dispositions et à montrer la démarche (écran « Méthode et limites »).

La page est un seul fichier autonome : styles, script et données sont inclus. Elle tourne entièrement dans le
navigateur ; aucune image de plan importée ne quitte l'ordinateur. Seules les polices sont chargées depuis Google Fonts.
Les plans importés ou modifiés sont enregistrés dans le stockage local du navigateur (voir « Sauvegarde des plans »).

## Les trois écrans

| Écran | Identifiant | Contenu |
|---|---|---|
| Accueil | `#v-accueil` | Dépôt d'une image de plan ou d'un plan exporté (.json), largeur réelle du bâtiment, option « meubles → présentoirs », cadrage du bâtiment avant la lecture (`#crop`), dispositions d'exemple et plans enregistrés |
| Boutique | `#v-boutique` | Plan en grand (canvas `#plan`), messages sur le plan et confirmation de l'entrée, Lancer / Vitesse / Arrêter, affluence, édition du plan, export .json, poids des espaces, grille de personas (couleur par état ou par zone du cerveau qui a le plus pesé), carte du plan (passages ou une zone du cerveau), résultats du panel, cerveau du panel (`#zcard`) |
| Fiche d'un persona | `#v-persona` | Cerveau 3D aux zones cliquables, boutons de zone et détail d'une zone (`#d-zone`), traits en rangs centiles, verdict, trajet, courbe de l'envie de rester, activité des zones au fil de la visite (`#d-eeg`), journal de visite en 8 étapes |

## Organisation du fichier

Le script est découpé en sections repérées par des commentaires `// ----------`. Dans l'ordre :

| Section | Éléments principaux | Rôle |
|---|---|---|
| Styles (`<style>`) | variables `:root` | Console claire (gris perle, encre noire, halo bleu) et « écrans de crépuscule » pour le plan et le cerveau |
| Données | `DATA` | 2 058 profils Twin-2K-500 (voir plus bas) |
| Moteur | `T`, `PLANS`, `parsePlan`, `WT`, `analyse` | Types de cases, 4 dispositions d'exemple, poids du modèle, analyse spatiale du plan (visibilité, largeur des passages, culs-de-sac, sol non relié à l'entrée, caisses posées, nombre d'entrées) |
| Déplacement | `ARRIVEE`, `crowd`, `ZB` | Champ de plancher : tous les clients simulés ensemble, arrivées selon l'affluence, caisse et file d'attente. À chaque pas, les zones du cerveau allumées sont notées (un bit par zone, ordre `ZB`), sans effet sur la simulation |
| Lecture d'un plan d'architecte | `chamfer`, `recognize` | Seuil d'Otsu, murs épais par transformée de distance, retrait du cadre de feuille, extérieur, entrée (en façade de préférence), meubles |
| Interface | `ZONES`, `STEPS`, `ZINFO`, `ZROWS`, `TL`, `LL` | Zones du cerveau, 8 étapes de décision, rôle de chaque zone, ce qui l'allume et le trait qui l'amplifie, libellés des traits et des catégories |
| Cerveau 3D | `B3` | Maillage filaire calculé (forme approchée, pas un scan anatomique), dessiné sur canvas 2D ; un clic sur une zone encadrée ou sa légende appelle `onPick` |
| État | `SHOPS`, `S` | Boutiques chargées et état de l'interface (vue, affluence, vitesse, nombre de personas, tirage) |
| Plan | `TOOLS`, `drawShop` | Dessin du plan, du sol non relié (hachuré en rouge), des clients, de la carte de chaleur ou de la carte d'une zone du cerveau, des taux d'arrêt, et des cases du trajet où une zone s'allume |
| Vues | `go`, `renderShop`, `runnable`, `computeRun`, `results` | Navigation, messages sur le plan, conditions de lancement, simulation, résultats du panel |
| Cerveau du panel | `zresults`, `zcause`, `setZmap` | Bilan par zone, zone qui coûte le plus et sa cause, carte du plan par zone |
| Fiche d'un persona | `journal`, `chartE`, `openPersona`, `replay` | Journal de visite, courbe, cerveau animé, relecture |
| Zones de la fiche | `selectDz`, `zoneCard`, `eeg` | Choix d'une zone, détail de la zone, bande d'activité des zones |
| Import d'une image | `importFile`, `addShop`, `applyRecog`, `redetect` | Chargement d'une image et relance de la détection |
| Cadrage avant lecture | `CROP`, `showCrop`, `drawCrop`, `cropOk` | Rectangle tracé autour du bâtiment ; seule cette zone est lue |
| Sauvegarde des plans | `saveShops`, `loadShops`, `packShop`, `unpackShop`, `exportShop`, `importJSON` | Stockage local du navigateur, export et import .json |
| Poids des espaces | `ZW`, `renderWeights` | Curseurs d'attrait, de chance d'achat et de caisse |
| Événements | — | Boutons, édition du plan à la souris ou au doigt |

## Les zones du cerveau

Les zones sont une lecture du modèle, pas une mesure : chacune s'allume selon une règle sur le plan ou sur l'état du client, et porte une catégorie de points de l'envie de rester.

| Zone | S'allume quand | Trait qui amplifie | Points |
|---|---|---|---|
| Cortex visuel, thalamus | Des présentoirs pas encore visités sont en vue ; premier pas | Ouverture | Perception |
| Amygdale | Passage de 1 m ou moins, ou chemin bloqué par d'autres clients | Névrosisme | Émotion |
| Hippocampe | Sortie hors de vue | Aversion au risque | Mémoire |
| Noyau accumbens | Arrêt devant un présentoir ou paiement | Ouverture, rapport à la dépense | Récompense |
| Insula | Temps passé au-delà de 70 % de la patience | Impatience, besoin de cognition | Fatigue |
| Jonction temporo-pariétale | Au moins 2 autres clients à moins de 1,25 m | Monitorage de soi | Social |
| Préfrontal dorsolatéral | Pendant 3 s après le choix d'une destination | Impatience | — |
| Préfrontal ventromédian | En permanence : porte l'envie de rester | — | Total |

Dans le bilan du panel, « Allumée » est la part des pas de visite où la zone est allumée ; « Points » est la moyenne de sa catégorie sur les personas sortis ; « Pèse le plus » est la part des personas chez qui cette catégorie a la plus grande valeur absolue. La carte d'une zone colore chaque case selon la part des passages où la zone y est allumée, atténuée là où passent moins de 3 % du maximum de clients.

## Les codes du plan

Une case vaut 50 cm, la place d'une personne. Dans `PLANS`, chaque caractère code un type de case :

| Caractère | Type (`T`) | Sens |
|---|---|---|
| `#` | `MUR` | Mur |
| `.` | `SOL` | Sol où l'on marche |
| `E` | `ENT` | Entrée |
| `C` | `CAI` | Caisse |
| `c` | `COU` | Présentoir courant |
| `N` | `NOU` | Nouveautés |
| `P` | `PRO` | Promotions |
| `R` | `REP` | Coin repos |

## Importer un plan : ce que fait la page

1. **Cadrage.** L'image s'affiche ; on trace un rectangle autour du bâtiment seul (sans cadre, cartouche, légende ni second plan). Sans rectangle, toute l'image est lue et un cadre fin qui longe les bords de la feuille est retiré automatiquement. Si un ensemble longe les 4 bords sans pouvoir être retiré (cadre relié au cartouche ou aux notes), l'écran reste ouvert et invite à tracer la zone ; un second clic sur « Lire le plan » lit quand même toute l'image.
2. **Lecture.** La largeur réelle saisie (3 à 44 m) vaut pour le bâtiment dans la zone lue. La grille fait au plus 90 × 90 cases de 50 cm.
3. **Entrée à confirmer.** L'entrée proposée donne sur l'extérieur, de préférence sur une façade longue. Ce n'est qu'une suggestion : il faut cliquer la vraie porte (l'outil « Entrée » est déjà choisi) ou garder la suggestion. « Lancer » reste bloqué d'ici là. Poser une entrée remplace l'ancienne : une seule entrée est prise en compte.
4. **Vérification.** Sous le plan, la page liste ce qui manque : sol non relié à l'entrée (hachuré en rouge), caisse absente ou hors d'atteinte, présentoirs inaccessibles (croix rouge). « Lancer » reste bloqué tant qu'aucun présentoir n'est accessible.

## Sauvegarde des plans

Chaque plan importé, et chaque exemple modifié, est enregistré dans le `localStorage` du navigateur sous la clé
`lsm.plans.v1`, après l'import, chaque trait de pinceau, la confirmation de l'entrée et « Rétablir le plan ».
Les plans enregistrés reviennent dans la liste de l'accueil au chargement de la page ; « Retirer de la liste » les efface.
Un plan réel y prend environ 0,3 Mo. Au-delà de 3,5 Mo de plans, la page prévient que le stockage (environ 5 Mo) sera bientôt plein.
Si le stockage est plein, les plans sont gardés sans l'image d'origine, puis la page invite à exporter en .json.

« Exporter (.json) » télécharge le plan courant. Le fichier se redépose sur l'accueil, sur cet ordinateur ou un autre.
Format :

```json
{"lsm": 1,
 "ex": [{"ex": 0, "grid": "1111…"}],
 "plans": [{"nom": "…", "desc": "…", "w": 42, "h": 24, "grid": "1111…", "grid0": "1111…",
            "edited": true, "entPending": false, "widthM": 20, "meubles": true,
            "under": "data:image/jpeg;base64,…", "img": "data:image/jpeg;base64,…"}]}
```

- `grid` : un chiffre par case, ligne après ligne (0 sol, 1 mur, 2 entrée, 3 caisse, 4 présentoir courant, 5 nouveautés, 6 promotions, 7 coin repos) ; `grid0` est la grille lue avant corrections (« Rétablir le plan ») ;
- `under` : calque du plan d'origine réduit à 900 px, en JPEG gris sur fond noir (le gris vaut l'opacité du trait) ; un calque PNG enregistré par la v7.1 est encore lu, puis réenregistré en JPEG ; `img` : image d'origine réduite à 1 400 px, pour « Relancer la détection » ;
- `ex` (stockage local seulement) : grilles des exemples modifiés, par numéro d'exemple.

À l'import, un fichier dont la grille n'a pas la bonne taille ou contient d'autres valeurs que 0 à 7 est refusé.

## Le format des données

`DATA.personnes` contient une ligne par profil :

| Colonne | Contenu |
|---|---|
| 0 | Identifiant du profil |
| 1 | Sexe (0 homme, 1 femme) |
| 2 | Tranche d'âge (`LL.age`) |
| 3 | Région (`LL.reg`) |
| 5 | Situation d'emploi (`LL.emp`) |
| 6 | Revenu du foyer (`LL.rev`) |
| 4, 7 | Autres catégories démographiques, non affichées dans la v7 |
| 8 à 14 | Les 7 traits en rangs centiles (0 à 100), dans l'ordre de `TRAITS` : rapport à la dépense, impatience, ouverture, monitorage de soi, aversion au risque, besoin de cognition, névrosisme. `-1` = non mesuré |

## Les poids du modèle

Tous les poids sont réunis dans l'objet `WT`. Ce sont des **hypothèses** : aucun n'est calé sur des visites réelles.
Les plus importants :

- `patience`, `leave` (25) et `partE` (40) : patience de base, seuil de sortie et seuil d'« envie de partir » sur l'envie de rester (0 à 100) ;
- `aCou`, `aNou`, `aPro`, `aRep` : attrait des présentoirs courants, nouveautés, promotions et coin repos ;
- `bCou`, `bNou`, `bPro` : chance d'achat à l'arrêt ; `tCai` : temps de service en caisse (s) ; `queue` : gêne dans la file ;
- `kS`, `kD` : poids du but et des traces des autres clients dans le champ de plancher.

Les curseurs « Poids des espaces » de la page modifient ces valeurs pendant la session ; « Revenir aux valeurs de départ » les rétablit.
