# Calculateurs ajoutés le 27/12/2026 (recherches fréquentes : kW en CV, condensateur, étoile-triangle, section de câble, domaines de tension), et le 30/12/2026 : TRS (OEE), et le 01/01/2027 : durée de vie d’un roulement (L10)
# et compléments (« plus ») des calculateurs déjà en ligne. Même format que calcs_fr.py, avec en plus :
# "plus" : HTML placé entre le résultat et la formule ; "sources" : liste de références affichée en bas de page.
import math

def _n(x, d=0):
    s = f"{x:,.{d}f}".replace(",", "\u202f").replace(".", ",")
    return s
def _table(head, rows):
    return ('<div class="tw"><table><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")

CH, HP = 0.73549875, 0.745699872
_KW = [0.37, 0.55, 0.75, 1.1, 1.5, 2.2, 3, 4, 5.5, 7.5, 11, 15, 18.5, 22, 30, 37, 45, 55, 75, 90, 110]
_USU = ["0,5", "0,75", "1", "1,5", "2", "3", "4", "5,5", "7,5", "10", "15", "20", "25", "30", "40", "50", "60", "75", "100", "125", "150"]

# Courants admissibles, cuivre, isolation PVC, méthode de référence B, 30 °C (tableau repris par l'UTE C 15-105) : (section, 3 conducteurs chargés, 2 conducteurs chargés)
IZ = [(1.5, 15.5, 17.5), (2.5, 21, 24), (4, 28, 32), (6, 36, 41), (10, 50, 57), (16, 68, 76), (25, 89, 96), (35, 110, 119), (50, 134, 144), (70, 171, 184), (95, 207, 223), (120, 239, 259)]

def bornes(mode, uid=""):
    """Plaque à bornes : mode « Y » (barrettes horizontales) ou « D » (barrettes verticales)."""
    xs = (60, 140, 220)
    t = "Couplage étoile : une barrette horizontale relie W2, U2 et V2" if mode == "Y" else "Couplage triangle : trois barrettes verticales relient U1 à W2, V1 à U2 et W1 à V2"
    s = f'<svg viewBox="0 0 290 190" role="img" aria-label="{t}" style="width:100%;max-width:290px;height:auto;display:block;color:var(--ink)">'
    s += '<rect x="20" y="28" width="252" height="142" rx="8" fill="var(--plate)" stroke="var(--line)"/>'
    if mode == "Y": s += '<path d="M60 128H220" stroke="#C07A2B" stroke-width="14" stroke-linecap="round"/>'
    else: s += "".join(f'<path d="M{x} 68V128" stroke="#C07A2B" stroke-width="14" stroke-linecap="round"/>' for x in xs)
    for x, a, b, l in zip(xs, ("U1", "V1", "W1"), ("W2", "U2", "V2"), ("L1", "L2", "L3")):
        s += f'<path d="M{x} 20V60" stroke="currentColor" stroke-width="3"/><text x="{x+8}" y="18" font-size="14" font-weight="600" fill="currentColor">{l}</text>'
        for y, n, ty in ((68, a, 100 if mode == "Y" else 60), (128, b, 158)):
            s += f'<circle cx="{x}" cy="{y}" r="9" fill="var(--bg-2)" stroke="currentColor" stroke-width="2.5"/>'
            s += f'<text x="{x+15}" y="{y+5 if y == 68 else 156}" font-size="14" font-weight="700" fill="currentColor">{n}</text>'
    return s + "</svg>"

CALCS_PLUS = [
{"slug": "convertisseur-kw-cv",
 "title": "kW en CV : convertisseur et tableau (ch, hp)",
 "h1": "Convertir des kW en CV, et des CV en kW",
 "desc": "Convertisseur kW en CV gratuit : 1 kW = 1,36 ch. Tableau des puissances de moteurs électriques de 0,37 à 110 kW, différence entre ch, hp et CV fiscaux.",
 "intro": "1 kW vaut 1,36 CV, et 1 CV vaut 0,736 kW. Entrez la puissance lue sur la plaque du moteur ou dans la notice : le résultat s’affiche dans les trois unités.",
 "fields": [("x", "Puissance", 7.5, "any"), ("u", "Unité", [("1", "kW"), ("0.73549875", "CV ou ch (cheval métrique)"), ("0.745699872", "hp (horsepower américain)")])],
 "js": "var k=v.x*v.u;return '<p class=\"res\"><strong>'+f(k,2)+' kW</strong> = <strong>'+f(k/0.73549875,2)+' CV (ch)</strong> = <strong>'+f(k/0.745699872,2)+' hp</strong></p><p class=\"muted\">Pour un moteur électrique, prenez la puissance utile de la plaque, celle qui est disponible sur l’arbre.</p>';",
 "formule": "CV = kW × 1,3596 et kW = CV × 0,7355. En hp : hp = kW × 1,341.",
 "exemple": "Un moteur de 7,5 kW donne 7,5 × 1,3596 ≈ 10,2 CV. On le vend sous le nom de « moteur 10 CV ». Dans l’autre sens, une pompe de 3 CV demande 3 × 0,7355 ≈ 2,2 kW.",
 "plus": "<h2>Tableau kW en CV des moteurs électriques</h2><p>Les moteurs suivent une gamme de puissances normalisées. La colonne « appellation » donne le chiffre rond écrit dans les catalogues et sur les vieilles machines.</p>"
         + _table(["kW", "CV exact", "Appellation"], [[_n(k, 2).rstrip("0").rstrip(","), _n(k / CH, 1), u + " CV"] for k, u in zip(_KW, _USU)])
         + "<h2>CV, ch, hp, CV fiscaux : ne pas les mélanger</h2><ul>"
           "<li><strong>CV et ch</strong> désignent ici la même unité, le cheval-vapeur métrique : 735,5 W.</li>"
           "<li><strong>hp</strong> est le horsepower des plaques américaines et britanniques : 745,7 W, soit 1,4 % de plus. Un moteur de 10 hp fait 7,46 kW.</li>"
           "<li><strong>CV fiscaux</strong> : c’est la puissance administrative d’un véhicule, à la case P.6 de la carte grise. Elle ne se convertit pas en kW par une multiplication. La puissance réelle du moteur, en kW, est à la case P.2.</li></ul>"
           "<h2>Remplacer un moteur marqué en CV</h2><p>Convertissez, puis prenez la puissance normalisée la plus proche, sans descendre en dessous de l’ancienne. Comparez aussi la vitesse (tr/min), la tension, la hauteur d’axe et le diamètre d’arbre : deux moteurs de même puissance ne se montent pas forcément au même endroit.</p>",
 "see": "<a href=\"/calculateurs/intensite-moteur-triphase/\">Calculer l’intensité d’un moteur triphasé à partir de ses kW</a> · <a href=\"/calculateurs/couplage-etoile-triangle/\">Étoile ou triangle : quel couplage ?</a>",
 "faq": [["Combien font 100 kW en CV ?", "100 kW font 136 CV (100 × 1,3596)."],
         ["Combien font 1 500 W en CV ?", "1 500 W, soit 1,5 kW, font 2,04 CV. C’est le moteur dit « 2 CV »."],
         ["Pourquoi mon moteur consomme-t-il plus que sa puissance en kW ?", "La plaque donne la puissance mécanique sur l’arbre. Le moteur prend un peu plus au réseau, à cause de ses pertes : on divise par le rendement pour trouver la puissance absorbée."]]},

{"slug": "condensateur-moteur",
 "title": "Condensateur de démarrage : choisir et tester (moteur)",
 "h1": "Condensateur de démarrage ou permanent : le choisir et le tester",
 "desc": "Moteur monophasé qui ronfle sans démarrer ? Testez son condensateur : écart admis en µF, différence entre démarrage et permanent, tension à respecter.",
 "intro": "Un moteur monophasé qui ronfle sans partir, ou qui démarre si on lance l’arbre, a souvent un condensateur mort ou affaibli. Mesurez-le au capacimètre une fois déchargé et débranché, puis comparez avec la valeur écrite dessus.",
 "fields": [("n", "Capacité marquée sur le condensateur (µF)", 25, "any"), ("t", "Tolérance marquée", [("5", "± 5 % (courant sur un permanent)"), ("10", "± 10 %"), ("20", "± 20 % (courant sur un démarrage)")]), ("m", "Capacité mesurée (µF)", 21, "any")],
 "js": "var b=v.n*(1-v.t/100),h=v.n*(1+v.t/100),e=(v.m-v.n)/v.n*100;var r=v.m<b?'<strong>À remplacer</strong> : la capacité est trop basse. Le moteur manque de couple au démarrage et peut chauffer.':(v.m>h?'<strong>Valeur trop haute</strong> : refaites la mesure, condensateur débranché. Si elle se confirme, remplacez-le.':'<strong>Dans la tolérance.</strong> Si le moteur ne démarre toujours pas, cherchez ailleurs : coupleur centrifuge ou relais, roulements, bobinage, machine bloquée.');return '<p class=\"res\">Plage admise : <strong>'+f(b,1)+' à '+f(h,1)+' µF</strong></p><p>Mesure : '+f(v.m,1)+' µF, soit un écart de '+(e>0?'+':'')+f(e,1)+' %. '+r+'</p>';",
 "formule": "Plage admise = capacité marquée × (1 ± tolérance). Écart (%) = 100 × (mesure − valeur marquée) / valeur marquée.",
 "exemple": "Condensateur de 25 µF ± 5 % : la mesure doit tomber entre 23,8 et 26,3 µF. À 21 µF, il a perdu 16 % : on le remplace.",
 "plus": "<div class=\"card\"><strong>Sécurité d’abord.</strong> Un condensateur garde sa charge après la coupure du courant. Consignez la machine, vérifiez l’absence de tension, puis faites-le décharger à travers une résistance adaptée, jamais avec un tournevis. Contrôlez au voltmètre qu’il est à zéro avant d’y toucher. Ce travail revient à une personne habilitée.</div>"
         "<h2>Démarrage ou permanent : la différence</h2>"
         + _table(["", "Permanent", "De démarrage"], [
             ["Rôle", "Reste branché tant que le moteur tourne", "Donne du couple au lancement, puis se coupe"],
             ["Coupure", "Aucune", "Coupleur centrifuge ou relais, en quelques secondes"],
             ["Capacité", "Souvent de quelques µF à quelques dizaines", "Nettement plus élevée, souvent au-delà de 50 µF"],
             ["Tension marquée", "Souvent 400 ou 450 V", "Souvent autour de 250 V"],
             ["Machines", "Pompes, ventilateurs, VMC, volets roulants", "Scies, bétonnières, petits compresseurs"]])
         + "<p>Certains moteurs ont les deux. Ne mettez pas un condensateur de démarrage à la place d’un permanent : il n’est pas prévu pour rester sous tension, il chauffe et peut éclater.</p>"
           "<h2>Bien choisir le remplaçant</h2><ol><li><strong>Même capacité en µF</strong> que l’ancien. Un condensateur plus gros ne rend pas le moteur plus fort : il le fait chauffer.</li>"
           "<li><strong>Tension égale ou supérieure.</strong> Un 450 V remplace un 400 V, pas l’inverse.</li><li><strong>Même type</strong>, permanent ou démarrage.</li><li><strong>Même format</strong> : cosses ou câble, diamètre, fixation.</li></ol>"
           "<p>Étiquette illisible ? Cherchez la valeur sur la plaque du moteur ou dans la notice, elle y est souvent.</p>"
           "<h2>Les signes d’un condensateur fatigué</h2><ul><li>Le moteur ronfle et ne part pas, ou part si on lance l’arbre à la main (à ne pas faire sur une scie ou une machine qui peut entraîner).</li><li>Il démarre de plus en plus lentement, ou fait déclencher la protection.</li><li>Le boîtier est gonflé, fendu, ou il a coulé.</li></ul>"
           "<h2>Moteur triphasé branché en monophasé</h2><p>Un petit moteur marqué 230/400 V peut tourner sur du 230 V monophasé, couplé en triangle, avec un condensateur permanent d’environ 70 µF par kW comme point de départ :</p>"
         + _table(["Moteur", "Condensateur de départ"], [[f"{_n(k, 2)} kW", f"environ {round(k * 70)} µF"] for k in (0.25, 0.37, 0.55, 0.75, 1.1, 1.5)])
         + "<p>Le moteur perd à peu près un tiers de sa puissance et démarre mal en charge. Au-delà de 1,5 kW, ou pour un compresseur, un variateur monophasé vers triphasé 230 V convient mieux.</p>",
 "see": "<a href=\"/fiches/moteur-bourdonne-ne-demarre-pas/\">Moteur qui bourdonne et ne démarre pas</a> · <a href=\"/fiches/compresseur-ne-demarre-pas/\">Compresseur qui ne démarre pas</a>",
 "faq": [["Peut-on tester un condensateur sans capacimètre ?", "Un multimètre avec la fonction capacité (µF) suffit. La position ohmmètre montre seulement s’il est en court-circuit ou coupé : un condensateur affaibli passe ce test sans être bon."],
         ["Un condensateur de moteur a-t-il un sens de branchement ?", "Non, ceux des moteurs à courant alternatif n’ont pas de polarité. Reprenez quand même le câblage à l’identique : une photo avant démontage évite les erreurs."],
         ["Pourquoi le condensateur neuf a-t-il lâché tout de suite ?", "Souvent parce que le coupleur centrifuge ou le relais reste collé et laisse le condensateur de démarrage sous tension, ou parce que la tension marquée était trop faible."]]},

{"slug": "couplage-etoile-triangle",
 "title": "Couplage étoile ou triangle : lequel choisir ?",
 "h1": "Étoile ou triangle : quel couplage pour votre moteur ?",
 "desc": "Choisissez la plaque du moteur et la tension du réseau : l’outil donne le couplage étoile ou triangle, la position des barrettes et le démarrage possible.",
 "intro": "Deux informations suffisent : les tensions écrites sur la plaque du moteur et la tension entre phases du réseau. Un moteur 230/400 V se couple en étoile sur un réseau 400 V. Un moteur 400/690 V se couple en triangle.",
 "fields": [("b", "Tensions sur la plaque du moteur", [("230", "230/400 V (ou 220/380 V)"), ("400", "400/690 V (ou 380/660 V)")]), ("r", "Réseau, entre phases", [("400", "400 V triphasé"), ("230", "230 V triphasé"), ("690", "690 V triphasé")])],
 "js": "var h=v.b===230?400:690,Y='" + bornes("Y") + "',D='" + bornes("D") + "';if(v.r===v.b)return '<p class=\"res\">Couplage <strong>triangle (Δ)</strong></p><p>Chaque enroulement reçoit '+v.r+' V. Trois barrettes verticales. Démarrage étoile-triangle possible, avec un moteur à six bornes.</p>'+D;if(v.r===h)return '<p class=\"res\">Couplage <strong>étoile (Y)</strong></p><p>Chaque enroulement reçoit '+v.b+' V. Une seule rangée de barrettes, horizontale. Démarrage étoile-triangle <strong>impossible</strong> : le passage en triangle mettrait '+v.r+' V sur des enroulements prévus pour '+v.b+' V.</p>'+Y;return '<p class=\"res\"><strong>Moteur non adapté à ce réseau</strong></p><p>'+(v.r>h?'La tension est trop élevée, quel que soit le couplage : le moteur grillerait.':'La tension est trop basse, même en triangle : le moteur manquerait de couple et chaufferait.')+' Changez de moteur ou faites étudier l’alimentation.</p>';",
 "formule": "La plus petite tension de la plaque est celle que supporte un enroulement. Réseau égal à la petite tension : triangle. Réseau égal à la grande tension : étoile (l’enroulement reçoit U / √3).",
 "exemple": "Plaque 230/400 V, réseau 400 V : en étoile, chaque enroulement reçoit 400 / 1,732 ≈ 230 V. En triangle, il recevrait 400 V et brûlerait.",
 "plus": "<h2>La position des barrettes</h2><p>Dans la boîte à bornes, les trois phases arrivent sur U1, V1 et W1. Les barrettes font le reste.</p>"
         f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:20px"><figure style="margin:0">{bornes("Y")}<figcaption class="muted">Étoile : W2, U2 et V2 reliés entre eux.</figcaption></figure><figure style="margin:0">{bornes("D")}<figcaption class="muted">Triangle : U1-W2, V1-U2 et W1-V2.</figcaption></figure></div>'
         "<h2>Le tableau à retenir</h2>" + _table(["Plaque du moteur", "Réseau 230 V", "Réseau 400 V", "Réseau 690 V"], [["230/400 V", "Triangle", "Étoile", "Non adapté"], ["400/690 V", "Non adapté", "Triangle", "Étoile"]])
         + "<h2>Le démarrage étoile-triangle</h2><p>On lance le moteur en étoile, puis on passe en triangle quand il a pris sa vitesse. Le courant pris au réseau au démarrage est divisé par trois. Le couple aussi, et c’est la limite du procédé : il convient à un ventilateur ou à une pompe centrifuge vanne fermée, mal à un convoyeur chargé.</p>"
           "<p>Trois conditions : un moteur qui tourne normalement en triangle sur votre réseau (400/690 V sur du 400 V), ses six bornes accessibles, et une machine qui accepte un démarrage à faible couple. Pour le reste, on prend un démarreur progressif ou un variateur.</p>"
           "<div class=\"card\"><strong>Avant d’ouvrir la boîte à bornes.</strong> Consignez le départ et vérifiez l’absence de tension. Après une modification, contrôlez le serrage, le sens de rotation machine désaccouplée si possible, et le réglage du relais thermique : le courant nominal n’est pas le même en étoile et en triangle, les deux valeurs sont sur la plaque.</div>",
 "see": "<a href=\"/calculateurs/intensite-moteur-triphase/\">Calculer l’intensité d’un moteur triphasé</a> · <a href=\"/fiches/moteur-electrique-qui-chauffe/\">Moteur électrique qui chauffe</a> · <a href=\"/methodes/consignation-securite-des-interventions/\">Consigner une machine</a>",
 "faq": [["Que se passe-t-il si on se trompe de couplage ?", "Un moteur prévu pour l’étoile et monté en triangle reçoit 1,73 fois sa tension : il chauffe très vite et grille. L’inverse, étoile au lieu de triangle, laisse environ un tiers du couple : le moteur peine, cale ou chauffe en charge."],
         ["La plaque indique 220/380 V : que faire sur du 400 V ?", "C’est l’ancienne désignation du réseau 230/400 V. Le moteur se couple en étoile sur du 400 V. S’il est ancien et très chargé, surveillez sa température."],
         ["Pourquoi mon moteur a-t-il seulement trois bornes ?", "Le couplage est fait à l’intérieur du moteur. Il n’accepte que la tension écrite sur sa plaque, et pas de démarrage étoile-triangle."]]},

{"slug": "section-cable",
 "title": "Calcul de section de câble électrique (mono et triphasé)",
 "h1": "Calculer la section d’un câble électrique",
 "desc": "Calcul gratuit de section de câble cuivre en monophasé 230 V ou triphasé 400 V : courant admissible et chute de tension selon la longueur. Tableau inclus.",
 "intro": "Un câble doit passer deux contrôles : supporter le courant sans chauffer, et ne pas perdre trop de tension sur la longueur. L’outil calcule les deux et retient la plus grosse section. Il vaut pour du cuivre isolé PVC, en conduit ou en goulotte.",
 "fields": [("b", "Type de circuit", [("1", "Triphasé 400 V"), ("2", "Monophasé 230 V")]), ("i", "Calibre de la protection (A)", 32, "any"), ("l", "Longueur du câble (m)", 40, "any"), ("c", "cos φ", 0.85, "0.01"),
            ("d", "Chute de tension admise", [("5", "5 % (moteurs, prises)"), ("3", "3 % (éclairage)")]), ("k", "Facteur de correction (voir le tableau plus bas)", 1, "0.01")],
 "js": "var T=" + str([list(x) for x in IZ]) + ",sn=Math.sqrt(1-v.c*v.c),a=0,z=0,p=0;T.forEach(function(x){var iz=(v.b===1?x[1]:x[2])*v.k,u=v.b*(0.0225*v.l/x[0]*v.c+0.00008*v.l*sn)*v.i/230*100;if(!a&&iz>=v.i)a=x[0];if(!z&&u<=v.d)z=x[0]});if(!a||!z)return '<p class=\"res\"><strong>Au-delà de 120 mm²</strong></p><p>Le circuit sort de la plage de cet outil. Faites-le étudier : câbles en parallèle, autre isolant, autre mode de pose ou tension plus élevée.</p>';var s=Math.max(a,z);T.forEach(function(x){if(x[0]===s)p=v.b*(0.0225*v.l/s*v.c+0.00008*v.l*sn)*v.i/230*100});return '<p class=\"res\">Section minimale estimée : <strong>'+f(s,1)+' mm²</strong> cuivre</p><ul><li>Pour l’échauffement : '+f(a,1)+' mm²</li><li>Pour la chute de tension : '+f(z,1)+' mm²</li><li>Chute de tension avec '+f(s,1)+' mm² : '+f(p,1)+' %</li></ul><p class=\"muted\">À faire valider par un électricien habilité : il vérifie aussi la protection contre les courts-circuits et les contacts indirects.</p>';",
 "formule": "1) Courant admissible du câble × facteur de correction ≥ calibre de la protection. 2) ΔU % = 100 × b × (0,0225 × L / S × cos φ + 0,00008 × L × sin φ) × I / 230 ≤ limite, avec b = 1 en triphasé et 2 en monophasé. On garde la plus grande des deux sections.",
 "exemple": "Triphasé, protection 32 A, 40 m, cos φ 0,85 : l’échauffement demande 6 mm² (36 A admissibles). La chute de tension avec 6 mm² est d’environ 1,8 %. On retient 6 mm².",
 "plus": "<h2>Tableau : section et courant admissible</h2><p>Cuivre, isolant PVC, fils séparés sous conduit en montage apparent, un seul circuit, 30 °C.</p>"
         + _table(["Section", "Triphasé (3 conducteurs chargés)", "Monophasé (2 conducteurs chargés)"], [[f"{_n(s, 1).replace(',0', '')} mm²", f"{_n(t, 1).replace(',0', '')} A", f"{_n(m, 1).replace(',0', '')} A"] for s, t, m in IZ])
         + "<h2>Le facteur de correction</h2><p>Un câble serré contre d’autres ou placé au chaud refroidit moins bien : il supporte moins de courant. Multipliez les facteurs qui s’appliquent.</p>"
         + _table(["Situation", "Facteur"], [["Câble multiconducteur (3G, 5G) glissé dans un conduit ou une goulotte", "0,90"], ["2 circuits côte à côte dans le même conduit", "0,80"], ["3 circuits", "0,70"], ["Local à 35 °C (isolant PVC)", "0,94"], ["Local à 40 °C (isolant PVC)", "0,87"]])
         + "<p>Exemple : trois circuits groupés dans un local à 40 °C donnent 0,70 × 0,87 ≈ 0,61. Pour une protection de 32 A en triphasé, il faut alors 16 mm² au lieu de 6.</p>"
           "<h2>Dans un logement</h2><p>La NF C 15-100 fixe des sections minimales par circuit, quel que soit le calcul :</p>"
         + _table(["Circuit", "Section minimale (cuivre)", "Disjoncteur maximal"], [["Éclairage", "1,5 mm²", "16 A"], ["Prises de courant", "2,5 mm²", "20 A"], ["Chauffe-eau, lave-linge, four", "2,5 mm²", "20 A"], ["Plaque de cuisson (monophasé)", "6 mm²", "32 A"]])
         + "<div class=\"card\"><strong>Ce que l’outil ne fait pas.</strong> Il ne vérifie ni les courts-circuits, ni la longueur maximale protégée, ni la sélectivité, ni les câbles enterrés. Il sert à préparer un chiffrage ou à contrôler un ordre de grandeur. Le choix final revient à un électricien habilité, avec l’édition en vigueur de la norme.</div>",
 "see": "<a href=\"/calculateurs/chute-de-tension-cable/\">Calculer seulement la chute de tension</a> · <a href=\"/calculateurs/intensite-moteur-triphase/\">Trouver le courant d’un moteur</a> · <a href=\"/fiches/prise-ou-cable-qui-chauffe/\">Prise ou câble qui chauffe</a>",
 "sources": ["Guide UTE C 15-105 (courants admissibles et facteurs de correction de la NF C 15-100)", "NF C 15-100 : chutes de tension admises et sections minimales dans les locaux d’habitation"],
 "faq": [["Quelle section de câble pour 32 A ?", "En triphasé, 6 mm² pour un câble cuivre seul, sous conduit, à 30 °C, si la longueur reste raisonnable. En monophasé, 6 mm² aussi pour une plaque de cuisson. Regroupé avec d’autres circuits ou très long, le câble doit être plus gros."],
         ["Faut-il entrer le courant du moteur ou celui du disjoncteur ?", "Celui de la protection. C’est elle qui limite le courant dans le câble : si le câble supporte moins que le calibre, il peut chauffer sans que rien ne coupe."],
         ["Et en aluminium ?", "L’aluminium conduit moins bien : il faut en général une à deux tailles de plus, et des raccords prévus pour. Cet outil ne traite que le cuivre."]]},

{"slug": "domaines-de-tension",
 "title": "HTA, HTB, BT, TBT : domaines de tension et distances",
 "h1": "HTA, HTB, BT ou TBT : dans quel domaine de tension êtes-vous ?",
 "desc": "HTA ou HTB ? Entrez la tension : domaine (TBT, BT, HTA, HTB), distances de voisinage de la NF C 18-510 et lettre d’habilitation. Tableau et exemples.",
 "intro": "En courant alternatif, la basse tension s’arrête à 1 000 V, la HTA va jusqu’à 50 000 V et la HTB commence au-dessus. Entrez une tension pour connaître son domaine et les distances à respecter autour d’une pièce nue.",
 "fields": [("t", "Tension nominale (V)", 20000, "any"), ("a", "Type de courant", [("1", "Alternatif (50 Hz)"), ("2", "Continu lisse")])],
 "js": "var L=v.a===1?[50,1000,50000,250000]:[120,1500,75000,375000],i=v.t<=L[0]?0:v.t<=L[1]?1:v.t<=L[2]?2:3;var N=['TBT, très basse tension','BT, basse tension','HTA, haute tension A','HTB, haute tension B'];var d=i===0?'<p>Les distances de voisinage de la basse tension servent de repère, mais le risque dépend du local et de l’humidité. Le court-circuit reste dangereux : une batterie peut provoquer une brûlure grave.</p>':'<ul><li>Voisinage simple : à moins de <strong>'+(i===3?5:3)+' m</strong> d’une pièce nue sous tension</li><li>Voisinage renforcé : à moins de <strong>'+(i===1?'0,30':i===2?'2':v.t<=L[3]?'3':'4')+' m</strong></li></ul>';return '<p class=\"res\"><strong>'+N[i]+'</strong></p>'+d+'<p>Symbole d’habilitation : lettre <strong>'+(i<2?'B':'H')+'</strong>'+(i<2?' (B0, BS, BR, B1V…).':' (H0, H0V, H1V, HC…).')+'</p>';",
 "formule": "Alternatif : TBT jusqu’à 50 V, BT jusqu’à 1 000 V, HTA jusqu’à 50 000 V, HTB au-dessus. Continu lisse : 120 V, 1 500 V et 75 000 V.",
 "exemple": "Une ligne de distribution de 20 000 V est en HTA. On entre dans le voisinage simple à 3 m et dans le voisinage renforcé à 2 m.",
 "plus": "<h2>Le tableau des domaines de tension</h2>"
         + _table(["Domaine", "Alternatif", "Continu lisse"], [
             ["<strong>TBT</strong>", "Jusqu’à 50 V", "Jusqu’à 120 V"],
             ["<strong>BT</strong>", "De 50 à 1 000 V", "De 120 à 1 500 V"],
             ["<strong>HTA</strong>", "De 1 000 à 50 000 V", "De 1 500 à 75 000 V"],
             ["<strong>HTB</strong>", "Plus de 50 000 V", "Plus de 75 000 V"]])
         + "<ul><li><strong>TBT</strong> : commande 24 V, batterie 12 V.</li><li><strong>BT</strong> : prise 230 V, moteur 400 V ou 690 V.</li><li><strong>HTA</strong> : réseau de distribution 20 kV, poste de transformation d’usine.</li><li><strong>HTB</strong> : lignes de transport 63, 90, 225 et 400 kV.</li></ul><p>Une tension pile sur la limite appartient au domaine du dessous : 1 000 V en alternatif, c’est encore de la basse tension.</p>"
           "<h2>HTA et HTB : ce qui change sur le terrain</h2><p>La HTA alimente les quartiers et les usines. Le poste privé d’un site industriel la transforme en 400 V. La HTB transporte l’énergie sur de longues distances. Pour l’habilitation, la lettre est la même (H), mais les distances augmentent avec la tension.</p>"
         + _table(["Tension (alternatif)", "Voisinage simple", "Voisinage renforcé"], [["BT", "3 m", "0,30 m"], ["HTA", "3 m", "2 m"], ["HTB jusqu’à 250 kV", "5 m", "3 m"], ["HTB de 250 à 500 kV", "5 m", "4 m"]])
         + "<p>Ces distances se mesurent dans l’air, à partir de la pièce nue sous tension. Elles ne donnent aucune autorisation : pour entrer dans ces zones, il faut le bon symbole et l’accord de l’employeur.</p>"
           "<h2>BTA et BTB : des sigles dépassés</h2><p>On les voit encore dans de vieux documents, qui coupaient la basse tension en deux à 500 V. La NF C 18-510 ne fait plus cette distinction : il n’y a que la BT.</p>",
 "see": "<a href=\"/habilitation-electrique/\">Tous les symboles d’habilitation électrique</a> · <a href=\"/qcm-habilitation-electrique/\">Le QCM corrigé</a> · <a href=\"/habilitation-electrique/h0v/\">H0V : travailler près de la haute tension</a>",
 "sources": ["Code du travail, article R4226-2 : définition des domaines de tension", "NF C 18-510 : distances limites de voisinage simple et renforcé"],
 "faq": [["Que veulent dire HTA et HTB ?", "Haute tension A et haute tension B. La HTA va de 1 000 à 50 000 V en alternatif, la HTB commence au-dessus de 50 000 V."],
         ["Le 400 V triphasé est-il de la haute tension ?", "Non. Le 400 V est de la basse tension, comme le 230 V. Il peut tuer quand même : le mot « basse » ne veut pas dire sans danger."],
         ["Quelle habilitation pour un poste HTA/BT ?", "Un symbole H pour la partie haute tension (H0 pour y entrer sans opération électrique, H1V, H2V ou HC selon la tâche), et un symbole B pour la partie basse tension. C’est l’employeur qui décide, après la formation."]]},
{"slug": "trs-oee",
 "title": "Calcul du TRS (OEE) d’une machine : calculateur",
 "h1": "Calculer le TRS d’une machine : disponibilité, performance, qualité",
 "desc": "Calculateur de TRS (OEE) gratuit : entrez le temps requis, les arrêts, le temps de cycle et les pièces. Disponibilité, performance, qualité et plus grosse perte.",
 "intro": "Le TRS (taux de rendement synthétique, OEE en anglais) dit quelle part du temps prévu a vraiment servi à faire des pièces bonnes, à la bonne cadence. Entrez les chiffres d’une équipe ou d’une journée : le calculateur donne les trois taux et montre où part le plus de temps.",
 "fields": [("r", "Temps requis : temps d’ouverture moins les arrêts planifiés (min)", 450, "any"), ("a", "Arrêts non planifiés : pannes, réglages, attentes (min)", 45, "any"),
            ("c", "Temps de cycle théorique, à la cadence nominale (s par pièce)", 30, "any"), ("n", "Pièces produites, bonnes et mauvaises", 729, "1"), ("b", "Pièces bonnes du premier coup", 715, "1")],
 "js": "var tf=v.r-v.a,D=tf/v.r,tn=v.n*v.c/60,P=tn/tf,Q=v.b/v.n,T=D*P*Q;if(P>1.02)return '<p>Avec ce temps de cycle, la machine aurait produit plus vite que sa cadence nominale (performance de '+f(P*100,0)+' %). Vérifiez le temps de cycle : prenez celui de la cadence nominale, la plus rapide prévue par le constructeur, pas un temps moyen constaté.</p>';var pd=v.a,pp=Math.max(tf-tn,0),pq=(v.n-v.b)*v.c/60,L=[[pd,'la disponibilité','Notez chaque arrêt avec sa cause et sa durée, puis traitez d’abord les causes qui coûtent le plus de minutes. Le <a href=\"/calculateurs/mtbf-mttr-disponibilite/\">calcul du MTBF et du MTTR</a> dit si ce sont les pannes trop fréquentes ou les dépannages trop longs.'],[pp,'la performance','Le temps perdu est caché dans les micro-arrêts et les ralentissements : observez la machine une heure, montre en main, et notez chaque petit arrêt (bourrage, capteur, appro).'],[pq,'la qualité','Comptez les rebuts et les retouches par cause : un réglage qui dérive ou une pièce usée en sont souvent l’origine.']];L.sort(function(x,y){return y[0]-x[0]});var lev=L[0][0]>0.5?'<p>Plus gros levier : <strong>'+L[0][1]+'</strong>. '+L[0][2]+'</p>':'<p>Aucune perte mesurée sur cette période.</p>';return '<p class=\"res\">TRS ≈ <strong>'+f(T*100,1)+' %</strong></p><ul><li>Disponibilité : <strong>'+f(D*100,1)+' %</strong></li><li>Performance : <strong>'+f(P*100,1)+' %</strong></li><li>Qualité : <strong>'+f(Q*100,1)+' %</strong></li></ul><p>Temps perdu sur '+f(v.r,0)+' min : arrêts <strong>'+f(pd,0)+' min</strong> · cadence <strong>'+f(pp,0)+' min</strong> · défauts <strong>'+f(pq,0)+' min</strong>.</p>'+lev;",
 "plus": "<h2>D’où viennent les trois taux</h2><p>Le TRS découpe le temps en étages. À chaque étage, on retire une famille de pertes.</p>"
         + _table(["Temps", "Ce qu’on retire", "Taux"], [
             ["Temps d’ouverture", "Les arrêts planifiés : pauses, préventif programmé, réunions, essais", ""],
             ["<strong>Temps requis</strong>", "Les arrêts non planifiés : pannes, changements de série, réglages, manque de matière", "Disponibilité = temps de fonctionnement / temps requis"],
             ["Temps de fonctionnement", "Les pertes de cadence : micro-arrêts, marche ralentie", "Performance = temps net / temps de fonctionnement"],
             ["Temps net", "Les pertes de qualité : rebuts, retouches, pièces de démarrage", "Qualité = pièces bonnes / pièces produites"],
             ["<strong>Temps utile</strong>", "", "TRS = temps utile / temps requis"]])
         + "<p>Le temps utile, c’est le temps qu’il aurait fallu pour faire les seules pièces bonnes, à la cadence nominale. C’est pourquoi le TRS se calcule aussi en une ligne : pièces bonnes × temps de cycle théorique / temps requis.</p>"
           "<h2>TRS, TRG, TRE : trois dénominateurs</h2><ul><li><strong>TRS</strong> : temps utile / temps requis. Il juge la machine sur le temps où on lui demandait de produire.</li><li><strong>TRG</strong> (taux de rendement global) : temps utile / temps d’ouverture. Il compte aussi les arrêts planifiés.</li><li><strong>TRE</strong> (taux de rendement économique) : temps utile / temps total, 24 h sur 24 et 7 jours sur 7. Il montre la capacité inutilisée.</li></ul><p>Le TRS est toujours le plus élevé des trois. Pour la maintenance, c’est lui qu’on suit.</p>"
           "<h2>Quel TRS viser ?</h2><p>Le chiffre de 85 % revient souvent comme « niveau mondial ». Il vient de Seiichi Nakajima, l’un des fondateurs de la TPM, qui proposait environ 90 % de disponibilité, 95 % de performance et 99 % de qualité. Ces repères viennent de l’industrie automobile japonaise des années 1970 : ils ne s’appliquent pas tels quels à une conserverie ou à une ligne de conditionnement.</p><p>Le bon objectif est la machine comparée avec elle-même, mois après mois, toujours avec les mêmes règles de calcul. Gagner 5 points de TRS sur une ligne à 60 %, c’est environ 8 % de pièces bonnes en plus sans acheter de machine.</p>"
           "<h2>Les erreurs qui faussent le TRS</h2><ul><li><strong>Un temps de cycle trop lent</strong> : avec un temps moyen au lieu de la cadence nominale, la performance paraît bonne et les ralentissements disparaissent du calcul.</li><li><strong>Des micro-arrêts oubliés</strong> : ils ne sont pas perdus pour autant, ils baissent la performance au lieu de la disponibilité. On ne sait plus où agir.</li><li><strong>Des règles qui changent</strong> : si un mois les changements de série comptent comme arrêts planifiés et le suivant non, les TRS ne se comparent plus.</li></ul>",
 "formule": "Disponibilité = (temps requis − arrêts) / temps requis ; performance = pièces produites × temps de cycle / temps de fonctionnement ; qualité = pièces bonnes / pièces produites ; TRS = disponibilité × performance × qualité = pièces bonnes × temps de cycle / temps requis.",
 "exemple": "Équipe de 8 h avec 30 min de pause : temps requis 450 min. 45 min d’arrêts : disponibilité = 405 / 450 = 90 %. 729 pièces à 30 s : 364,5 min de temps net, performance = 364,5 / 405 = 90 %. 715 pièces bonnes : qualité ≈ 98,1 %. TRS = 0,90 × 0,90 × 0,981 ≈ 79,4 %, soit 715 × 0,5 / 450.",
 "see": "<a href=\"/methodes/tpm-et-trs/\">TPM et TRS : la méthode</a> · <a href=\"/calculateurs/mtbf-mttr-disponibilite/\">Calculer le MTBF, le MTTR et la disponibilité</a> · <a href=\"/calculateur-cout-panne/\">Calculer le coût d’une panne</a>",
 "sources": ["NF E60-182 (AFNOR) : moyens de production, indicateurs de performances, taux de rendement synthétique (TRS), taux de rendement global (TRG), taux de rendement économique (TRE)", "Seiichi Nakajima, Introduction to TPM, Productivity Press, 1988 : les six grandes pertes et les repères de disponibilité, performance et qualité"],
 "faq": [["Quelle différence entre TRS et OEE ?", "Aucune dans le calcul : OEE (Overall Equipment Effectiveness) est le nom anglais du TRS. Les deux multiplient disponibilité, performance et qualité."],
         ["Les changements de série comptent-ils comme arrêts ?", "En général oui : ils font partie des pertes de disponibilité, et les réduire fait monter le TRS. L’essentiel est de choisir une règle et de la garder."],
         ["Où trouver le temps de cycle théorique ?", "Dans la cadence nominale de la machine, donnée par le constructeur ou mesurée sur une bonne période, sans arrêt. 120 pièces par heure font 30 secondes par pièce."],
         ["Un TRS de 100 % est-il possible ?", "Non en pratique : il faudrait ni arrêt, ni ralentissement, ni défaut. Au-dessus de 100 %, c’est que le temps de cycle saisi est trop long."]]},
{"slug": "duree-de-vie-roulement",
 "title": "Durée de vie d’un roulement (L10) : calculateur",
 "h1": "Calculer la durée de vie d’un roulement (L10, ISO 281)",
 "desc": "Calculateur gratuit de durée de vie L10 d’un roulement à billes ou à rouleaux : charge C et P, vitesse, fiabilité. Résultat en heures et en années.",
 "intro": "La durée de vie L10 est le nombre d’heures que 90 % des roulements identiques atteignent ou dépassent, dans les mêmes conditions. Entrez la charge dynamique de base C (dans le catalogue, à partir de la référence du roulement), la charge réellement appliquée et la vitesse : le calculateur donne la durée en heures et en années de marche.",
 "fields": [("t", "Type de roulement", [("3", "À billes (séries 60, 62, 63…)"), ("3.333333", "À rouleaux (cylindriques, coniques, rotule sur rouleaux)")], ""),
            ("c", "Charge dynamique de base C, lue dans le catalogue (kN)", 14.8, "any"), ("p", "Charge équivalente P appliquée au roulement (kN)", 1.5, "any"),
            ("n", "Vitesse de rotation (tr/min)", 1500, "any"), ("h", "Heures de marche par an (8 h × 220 jours ≈ 1 760 h ; 24 h/24 toute l’année = 8 760 h)", 1760, "any"),
            ("r", "Fiabilité voulue", [("1", "90 % (L10, la valeur des catalogues)"), ("0.64", "95 %"), ("0.55", "96 %"), ("0.47", "97 %"), ("0.37", "98 %"), ("0.25", "99 %")], "")],
 "js": "var bi=v.t<3.1,L=Math.pow(v.c/v.p,v.t),Lh=L*1e6/(60*v.n),La=Lh*v.r,an=La/v.h,R={'1':'90','0.64':'95','0.55':'96','0.47':'97','0.37':'98','0.25':'99'}[String(v.r)]||'90',km=bi?0.01:0.02,dur=an>=100?'plus de 100 ans':'environ '+(an>=2?f(an,1)+' ans':an>=1?f(an,1)+' an':f(an*12,0)+' mois');var s='<p class=\"res\">Durée de vie ≈ <strong>'+f(La,0)+' h</strong> de marche</p><ul><li>Soit <strong>'+dur+'</strong> à '+f(v.h,0)+' h par an</li><li>À '+R+' % de fiabilité : '+(v.r<1?R+' roulements sur 100 dépassent cette durée ; la durée L10 (90 %) est de '+f(Lh,0)+' h':'9 roulements sur 10 dépassent cette durée, 1 sur 10 lâche avant')+'</li><li>En tours : '+f(L,0)+' millions de tours (C / P = '+f(v.c/v.p,2)+')</li></ul><p>Si la charge augmente de 20 %, la durée baisse d’environ <strong>'+f((1-Math.pow(1/1.2,v.t))*100,0)+' %</strong>. Si elle double, elle est divisée par '+f(Math.pow(2,v.t),0)+'.</p>';if(v.p<km*v.c)s+='<p><strong>Charge très faible</strong> : P est sous '+(bi?'1 %':'2 %')+' de C. Les éléments roulants risquent de glisser au lieu de rouler, ce qui abîme les pistes. Le calcul de durée n’a plus beaucoup de sens : demandez l’avis du fabricant.</p>';return s+'<p class=\"muted\">Durée calculée pour une bonne lubrification, sans pollution ni défaut de montage. Sur le terrain, c’est le plus souvent la graisse, la poussière ou l’alignement qui limitent la vie du roulement.</p>';",
 "plus": "<h2>Quelle durée viser selon la machine ?</h2><p>Repères donnés par le fabricant SKF dans son catalogue général pour choisir un roulement. Si votre calcul tombe bien en dessous, le roulement est sous-dimensionné ou trop chargé.</p>"
         + _table(["Utilisation de la machine", "Durée conseillée (heures de marche)"], [
             ["Fonctionnement court ou intermittent : outillage à main, engins de chantier", "3\u202f000 à 8\u202f000"],
             ["Service court mais très fiable : ascenseurs, ponts roulants", "8\u202f000 à 12\u202f000"],
             ["8 h par jour, pas toujours à pleine charge : moteurs électriques, réducteurs", "10\u202f000 à 25\u202f000"],
             ["8 h par jour à pleine charge : machines-outils, convoyeurs, ventilateurs", "20\u202f000 à 30\u202f000"],
             ["24 h sur 24 : pompes, compresseurs, lignes textiles", "40\u202f000 à 50\u202f000"],
             ["Longue durée 24 h sur 24 : stations d’eau, fours rotatifs", "60\u202f000 à 100\u202f000"]])
         + "<h2>Trouver C et P</h2><ul><li><strong>C, la charge dynamique de base</strong>, figure dans le catalogue du fabricant, à partir de la référence gravée sur la bague (6205, 6309, 22220…). Deux marques peuvent donner des valeurs un peu différentes pour la même référence : prenez celle de la marque montée.</li><li><strong>P, la charge équivalente</strong>, est la charge réellement supportée. Pour une charge purement radiale (poids d’un rotor, tension de courroie), P est égale à cette charge. S’il y a aussi une poussée axiale, le catalogue donne P = X × Fr + Y × Fa, avec des coefficients X et Y propres à chaque type de roulement.</li><li><strong>Les unités</strong> : C et P dans la même unité, en général le kN. 1 kN, c’est à peu près le poids d’une masse de 100 kg.</li></ul>"
           "<h2>Pourquoi un roulement lâche bien avant sa durée calculée</h2><p>Le calcul L10 ne voit que la fatigue du métal sous la charge. Sur le terrain, la plupart des roulements meurent d’autre chose :</p><ul><li><strong>La lubrification</strong> : pas assez de graisse, ou trop, qui fait chauffer le palier. Voir <a href=\"/fiches/roulement-qui-chauffe-apres-graissage/\">roulement qui chauffe après graissage</a> et le <a href=\"/calculateurs/quantite-graisse-roulement/\">calcul de la quantité de graisse</a>.</li><li><strong>La pollution</strong> : poussière, eau ou particules qui marquent les pistes.</li><li><strong>Le montage</strong> : roulement frappé au marteau, ajustement trop serré ou trop lâche, <a href=\"/fiches/desalignement-accouplement/\">arbres mal alignés</a>.</li><li><strong>Le courant électrique</strong> qui traverse le roulement, avec un variateur de vitesse : voir <a href=\"/fiches/courants-de-palier-variateur/\">courants de palier</a>.</li></ul><p>Les fabricants ont pour cela une durée corrigée (Lnm = a1 × aISO × L10) qui tient compte de l’huile ou de la graisse et de la propreté. Avec une lubrification propre et adaptée, elle peut dépasser largement L10 ; dans un milieu sale, elle tombe bien en dessous.</p>"
           "<h2>Ce que ce calcul change pour la maintenance</h2><p>Une durée L10 n’est pas une date de remplacement : 1 roulement sur 10 peut lâcher avant, et beaucoup iront bien au-delà. Pour un roulement de machine critique, on s’en sert pour prévoir le stock de pièces et la fréquence des contrôles (bruit, température, vibrations), puis on change le roulement sur signe d’usure, pas au calendrier. Voir <a href=\"/fiches/roulement-qui-siffle-ou-gronde/\">roulement qui siffle ou qui gronde</a>.</p>",
 "formule": "L10 = (C / P)<sup>p</sup> en millions de tours, avec p = 3 pour un roulement à billes et p = 10/3 pour un roulement à rouleaux. En heures : L10h = 1\u202f000\u202f000 / (60 × n) × L10, n en tr/min. Pour une autre fiabilité : Ln = a1 × L10h, avec a1 = 0,64 à 95 %, 0,55 à 96 %, 0,47 à 97 %, 0,37 à 98 % et 0,25 à 99 %.",
 "exemple": "Roulement à billes de C = 14,8 kN, chargé à 1,5 kN, à 1\u202f500 tr/min. C / P = 9,87 ; L10 = 9,87³ ≈ 960 millions de tours. L10h = 1\u202f000\u202f000 / (60 × 1\u202f500) × 960 ≈ 10\u202f700 h, soit environ 6 ans à 1\u202f760 h par an. À 99 % de fiabilité : 10\u202f700 × 0,25 ≈ 2\u202f700 h.",
 "see": "<a href=\"/calculateurs/quantite-graisse-roulement/\">Quantité de graisse d’un roulement</a> · <a href=\"/methodes/lubrification-des-machines/\">Lubrification des machines</a> · <a href=\"/fiches/roulement-qui-siffle-ou-gronde/\">Roulement qui siffle ou qui gronde</a>",
 "sources": ["ISO 281:2007, Roulements : charges dynamiques de base et durée nominale (formule L10 et facteurs de fiabilité a1)", "SKF, « SKF rating life » et catalogue général Roulements : exposants 3 et 10/3, durées conseillées selon le type de machine, charge minimale"],
 "faq": [["Que veut dire L10 ?", "C’est la durée que 90 % d’un grand lot de roulements identiques atteignent ou dépassent dans les mêmes conditions. Les 10 % restants lâchent avant, par fatigue du métal."],
         ["Où trouver la charge dynamique C ?", "Dans le catalogue ou sur le site du fabricant, à partir de la référence gravée sur le roulement. Elle est donnée en kN."],
         ["Pourquoi la charge compte-t-elle autant ?", "Parce que la durée varie avec le cube de C / P pour un roulement à billes : une charge doublée divise la durée par 8. Une courroie trop tendue ou un balourd raccourcissent donc fortement la vie des roulements."],
         ["Et la vitesse ?", "En millions de tours, la durée ne dépend pas de la vitesse. En heures, elle lui est inversement proportionnelle : deux fois plus vite, deux fois moins d’heures."]]},
]

def _lmax(s, i, pc):  # monophasé 230 V, cos phi = 1
    return math.floor(pc / 100 * 230 / (2 * 0.0225 / s * i))
_PSI = 0.0689476
COMPLEMENTS = {
 "convertisseur-pression": {
  "title": "Bar en psi, kPa en mCE : convertisseur de pression",
  "plus": "<h2>Tableau bar en psi</h2>" + _table(["bar", "psi", "kPa", "m d’eau (mCE)"], [[_n(b, 1).replace(",0", ""), _n(b / _PSI, 1), _n(b * 100), _n(b / 0.0980665, 1)] for b in (0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8, 10, 12, 16)])
          + "<h2>Tableau psi en bar</h2>" + _table(["psi", "bar"], [[p, _n(p * _PSI, 2)] for p in (10, 20, 30, 32, 35, 40, 50, 60, 80, 90, 100, 120, 150, 200, 300)])
          + "<p>Sans calculatrice : divisez les psi par 15 et ajoutez un petit peu. 90 psi donnent 6 par cette méthode, 6,2 en réalité.</p>",
  "see": "<a href=\"/fiches/fuites-air-comprime/\">Fuites d’air comprimé</a> · <a href=\"/fiches/cavitation-pompe/\">Reconnaître la cavitation d’une pompe</a>",
  "faq": [["Combien font 1 bar en psi ?", "1 bar vaut 14,5 psi. Dans l’autre sens, 1 psi vaut 0,069 bar."], ["Combien font 100 kPa en mCE ?", "100 kPa, soit 1 bar, font 10,2 m de colonne d’eau."]]},
 "chute-de-tension-cable": {
  "plus": "<h2>Longueur maximale d’un câble en monophasé 230 V</h2><p>Cuivre, cos φ de 1. Au-delà de ces longueurs, la chute de tension dépasse la limite et il faut une section plus grosse.</p>"
          + _table(["Section", "Courant", "Limite 3 % (éclairage)", "Limite 5 % (autres usages)"], [[f"{_n(s, 1).replace(',0', '')} mm²", f"{i} A", f"{_lmax(s, i, 3)} m", f"{_lmax(s, i, 5)} m"] for s, i in ((1.5, 10), (1.5, 16), (2.5, 16), (2.5, 20), (4, 25), (6, 32), (10, 40), (16, 63))])
          + "<h2>La chute est trop forte : que faire ?</h2><ul><li><strong>Grossir la section</strong> : doubler les mm² divise la chute par deux environ.</li><li><strong>Raccourcir la ligne</strong>, ou rapprocher le tableau divisionnaire de la machine.</li><li><strong>Passer en triphasé</strong> si la machine le permet : à puissance égale, le courant et la chute baissent nettement.</li><li><strong>Contrôler les connexions</strong> : une borne desserrée ajoute une chute que le calcul ne voit pas. Elle chauffe, cherchez-la en priorité.</li></ul>",
  "see": "<a href=\"/calculateurs/section-cable/\">Calculer la section du câble</a> · <a href=\"/fiches/armoire-electrique-connexion-qui-chauffe/\">Connexion qui chauffe dans une armoire</a>",
  "faq": [["Pourquoi le moteur chauffe-t-il quand la tension est basse ?", "Pour fournir la même puissance avec moins de tension, il prend plus de courant, et ce courant échauffe le bobinage."]]},
}
CHK_PLUS = {
 "convertisseur-kw-cv": [],
 "condensateur-moteur": [("v.n<=0", "La capacité marquée doit être supérieure à 0.", "")],
 "section-cable": [("v.i<=0||v.l<=0", "Le courant et la longueur doivent être supérieurs à 0.", ""), ("v.c<=0||v.c>1", "Le cos φ se situe entre 0 et 1 (exemple : 0,85).", ""), ("v.k<=0||v.k>1.3", "Le facteur de correction se situe en général entre 0,3 et 1,2.", "")],
 "domaines-de-tension": [("v.t<=0", "La tension doit être supérieure à 0.", "")],
 "duree-de-vie-roulement": [("v.c<=0||v.p<=0||v.n<=0", "La charge C, la charge P et la vitesse doivent être supérieures à 0.", "C, P and speed must be above 0."), ("v.p>=v.c", "La charge P doit être inférieure à la charge dynamique C. Vérifiez que les deux sont dans la même unité (kN).", "Load P must be lower than the dynamic rating C. Check that both are in the same unit (kN)."), ("v.h<=0||v.h>8760", "Les heures de marche par an vont de 1 à 8 760.", "Running hours per year go from 1 to 8,760.")],
 "trs-oee": [("v.r<=0", "Le temps requis doit être supérieur à 0.", ""), ("v.a>=v.r", "Les arrêts doivent être inférieurs au temps requis.", ""), ("v.c<=0||v.n<=0", "Le temps de cycle et le nombre de pièces produites doivent être supérieurs à 0.", ""), ("v.b>v.n", "Les pièces bonnes ne peuvent pas dépasser les pièces produites.", "")],
}
# Liens des fiches vers les outils utiles
OUTILS_FICHES = {
 "moteur-bourdonne-ne-demarre-pas": [("condensateur-moteur", "Choisir et tester un condensateur de moteur"), ("couplage-etoile-triangle", "Vérifier le couplage étoile ou triangle")],
 "compresseur-ne-demarre-pas": [("condensateur-moteur", "Choisir et tester un condensateur de moteur")],
 "compresseur-qui-fait-disjoncter": [("couplage-etoile-triangle", "Étoile ou triangle : quel couplage ?"), ("section-cable", "Calculer la section du câble d’alimentation")],
 "moteur-electrique-qui-chauffe": [("couplage-etoile-triangle", "Vérifier le couplage étoile ou triangle"), ("section-cable", "Calculer la section du câble d’alimentation")],
 "moteur-qui-disjoncte": [("couplage-etoile-triangle", "Vérifier le couplage étoile ou triangle"), ("intensite-moteur-triphase", "Calculer l’intensité du moteur")],
 "prise-ou-cable-qui-chauffe": [("section-cable", "Calculer la section d’un câble")],
 "armoire-electrique-connexion-qui-chauffe": [("section-cable", "Calculer la section d’un câble")],
 "pompe-ne-s-amorce-pas": [("convertisseur-pression", "Convertir des bar en mètres de colonne d’eau")],
 "vmc-ne-fonctionne-plus": [("condensateur-moteur", "Tester le condensateur du moteur")],
 "ventilateur-qui-vibre": [("convertisseur-kw-cv", "Convertir des kW en CV")],
 "disjoncteur-qui-saute": [("section-cable", "Calculer la section d’un câble")],
 "roulement-qui-siffle-ou-gronde": [("duree-de-vie-roulement", "Calculer la durée de vie du roulement"), ("quantite-graisse-roulement", "Calculer la quantité de graisse")],
 "roulement-qui-chauffe-apres-graissage": [("quantite-graisse-roulement", "Calculer la quantité de graisse"), ("duree-de-vie-roulement", "Calculer la durée de vie du roulement")],
}
