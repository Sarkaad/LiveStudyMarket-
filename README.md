# LiveStudyMarket (LSM)

Simulation de clients réels (Twin-2K-500) qui parcourent un plan de boutique pour prédire l'attrait des espaces, les achats et les files d'attente.

On dépose le plan d'une boutique, des personas issus de vrais profils la parcourent, et on voit qui a envie de rester,
qui a envie de partir, et au bout de combien de temps.

## Contenu du dépôt

| Chemin | Rôle | Documentation |
|---|---|---|
| `app/index.html` | La page LSM v7, autonome : HTML, CSS, JavaScript et données dans un seul fichier | [app/README.md](app/README.md) |
| `suivi/` | Script qui génère le classeur de suivi du projet `LSM_suivi_projet.xlsx` | [suivi/README.md](suivi/README.md) |
| `docs/HISTORIQUE.md` | Les versions v1 à v7 et ce que chacune a changé | [docs/HISTORIQUE.md](docs/HISTORIQUE.md) |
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

## Ce que fait la version actuelle (v7)

- **Trois écrans :** accueil avec dépôt du plan, boutique avec Lancer / Vitesse / Arrêter et grille de personas, fiche d'un persona avec cerveau 3D et journal de visite.
- **Lecture des plans d'architecte :** murs épais et fins, extérieur, entrée, meubles dessinés devenant des présentoirs ; la largeur réelle du bâtiment sert d'échelle (cases de 50 cm, jusqu'à 45 m).
- **Déplacement en foule :** champ de plancher (automate cellulaire, Burstedde et coll., 2001), une personne par case, contournement des clients bloqués.
- **Poids des espaces :** attrait et chance d'achat par type d'espace, passage en caisse avec file d'attente.
- **Nombre de personas :** de 10 à 2 058, dans l'ordre du jeu de données ou tirés au hasard (tirage fixe).

## Limites

Les profils et leurs traits sont réels, mais leur réaction à un plan est un modèle d'hypothèses :
aucun poids n'est encore calé sur des visites réelles. Les durées servent à comparer des dispositions,
pas à prédire un chiffre en magasin. La liste complète des failles est dans l'onglet « Failles » du classeur de suivi.

## Licences

- **Code :** MIT, voir [LICENSE](LICENSE).
- **Données de profils :** Twin-2K-500 (Toubia et coll., 2025), CC BY 4.0, voir [ATTRIBUTION.md](ATTRIBUTION.md).
