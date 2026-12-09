# LiveStudyMarket (LSM)

**Prototype exploratoire** d'une idée : aider à mieux placer et exposer les éléments centraux d'une boutique en la faisant
parcourir par des personas simulés avant de la construire.

On dépose le plan d'une boutique. Des personas construits à partir de profils réels (jeu Twin-2K-500) la parcourent selon un
comportement simulé, et on compare des dispositions : qui a envie de rester, qui a envie de partir, au bout de combien de temps,
quels espaces arrêtent les clients, où se forment les files.

## Statut

LSM est un prototype de démonstration, pas un produit ni un outil de prédiction.

- **Réel :** les 2 058 profils et leurs 7 traits, mesurés par questionnaire auprès d'adultes américains (Twin-2K-500).
- **Simulé :** la façon dont ces profils réagissent à un plan. Chaque poids du modèle est une hypothèse, aucun n'est calé sur des visites réelles.
- **Illustratif :** les zones du cerveau traduisent les règles du modèle ; elles ne mesurent pas l'activité d'un vrai cerveau.
- **À quoi il sert :** comparer deux dispositions entre elles et montrer la démarche, pas annoncer un chiffre en magasin.

La page a un écran « Méthode et limites » qui raconte la démarche et ce qu'il faudrait pour valider le modèle.

## Contenu du dépôt

| Chemin | Rôle | Documentation |
|---|---|---|
| `app/index.html` | La page LSM v7.4, autonome : HTML, CSS, JavaScript et données dans un seul fichier | [app/README.md](app/README.md) |
| `suivi/` | Script qui génère le classeur de suivi du projet `LSM_suivi_projet.xlsx` | [suivi/README.md](suivi/README.md) |
| `docs/HISTORIQUE.md` | Les versions v1 à v7.4 et ce que chacune a changé | [docs/HISTORIQUE.md](docs/HISTORIQUE.md) |
| `docs/TESTS_PLANS_REELS_v7.md` | Test de la v7 sur 5 vrais plans de boutique et correctifs proposés (A à D appliqués en v7.1) | |
| `docs/TESTS_PLANS_REELS_v7_1.md` | Retest de la v7.1 sur les mêmes 5 plans : gains des correctifs A à D et points restants | |
| `ATTRIBUTION.md` | Source et licence des données Twin-2K-500 | [ATTRIBUTION.md](ATTRIBUTION.md) |
| `LICENSE` | Licence MIT du code | |

## Démarrage rapide

**La page :** ouvre `app/index.html` dans un navigateur récent. Rien à installer ; les polices viennent de Google Fonts.

**Le classeur de suivi :**

```bash
cd suivi
pip install -r requirements.txt
python LSM_suivi_projet_generateur.py   # crée LSM_suivi_projet.xlsx
```

## Ce que fait la version actuelle (v7.4)

- **Quatre écrans :** accueil avec dépôt du plan, boutique avec Lancer / Vitesse / Arrêter et grille de personas, fiche d'un persona avec cerveau 3D et journal de visite, « Méthode et limites » (la démarche, ce qui est réel, simulé ou illustratif, ce qu'il faudrait pour valider).
- **Plusieurs tirages :** chaque simulation est relancée en tâche de fond sur 10 tirages. Les résultats donnent la fourchette obtenue et disent si l'écart avec un autre plan, simulé avec les mêmes réglages, dépasse le hasard des tirages.
- **Solidité du résultat :** un encart repliable relance le plan « Sans les traits » (tous les personas au 50e rang centile) pour voir ce que les profils changent, et mesure « l'effet des poids » (15 poids à −50 % et +50 %).
- **Cerveaux :** 9 zones simulées (cortex visuel, thalamus, amygdale, hippocampe, noyau accumbens, insula, jonction temporo-pariétale, préfrontal dorsolatéral et ventromédian). Dans la boutique, le plan peut se colorer là où une zone s'allume, et la carte « Cerveau du panel » dit quelle zone coûte le plus sur ce plan, pourquoi et où. Sur la fiche, chaque zone se clique pour savoir ce qu'elle fait, ce qui l'a allumée, le trait qui l'amplifie et où sur le trajet ; une bande montre l'activité des zones au fil de la visite.
- **Lecture des plans d'architecte :** murs épais et fins, extérieur, entrée, meubles dessinés devenant des présentoirs ; la largeur réelle du bâtiment sert d'échelle (cases de 50 cm, jusqu'à 44 m). Avant la lecture, on cadre le bâtiment sur l'image, et la page prévient si la feuille entière est lue avec son cadre ; l'entrée détectée est une suggestion à confirmer, une caisse est proposée près de l'entrée quand l'image n'en montre pas, et le plan lu doit être vérifié avant de lancer. Un plan peut avoir plusieurs entrées : chaque persona entre par l'une d'elles et sort par la plus proche.
- **Garde-fous :** le sol non relié à l'entrée est hachuré en rouge, une caisse hors d'atteinte est signalée, « Lancer » reste bloqué sans présentoir accessible.
- **Sauvegarde :** les plans importés ou modifiés sont gardés dans le navigateur ; « Exporter (.json) » les met dans un fichier à partager et à redéposer sur l'accueil. Un plan réel prend environ 0,3 Mo ; la page prévient avant la limite du navigateur.
- **Déplacement en foule :** champ de plancher (automate cellulaire, Burstedde et coll., 2001), une personne par case, contournement des clients bloqués.
- **Poids des espaces :** attrait et chance d'achat par type d'espace, passage en caisse avec file d'attente.
- **Nombre de personas :** de 10 à 2 058, dans l'ordre du jeu de données ou tirés au hasard (tirage fixe).

## Limites

Les profils et leurs traits sont réels, mais leur réaction à un plan est un modèle d'hypothèses :
aucun poids n'est encore calé sur des visites réelles. Les durées servent à comparer des dispositions,
pas à prédire un chiffre en magasin. Pour valider le modèle, il faudrait le confronter à des trajets réels en magasin
(jeu VRAI) puis mener une petite étude-pont (trajet + questionnaire de traits). La liste complète des failles est dans
l'onglet « Failles » du classeur de suivi.

## Licences

- **Code :** MIT, voir [LICENSE](LICENSE).
- **Données de profils :** Twin-2K-500 (Toubia et coll., 2025), CC BY 4.0, voir [ATTRIBUTION.md](ATTRIBUTION.md).
