# Attribution des données : Twin-2K-500

La page LSM (`app/index.html`) contient des données dérivées du jeu **Twin-2K-500** :
2 058 profils et 7 traits par profil (rangs centiles), ainsi que des variables démographiques regroupées en catégories.

- **Jeu de données :** Twin-2K-500 (dépôt Hugging Face `LLM-Digital-Twin/Twin-2K-500`)
- **Auteurs :** Olivier Toubia et coll. (2025), *Twin-2K-500: A dataset for building digital twins of over 2,000 people based on their answers to over 500 questions*, arXiv:2505.17479 ; publié dans *Marketing Science* (doi:10.1287/mksc.2025.0262)
- **Licence :** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)

## Modifications apportées

Les réponses d'origine ont été réduites à 7 traits convertis en rangs centiles (0 à 100) et à quelques
catégories démographiques. Les valeurs manquantes sont codées `-1` et remplacées par la médiane dans la simulation.
Le comportement simulé en boutique n'est pas issu de Twin-2K-500 : c'est un modèle d'hypothèses propre à LSM.

Les auteurs de Twin-2K-500 n'approuvent ni ne cautionnent ce projet.

Le code de LSM est sous licence MIT (voir `LICENSE`) ; les données dérivées de Twin-2K-500 restent sous CC BY 4.0.
