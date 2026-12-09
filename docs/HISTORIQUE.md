# Historique des versions

La page s'appelait Persona Lab jusqu'à la v4 ; elle est devenue LiveStudyMarket à la v5.
Le détail de chaque décision (propositions, raisons, plan en place) est dans le classeur de suivi, onglet « Journal des décisions ».
Le dépôt commence à la v7 ; les versions suivantes sont dans l'historique Git.

| Version | Date | Ce qui change | Déplacement | Décision |
|---|---|---|---|---|
| v1 | 2026-11-09 | Maquette du cerveau (8 étapes, zones colorées), 5 personas fictifs × 5 produits | — | 2 |
| v2 | 2026-11-09 | 5 profils réels, 40 produits de l'enquête, poids ajustés, comparaison à la réponse réelle de chaque personne | — | 3 |
| v3 | 2026-11-09 | Cerveau 3D en maillage filaire, rotation à la souris | — | 4 |
| v4 | 2026-11-09 | Passage au test de dispositions de boutique : 4 plans, parcours, envie de rester, durée, panel complet | Plus court chemin, un client à la fois | 5 |
| v5 | 2026-11-15 | Design en 3 écrans (accueil, boutique, fiche), import d'une image de plan, 250 personas par lot | Plus court chemin, un client à la fois | 10 |
| v6 | 2026-11-24 | Foule simulée ensemble, une personne par case, blocages et contournements, flux d'arrivées, nouveaux indicateurs | Champ de plancher (automate cellulaire) | 12 |
| v7 | 2026-11-24 | Lecture des plans d'architecte, échelle par largeur réelle, grille de taille variable, poids des espaces, achat et passage en caisse avec file, choix du nombre de personas | Champ de plancher, avec caisse et file d'attente | 13 à 16 |
| v7.1 | 2026-12-02 | Correctifs après le test sur 5 vrais plans : cadrage à l'import et retrait du cadre de feuille, entrée proposée en façade et à confirmer, garde-fous (sol non relié, caisse inaccessible, « Lancer » bloqué sans présentoir accessible, 44 m max), sauvegarde dans le navigateur et en .json | Inchangé | 17 |
| v7.2 | 2026-12-04 | Après le retest de la v7.1 : sauvegarde allégée (calque en JPEG, environ 0,3 Mo par plan réel au lieu de 0,3 à 1,5 Mo, alerte avant la limite du navigateur) ; avertissement sur l'écran de cadrage quand le cadre de la feuille n'a pas pu être retiré | Inchangé | 18 |
| v7.3 | 2026-12-04 | Le cerveau devient un outil de lecture : dans la boutique, carte du plan par zone, carte « Cerveau du panel » (zone qui coûte le plus, cause, endroit, bilan par zone) et points colorés par zone dominante ; sur la fiche, zones cliquables, détail de chaque zone et bande d'activité des zones. Aucun résultat ne change | Inchangé | 19 |
| v7.4 | 2026-12-06 | Prototype exploratoire assumé : README et accueil reformulés, bandeau « zones illustratives », écran « Méthode et limites » ; chaque simulation relancée sur 10 tirages avec fourchette et comparaison des plans ; tests « Sans les traits » et « Effet des poids » ; vérification d'un plan importé avant de lancer, caisse proposée (G) | Plusieurs entrées (E), sortie par la plus proche | 20 |

## Prochaines étapes envisagées

- Caler les durées sur des trajets réels (jeu VRAI, Università Politecnica delle Marche), sur demande.
- Mener une petite étude-pont en boutique virtuelle (trajet + questionnaire de traits) pour mesurer le lien entre traits et comportement.
- Piste 3 des cerveaux, à décider : faire piloter le comportement par les zones (par exemple une amygdale saturée qui pousse vers la sortie).
- Correctifs restants du test sur vrais plans, à décider : filtre des textes et des trames (F), grands magasins au-delà de 44 m (H).
- Revoir le design du site pour qu'il ne soit pas surchargé.
- Lot 3 de l'état des lieux, à décider : polices intégrées au fichier, export d'un rapport reproductible, tests automatiques.
