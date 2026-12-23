# Calculateurs gratuits (une page chacun : outil, formule, exemple chiffré, questions fréquentes)
# et modèles à imprimer. Générés par gen.py.
# Champs : (id, libellé, valeur par défaut, pas) ou (id, libellé, [options (valeur, texte)]).
# "js" : corps d'une fonction qui reçoit v (valeurs numériques ou texte) et retourne du HTML.

CALCS = [
{"slug": "intensite-moteur-triphase",
 "title": "Calcul de l’intensité d’un moteur triphasé",
 "h1": "Calculer l’intensité d’un moteur triphasé",
 "desc": "Calculez gratuitement le courant absorbé par un moteur triphasé à partir de sa puissance, de la tension, du cos φ et du rendement. Formule et exemple.",
 "intro": "Le courant nominal permet de vérifier un réglage de relais thermique, de comparer avec une mesure à la pince ou de dimensionner un câble. La valeur de la plaque signalétique reste la référence : ce calcul sert quand elle est illisible ou pour contrôler une mesure.",
 "fields": [("p", "Puissance utile du moteur (kW)", 7.5, "any"), ("u", "Tension entre phases (V)", 400, "any"), ("c", "Facteur de puissance cos φ", 0.85, "0.01"), ("r", "Rendement (%)", 89, "any")],
 "js": "var I=v.p*1000/(Math.sqrt(3)*v.u*v.c*(v.r/100));return '<p class=\"res\">Intensité nominale ≈ <strong>'+f(I,1)+' A</strong> par phase</p><p class=\"muted\">Une mesure à la pince plus de 10 % au-dessus, à charge normale, mérite une recherche de cause : surcharge, tension basse ou déséquilibre entre phases.</p>';",
 "formule": "I = P × 1000 / (√3 × U × cos φ × η)",
 "exemple": "Moteur de 7,5 kW sous 400 V, cos φ 0,85, rendement 89 % : I = 7 500 / (1,732 × 400 × 0,85 × 0,89) ≈ 14,3 A.",
 "faq": [["Pourquoi utiliser la puissance utile et le rendement ?", "La puissance de la plaque est la puissance mécanique sur l’arbre. Le moteur absorbe davantage sur le réseau : le rendement fait le lien entre les deux."],
         ["Quel courant pour régler le relais thermique ?", "On règle en général le relais thermique sur le courant nominal de la plaque signalétique, pas sur un courant mesuré ou calculé. Suivez la notice du constructeur du relais."]]},

{"slug": "chute-de-tension-cable",
 "title": "Calcul de la chute de tension dans un câble",
 "h1": "Calculer la chute de tension dans un câble",
 "desc": "Calcul gratuit de la chute de tension en monophasé ou triphasé selon la longueur, la section, le courant et le cos φ, avec les limites de la NF C 15-100.",
 "intro": "Un câble trop long ou trop fin fait chuter la tension au bout de la ligne : le moteur chauffe, démarre mal ou déclenche. Ce calcul donne une estimation rapide à comparer avec les limites usuelles de la norme NF C 15-100.",
 "fields": [("b", "Type de circuit", [("1", "Triphasé"), ("2", "Monophasé")]), ("m", "Conducteur", [("0.0225", "Cuivre"), ("0.036", "Aluminium")]),
            ("l", "Longueur du câble (m)", 50, "any"), ("s", "Section (mm²)", 6, "any"), ("i", "Courant (A)", 25, "any"), ("c", "cos φ", 0.85, "0.01")],
 "js": "var sn=Math.sqrt(1-v.c*v.c);var du=v.b*(v.m*v.l/v.s*v.c+0.00008*v.l*sn)*v.i;var pc=du/230*100;var etat=pc<=3?'conforme pour l’éclairage comme pour les autres usages':(pc<=5?'conforme pour les moteurs et autres usages, trop élevée pour l’éclairage':'au-delà des 5 % admis pour les autres usages (alimentation par le réseau public) : augmenter la section');return '<p class=\"res\">Chute de tension ≈ <strong>'+f(du,1)+' V</strong>, soit <strong>'+f(pc,2)+' %</strong></p><p>'+etat+'.</p>';",
 "formule": "ΔU = b × (ρ × L / S × cos φ + λ × L × sin φ) × I, puis ΔU % = 100 × ΔU / 230. Avec b = 1 en triphasé et 2 en monophasé, ρ = 0,0225 Ω·mm²/m pour le cuivre et 0,036 pour l’aluminium, λ = 0,08 mΩ/m.",
 "exemple": "Triphasé, cuivre, 50 m, 6 mm², 25 A, cos φ 0,85 : ΔU = (0,0225 × 50 / 6 × 0,85 + 0,00008 × 50 × 0,53) × 25 ≈ 4,0 V, soit environ 1,8 %.",
 "faq": [["Quelles chutes de tension sont admises ?", "Pour une installation alimentée par le réseau public basse tension, la NF C 15-100 admet 3 % pour l’éclairage et 5 % pour les autres usages (6 % et 8 % si l’installation a son propre poste de transformation)."],
         ["Ce calcul suffit-il pour choisir un câble ?", "Non. Il faut aussi vérifier le courant admissible selon le mode de pose, la protection contre les surcharges et les courts-circuits. Le choix final revient à un électricien habilité."]]},

{"slug": "desequilibre-tension",
 "title": "Calcul du déséquilibre de tension d’un moteur",
 "h1": "Calculer le déséquilibre de tension d’un moteur triphasé",
 "desc": "Entrez les trois tensions entre phases : le calculateur donne le déséquilibre en % et l’échauffement supplémentaire du moteur triphasé.",
 "intro": "Quelques volts d’écart entre phases suffisent à faire chauffer un moteur. Faites mesurer les trois tensions entre phases aux bornes du moteur, en charge, par une personne habilitée, puis entrez-les ici.",
 "fields": [("a", "Tension L1-L2 (V)", 400, "any"), ("b", "Tension L2-L3 (V)", 392, "any"), ("c", "Tension L3-L1 (V)", 408, "any")],
 "js": "var m=(v.a+v.b+v.c)/3;if(!(m>0))return '<p>Entrez les trois tensions.</p>';var u=Math.max(Math.abs(v.a-m),Math.abs(v.b-m),Math.abs(v.c-m))/m*100;var e=u<=1?'Dans la limite de 1 % habituellement recommandée.':(u<=5?'Au-dessus de 1 % : réduire la charge du moteur et chercher la cause.':'Au-dessus de 5 % : ne pas faire tourner le moteur, chercher d’abord la cause.');return '<p class=\"res\">Déséquilibre ≈ <strong>'+f(u,1)+' %</strong></p><p>'+e+(u<=5?' Échauffement supplémentaire : environ '+f(2*u*u,1)+' %.':'')+'</p>';",
 "formule": "Déséquilibre (%) = 100 × plus grand écart à la moyenne / moyenne. Échauffement supplémentaire (%) ≈ 2 × (déséquilibre en %)².",
 "exemple": "400 V, 392 V et 408 V : moyenne 400 V, plus grand écart 8 V, déséquilibre de 2 %. L’échauffement du moteur augmente d’environ 8 %.",
 "see": "<a href=\"/fiches/moteur-electrique-qui-chauffe/\">Moteur électrique qui chauffe : 5 causes à vérifier</a>",
 "faq": [["D’où vient un déséquilibre de tension ?", "Le plus souvent de charges monophasées mal réparties, d’une connexion desserrée ou oxydée, ou d’un défaut côté réseau."],
         ["Le déséquilibre de courant est-il la même chose ?", "Non. Un petit déséquilibre de tension crée un déséquilibre de courant plusieurs fois plus grand : c’est lui qui échauffe le bobinage."]]},

{"slug": "mtbf-mttr-disponibilite",
 "title": "Calculateur MTBF, MTTR et disponibilité",
 "h1": "Calculer le MTBF, le MTTR et la disponibilité d’une machine",
 "desc": "Calculez gratuitement le MTBF, le MTTR et le taux de disponibilité d’une machine à partir de la période observée, du nombre de pannes et du temps d’arrêt.",
 "intro": "Trois indicateurs suffisent pour savoir si une machine se dégrade : le temps moyen entre deux pannes (MTBF), le temps moyen pour la remettre en marche (MTTR) et la disponibilité qui en découle. Suivez-les chaque mois, machine par machine.",
 "fields": [("t", "Temps d’ouverture sur la période (h)", 720, "any"), ("n", "Nombre de pannes", 3, "1"), ("a", "Temps total d’arrêt pour panne (h)", 12, "any")],
 "js": "if(v.n<=0)return '<p class=\"res\">Aucune panne : MTBF supérieur à '+f(v.t,0)+' h et disponibilité de 100 %.</p>';var mtbf=(v.t-v.a)/v.n,mttr=v.a/v.n,d=mtbf/(mtbf+mttr)*100;return '<p class=\"res\">MTBF ≈ <strong>'+f(mtbf,0)+' h</strong> · MTTR ≈ <strong>'+f(mttr,1)+' h</strong> · Disponibilité ≈ <strong>'+f(d,1)+' %</strong></p><p class=\"muted\">Un MTBF qui baisse d’un mois à l’autre signale une machine qui se dégrade ; un MTTR qui monte signale souvent un problème de pièces ou de compétences.</p>';",
 "formule": "MTBF = (temps d’ouverture − temps d’arrêt) / nombre de pannes ; MTTR = temps d’arrêt / nombre de pannes ; disponibilité = MTBF / (MTBF + MTTR).",
 "exemple": "720 h d’ouverture, 3 pannes et 12 h d’arrêt : MTBF = 708 / 3 = 236 h, MTTR = 12 / 3 = 4 h, disponibilité = 236 / 240 ≈ 98,3 %.",
 "faq": [["Faut-il compter les arrêts programmés ?", "Non : seuls les arrêts dus à des pannes entrent dans ce calcul. Les arrêts de maintenance préventive se suivent à part."],
         ["Quelle disponibilité viser ?", "Il n’y a pas de valeur universelle : elle dépend de la machine et du coût d’un arrêt. Comparez surtout la machine avec elle-même dans le temps."]]},

{"slug": "quantite-graisse-roulement",
 "title": "Quantité de graisse pour un roulement",
 "h1": "Calculer la quantité de graisse à mettre dans un roulement",
 "desc": "Calculez la quantité de graisse de regraissage d’un roulement à partir de ses dimensions, et l’effet de la température sur l’intervalle.",
 "intro": "Trop de graisse fait chauffer un roulement autant que pas assez. Cette formule donne la quantité à injecter à chaque regraissage par le graisseur, à partir du diamètre extérieur et de la largeur du roulement (lisibles dans sa référence ou son catalogue).",
 "fields": [("d", "Diamètre extérieur D (mm)", 100, "any"), ("b", "Largeur B (mm)", 25, "any"), ("t", "Température de fonctionnement du palier (°C)", 70, "any")],
 "js": "var g=0.005*v.d*v.b;var k=v.t>70?Math.pow(0.5,(v.t-70)/15):1;return '<p class=\"res\">Quantité par regraissage ≈ <strong>'+f(g,1)+' g</strong></p><p>'+(k<1?'À '+f(v.t,0)+' °C, l’intervalle de regraissage donné pour 70 °C est à multiplier par environ <strong>'+f(k,2)+'</strong>.':'Jusqu’à 70 °C, appliquez l’intervalle donné par le constructeur.')+'</p><p class=\"muted\">Une pompe à graisse manuelle donne souvent environ 1 à 1,5 g par coup : vérifiez la vôtre en pesant 10 coups.</p>';",
 "formule": "Quantité de regraissage (g) = 0,005 × D × B. Au-dessus de 70 °C, l’intervalle de regraissage est divisé par deux tous les 15 °C environ.",
 "exemple": "Roulement 6309 (D = 100 mm, B = 25 mm) : 0,005 × 100 × 25 = 12,5 g par regraissage. À 85 °C, l’intervalle prévu pour 70 °C est divisé par deux.",
 "faq": [["Où trouver D et B ?", "Dans le catalogue du fabricant à partir de la référence gravée sur le roulement, ou en mesurant au pied à coulisse, roulement démonté."],
         ["Et pour un roulement étanche ?", "Un roulement étanche (suffixe 2RS ou 2Z, par exemple) est graissé à vie : il ne se regraisse pas, il se remplace."]]},

{"slug": "criticite-amdec",
 "title": "Calculateur de criticité AMDEC",
 "h1": "Calculer la criticité d’un mode de défaillance (AMDEC)",
 "desc": "Calculez gratuitement la criticité d’une défaillance en AMDEC : gravité × occurrence × détection, avec une aide pour prioriser les actions.",
 "intro": "L’AMDEC classe les défaillances possibles d’une machine pour traiter les plus critiques en premier. Notez chaque mode de défaillance de 1 à 10 sur trois critères, puis comparez les résultats entre eux.",
 "fields": [("g", "Gravité G (1 à 10)", 8, "1"), ("o", "Occurrence O (1 à 10)", 4, "1"), ("d", "Détection D (1 à 10, 10 = indétectable)", 5, "1")],
 "js": "var c=v.g*v.o*v.d;var p=v.g>=9?'<strong>À traiter en priorité</strong> : gravité de '+v.g+', risque pour les personnes ou arrêt majeur, quelle que soit la criticité.':(c>=100?'<strong>Prioritaire</strong> au regard du seuil courant de 100 (à adapter à votre site).':'Sous le seuil courant de 100 : à suivre, à comparer aux autres modes de défaillance.');return '<p class=\"res\">Criticité C = <strong>'+c+'</strong> sur 1 000</p><p>'+p+'</p>';",
 "formule": "C = G × O × D, de 1 à 1 000. Les seuils de priorité se fixent par le site ; une gravité de 9 ou 10 se traite toujours en premier.",
 "exemple": "Roulement de pompe de forage : gravité 8, occurrence 4, détection 5. C = 8 × 4 × 5 = 160 : prioritaire, on ajoute par exemple une mesure de vibration mensuelle pour améliorer la détection.",
 "faq": [["Comment noter la détection ?", "1 signifie que la défaillance sera forcément repérée avant la panne, 10 qu’elle est invisible jusqu’à la casse. Une ronde ou une mesure régulière fait baisser cette note."],
         ["Quelle est la méthode complète ?", "Elle est détaillée dans la méthode AMDEC de ce site, avec un exemple pas à pas."]]},

{"slug": "fleche-courroie",
 "title": "Flèche de contrôle d’une courroie",
 "h1": "Calculer la flèche de contrôle de tension d’une courroie",
 "desc": "Calculez la flèche à mesurer au milieu de l’entraxe pour contrôler la tension d’une courroie trapézoïdale, avec la méthode pas à pas.",
 "intro": "Une courroie trop lâche patine et siffle, une courroie trop tendue use les roulements. La règle courante est une flèche d’environ 16 mm par mètre d’entraxe sous la force d’essai indiquée par le fabricant de la courroie.",
 "fields": [("e", "Entraxe entre les deux poulies (mm)", 800, "any")],
 "js": "var fl=v.e*16/1000;return '<p class=\"res\">Flèche à obtenir ≈ <strong>'+f(fl,1)+' mm</strong> au milieu de l’entraxe</p><p class=\"muted\">Machine arrêtée et consignée. Appliquez la force d’essai donnée par le fabricant de la courroie, avec un tensiomètre à ressort si possible.</p>';",
 "formule": "Flèche (mm) = entraxe (mm) × 16 / 1 000.",
 "exemple": "Entraxe de 800 mm : 800 × 16 / 1 000 = 12,8 mm de flèche au milieu de la courroie.",
 "faq": [["Faut-il retendre une courroie neuve ?", "Oui. Une courroie neuve se met en place et s’allonge : recontrôlez la tension après 24 à 48 h de marche."],
         ["Que vérifier en même temps ?", "L’alignement des poulies (à la règle ou au fil), l’usure des gorges et l’état des flancs de la courroie."]]},

{"slug": "convertisseur-pression",
 "title": "Convertir kPa en mCE, bar, psi : convertisseur de pression",
 "h1": "Convertir une pression : bar, psi, kPa, MPa, mètres de colonne d’eau",
 "desc": "Convertisseur gratuit de pression entre bar, psi, kPa, MPa et mètres de colonne d’eau, pour lire un manomètre ou une notice étrangère.",
 "intro": "Les manomètres et les notices mélangent souvent les unités : bar en Europe, psi sur le matériel américain, mètres de colonne d’eau pour les pompes. Entrez une valeur pour l’avoir dans toutes les unités.",
 "fields": [("x", "Valeur", 6, "any"), ("u", "Unité", [("1", "bar"), ("0.0689476", "psi"), ("0.01", "kPa"), ("10", "MPa"), ("0.0980665", "m de colonne d’eau (mCE)")])],
 "js": "var b=v.x*v.u;return '<div class=\"tw\"><table><tbody><tr><td>bar</td><td><strong>'+f(b,3)+'</strong></td></tr><tr><td>psi</td><td><strong>'+f(b/0.0689476,1)+'</strong></td></tr><tr><td>kPa</td><td><strong>'+f(b*100,1)+'</strong></td></tr><tr><td>MPa</td><td><strong>'+f(b/10,3)+'</strong></td></tr><tr><td>m de colonne d’eau</td><td><strong>'+f(b/0.0980665,2)+'</strong></td></tr></tbody></table></div>';",
 "formule": "1 bar = 100 kPa = 0,1 MPa ≈ 14,504 psi ≈ 10,197 m de colonne d’eau.",
 "exemple": "Un compresseur réglé à 6 bar travaille à environ 87 psi. Une pompe qui fournit 30 m de hauteur manométrique donne environ 2,9 bar.",
 "faq": [["Bar relatif ou bar absolu ?", "Un manomètre courant affiche une pression relative (0 à l’air libre). La pression absolue ajoute environ 1 bar de pression atmosphérique."],
         ["Pourquoi les pompes parlent-elles en mètres ?", "La hauteur manométrique d’une pompe s’exprime en mètres de colonne de liquide : environ 10 m d’eau correspondent à 1 bar."]]},
]

MODELES = [
{"slug": "check-list-ronde",
 "title": "Check-list de ronde de maintenance à imprimer",
 "h1": "Check-list de ronde de maintenance (à imprimer)",
 "desc": "Modèle gratuit de check-list de ronde hebdomadaire pour pompes, moteurs, compresseurs et armoires : bruit, vibration, température, fuites, niveaux.",
 "intro": "Une ronde de 15 minutes, toujours dans le même ordre, repère la plupart des défauts avant la panne. Imprimez cette feuille, affichez-la près de la machine et cochez à chaque passage.",
 "head": ["Point de contrôle", "Normal si…", "L", "M", "Me", "J", "V", "Remarque"],
 "rows": [["Bruit", "Régulier, sans claquement ni sifflement"], ["Vibration (main ou vibromètre)", "Comme d’habitude, valeur notée"], ["Température des paliers et du moteur", "Tiède à chaud, sans odeur"],
          ["Fuites (huile, eau, air)", "Aucune trace nouvelle au sol"], ["Niveaux (huile, graisse, liquide)", "Entre mini et maxi"], ["Courroies et accouplement", "Pas de poussière noire, pas de jeu"],
          ["Pression et débit", "Dans la plage habituelle"], ["Armoire électrique", "Fermée, ventilée, sans odeur de chaud"], ["Propreté et protections", "Carters en place, abords dégagés"]]},
{"slug": "fiche-intervention",
 "title": "Fiche d’intervention maintenance : modèle gratuit à imprimer",
 "h1": "Fiche d’intervention de maintenance (à imprimer)",
 "desc": "Modèle gratuit de fiche d’intervention : symptôme, cause, travaux réalisés, pièces, temps d’arrêt, consignation. Pour garder l’historique de chaque machine.",
 "intro": "Sans historique, chaque panne repart de zéro. Remplissez une fiche à chaque intervention et rangez-la par machine : au bout de quelques mois, vous saurez quelles machines coûtent le plus et pourquoi.",
 "head": ["Rubrique", "À remplir"],
 "rows": [["Date et heure de la demande", ""], ["Machine et repère", ""], ["Demandeur", ""], ["Symptôme constaté", ""], ["Consignation réalisée (oui / non, par qui)", ""],
          ["Cause trouvée", ""], ["Travaux réalisés", ""], ["Pièces utilisées (référence, quantité)", ""], ["Temps d’intervention (h)", ""], ["Temps d’arrêt de production (h)", ""],
          ["Remise en service vérifiée par", ""], ["Action pour éviter que ça recommence", ""]],
 "guide": [
  ["À quoi sert une fiche d’intervention ?",
   "<p>La fiche d’intervention (on dit aussi bon de travail, rapport d’intervention ou fiche de dépannage) garde la trace de ce qui a été fait sur une machine, par qui, quand et pourquoi. Elle sert à trois choses :</p>"
   "<ul><li><strong>Ne pas repartir de zéro</strong> à la panne suivante : le technicien suivant sait ce qui a déjà été vérifié et changé.</li>"
   "<li><strong>Chiffrer la maintenance</strong> : temps passé, pièces, heures d’arrêt de production, machine par machine.</li>"
   "<li><strong>Calculer les indicateurs</strong> : avec les dates de panne et les durées de réparation, vous obtenez le <a href=\"/methodes/mtbf-mttr-disponibilite/\">MTBF, le MTTR et la disponibilité</a> de chaque machine.</li></ul>"],
  ["Ce qu’elle doit contenir au minimum",
   "<ul><li><strong>L’identification</strong> : date et heure de la demande, machine et son repère, demandeur, intervenant.</li>"
   "<li><strong>Le symptôme tel qu’il a été constaté</strong>, avec les mots de l’opérateur : « bruit de claquement au démarrage », pas seulement « moteur HS ».</li>"
   "<li><strong>La sécurité</strong> : consignation réalisée ou non, et par qui (voir <a href=\"/methodes/consignation-securite-des-interventions/\">la consignation des interventions</a>).</li>"
   "<li><strong>La cause trouvée</strong>, distincte des travaux : remplacer un roulement est un travail, le manque de graissage est la cause.</li>"
   "<li><strong>Les travaux, les pièces</strong> (référence et quantité) et <strong>les temps</strong> : temps d’intervention et temps d’arrêt de production, qui ne sont pas les mêmes.</li>"
   "<li><strong>La remise en service</strong> : qui a vérifié que la machine fonctionne, et l’action prévue pour éviter que la panne revienne.</li></ul>"],
  ["Exemple de fiche remplie",
   "<p>Exemple fictif, pour montrer le niveau de détail utile :</p>"
   "<div class=\"tw\"><table><tbody>"
   "<tr><td>Machine</td><td>Pompe de relevage P2 (local technique)</td></tr>"
   "<tr><td>Symptôme</td><td>La pompe tourne mais le débit a baissé de moitié depuis deux jours, bruit de gravier</td></tr>"
   "<tr><td>Consignation</td><td>Oui, sectionneur cadenassé par l’intervenant</td></tr>"
   "<tr><td>Cause trouvée</td><td>Crépine d’aspiration à moitié bouchée, début de cavitation</td></tr>"
   "<tr><td>Travaux</td><td>Nettoyage de la crépine, contrôle de la garniture (pas de fuite), essai</td></tr>"
   "<tr><td>Pièces</td><td>Aucune</td></tr>"
   "<tr><td>Temps</td><td>Intervention 1 h 15 ; arrêt de production 1 h 30</td></tr>"
   "<tr><td>Pour éviter que ça recommence</td><td>Ajouter le nettoyage de la crépine à la ronde mensuelle</td></tr>"
   "</tbody></table></div>"],
  ["Les erreurs qui rendent la fiche inutile",
   "<ul><li><strong>« RAS » ou « réparé »</strong> comme seul commentaire : impossible d’en tirer quoi que ce soit six mois plus tard.</li>"
   "<li><strong>Mélanger cause et action</strong> : si la cause n’est pas notée, la même panne reviendra. Pour remonter à la vraie cause, voir <a href=\"/methodes/analyse-des-causes-racines/\">l’analyse des causes racines</a>.</li>"
   "<li><strong>Remplir la fiche le lendemain</strong> : les heures et les références sont alors approximatives. Remplissez-la juste après l’intervention.</li>"
   "<li><strong>Ranger les fiches par date</strong> plutôt que par machine : on ne voit plus quelle machine tombe souvent en panne.</li></ul>"
   "<p>Une fois les fiches classées par machine, relisez-les chaque mois : les pannes qui reviennent indiquent où mettre votre <a href=\"/methodes/plan-de-maintenance-preventive/\">maintenance préventive</a>.</p>"]],
 "faq": [["Fiche d’intervention, bon de travail, rapport d’intervention : quelle différence ?", "Dans la pratique ce sont souvent les mêmes documents. Le bon de travail (ou ordre de travail) est parfois émis avant l’intervention pour la demander, la fiche ou le rapport d’intervention est rempli après pour dire ce qui a été fait. Ce modèle couvre les deux."],
         ["Faut-il une fiche même pour une petite intervention ?", "Oui, quelques lignes suffisent. Ce sont justement les petites interventions répétées sur la même machine qui révèlent un défaut de fond."],
         ["Papier ou logiciel ?", "Le papier suffit pour commencer, à condition de classer les fiches par machine. Un tableur ou une GMAO devient utile quand le nombre de machines et d’interventions augmente."]]},
]
