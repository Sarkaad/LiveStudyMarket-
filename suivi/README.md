# Classeur de suivi du projet

`LSM_suivi_projet_generateur.py` génère `LSM_suivi_projet.xlsx`, le journal de bord du projet. Le script fait foi :
le fichier Excel n'est pas versionné (voir `.gitignore`) et se régénère à tout moment.

## Générer le classeur

```bash
pip install -r requirements.txt   # openpyxl
python LSM_suivi_projet_generateur.py
```

Le fichier est créé dans le dossier courant.

## Les onglets

| Onglet | Contenu |
|---|---|
| Lisez-moi | Date de mise à jour, version actuelle, compteurs calculés (décisions, actions ouvertes, failles ouvertes) |
| Journal des décisions | Chaque décision : question, propositions envisagées, option retenue, raison, plan en place juste après, statut, version, sources |
| Plan d'action | Les actions à mener, leur responsable, leur statut et leurs dépendances |
| Versions | Les versions v1 à v7.2 de la page et la décision liée à chacune |
| Indicateurs | Résultats de simulation des v5, v6 et v7 par disposition et par affluence, sur les 2 058 profils |
| Failles | Les limites connues du modèle et leur état (ouverte, partiellement corrigée, corrigée) |

Les cases sur fond jaune sont à remplir à la main.

## Mettre à jour après une modification du projet

1. Ajouter la décision dans la liste du « Journal des décisions », avec le numéro suivant.
2. Mettre à jour le plan d'action, les failles et, si la page change, la liste des versions.
3. Coller les nouveaux indicateurs dans `M7` (ou un nouveau bloc) si une simulation a été relancée.
4. Changer la « Dernière mise à jour » de l'onglet Lisez-moi.
5. Relancer le script, puis faire un commit qui explique la décision.

Les indicateurs sont collés depuis la simulation de la page : ce sont des sorties du modèle, pas des mesures en magasin.
