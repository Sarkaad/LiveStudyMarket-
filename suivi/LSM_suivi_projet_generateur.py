# Générateur du classeur LSM_suivi_projet.xlsx. À mettre à jour à chaque modification du projet, puis relancer.
import json
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
from openpyxl.formatting.rule import CellIsRule, FormulaRule

# Indicateurs du 2026-11-24 (2 058 profils), collés depuis la simulation
M=json.loads('''{"Grille|0": {"v5": {"part": 0.00048590864917395527, "med": 202.5, "stops": 5.237609329446064}, "v6": {"part": 0.011175898931000973, "med": 203.5, "stops": 5.270165208940719, "dev": 1.0933333333333333, "wait": 0, "wait90": 0, "block": 0, "dens": 0, "ms": 204, "unfinished": 0}}, "Grille|0.5": {"v5": {"part": 0.03644314868804665, "med": 200.5, "stops": 5.218172983479106}, "v6": {"part": 0.4076773566569485, "med": 234, "stops": 4.576773566569485, "dev": 2.6578947368421053, "wait": 0.26210754720523255, "wait90": 0.4676308363486896, "block": 1.118804664723032, "dens": 2.303691712960225, "ms": 722, "unfinished": 0}}, "Grille|1": {"v5": {"part": 0.2954324586977648, "med": 194, "stops": 5.115646258503402}, "v6": {"part": 0.826530612244898, "med": 215, "stops": 3.1132167152575314, "dev": 5.434782608695652, "wait": 0.2805099587658333, "wait90": 0.6130313058142747, "block": 8.712342079689018, "dens": 6.277245624632073, "ms": 430, "unfinished": 0}}, "Boucle|0": {"v5": {"part": 0, "med": 210, "stops": 5.355685131195335}, "v6": {"part": 0, "med": 217, "stops": 5.365403304178814, "dev": 1.1134020618556701, "wait": 0, "wait90": 0, "block": 0, "dens": 0, "ms": 193, "unfinished": 0}}, "Boucle|0.5": {"v5": {"part": 0.01020408163265306, "med": 210, "stops": 5.354713313896988}, "v6": {"part": 0.3780369290573372, "med": 287, "stops": 4.762390670553936, "dev": 2.8444444444444446, "wait": 0.2637423105588823, "wait90": 0.4669202378411228, "block": 1.8748785228377065, "dens": 2.376392207071708, "ms": 689, "unfinished": 0}}, "Boucle|1": {"v5": {"part": 0.1345966958211856, "med": 208.5, "stops": 5.328474246841594}, "v6": {"part": 0.7925170068027211, "med": 232, "stops": 2.562196307094266, "dev": 5.625, "wait": 0.29525394037773367, "wait90": 0.7517751395416781, "block": 22.94047619047619, "dens": 8.714220827887976, "ms": 379, "unfinished": 0}}, "Libre|0": {"v5": {"part": 0, "med": 167, "stops": 4.476190476190476}, "v6": {"part": 0.00048590864917395527, "med": 171.5, "stops": 4.51360544217687, "dev": 1.1, "wait": 0, "wait90": 0, "block": 0, "dens": 0, "ms": 134, "unfinished": 0}}, "Libre|0.5": {"v5": {"part": 0, "med": 167, "stops": 4.476190476190476}, "v6": {"part": 0.08309037900874636, "med": 204, "stops": 4.197764820213799, "dev": 2.2580645161290325, "wait": 0.2652782340810518, "wait90": 0.47196277592433944, "block": 0.7310495626822158, "dens": 2.1715950568479596, "ms": 745, "unfinished": 0}}, "Libre|1": {"v5": {"part": 0, "med": 167, "stops": 4.476190476190476}, "v6": {"part": 0.6399416909620991, "med": 234.5, "stops": 3.2094266277939747, "dev": 5.857142857142857, "wait": 0.32076250989484834, "wait90": 0.9645638736801629, "block": 12.538872691933916, "dens": 7.366456417971367, "ms": 446, "unfinished": 0}}, "Encombr\u00e9e|0": {"v5": {"part": 0.7094266277939747, "med": 156.5, "stops": 4.818756073858115}, "v6": {"part": 0.6841593780369291, "med": 162.5, "stops": 4.928571428571429, "dev": 1.0714285714285714, "wait": 0, "wait90": 0, "block": 0, "dens": 0, "ms": 131, "unfinished": 0}}, "Encombr\u00e9e|0.5": {"v5": {"part": 0.8814382896015549, "med": 131.5, "stops": 4.210398445092323}, "v6": {"part": 0.9810495626822158, "med": 137.5, "stops": 1.7915451895043732, "dev": 12.117647058823529, "wait": 0.26645884707249934, "wait90": 0.47581907047606364, "block": 20.003401360544217, "dens": 5.544445499998749, "ms": 504, "unfinished": 0}}, "Encombr\u00e9e|1": {"v5": {"part": 0.9460641399416909, "med": 111, "stops": 3.61175898931001}, "v6": {"part": 0.9990281827016521, "med": 75, "stops": 0.8940719144800777, "dev": 8.666666666666666, "wait": 0.5016078998437479, "wait90": 5.246285905241848, "block": 133.0524781341108, "dens": 12.191708012541788, "ms": 419, "unfinished": 0}}}''')
M7=json.loads('''{"Grille|0": {"part": 0.02478134110787172, "med": 240.5, "stops": 5.272594752186589, "dev": 1.1025641025641026, "block": 0, "wait90": 0, "intent": 0.760932944606414, "paid": 0.7604470359572401, "aband": 0.00048590864917395527, "queue": 0, "ms": 378, "unf": 0}, "Grille|0.5": {"part": 0.7419825072886297, "med": 275, "stops": 4.573858114674441, "dev": 2.816901408450704, "block": 1.1362973760932944, "wait90": 0.4724881908523457, "intent": 0.7337220602526725, "paid": 0.3469387755102041, "aband": 0.2793974732750243, "queue": 27.476190476190474, "ms": 989, "unf": 0}, "Grille|1": {"part": 0.9261418853255587, "med": 224.5, "stops": 3.139455782312925, "dev": 5.348837209302325, "block": 8.439261418853256, "wait90": 0.6462054633639127, "intent": 0.5879494655004859, "paid": 0.10835762876579202, "aband": 0.1618075801749271, "queue": 17.791479820627803, "ms": 552, "unf": 0}, "Boucle|0": {"part": 0.0009718172983479105, "med": 249.5, "stops": 5.358114674441205, "dev": 1.1272727272727272, "block": 0, "wait90": 0, "intent": 0.7623906705539358, "paid": 0.7623906705539358, "aband": 0, "queue": 0, "ms": 230, "unf": 0}, "Boucle|0.5": {"part": 0.7303206997084548, "med": 331.5, "stops": 4.760932944606414, "dev": 3.027027027027027, "block": 1.8892128279883382, "wait90": 0.46844961297847476, "intent": 0.7512147716229349, "paid": 0.36054421768707484, "aband": 0.27988338192419826, "queue": 36.007412398921836, "ms": 793, "unf": 0}, "Boucle|1": {"part": 0.9071914480077745, "med": 242.5, "stops": 2.5242954324586977, "dev": 6, "block": 23.908649173955297, "wait90": 0.8328763166409772, "intent": 0.4956268221574344, "paid": 0.12147716229348883, "aband": 0.17249757045675412, "queue": 26.746, "ms": 507, "unf": 0}, "Libre|0": {"part": 0.00048590864917395527, "med": 206.5, "stops": 4.4907677356656945, "dev": 1.105263157894737, "block": 0, "wait90": 0, "intent": 0.7137998056365403, "paid": 0.7137998056365403, "aband": 0, "queue": 0, "ms": 241, "unf": 0}, "Libre|0.5": {"part": 0.5053449951409135, "med": 288.5, "stops": 4.195821185617104, "dev": 2.711864406779661, "block": 0.7541302235179786, "wait90": 0.4724881908523457, "intent": 0.6836734693877551, "paid": 0.3722060252672498, "aband": 0.29931972789115646, "queue": 53.532637075718014, "ms": 929, "unf": 0}, "Libre|1": {"part": 0.8391642371234208, "med": 263.5, "stops": 3.193877551020408, "dev": 6.166666666666667, "block": 14.412779397473274, "wait90": 0.9456864775361282, "intent": 0.5728862973760933, "paid": 0.12730806608357628, "aband": 0.23809523809523808, "queue": 48.93893129770992, "ms": 616, "unf": 0}, "Encombr\u00e9e|0": {"part": 0.892128279883382, "med": 189.5, "stops": 4.9538386783284745, "dev": 1.0714285714285714, "block": 0, "wait90": 0, "intent": 0.7964042759961127, "paid": 0.5102040816326531, "aband": 0.03741496598639456, "queue": 0, "ms": 225, "unf": 0}, "Encombr\u00e9e|0.5": {"part": 0.9941690962099126, "med": 140.5, "stops": 1.8216715257531584, "dev": 12.25, "block": 19.28206997084548, "wait90": 0.47581907047606364, "intent": 0.4402332361516035, "paid": 0.03547133138969873, "aband": 0.038872691933916424, "queue": 0.9726027397260274, "ms": 644, "unf": 0}, "Encombr\u00e9e|1": {"part": 0.999514091350826, "med": 75.5, "stops": 0.8926141885325559, "dev": 7, "block": 139.27113702623907, "wait90": 5.433307879586323, "intent": 0.2599611273080661, "paid": 0.0014577259475218659, "aband": 0.008746355685131196, "queue": 3.3333333333333335, "ms": 573, "unf": 0}}''')
F="Arial"
H=Font(name=F,bold=True,color="FFFFFF",size=10); B=Font(name=F,size=10); BB=Font(name=F,size=10,bold=True)
TITLE=Font(name=F,size=16,bold=True); SUB=Font(name=F,size=10,italic=True,color="555555")
HF=PatternFill("solid",fgColor="1D1E21"); IN=PatternFill("solid",fgColor="FFF4C2"); ZEB=PatternFill("solid",fgColor="F3F4F6")
thin=Side(style="thin",color="C9CCD1"); BOR=Border(bottom=thin)
WR=Alignment(wrap_text=True,vertical="top"); CEN=Alignment(horizontal="center",vertical="top",wrap_text=True)
wb=Workbook()

def table(ws,r0,headers,widths,rows,input_cols=()):
    for j,(h,w) in enumerate(zip(headers,widths),1):
        c=ws.cell(r0,j,h);c.font=H;c.fill=HF;c.alignment=Alignment(wrap_text=True,vertical="center")
        ws.column_dimensions[c.column_letter].width=w
    ws.row_dimensions[r0].height=30
    for i,row in enumerate(rows,1):
        for j,v in enumerate(row,1):
            c=ws.cell(r0+i,j,v);c.font=B;c.alignment=WR;c.border=BOR
    ws.freeze_panes=ws.cell(r0+1,1)
    ws.auto_filter.ref=f"A{r0}:{ws.cell(r0+len(rows),len(headers)).coordinate}"
    return r0+len(rows)

# ---------------- Lisez-moi ----------------
ws=wb.active;ws.title="Lisez-moi"
ws["A1"]="LiveStudyMarket (LSM) : suivi du projet";ws["A1"].font=TITLE
ws["A2"]="Journal des décisions, plan d'action, versions de la page, indicateurs et failles. Mis à jour à chaque modification du projet.";ws["A2"].font=SUB
rows=[("Dernière mise à jour","2026-12-04"),("Version actuelle de la page","v7.3 : cerveau du panel dans la boutique, zones expliquées sur la fiche d'un persona"),
 ("Décisions enregistrées","=COUNTA('Journal des décisions'!A6:A200)"),
 ("Actions en cours ou à faire",'=COUNTIF(\'Plan d\'\'action\'!D6:D200,"En cours")+COUNTIF(\'Plan d\'\'action\'!D6:D200,"À faire")'),
 ("Failles ouvertes",'=COUNTIF(Failles!D6:D200,"Ouverte")+COUNTIF(Failles!D6:D200,"Partiellement corrigée")')]
for i,(k,v) in enumerate(rows,4):
    ws.cell(i,1,k).font=BB;c=ws.cell(i,2,v);c.font=B;c.alignment=Alignment(horizontal="left")
ws["A10"]="Onglets";ws["A10"].font=BB
tabs=[("Journal des décisions","Une ligne par décision : la question posée, les propositions envisagées, l'option retenue, pourquoi, et l'état du système juste après."),
 ("Plan d'action","Les étapes à venir, qui s'en charge et leur statut."),
 ("Versions","Ce qui change à chaque publication de la page Persona Lab / LSM."),
 ("Indicateurs","Résultats du panel de 2 058 profils par disposition et par affluence, pour comparer les versions du moteur."),
 ("Failles","Les limites connues du système et leur état.")]
for i,(k,v) in enumerate(tabs,11):
    ws.cell(i,1,k).font=B;c=ws.cell(i,2,v);c.font=B;c.alignment=WR
ws["A17"]="Comment ajouter une ligne";ws["A17"].font=BB
ws["A18"]="Les cellules sur fond jaune pâle sont à remplir à la main (dates prévues, notes). Les autres colonnes suivent le modèle des lignes existantes ; les statuts se choisissent dans une liste.";ws["A18"].font=B;ws["A18"].alignment=WR;ws.merge_cells("A18:B18");ws.row_dimensions[18].height=32
ws["A19"]="Statuts possibles : Décidé · En place · Remplacé · Abandonné (journal) ; À faire · En cours · Fait · En attente (plan) ; Ouverte · Partiellement corrigée · Corrigée (failles).";ws["A19"].font=B;ws["A19"].alignment=WR;ws.merge_cells("A19:B19");ws.row_dimensions[19].height=32
ws.column_dimensions["A"].width=30;ws.column_dimensions["B"].width=95
for r in range(11,16):ws.row_dimensions[r].height=30

# ---------------- Journal ----------------
ws=wb.create_sheet("Journal des décisions")
ws["A1"]="Journal des décisions";ws["A1"].font=TITLE
ws["A2"]="Chaque ligne garde la trace d'un choix : ce qui était sur la table, ce qui a été retenu et l'état du système juste après.";ws["A2"].font=SUB
ws["A3"]="Les chiffres de précision viennent du modèle ajusté sur les réponses d'achat de Twin-2K-500 ; les durées et pourcentages de la boutique sont des sorties de simulation non calées.";ws["A3"].font=SUB
hd=["N°","Date","Domaine","Question ou problème","Propositions envisagées","Décision retenue","Pourquoi","Plan en place après la décision","Statut","Version de la page","Sources","Prochaine action"]
wd=[5,11,14,36,44,38,44,48,13,11,36,36]
J=[
(1,"2026-11-07","Données","Comment obtenir des avis sur un produit sans clients réels ?","Clé API d'un LLM (OpenAI, Claude, Gemini) ; modèle local (Ollama) ; analyser les profils sans modèle.","Utiliser le panel de 2 058 profils Twin-2K-500 et le dépôt Digital-Twin-Simulation pour un pré-test exploratoire.","Profils réels issus d'enquêtes, licence CC BY 4.0 ; pré-test, pas de faux avis publiés.","Données téléchargées dans C:\\Users\\Norris\\Digital-Twin-Simulation\\data ; script pretest_personas.py prêt, testé avec un faux modèle.","En attente","—","Twin-2K-500 (Hugging Face) ; dépôt tianyipeng-lab/Digital-Twin-Simulation","Choisir un fournisseur de LLM si le pré-test produit reprend."),
(2,"2026-11-09","Modèle","Comment représenter la façon dont un persona forme un avis ?","Schéma de cerveau en 8 étapes, chacune liée à une zone ; valeurs choisies à la main.","Maquette « Persona Lab » : 8 étapes, 5 personas fictifs × 5 produits.","Rendre le raisonnement visible avant d'avoir des données.","Traits, attributs et poids inventés ; scores sans calage.","Remplacé","v1","—","Remplacer les valeurs inventées par des données."),
(3,"2026-11-09","Données","Les valeurs du simulateur venaient-elles des données téléchargées ?","Garder les valeurs inventées ; brancher Twin-2K-500.","Brancher Twin-2K-500 : 5 profils réels, 40 produits de l'enquête, poids ajustés par régression logistique sur 82 320 réponses d'achat.","Toutes les valeurs étaient inventées.","Modèle à 74,1 % de réponses bien classées (73,1 % sans les traits, 56,3 % en répondant toujours non, 83,9 % pour la même personne réinterrogée).","Remplacé","v2","Bloc « Product Preferences - Pricing », vague 4","—"),
(4,"2026-11-09","Interface","Quel rendu pour le cerveau ?","Schéma plat ; cerveau 3D en maillage filaire.","Cerveau 3D filaire qui tourne, zones allumées sur le maillage.","Demande explicite, sur image d'exemple.","Forme générée par calcul : approximation, pas un scan anatomique.","En place","v3","—","—"),
(5,"2026-11-09","Objectif","Que tester : des produits ou des boutiques ?","Continuer sur les produits ; tester des dispositions de boutique.","Tester des dispositions de boutique : rester ou partir, et combien de temps.","Nouvel objectif du projet.","Plan quadrillé de 12 m × 8 m (cases de 50 cm), 4 dispositions, envie de rester de 0 à 100, sortie sous 25, « envie de partir » sous 40. Poids choisis à la main.","En place","v4","Mehrabian et Russell (1974) ; Donovan et Rossiter (1982) ; Underhill (1999)","—"),
(6,"2026-11-15","Validation","Quelles failles présente le système ?","—","Faille principale retenue : aucun poids n'est calé sur des visites réelles.","Le système montre des hypothèses, il ne les teste pas.","Voir l'onglet Failles.","Décidé","v4","—","Trouver des données de visites réelles."),
(7,"2026-11-15","Données","Existe-t-il des jeux publics de trajets en magasin ?","Jeu VRAI (UWB, 3 supermarchés, sur demande) ; droguerie japonaise (non public) ; Standard AI (non public) ; hypermarché virtuel et Big Five (60 personnes).","Demander le jeu VRAI ; aucun jeu public ne réunit trajets, plan, plusieurs dispositions et traits.","Le jeu VRAI est le seul gros jeu réel accessible.","Aucune donnée de trajet en main.","Décidé","v4","vrai.dii.univpm.it ; Scientific Reports 2025 ; arXiv 2601.00928 ; Zenodo 6346097","Envoyer le formulaire VRAI depuis l'adresse UQAC."),
(8,"2026-11-15","Données","Peut-on relier au hasard des jeux séparés (trajets, visages, profils) ?","Appariement aléatoire ; appariement par variables communes ; effets publiés ; étude-pont.","Pas d'appariement aléatoire. Caler chaque morceau sur son propre jeu et mesurer le lien dans une étude-pont.","Un appariement aléatoire fabrique le lien qu'on cherche à mesurer.","Trajets réels pour les durées, Twin-2K-500 pour les traits, étude-pont pour le lien.","Décidé","v4","—","Plan d'action étapes 1 à 6."),
(9,"2026-11-15","Méthode","Comment atteindre un modèle calé ?","—","Plan en 6 étapes : VRAI, calage des durées, boutique virtuelle, éthique, recrutement de 60 à 100 personnes, ajustement et validation.","Seule voie qui fournit plan, trajet, durée et traits ensemble.","Points à trancher : support (web ou Unreal), type de boutique, statut du projet.","Décidé","v4","—","Trancher les trois points ouverts."),
(10,"2026-11-15","Interface","Quel design pour LSM ?","Croquis en 3 écrans (PDF L5M_design) ; références visuelles Next.js, Reventon, satellites.","Trois écrans : accueil avec dépôt du plan, boutique avec personas 1 à 250, fiche d'un persona avec cerveau 3D.","Demande explicite.","Import d'image avec détection grossière des murs ; entrée et présentoirs placés à la main.","En place","v5","Croquis L5M_design.pdf","—"),
(11,"2026-11-24","Déplacement","Comment les personas doivent-ils se déplacer ?","1. Champ de plancher (automate cellulaire) ; 2. Forces sociales et évitement ORCA ; 3. Choix de trajet appris sur des trajets réels.","Proposition 1 maintenant ; 3 quand les données VRAI arrivent ; 2 si l'étude-pont se fait dans Unreal.","Les vrais clients ne prennent pas le plus court chemin (trajets environ 4 fois plus longs, Hui et coll. 2009). La 1 s'intègre à la grille existante.","Voir ligne 12.","Décidé","v5","Hui, Fader et Bradlow (2009) ; Burstedde et coll. (2001) ; RVO2 ; Ziebart et coll. (2009)","—"),
(12,"2026-11-24","Déplacement","Mise en œuvre du champ de plancher.","Garder un client à la fois ; simuler toute la foule ensemble.","Tous les clients simulés ensemble, une personne par case de 50 cm, choix de case aléatoire pondéré par le but (kS) et les traces des autres (kD) ; un client bloqué depuis 2 s peut se faufiler.","Sans contournement, la forte affluence créait des bouchons de 10 à 20 minutes dans les allées de 50 cm.","Affluence = flux d'arrivées : un client à la fois, 1 arrivée / 15 s, 1 arrivée / 5 s. kS = 1,8 et kD = 0,8, modulés par les traits : hypothèses. Seul, un client marche presque au plus court (× 1,1).","En place","v6","Burstedde et coll. (2001) ; Kirchner et Schadschneider (2002)","Caler kS, kD et le seuil de contournement sur les trajets VRAI."),
(13,"2026-11-24","Plan","Faut-il réduire la taille des cases pour mieux lire les plans d'architecte ?","Cases de 25 cm ; cases de 50 cm avec lecture de l'image à haute résolution.","Garder des cases de 50 cm pour le déplacement, lire l'image à haute résolution (jusqu'à 1 400 px) et adapter la taille de la grille au bâtiment (jusqu'à 45 m, 90 × 90 cases).","Une case de 50 cm est la place d'une personne : c'est l'unité du champ de plancher (40 cm chez Burstedde et coll.). Des cases plus petites demanderaient qu'un client occupe plusieurs cases.","L'utilisateur saisit la largeur réelle du bâtiment, qui sert d'échelle. Avant, tout plan était comprimé dans 12 m × 8 m.","En place","v7","Burstedde et coll. (2001)","Tester sur de vrais plans de boutique."),
(14,"2026-11-24","Plan","Comment reconnaître un plan d'architecte ?","Détection par seuil sombre seul (v5) ; détection des murs épais, des traits fins longs et de l'extérieur.","Murs = traits épais (transformée de distance) et traits fins droits de plus de 1 m rattachés aux murs ; ombres en dégradé écartées ; poteaux gardés près du bâtiment ; intérieur = case entourée de murs dans au moins 3 directions, baies de 3 m au plus refermées pour ce test ; entrée = plus grande ouverture vers l'extérieur ; meubles en traits fins → présentoirs courants.","Le seuil sombre seul prenait cotes, ombres et textes pour des murs et ratait l'extérieur.","Plan de boutique d'essai lu correctement (salle, réserve, porte, rayonnages). Plan de maison de référence lu en partie : entrée mal placée, quelques murs manquants. Caisse jamais reconnue : à placer à la main.","En place","v7","Plan d'essai généré ; plan d'architecte fourni le 2026-11-09","Ajouter des plans réels de boutique aux tests."),
(15,"2026-11-24","Espaces","Comment pondérer les espaces de la boutique (caisse, nouveautés, etc.) vis-à-vis des clients ?","Un seul poids d'attrait par type ; attrait + chance d'achat + caisse comme lieu de passage.","Pour chaque type : attrait (s'arrêter) et chance d'achat à l'arrêt, réglables. Un client qui a choisi un article passe en caisse ; une caisse sert un client à la fois (temps de service réglable) ; l'attente gêne (névrosisme) et peut faire abandonner. Un client qui part par lassitude ne paie pas.","Relier l'état émotionnel au passage en caisse ; rendre visible le poids de la caisse sur le départ des clients.","Valeurs de départ (hypothèses) : attrait 6 / 12 / 10 / 8, achat 25 % / 15 % / 40 %, service 40 s, gêne 6. Avec 1 arrivée / 15 s et une seule caisse, la file fait abandonner 28 à 30 % des clients.","En place","v7","—","Caler chances d'achat et temps de service sur des données de caisse."),
(16,"2026-11-24","Interface","Comment réduire le nombre de personas testés ?","Bouton « charger plus » seulement ; choix du nombre et du mode de tirage.","Choix du nombre (10 à 2 058) et du tirage : dans l'ordre du jeu de données ou au hasard (tirage fixe, reproductible).","Tests plus rapides et échantillons comparables.","Le bouton « Ajouter 250 personas » reste disponible.","En place","v7","—","—"),
(17,"2026-12-02","Plan","Quels correctifs appliquer après le test sur 5 vrais plans de boutique ?","A recadrage à l'import ; B entrée à confirmer ; C garde-fous ; D sauvegarde ; E plusieurs entrées ; F filtre des textes et trames ; G caisse suggérée ; H grands magasins.","Appliquer A, B, C et D (v7.1) ; garder E à H pour plus tard. Accord de Sarkaad le 2026-12-02.","Ce sont les quatre points qui rendent la page utilisable sur un vrai plan aujourd'hui, pour un effort faible à moyen ; F et G améliorent la lecture mais demandent plus de travail.","Écran de cadrage avant la lecture et retrait automatique du cadre de feuille ; entrée proposée en façade, toujours à confirmer, « Lancer » bloqué d'ici là ; sol non relié hachuré, caisse inaccessible signalée, « Lancer » bloqué sans présentoir accessible, largeur max 44 m ; plans enregistrés dans le navigateur, export et import .json. Seuil d'Otsu corrigé pour les images en noir et blanc pur.","En place","v7.1","docs/TESTS_PLANS_REELS_v7.md","Retester la v7.1 sur les 5 vrais plans (plan d'action 14)."),
(18,"2026-12-04","Plan","Que corriger après le retest de la v7.1 ?","Sauvegarde trop lourde : calque en JPEG, ou recalculé depuis l'image. Cadre non retiré : assouplir la règle de retrait, ou inviter à tracer la zone.","Calque en JPEG et invitation à tracer la zone (v7.2). Accord de Sarkaad le 2026-12-04, après la fusion de la PR 2.","Effort faible et sans risque pour ce qui marche. Une règle de retrait plus large a été essayée : elle retirait le cadre de 2 feuilles de plus, mais l'échelle restait fausse (cartouche et notes gardés).","Calque enregistré en JPEG (64 à 77 Ko par plan au lieu de 156 Ko à 1 Mo), anciennes sauvegardes converties au chargement, alerte au-delà de 3,5 Mo. Sur une feuille entière dont le cadre reste, l'écran de cadrage avertit ; un second clic lit quand même toute l'image.","En place","v7.2","docs/TESTS_PLANS_REELS_v7_1.md","—"),
(19,"2026-12-04","Cerveau","Comment rendre la présence des cerveaux plus pertinente ?","1 : cerveau du panel dans la boutique (carte du plan par zone, bilan par zone, couleur des points). 2 : zones expliquées sur la fiche (zone cliquable, détail, bande d'activité). 3 : zones qui pilotent le comportement (nouvelles hypothèses).","Pistes 1 et 2 (v7.3). Choix de Sarkaad le 2026-12-04.","Rend le cerveau utile pour juger un plan en réutilisant ce que le moteur calcule déjà, sans changer aucun résultat. La piste 3 attend de voir quelles zones parlent vraiment.","Le moteur enregistre les zones allumées à chaque pas ; carte du plan par zone, carte « Cerveau du panel », points colorés par zone dominante ; sur la fiche, zones cliquables, détail d'une zone et bande d'activité. Résultats identiques à la v7.2 sur les 4 plans d'exemple.","En place","v7.3","app/README.md","Piste 3 à décider."),
]
end=table(ws,5,hd,wd,J)
dv=DataValidation(type="list",formula1='"Décidé,En place,Remplacé,Abandonné,En attente"',allow_blank=True);ws.add_data_validation(dv);dv.add(f"I6:I200")
for r in range(6,end+1):ws.cell(r,2).alignment=CEN;ws.cell(r,1).alignment=CEN;ws.cell(r,10).alignment=CEN

# ---------------- Plan d'action ----------------
ws=wb.create_sheet("Plan d'action")
ws["A1"]="Plan d'action";ws["A1"].font=TITLE
ws["A2"]="Fond jaune pâle : à remplir à la main.";ws["A2"].font=SUB
hd=["N°","Action","Responsable","Statut","Dépend de","Date prévue","Résultat attendu","Notes","Décision liée (N°)"]
wd=[5,46,13,12,11,13,44,40,12]
P=[
(1,"Demander le jeu VRAI (formulaire signé, envoyé depuis l'adresse UQAC)","Sarkaad","À faire","—",None,"Accès aux trajets UWB de 3 supermarchés",None,7),
(2,"Caler vitesse de marche, durée des visites et durée des arrêts sur VRAI","Claude","En attente","1",None,"Remplacer les durées choisies à la main",None,9),
(3,"Caler kS, kD et le seuil de contournement du champ de plancher sur VRAI","Claude","En attente","1",None,"Déviation de trajet comparable aux observations",None,12),
(4,"Trancher le support de l'étude-pont (web ou Unreal), le type de boutique et le statut du projet","Sarkaad","À faire","—",None,"Cadre de l'étude-pont fixé",None,9),
(5,"Construire la boutique virtuelle avec questionnaire (échelles Twin-2K-500)","Claude / Sarkaad","En attente","4",None,"Plan, trajet, durée et traits enregistrés pour chaque visite",None,9),
(6,"Vérifier l'exigence d'un comité d'éthique, préparer le consentement","Sarkaad","En attente","4",None,"Collecte conforme (Loi 25)",None,9),
(7,"Recruter 60 à 100 participants","Sarkaad","En attente","5, 6",None,"Données de l'étude-pont",None,9),
(8,"Ajuster et valider le modèle, comparer à un repère sans traits","Claude","En attente","2, 3, 7",None,"Poids calés et précision mesurée sur des visites mises de côté",None,9),
(9,"Proposition 3 : apprendre le choix de trajet sur les trajets réels","Claude","En attente","1",None,"Choix des présentoirs appris plutôt que fixé",None,11),
(10,"Proposition 2 : évitement continu (RVO / Detour Crowd) si l'étude-pont se fait dans Unreal","Claude / Sarkaad","En attente","4",None,"Déplacement fluide dans la boutique virtuelle",None,11),
(11,"Tester la lecture automatique sur 5 vrais plans de boutique (Wikimedia Commons, domaine public)","Claude","Fait","—",None,"Mesurer ce que la lecture rate sur de vrais plans","2026-12-02 : aucun plan utilisable sans correction ; entrée fausse 5/5, caisse jamais reconnue. Voir docs/TESTS_PLANS_REELS_v7.md.",14),
(12,"Améliorer la lecture : caisse, entrée réelle, textes pris pour des meubles","Claude","En cours","11",None,"Moins de corrections à la main après import","2026-12-02 : correctifs A, B, C et D appliqués (v7.1). Restent E (plusieurs entrées), F (textes et trames), G (caisse suggérée) et H (grands magasins), à décider.",17),
(14,"Retester la v7.1 sur les 5 vrais plans du 2026-12-02","Claude","Fait","12",None,"Mesurer le gain des correctifs A à D sur les mêmes plans","2026-12-02 : entrée juste 2/5 (0/5 en v7), « Lancer » bloqué avec la raison sur les 5 plans, sauvegarde et .json vérifiés. Retrait auto du cadre 1/4 ; stockage plein après quelques plans. Voir docs/TESTS_PLANS_REELS_v7_1.md.",17),
(15,"Alléger la sauvegarde et avertir quand le cadre de la feuille reste (v7.2)","Claude","Fait","14",None,"Plus de plans gardés dans le navigateur ; échelle juste sur une feuille entière","2026-12-04 : plan réel de 0,28 à 0,35 Mo au lieu de 0,3 à 1,5 Mo ; avertissement sur 3 feuilles sur 3 dont le cadre reste, aucun sur le Holly Store ni sur une zone tracée.",18),
(16,"Cerveau du panel et zones expliquées (v7.3, pistes 1 et 2)","Claude","Fait","—",None,"Le cerveau sert à juger un plan et chaque zone s'explique","2026-12-04 : résultats de simulation identiques à la v7.2 (4 plans × 3 affluences) ; zones allumées identiques à l'ancien calcul de la fiche sur 8 001 pas.",19),
(13,"Trouver des données de caisse (taux d'achat, temps de service) pour caler les poids des espaces","Sarkaad / Claude","À faire","—",None,"Chances d'achat et temps de service calés",None,15),
]
end=table(ws,5,hd,wd,P)
for r in range(6,201):
    for col in (6,8):ws.cell(r,col).fill=IN
    ws.cell(r,6).number_format="yyyy-mm-dd"
dv=DataValidation(type="list",formula1='"À faire,En cours,Fait,En attente"',allow_blank=True);ws.add_data_validation(dv);dv.add("D6:D200")
for r in range(6,end+1):
    for col in (1,4,5,9):ws.cell(r,col).alignment=CEN

# ---------------- Versions ----------------
ws=wb.create_sheet("Versions")
ws["A1"]="Versions de la page";ws["A1"].font=TITLE
ws["A2"]="Page publiée : Persona Lab, devenue LiveStudyMarket à la v5.";ws["A2"].font=SUB
hd=["Version","Date","Ce qui change","Moteur de déplacement","Données utilisées","Décision liée (N°)"]
wd=[9,11,62,38,40,12]
V=[("v1","2026-11-09","Maquette cerveau (8 étapes, zones colorées), 5 personas fictifs × 5 produits, options de contexte.","—","Aucune : valeurs inventées",2),
("v2","2026-11-09","5 profils réels, 40 produits de l'enquête, poids ajustés, comparaison à la réponse réelle de chaque personne.","—","Twin-2K-500 : 2 058 profils, 82 320 réponses d'achat",3),
("v3","2026-11-09","Cerveau 3D en maillage filaire, rotation à la souris.","—","Idem v2",4),
("v4","2026-11-09","Dispositions de boutique : 4 plans, parcours, envie de rester, durée, tableau profils × dispositions, panel complet.","Plus court chemin, un client à la fois","Traits Twin-2K-500 ; règles de boutique supposées",5),
("v5","2026-11-15","Design en 3 écrans (accueil, boutique, fiche), import d'une image de plan, 250 personas par lot.","Plus court chemin, un client à la fois","Idem v4",10),
("v6","2026-11-24","Foule simulée ensemble, une personne par case, blocages et contournements, flux d'arrivées, nouveaux indicateurs (déviation de trajet, temps bloqué, attente à l'entrée).","Champ de plancher (automate cellulaire)","Idem v4",12),
("v7","2026-11-24","Lecture des plans d'architecte (murs épais et fins, extérieur, entrée, meubles), échelle par largeur réelle, grille de taille variable ; poids des espaces réglables ; achat aux arrêts et passage en caisse avec file ; choix du nombre de personas et du tirage.","Champ de plancher, avec caisse et file d'attente","Idem v4","13 à 16"),
("v7.1","2026-12-02","Correctifs après le test sur vrais plans : cadrage à l'import et retrait du cadre de feuille, entrée proposée en façade et à confirmer, garde-fous (sol non relié, caisse inaccessible, « Lancer » bloqué sans présentoir accessible, 44 m max), sauvegarde des plans dans le navigateur et en .json.","Champ de plancher, avec caisse et file d'attente (inchangé)","Idem v4",17),
("v7.2","2026-12-04","Sauvegarde allégée (calque en JPEG, anciennes sauvegardes converties, alerte avant la limite du navigateur) ; avertissement sur l'écran de cadrage quand le cadre de la feuille n'a pas pu être retiré.","Inchangé","Idem v4",18),
("v7.3","2026-12-04","Cerveau du panel dans la boutique (carte du plan par zone, bilan par zone, points colorés par zone dominante) ; sur la fiche d'un persona, zones cliquables, détail de chaque zone et bande d'activité des zones. Aucun résultat ne change.","Inchangé","Idem v4",19)]
end=table(ws,5,hd,wd,V)
for r in range(6,end+1):
    for col in (1,2,6):ws.cell(r,col).alignment=CEN

# ---------------- Indicateurs ----------------
ws=wb.create_sheet("Indicateurs")
ws["A1"]="Indicateurs du panel";ws["A1"].font=TITLE
ws["A2"]="2 058 profils par version, disposition et affluence. Sorties de simulation non calées : elles servent à comparer les versions et les dispositions entre elles.";ws["A2"].font=SUB
ws["A3"]="Attention : en v5, l'affluence était un réglage de gêne sans autres clients simulés ; à partir de v6, c'est un flux d'arrivées. En v7, la caisse ajoute une file d'attente. Une même ligne ne mesure donc pas exactement la même chose d'une version à l'autre.";ws["A3"].font=Font(name=F,size=10,italic=True,color="B42318");ws.merge_cells("A3:L3");ws["A3"].alignment=WR;ws.row_dimensions[3].height=30
hd=["Version","Disposition","Affluence","Envie de partir","Durée médiane","Arrêts par visite","Trajet / plus court chemin","Temps bloqué moyen (s)","Attente à l'entrée, 9e décile (s)","Achètent (passent en caisse)","Abandonnent en caisse","Date du calcul"]
wd=[9,13,20,12,12,12,14,14,15,14,14,12]
lab={"0":"un client à la fois","0.5":"moyenne","1":"forte"}
R=[]
for k,v in M.items():
    d,cr=k.split("|");a=v["v5"];R.append(["v5",d,lab[cr],a["part"],a["med"]/86400,a["stops"],None,None,None,None,None,"2026-11-24"])
for k,v in M.items():
    d,cr=k.split("|");b=v["v6"];R.append(["v6",d,lab[cr],b["part"],b["med"]/86400,b["stops"],b["dev"],b["block"],b["wait90"],None,None,"2026-11-24"])
for k,c in M7.items():
    d,cr=k.split("|");R.append(["v7",d,lab[cr],c["part"],c["med"]/86400,c["stops"],c["dev"],c["block"],c["wait90"],c["paid"],c["aband"],"2026-11-24"])
end=table(ws,5,hd,wd,R)
for r in range(6,end+1):
    for col,fmt in [(4,"0%"),(5,"[m]:ss"),(6,"0.0"),(7,'0.00"×"'),(8,"0.0"),(9,"0"),(10,"0%"),(11,"0%")]:
        ws.cell(r,col).number_format=fmt;ws.cell(r,col).alignment=Alignment(horizontal="right",vertical="top")
    ws.cell(r,1).alignment=CEN;ws.cell(r,12).alignment=CEN
    if ws.cell(r,1).value=="v6":
        for col in range(1,13):ws.cell(r,col).fill=ZEB
ws.cell(5,7).comment=Comment("Distance parcourue divisée par le plus court chemin entre les mêmes arrêts (médiane). Repère réel : environ × 4 en supermarché, Hui, Fader et Bradlow (2009), Marketing Science 28(3).","Claude")
ws.cell(5,10).comment=Comment("v7 : un client qui a choisi un article (chance d'achat à chaque arrêt) passe en caisse s'il ne part pas par lassitude. Valeurs de départ des poids : voir le journal, décision 15.","Claude")
# résumé par version (formules)
n=end+2
ws.cell(n,1,"Moyenne par version").font=BB
for k,vv in enumerate(["v5","v6","v7"]):
    r=n+1+k;ws.cell(r,1,vv).font=BB;ws.cell(r,1).alignment=CEN
    for col in (4,6,7,8,10,11):
        L_=ws.cell(5,col).column_letter;c=ws.cell(r,col,f'=IFERROR(AVERAGEIFS({L_}$6:{L_}${end},$A$6:$A${end},$A{r}),"—")');c.font=B;c.number_format=ws.cell(6,col).number_format
ws.cell(n+5,1,"Source des valeurs : simulations du 2026-11-24 (Persona Lab / LSM v5, v6 et v7), 2 058 profils Twin-2K-500, poids de départ. Valeurs collées depuis la simulation, pas des mesures en magasin.").font=SUB
ws.cell(5,4).comment=Comment("Part des clients qui sortent avec une envie de rester inférieure à 40 sur 100.","Claude")

# ---------------- Failles ----------------
ws=wb.create_sheet("Failles")
ws["A1"]="Failles connues";ws["A1"].font=TITLE
ws["A2"]="Relevées le 2026-11-15, mises à jour à chaque version.";ws["A2"].font=SUB
hd=["N°","Faille","Catégorie","Statut","Corrigée en","Ce qui la corrigerait","Relevée le"]
wd=[5,60,16,20,11,50,11]
Fl=[(1,"Aucun poids n'est calé sur des visites réelles : le système montre des hypothèses.","Calage","Ouverte","—","Données VRAI et étude-pont (plan d'action 1 à 8)."),
(2,"Le lien trait → réaction en boutique est supposé ; les traits n'ajoutaient qu'un point de précision sur les achats.","Modèle","Ouverte","—","Étude-pont avec questionnaire."),
(3,"Intérêt pour chaque présentoir tiré au hasard (fixe par profil).","Modèle","Ouverte","—","Contenu réel des présentoirs (type de boutique)."),
(4,"La durée dépend surtout du nombre de présentoirs.","Modèle","Ouverte","—","Calage des durées sur VRAI."),
(5,"Seuils de départ (25) et d'« envie de partir » (40) arbitraires.","Modèle","Ouverte","—","Calage sur des sorties observées."),
(6,"Ni produits, ni prix, ni achat : rester ne veut pas dire acheter.","Boutique","Partiellement corrigée","v7","Achat simulé aux arrêts et passage en caisse ; reste à caler les chances d'achat et à ajouter les prix."),
(7,"Tous les clients flânent ; personne ne vient chercher un article précis.","Boutique","Ouverte","—","Liste de courses ou but de visite par profil."),
(8,"Pas d'ambiance : lumière, musique, signalétique, vitrine, personnel, hauteur des meubles.","Boutique","Ouverte","—","—"),
(9,"Autres clients non simulés : l'affluence était un seul réglage.","Déplacement","Corrigée","v6","Champ de plancher : foule simulée ensemble."),
(10,"Le client prend toujours le plus court chemin.","Déplacement","Partiellement corrigée","v6","Choix de case aléatoire ; seul, le trajet reste proche du plus court (× 1,1). Calage de kS sur VRAI."),
(11,"Le client connaît l'emplacement des présentoirs qu'il n'a pas encore vus.","Déplacement","Ouverte","—","Exploration vers les zones non vues plutôt que vers le présentoir le plus proche."),
(12,"Une seule case d'entrée est utilisée, sans avertissement (la première dans l'ordre de lecture) ; confirmé sur le Holly Store, deux boutiques mitoyennes.","Déplacement","Partiellement corrigée","v7.1","v7.1 : poser une entrée remplace l'ancienne et un message signale plusieurs entrées. Reste à gérer plusieurs entrées et sorties (correctif E)."),
(13,"Aucune validation ni marge d'erreur ; un même profil donne toujours le même résultat.","Validation","Ouverte","—","Validation croisée sur données ; plusieurs tirages."),
(14,"Population d'adultes américains ; deux traits non mesurés pour environ 200 profils (médiane utilisée).","Données","Ouverte","—","Profils locaux via l'étude-pont."),
(15,"Au-delà de 64 présentoirs, la perception est faussée ; plans modifiés non sauvegardés.","Technique","Corrigée","v7.1","Limite des 64 présentoirs levée en v7. v7.1 : plans importés et modifiés enregistrés dans le navigateur, export et import .json (correctif D)."),
(16,"Détection des murs à l'import d'image grossière ; entrée et présentoirs à placer à la main.","Technique","Partiellement corrigée","v7","Testé sur 5 vrais plans : murs justes 1/5, entrée juste 0/5. v7.1 : cadrage et retrait du cadre (A), entrée en façade à confirmer (B) ; retest : entrée juste 2/5. Reste le filtre des hachures, axes et textes (F)."),
(17,"La caisse n'est jamais reconnue sur un plan importé ; certains textes deviennent des présentoirs.","Technique","Ouverte","—","Confirmé sur 5 vrais plans (caisse 0/5, textes et cotes en présentoirs 4/5). Caisse suggérée près de l'entrée (correctif G) ; filtre des textes (correctif F)."),
(18,"Une caisse sert un client à la fois, sans file organisée : les clients attendent autour.","Boutique","Ouverte","—","File d'attente ordonnée ; nombre de caissiers."),
(19,"Chances d'achat, temps de service et gêne dans la file sont des hypothèses.","Calage","Ouverte","—","Données de caisse (plan d'action 13)."),
(20,"Le cadre et le cartouche de la feuille sont pris pour le bâtiment : l'échelle est fausse si l'image n'est pas recadrée.","Technique","Corrigée","v7.2","Écran de cadrage avant la lecture (correctif A) : l'échelle est juste quand on trace la zone. Le retrait automatique du cadre n'a marché que sur 1 feuille entière sur 4 au retest. v7.2 : quand un cadre reste, la page le dit et invite à tracer la zone (3 feuilles sur 3)."),
(21,"Hachures, lames de plancher et axes de poteaux sont lus comme des murs.","Technique","Ouverte","—","Filtre des traits parallèles réguliers et des lignes pointillées (correctif F)."),
(22,"Les zones de sol non reliées à l'entrée ne sont pas signalées ; une caisse dans une telle zone donne le message « pas de caisse ».","Technique","Corrigée","v7.1","Sol non relié hachuré en rouge avec sa surface ; message « La caisse n'est pas reliée à l'entrée » (correctif C)."),
(23,"Une simulation sans présentoir accessible affiche 100 % « envie de rester » en 0 s.","Technique","Corrigée","v7.1","« Lancer » bloqué tant qu'aucun présentoir n'est accessible, avec la raison (correctif C)."),
(24,"Largeur maximale réelle 44 m (45 m refusé) ; les grands magasins ne rentrent pas dans la grille de 90 × 90.","Technique","Partiellement corrigée","v7.1","Champ limité à 44 m avec la raison (v7.1). Reste : cases plus grandes au-delà (correctif H)."),
(25,"Une image en noir et blanc pur (sans gris) n'est pas lue : « Aucun trait sombre trouvé ».","Technique","Corrigée","v7.1","Seuil d'Otsu : le dernier seuil à égalité est retenu au lieu de 0."),
(26,"Un plan réel prend 0,3 à 1,5 Mo dans le stockage du navigateur (calque en PNG et image d'origine) : avec une limite courante d'environ 5 Mo, seuls quelques plans tiennent, puis plus rien n'est enregistré.","Technique","Partiellement corrigée","v7.2","v7.2 : calque en JPEG, un plan réel tient en 0,28 à 0,35 Mo (environ 15 plans dans 5 Mo) ; alerte au-delà de 3,5 Mo. Reste : l'image d'origine (200 à 270 Ko) pèse le plus."),
(27,"Les zones du cerveau sont un habillage des catégories de points : leur activité n'est pas mesurée, elle est déduite de règles sur le plan et des traits. Le préfrontal dorsolatéral et le ventromédian ne portent pas de points propres.","Modèle","Ouverte","—","Piste 3 (zones qui pilotent le comportement) puis calage sur l'étude-pont.")]
Fl=[f+("2026-12-02" if f[0]>=20 else "2026-11-24" if f[0]>=17 else "2026-11-15",) for f in Fl]
end=table(ws,5,hd,wd,Fl)
dv=DataValidation(type="list",formula1='"Ouverte,Partiellement corrigée,Corrigée"',allow_blank=True);ws.add_data_validation(dv);dv.add("D6:D200")
ws.conditional_formatting.add("D6:D200",FormulaRule(formula=['$D6="Corrigée"'],font=Font(name=F,size=10,color="067647",bold=True)))
ws.conditional_formatting.add("D6:D200",FormulaRule(formula=['$D6="Ouverte"'],font=Font(name=F,size=10,color="B42318")))
for r in range(6,end+1):
    for col in (1,4,5,7):ws.cell(r,col).alignment=CEN

for s in wb.worksheets:
    s.sheet_view.showGridLines=False
wb.save("LSM_suivi_projet.xlsx");print("saved")
