"""Fabrique modeles/qcm-habilitation-electrique-corrige.pdf (40 questions + corrigé) à partir de la banque du QCM en ligne.
Usage, depuis la racine : python3 outils/qcm_pdf.py"""
import base64, html, json, re, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
B = json.JSONDecoder().raw_decode(re.search(r"var B=(\[.*)", (R / "qcm-habilitation-electrique/index.html").read_text()).group(1))[0]
PLAN = [("general", "Règles générales", 10), ("b0", "B0", 4), ("bs", "BS", 5), ("br", "BR", 7), ("bc", "BC", 4), ("b1v", "B1V", 4), ("b2v", "B2V", 3), ("be-manoeuvre", "BE Manœuvre", 3)]
Q = []
for t, nom, n in PLAN:
    L = [q for q in B if q["t"] == t][:n]; assert len(L) == n, (t, len(L)); Q += [(nom, q) for q in L]
assert len(Q) == 40
font = lambda f: "data:font/woff2;base64," + base64.b64encode((R / "assets/fonts" / f).read_bytes()).decode()
e = html.escape; T = lambda s: re.sub(r" ([:;?!»%])", "\u00a0\\1", e(s)).replace("« ", "«\u00a0")
qs = cs = ""; last = ""
for i, (nom, q) in enumerate(Q, 1):
    h = f"<h2>{nom}</h2>" if nom != last else ""; last = nom
    qs += f'<section>{h}<p class="q"><b>{i}.</b> {T(q["q"])}</p><ul>' + "".join(f"<li><i></i>{'ABCD'[j]}. {T(o)}</li>" for j, o in enumerate(q["o"])) + "</ul></section>"
    cs += f'<li><b>{"ABCD"[q["a"]]}. {T(q["o"][q["a"]])}</b><br>{T(q["e"])}</li>'
doc = f"""<!doctype html><html lang="fr"><meta charset="utf-8"><title>QCM habilitation électrique : 40 questions et corrigé</title><style>
@font-face{{font-family:D;src:url({font("big-shoulders-display-latin-800-normal.woff2")});font-weight:800}}
@font-face{{font-family:I;src:url({font("instrument-sans-latin-400-normal.woff2")});font-weight:400}}@font-face{{font-family:I;src:url({font("instrument-sans-latin-700-normal.woff2")});font-weight:700}}
@page{{size:A4;margin:16mm 16mm 18mm}}body{{font:400 11pt/1.42 I,sans-serif;color:#14201D;margin:0}}h1{{font:800 30pt/1 D;margin:0 0 8pt;color:#21403A}}h2{{font:800 17pt/1 D;margin:14pt 0 5pt;color:#21403A;break-after:avoid}}
section{{break-inside:avoid;margin-bottom:8pt}}p{{margin:0 0 4pt}}ul{{list-style:none;margin:0;padding:0 0 0 14pt}}ul li{{margin:1.5pt 0}}i{{display:inline-block;width:9pt;height:9pt;border:1pt solid #4A5A55;border-radius:2pt;margin-right:6pt;vertical-align:-1pt}}
.id{{margin:10pt 0 4pt;border:1pt solid #B4BDB5;border-radius:6pt;padding:9pt 11pt}}.qs{{columns:2;column-gap:26pt}}.cor{{break-before:page}}ol{{padding-left:20pt;columns:2;column-gap:40pt;font-size:10.5pt}}ol li{{break-inside:avoid;margin-bottom:6pt}}a{{color:#21403A}}.n{{font-size:10pt;color:#4A5A55}}</style>
<h1>QCM habilitation électrique</h1><p>40 questions pour réviser les bases et les symboles B0, BS, BR, BC, B1V, B2V et BE Manœuvre. Une seule bonne réponse par question. Comptez 20 minutes et visez au moins 32 sur 40.</p>
<p class="id">Nom : .............................................................. Date : ............................ Score : ............ / 40</p><div class="qs">{qs}</div>
<div class="cor"><h1>Corrigé</h1><ol>{cs}</ol><p class="n">Entraînement gratuit de MaintenanceIQ. Il ne remplace ni la formation ni le titre d’habilitation, délivré par l’employeur. Seule la norme NF C 18-510 fait foi. Plus de questions, tous symboles : <a href="https://www.maintenanceiq.fr/qcm-habilitation-electrique/">www.maintenanceiq.fr/qcm-habilitation-electrique</a></p></div></html>"""
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(); g.set_content(doc); g.evaluate("document.fonts.ready")
    g.pdf(path=str(R / "modeles/qcm-habilitation-electrique-corrige.pdf"), format="A4", print_background=True, prefer_css_page_size=True, display_header_footer=True, header_template="<span></span>",
          footer_template='<div style="font:8pt sans-serif;color:#4A5A55;width:100%;padding:0 16mm;display:flex;justify-content:space-between"><span>maintenanceiq.fr</span><span class="pageNumber"></span></div>'); b.close()
