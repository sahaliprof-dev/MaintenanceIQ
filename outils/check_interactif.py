"""Teste les parties interactives : questionnaires, QCM (chaque thème), calculateurs. Usage : python3 outils/check_interactif.py http://localhost:8765"""
import os, re, sys, glob
from playwright.sync_api import sync_playwright
BASE = sys.argv[1]; bad = []
with sync_playwright() as p:
    kw = {"executable_path": os.environ["CHROME"]} if os.environ.get("CHROME") else {}
    b = p.chromium.launch(**kw); ctx = b.new_context(viewport={"width": 390, "height": 844})
    ctx.route("**/*", lambda r: r.abort() if not r.request.url.startswith(BASE) else r.continue_())
    pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("dialog", lambda d: d.accept())
    # questionnaires des pages habilitation
    for f in sorted(glob.glob("habilitation-electrique/**/index.html", recursive=True)):
        if 'class="card quiz"' not in open(f).read(): continue
        u = "/" + f[:-len("index.html")]; pg.goto(BASE + u); errs.clear()
        n = pg.locator(".quiz").count()
        for k in range(n): pg.click(f'.qopt[data-q="{k}"][data-ok="1"]')
        sc = pg.inner_text("#score")
        if errs or f"{n} / {n}" not in sc or pg.locator(".qex[hidden]").count(): bad.append(f"{u} quiz : {sc} {errs[:1]}")
    # QCM : chaque thème
    pg.goto(BASE + "/qcm-habilitation-electrique/")
    themes = pg.eval_on_selector_all("#qt option", "o => o.map(x => x.value)")
    for t in themes:
        pg.goto(BASE + "/qcm-habilitation-electrique/"); errs.clear()
        pg.select_option("#qt", t); pg.select_option("#qn", "999"); pg.click("#qgo")
        n = pg.locator("#qbox .quiz").count()
        for k in range(n): pg.click(f'#qbox .qopt[data-k="{k}"][data-j="0"]')
        pg.click("#qend"); res = pg.inner_text("#qcm-res")
        m = re.search(r"(\d+) / (\d+)", res)
        if errs or not m or int(m.group(2)) != n or n == 0 or pg.locator(".corr li").count() != n: bad.append(f"QCM {t} : {n} questions, résultat {m.group(0) if m else None} {errs[:1]}")
    # calculateurs : un résultat s'affiche sans message d'erreur
    for f in sorted(glob.glob("calculateurs/*/index.html")) + sorted(glob.glob("en/calculators/*/index.html")) + ["calculateur-cout-panne/index.html", "en/downtime-cost-calculator/index.html"]:
        u = "/" + f[:-len("index.html")]; pg.goto(BASE + u); errs.clear(); pg.wait_for_timeout(150)
        out = pg.evaluate("(document.getElementById('out')||document.getElementById('tot')||{}).innerText||''")
        if errs or not out.strip() or "Vérifiez" in out or "Check the values" in out or "NaN" in out or "Infinity" in out: bad.append(f"{u} calculateur : « {out[:80]} » {errs[:1]}")
    # calculateurs : une case vide, un zéro ou une valeur absurde ne donnent jamais un résultat absurde
    for f in sorted(glob.glob("calculateurs/*/index.html")) + sorted(glob.glob("en/calculators/*/index.html")):
        u = "/" + f[:-len("index.html")]; pg.goto(BASE + u); errs.clear()
        ct = pg.evaluate("""()=>{const L=c=>{const m=c.match(/[\\d.]+/g).slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*m[0]+.7152*m[1]+.0722*m[2]};
            return Math.min(21,...[...document.querySelectorAll('form.card select,form.card input')].map(e=>{const s=getComputedStyle(e),a=L(s.color),b=L(s.backgroundColor);return (Math.max(a,b)+.05)/(Math.min(a,b)+.05)}))}""")
        if ct < 4.5: bad.append(f"{u} : texte peu lisible dans un champ (contraste {ct:.1f})")
        for h in pg.eval_on_selector_all("form.card select", "o => o.map(e => e.offsetHeight)"):
            if h < 44: bad.append(f"{u} : liste déroulante trop petite pour le doigt ({h} px)")
        for i in pg.eval_on_selector_all("form.card input[type=number]", "o => o.map(x => x.id)"):
            ini = pg.input_value("#" + i)
            for val in ["", "0", "-5", "99999"]:
                pg.fill("#" + i, val); out = pg.inner_text("#out")
                if errs or not out.strip() or re.search(r"NaN|∞|Infinity|≈ -", out) or (val == "" and 'class="res"' in pg.inner_html("#out")): bad.append(f"{u} {i}={val!r} : « {out[:70]} » {errs[:1]}")
            pg.fill("#" + i, ini)
    # accueil : l'exemple fictif s'efface dès que le visiteur choisit sa machine ou coche un signe
    pg.goto(BASE + "/"); errs.clear()
    pg.click('#machines .chip[data-k="pump"]')
    if pg.locator("#syms input:checked").count() or pg.is_checked("#salt"): bad.append("accueil : signes de l'exemple encore cochés après le choix de la machine")
    pg.goto(BASE + "/"); pg.check("#s-leak")
    if pg.locator("#syms input:checked").count() != 1: bad.append("accueil : signes de l'exemple mélangés à ceux du visiteur")
    if errs: bad.append(f"accueil erreurs JS {errs[:1]}")
    # assistant « Trouver ma panne » : chaque équipement, chaque symptôme, danger oui/non, recherche, lien direct
    pg.goto(BASE + "/trouver-ma-panne/"); errs.clear(); vus = set()
    fams = pg.eval_on_selector_all("#tsteps [data-f]", "o => o.map(x => x.dataset.f)")
    for fk in fams:
        pg.click(f'#tsteps [data-f="{fk}"]')
        for sl in pg.eval_on_selector_all("#tsteps [data-s]", "o => o.map(x => x.dataset.s)"):
            pg.click(f'#tsteps [data-s="{sl}"]'); pg.click('#tsteps [data-d="non"]')
            href = pg.get_attribute("#tres a.btn", "href")
            if href != f"/fiches/{sl}/" or not os.path.exists(f"fiches/{sl}/index.html"): bad.append(f"assistant {fk}/{sl} : lien {href}")
            vus.add(sl)
        pg.click('#tsteps [data-d="oui"]')
        if not pg.locator(".tstop").count(): bad.append(f"assistant {fk} : pas d’alerte danger")
    if len(vus) != len(glob.glob("fiches/*/index.html")): bad.append(f"assistant : {len(vus)} fiches atteignables")
    for mot in ["chauffe", "pompe fuit", "disjoncte", "givre"]:
        pg.fill("#tq", mot)
        if not pg.locator("#tqr a[data-s]").count(): bad.append(f"assistant recherche « {mot} » : aucun résultat")
    pg.goto(BASE + "/trouver-ma-panne/#f=cavitation-pompe"); pg.reload()
    if not pg.locator('#tsteps [data-s="cavitation-pompe"][aria-pressed="true"]').count(): bad.append("assistant : lien direct #f= inopérant")
    if errs: bad.append(f"assistant erreurs JS {errs[:1]}")
    b.close()
for x in bad: print("PROBLÈME", x)
print(f"{len(bad)} problème(s) sur les parties interactives"); sys.exit(1 if bad else 0)
