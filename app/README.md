# La page LSM (`index.html`)

La page est un seul fichier autonome : styles, script et données sont inclus. Elle tourne entièrement dans le
navigateur ; aucune image de plan importée ne quitte l'ordinateur. Seules les polices sont chargées depuis Google Fonts.

## Les trois écrans

| Écran | Identifiant | Contenu |
|---|---|---|
| Accueil | `#v-accueil` | Dépôt d'une image de plan, largeur réelle du bâtiment, option « meubles → présentoirs », 4 dispositions d'exemple |
| Boutique | `#v-boutique` | Plan en grand (canvas `#plan`), Lancer / Vitesse / Arrêter, affluence, édition du plan, poids des espaces, grille de personas, résultats du panel |
| Fiche d'un persona | `#v-persona` | Cerveau 3D, traits en rangs centiles, verdict, trajet, courbe de l'envie de rester, journal de visite en 8 étapes |

## Organisation du fichier

Le script est découpé en sections repérées par des commentaires `// ----------`. Dans l'ordre :

| Section | Éléments principaux | Rôle |
|---|---|---|
| Styles (`<style>`) | variables `:root` | Console claire (gris perle, encre noire, halo bleu) et « écrans de crépuscule » pour le plan et le cerveau |
| Données | `DATA` | 2 058 profils Twin-2K-500 (voir plus bas) |
| Moteur | `T`, `PLANS`, `parsePlan`, `WT`, `analyse` | Types de cases, 4 dispositions d'exemple, poids du modèle, analyse spatiale du plan (visibilité, largeur des passages, culs-de-sac) |
| Déplacement | `ARRIVEE`, `crowd` | Champ de plancher : tous les clients simulés ensemble, arrivées selon l'affluence, caisse et file d'attente |
| Lecture d'un plan d'architecte | `chamfer`, `recognize` | Seuil d'Otsu, murs épais par transformée de distance, extérieur, entrée, meubles |
| Interface | `ZONES`, `STEPS`, `TL`, `LL` | Zones du cerveau, 8 étapes de décision, libellés des traits et des catégories |
| Cerveau 3D | `B3` | Maillage filaire calculé (forme approchée, pas un scan anatomique), dessiné sur canvas 2D |
| État | `SHOPS`, `S` | Boutiques chargées et état de l'interface (vue, affluence, vitesse, nombre de personas, tirage) |
| Plan | `TOOLS`, `drawShop` | Dessin du plan, des clients, de la carte de chaleur et des taux d'arrêt |
| Vues | `go`, `renderShop`, `computeRun`, `results` | Navigation, lancement d'une simulation, résultats du panel |
| Fiche d'un persona | `journal`, `chartE`, `openPersona`, `replay` | Journal de visite, courbe, cerveau animé, relecture |
| Import d'une image | `importFile`, `addShop`, `redetect` | Chargement d'une image et relance de la détection |
| Poids des espaces | `ZW`, `renderWeights` | Curseurs d'attrait, de chance d'achat et de caisse |
| Événements | — | Boutons, édition du plan à la souris ou au doigt |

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
