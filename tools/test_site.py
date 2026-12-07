"""Tests Playwright du site (à lancer depuis la racine : python tools/test_site.py).

Pour chaque largeur (1440, 768, 390) et chaque thème (clair, sombre) :
toutes les vues, tous les outils interactifs, le module QCM de bout en bout ;
aucune erreur JS, aucun débordement horizontal. Captures dans work/test/.
"""
import json
import os
import subprocess
import sys
import time

from playwright.sync_api import sync_playwright
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'work', 'test')
os.makedirs(OUT, exist_ok=True)
QCM = json.load(open(os.path.join(ROOT, 'qcm.json'), encoding='utf-8'))
QBY = {q['n']: q for q in QCM['questions']}
DATA = json.load(open(Path(__file__).resolve().parent / 'content/data.json', encoding='utf-8'))
VIEWS = ['accueil'] + [f'f{n}' for n in range(1, 10)] + ['qcm', 'cartes', 'vraifaux']
fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)
        print('  ÉCHEC :', msg)


def overflow(pg):
    return pg.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')


def run(pw, base, w, theme):
    tag = f'{w}-{theme}'
    print(f'== {tag}')
    ctx = pw.chromium.launch().new_context(viewport={'width': w, 'height': 900}, color_scheme=theme,
                                           has_touch=w < 800)
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' else None)
    pg.on('requestfailed', lambda r: errs.append('requestfailed: ' + r.url) if 'fonts.g' not in r.url else None)
    pg.goto(base + '#accueil')
    pg.wait_for_timeout(1200)
    # toutes les vues
    for v in VIEWS:
        pg.evaluate(f'location.hash="{v}"')
        pg.wait_for_timeout(350)
        check(pg.locator(f'#{v}').is_visible(), f'{tag} vue {v} invisible')
        check(pg.locator('.view:not([hidden])').count() == 1, f'{tag} {v} : plusieurs vues visibles')
        ov = overflow(pg)
        check(ov <= 0, f'{tag} débordement horizontal {ov}px sur {v}')
        # débordement d'un élément (hors zones défilantes prévues)
        wide = pg.evaluate('''()=>{const W=document.documentElement.clientWidth;return [...document.querySelectorAll('.view:not([hidden]) *')].filter(e=>{if(e.closest('.mapscroll,.tw,.frise,.res'))return false;const r=e.getBoundingClientRect();return r.width>0&&r.right>W+1}).slice(0,3).map(e=>e.tagName+'.'+e.className)}''')
        check(not wide, f'{tag} éléments qui dépassent sur {v} : {wide}')
        pg.screenshot(path=os.path.join(OUT, f'{v}_{tag}.png'))
    # thème : bouton
    pg.evaluate('location.hash="accueil"')
    t0 = pg.evaluate('document.documentElement.dataset.theme||"auto"')
    pg.click('#themeBtn')
    t1 = pg.evaluate('document.documentElement.dataset.theme||"auto"')
    check(t0 != t1, f'{tag} le bouton thème ne change rien')
    pg.click('#themeBtn'); pg.click('#themeBtn')
    check(pg.evaluate('document.documentElement.dataset.theme||"auto"') == t0, f'{tag} cycle de thème incomplet')
    # carte : survol + agrandir
    if w >= 800:
        pg.hover('#sheet a.node[data-k="ova"]')
        check(pg.locator('#sheet svg.hl').count() == 1 and pg.locator('#sheet a.node.on').count() >= 5, f'{tag} surbrillance de la carte')
    pg.click('#bigBtn'); check(pg.locator('#sheet.big').count() == 1, f'{tag} agrandir la carte')
    pg.keyboard.press('Escape'); check(pg.locator('#sheet.big').count() == 0, f'{tag} fermer la carte')
    # maîtrisée + progression
    pg.evaluate('location.hash="f3"'); pg.wait_for_timeout(200)
    pg.click('#f3 .done')
    check(pg.locator('[data-progtxt]').first.text_content().startswith('1'), f'{tag} progression non mise à jour')
    # curseur du cycle
    pg.evaluate('location.hash="f4"'); pg.wait_for_timeout(300)
    pg.evaluate("(()=>{const r=document.querySelector('#cR');r.value=21;r.dispatchEvent(new Event('input'))})()")
    check(pg.text_content('#cDay') == 'J21' and 'Corps jaune' in pg.text_content('#cFacts'), f'{tag} curseur du cycle')
    pg.click('#w-cycle [data-j="13"]'); check(pg.text_content('#cDay') == 'J13', f'{tag} bouton Pic de LH')
    pg.click('#cPlay'); pg.wait_for_timeout(1000); pg.click('#cPlay')
    check(pg.text_content('#cDay') != 'J13', f'{tag} lecture du cycle')
    # méiose
    pg.evaluate('location.hash="f1"'); pg.wait_for_timeout(300)
    pg.click('#mNext'); pg.click('#mNext')
    check('Spermatocytes II' in pg.text_content('#mFacts'), f'{tag} méiose mâle étape 3')
    pg.click('#mF'); pg.click('#mSteps [data-i="3"]')
    check('Ovotide' in pg.text_content('#mFacts'), f'{tag} méiose femelle étape 4')
    # fécondation
    pg.evaluate('location.hash="f5"'); pg.wait_for_timeout(300)
    for _ in range(7):
        pg.click('#fNext')
    check('Caryogamie' in pg.text_content('#fTitle'), f'{tag} fécondation étape 8')
    check(pg.evaluate("(()=>{const i=document.querySelector('#fFig img');return i.complete&&i.naturalWidth>0})()"), f'{tag} fécondation : image chargée')
    # frises
    check(pg.locator('.frise li').count() == 16, f'{tag} frises : {pg.locator(".frise li").count()} étapes')
    # rédaction à trous
    pg.evaluate('location.hash="f2"'); pg.wait_for_timeout(300)
    b = pg.locator('#f2 .trous-btn').first
    b.scroll_into_view_if_needed(); b.click()
    inp = pg.locator('#f2 .bac.holes input').first
    check(inp.count() == 1, f'{tag} pas de trous')
    if inp.count():
        inp.fill(inp.get_attribute('data-a'))
        pg.locator('#f2 .bac.holes .chk').click()
        check(pg.locator('#f2 .bac.holes input.ok').count() >= 1, f'{tag} correction des trous')
        b.click()
    # légendes en quiz
    pg.evaluate('location.hash="f8"'); pg.wait_for_timeout(300)
    q = pg.locator('#f8 .lq', has_text='Quiz').first
    q.scroll_into_view_if_needed(); q.click()
    li = pg.locator('#f8 .legend input').first
    li.fill(li.get_attribute('data-a'))
    pg.locator('#f8 .lq', has_text='Vérifier').first.click()
    check('/' in pg.locator('#f8 .lscore').first.text_content(), f'{tag} quiz des légendes')
    # glossaire
    check(pg.locator('.fiche .g').count() > 20, f'{tag} glossaire : {pg.locator(".fiche .g").count()} termes')
    # mode révision
    pg.click('#revBtn')
    check(pg.evaluate('document.body.classList.contains("revise")'), f'{tag} mode révision')
    r = pg.locator('#f8 .rv:visible').first
    if r.count():
        r.click(); check('shown' in (r.get_attribute('class') or ''), f'{tag} révéler un flou')
    pg.click('#revBtn')
    # recherche
    pg.fill('#q', 'inhibine'); pg.wait_for_timeout(150)
    check(pg.locator('#res [data-i]').count() > 0, f'{tag} recherche sans résultat')
    pg.locator('#res [data-i]').first.click(); pg.wait_for_timeout(200)
    check(pg.evaluate('/^#f\\d$/.test(location.hash)'), f'{tag} résultat de recherche ne mène pas à une fiche')
    # sommaire de fiche
    pg.evaluate('location.hash="f4"'); pg.wait_for_timeout(200)
    if w >= 1300:
        pg.locator('#f4 .toc a').nth(1).click()
    else:
        pg.locator('#f4 details.toc-m summary').click(); pg.locator('#f4 details.toc-m a').nth(1).click()
    pg.wait_for_timeout(200)
    check(pg.evaluate('location.hash.startsWith("#f4-")') and pg.locator('#f4').is_visible(), f'{tag} sommaire de fiche')
    # cartes-mémoire
    pg.evaluate('location.hash="cartes"'); pg.wait_for_timeout(200)
    pg.click('#fcF'); pg.click('#fcN')
    check(pg.text_content('#fcStats').find('1') >= 0 and pg.locator('#fcF').count() == 1, f'{tag} cartes-mémoire')
    pg.click('#fcFil [data-ch="gen"]'); pg.wait_for_timeout(100)
    ngen = int(pg.text_content('#fcStats span:first-child').split('/')[1])
    want = sum(1 for c in DATA['cards'] if c.get('ch', 'gen' if c['f'] == 7 else 'rep') == 'gen')
    check(ngen == want and pg.locator('#fcFil [data-th="2"]').count() == 0, f'{tag} cartes : chapitre génétique ({ngen}/{want})')
    pg.click('#fcFil [data-ch="all"]'); pg.click('#fcFil [data-th="4"]'); pg.wait_for_timeout(100)
    n4 = int(pg.text_content('#fcStats span:first-child').split('/')[1])
    check(n4 == sum(1 for c in DATA['cards'] if c['f'] == 4) and 'Fiche 4' in pg.text_content('#fc'), f'{tag} cartes : thème 4 ({n4})')
    pg.click('#fcFil [data-r]'); pg.wait_for_timeout(100)
    check(pg.locator('#fc').count() == 1, f'{tag} cartes : filtre à revoir')
    pg.click('#fcFil [data-r]'); pg.click('#fcFil [data-th="0"]')
    # vrai / faux complet
    pg.evaluate('location.hash="vraifaux"'); pg.wait_for_timeout(200)
    nvf = pg.evaluate('DATA.vf.length')
    for _ in range(nvf):
        pg.locator('#vfRow [data-v]').first.click(); pg.click('#vfN')
    check(f'/ {nvf}' in pg.text_content('#vf'), f'{tag} vrai/faux : pas de score final')
    pg.click('#vfFil [data-ch="gen"]'); pg.wait_for_timeout(100)
    ng = sum(1 for v in DATA['vf'] if v['f'] == 7)
    for _ in range(ng):
        pg.locator('#vfRow [data-v]').first.click(); pg.click('#vfN')
    check(f'/ {ng}' in pg.text_content('#vf'), f'{tag} vrai/faux : chapitre génétique ({ng})')
    pg.click('#vfFil [data-ch="all"]')
    # arbres généalogiques : chaque arbre résolu avec la clé doit donner 5 / 5
    pg.evaluate('location.hash="arbres"'); pg.wait_for_timeout(200)
    for k, pd in enumerate(pg.evaluate('DATA.peds')):
        pg.click(f'[data-pi="{k}"]')
        for h in ('RA', 'DA', 'RX', 'DX', 'Y'):
            pg.click(f'#pedApp [data-h="{h}"][data-v="{"p" if pd["r"][h]["ok"] else "r"}"]')
        pg.click('#pedCheck')
        check('5 / 5' in pg.text_content('#pedApp .fb'), f'{tag} arbre {k + 1} : la clé ne donne pas 5 / 5')
        check(pg.locator('#pedApp .phl').count() > 0, f'{tag} arbre {k + 1} : aucun contre-exemple entouré')
    check(pg.evaluate('document.documentElement.scrollWidth - innerWidth') <= 1, f'{tag} arbres : débordement')
    # électrophorèse : chaque gel résolu avec la clé, sans case rouge
    pg.evaluate('location.hash="electro"'); pg.wait_for_timeout(200)
    for k, e in enumerate(pg.evaluate('DATA.electro')):
        pg.click(f'[data-ei="{k}"]')
        for st in ('allele', 'dom', 'loc', 'fetus'):
            if st in e['ans']:
                pg.click(f'#elApp [data-es="{e["ans"][st]}"]'); pg.click('#elStep')
        for j, g in enumerate(e['geno']):
            b = pg.locator(f'#elApp [data-gj="{j}"][data-g="{g}"]')
            if b.count() and b.is_enabled():
                b.click()
        pg.click('#elG')
        check(pg.locator('#elApp .bad').count() == 0, f'{tag} gel {k + 1} : la clé est marquée fausse')
    check(pg.evaluate('document.documentElement.scrollWidth - innerWidth') <= 1, f'{tag} électrophorèse : débordement')
    # veille du DS
    pg.evaluate('location.hash="veille"'); pg.wait_for_timeout(200)
    check(pg.locator('#veille .a4').count() == 2 and pg.locator('#veille').is_visible(), f'{tag} veille du DS')
    check(pg.evaluate('document.documentElement.scrollWidth - innerWidth') <= 1, f'{tag} veille : débordement')
    # téléphone : tiroir + glisser
    if w < 1100:
        pg.evaluate('location.hash="f2"'); pg.wait_for_timeout(200)
        pg.click('#tabF'); check(pg.locator('#drawer').is_visible(), f'{tag} tiroir des fiches')
        pg.locator('#drawer a[href="#f5"]').click(); pg.wait_for_timeout(200)
        check(pg.evaluate('location.hash') == '#f5' and not pg.locator('#drawer').is_visible(), f'{tag} navigation par le tiroir')
        pg.evaluate('''()=>{const s=document.querySelector('#f5 .fbody p');const T=(x)=>new Touch({identifier:1,target:s,clientX:x,clientY:300});
          s.dispatchEvent(new TouchEvent('touchstart',{bubbles:true,touches:[T(300)],changedTouches:[T(300)]}));
          s.dispatchEvent(new TouchEvent('touchend',{bubbles:true,touches:[],changedTouches:[T(120)]}));}''')
        pg.wait_for_timeout(200)
        check(pg.evaluate('location.hash') == '#f6', f'{tag} glisser vers la fiche suivante')
    # --- module QCM de bout en bout ---
    pg.evaluate('location.hash="qcm"'); pg.wait_for_timeout(800)
    pg.locator('label.chip:has(input[value="2.2"])').click()
    pg.locator('.seg label:has(input[value="10"])').click()
    pg.click('#qGo'); pg.wait_for_timeout(300)
    expected_ok, wrong_ns, imgs_seen = 0, [], 0
    for i in range(10):
        n = int(pg.locator('.qsrc .qn').text_content().split()[-1])
        q = QBY[n]
        check(q['theme'] == '2.2', f'{tag} QCM {n} hors thème')
        check(f"Bac {q['year']}" in pg.text_content('.qsrc'), f'{tag} source QCM {n}')
        if q['imgs']:
            pg.wait_for_function('()=>[...document.querySelectorAll(".qfig img")].every(i=>i.complete)', timeout=5000)
            ok_img = pg.evaluate('[...document.querySelectorAll(".qfig img")].every(i=>i.naturalWidth>0)')
            check(ok_img, f'{tag} image QCM {n} non chargée'); imgs_seen += 1
        check(pg.locator('#qVal').is_disabled(), f'{tag} Valider actif sans réponse')
        letters = q['answer'] if i % 3 else ('A' if q['answer'] != 'A' else 'B')
        for L in letters:
            if w >= 800 and i % 2:
                pg.keyboard.press(L.lower())
            else:
                pg.locator(f'.prop:has(input[value="{L}"])').click()
        pg.click('#qVal')
        good = letters == q['answer']
        expected_ok += good
        if not good:
            wrong_ns.append(n)
        check(pg.locator('.prop.right, .prop.missed').count() == len(q['answer']), f'{tag} correction QCM {n}')
        check(('Juste' in pg.text_content('.verdict')) == good, f'{tag} verdict QCM {n}')
        check(pg.locator('.expl .blk').count() >= 1 and q['expl'][:20] in pg.text_content('.expl'), f'{tag} explication QCM {n}')
        if q.get('pieges'):
            check(pg.locator('.expl .blk.pg').count() == 1, f'{tag} pièges QCM {n}')
        if i == 0:
            pg.screenshot(path=os.path.join(OUT, f'qcm_corrige_{tag}.png'), full_page=True)
            check(overflow(pg) <= 0, f'{tag} débordement sur la correction QCM')
        pg.click('#qNext'); pg.wait_for_timeout(120)
    txt = pg.text_content('#qcmApp')
    check(f'{expected_ok} / 10' in txt, f'{tag} score final attendu {expected_ok} / 10')
    check(pg.locator('.misslist > li').count() == len(wrong_ns), f'{tag} liste des erreurs')
    check(' s ' in txt or 'min' in txt, f'{tag} temps passé absent')
    pg.screenshot(path=os.path.join(OUT, f'qcm_fin_{tag}.png'), full_page=True)
    errs_ls = pg.evaluate('localStorage.getItem("svt-qcm-err")')
    check(set(map(int, errs_ls.split(','))) == set(wrong_ns), f'{tag} erreurs enregistrées {errs_ls} vs {wrong_ns}')
    # séance « Mes erreurs » : tout juste -> la pile se vide
    pg.click('#qErrGo'); pg.wait_for_timeout(200)
    for _ in range(len(wrong_ns)):
        n = int(pg.locator('.qsrc .qn').text_content().split()[-1])
        check(n in wrong_ns, f'{tag} « Mes erreurs » propose QCM {n}')
        for L in QBY[n]['answer']:
            pg.locator(f'.prop:has(input[value="{L}"])').click()
        pg.click('#qVal'); pg.click('#qNext'); pg.wait_for_timeout(100)
    check(not pg.evaluate('localStorage.getItem("svt-qcm-err")'), f'{tag} « Mes erreurs » non vidée')
    pg.click('#qBack')
    check(pg.locator('label.chip:has(input[value="err"]) input').is_disabled(), f'{tag} « Mes erreurs » devrait être désactivé')
    # persistance après rechargement
    pg.reload(); pg.wait_for_timeout(800)
    check(pg.locator('[data-progtxt]').first.text_content().startswith('1'), f'{tag} progression perdue au rechargement')
    print(f'  {imgs_seen} QCM avec document vues')
    check(not errs, f'{tag} erreurs JS/réseau : {errs}')
    ctx.close()


def main():
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8766', '--bind', '127.0.0.1'], cwd=ROOT,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    try:
        with sync_playwright() as pw:
            for w in (1440, 768, 390):
                for th in ('light', 'dark'):
                    run(pw, 'http://127.0.0.1:8766/index.html', w, th)
            # ouverture directe du fichier (sans serveur) : QCM via qcm.js
            pg = pw.chromium.launch().new_page()
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file:///' + os.path.join(ROOT, 'index.html').replace('\\', '/') + '#qcm')
            pg.wait_for_timeout(1500)
            check(pg.locator('#qGo').count() == 1, 'file:// : le module QCM ne charge pas')
            check(not errs, f'file:// erreurs {errs}')
    finally:
        srv.terminate()
    # toutes les images de qcm.json existent
    for q in QCM['questions']:
        for im in q['imgs']:
            check(os.path.exists(os.path.join(ROOT, im['src'])), f'image manquante {im["src"]}')
    print('\nRÉSULTAT :', 'OK, aucun échec' if not fails else f'{len(fails)} échec(s)')
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()
