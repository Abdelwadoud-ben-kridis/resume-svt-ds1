"""Assemble index.html (page autonome) à partir de tools/content et tools/site.

Usage : python tools/build_site.py   (depuis la racine du dépôt)
Entrées : tools/content/fiche1..9.html, carte.svg, data.json ; tools/site/*
          qcm.json (produit par tools/parse_qcm.py)
Sorties : index.html, qcm.js (copie de qcm.json pour l'ouverture hors ligne)
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(ROOT, 'tools', 'content')
S = os.path.join(ROOT, 'tools', 'site')


# fiche 7 est générée à partir de fiche7.src.html + figures du livre de génétique
subprocess.run([sys.executable, '-I', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_fiche7.py')], check=True)
# les exercices (arbres, électrophorèses) doivent être justes avant toute publication
subprocess.run([sys.executable, '-I', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_train.py')], check=True)


def rd(*p):
    with open(os.path.join(*p), encoding='utf-8') as f:
        return f.read()


# couleur de chaque fiche (version claire : les schémas sont toujours sur fond blanc)
FC = {1: '#4338ca', 2: '#0e7490', 3: '#a16207', 4: '#be185d', 5: '#c2410c',
      6: '#7e22ce', 7: '#a21caf', 8: '#475569', 9: '#b91c1c'}

ICONS = {
    'LOGO': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 3c0 5 8 5 8 9s-8 4-8 9M16 3c0 5-8 5-8 9s8 4 8 9M9 6h6M9 18h6"/></svg>',
    'I_MAP': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="7" height="5" rx="1.5"/><rect x="14" y="3" width="7" height="5" rx="1.5"/><rect x="8.5" y="16" width="7" height="5" rx="1.5"/><path d="M6.5 8v3h11V8M12 11v5"/></svg>',
    'I_FICHES': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/></svg>',
    'I_QCM': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="5" height="5" rx="1"/><path d="M4.5 6.5l1 1 2-2"/><rect x="3" y="14" width="5" height="5" rx="1"/><path d="M11 6.5h10M11 16.5h10"/></svg>',
    'I_CARDS': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="7" width="14" height="12" rx="2"/><path d="M7 4h12a2 2 0 0 1 2 2v10"/></svg>',
    'I_VF': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12l4 4 7-8"/><path d="M15 14l6 6M21 14l-6 6"/></svg>',
    'I_TREE': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="6" height="6" rx="1"/><circle cx="18" cy="6" r="3"/><path d="M9 6h6M12 6v6M6 12h12M6 12v4M18 12v4"/><circle cx="6" cy="19" r="3"/><rect x="15" y="16" width="6" height="6" rx="1"/></svg>',
    'I_GEL': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M6.5 8h3M14.5 8h3M6.5 13h3M14.5 16h3M10 3v18" /></svg>',
    'I_SHEET': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 11h7M9 15h7M9 19h4"/></svg>',
    'I_CYCLE': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8"/><path d="M12 4v3M12 17v3M4 12h3M17 12h3"/><circle cx="12" cy="12" r="2.5"/></svg>',
}


def clean_svg(svg):
    svg = re.sub(r'\s*font-family="[^"]*"', '', svg)
    svg = re.sub(r'\s*font-style="normal"', '', svg)
    for old in ('#1f2d3d', '#111', '#141014'):
        svg = svg.replace(f'"{old}"', '"#000"')
    svg = svg.replace('"#8a94a0"', '"#4b5563"').replace('"#5d5058"', '"#3a3a36"')
    return svg


def recolor_map(svg):
    def node(m):
        n = int(m.group(1))
        body = m.group(2)
        body = re.sub(r'(<rect [^>]*?)stroke="#[0-9a-fA-F]+" stroke-width="[\d.]+"',
                      lambda r: f'{r.group(1)}stroke="{FC[n]}" stroke-width="1.6"', body, count=1)
        body = re.sub(r'(<text [^>]*?)fill="#[0-9a-fA-F]+"([^>]*font-weight="700")', r'\1fill="#000"\2', body, count=1)
        return f'<a href="#f{n}" class="node"{body}</a>'
    svg = re.sub(r'<a href="#f(\d)" class="node"(.*?)</a>', node, svg, flags=re.S)
    return svg.replace('<svg ', '<svg role="img" aria-label="Carte du chapitre : de l’hypothalamus à la génétique" ', 1)


def main():
    data = json.loads(rd(C, 'data.json'))
    data['fec_imgs'] = json.loads(rd(C, 'fec_imgs.json'))
    qcm = json.loads(rd(ROOT, 'qcm.json'))
    data['themes'] = qcm['themes']
    fiches = {f['n']: f for f in data['fiches']}
    order = data['order']
    pos = {n: i + 1 for i, n in enumerate(order)}
    short = {n: f['title'].split(':')[0].strip() for n, f in fiches.items()}

    side = ''.join(
        f'<a class="tab c{n}" href="#f{n}" data-nav="f{n}"><span class="num">{n}</span>'
        f'<span class="lbl">{short[n]}</span><span class="ok" data-ok="{n}"></span></a>' for n in range(1, 10))
    drawer = ''.join(
        f'<a class="tab c{n}" href="#f{n}" data-nav="f{n}"><span class="num">{n}</span>'
        f'<span class="lbl">{fiches[n]["title"]}</span><span class="ok" data-ok="{n}"></span></a>' for n in order)
    home = ''.join(
        f'<a class="icard c{n}" href="#f{n}"><span class="row1"><span class="tag">FICHE {n:02d}</span>'
        f'<span class="tm">étape {pos[n]} · {fiches[n]["minutes"]} min</span><span class="ok okt" data-ok="{n}"></span></span>'
        f'<h3>{fiches[n]["title"]}</h3><span class="ord" aria-hidden="true">{n}</span></a>' for n in order)

    secs = []
    for n in range(1, 10):
        f = fiches[n]
        body = clean_svg(rd(C, f'fiche{n}.html'))
        body = body.replace('<img src="img/', '<img loading="lazy" alt="Schéma à légender" src="img/')
        prev = (f'<a href="#f{n-1}"><small>← Fiche {n-1}</small><b>{short[n-1]}</b></a>' if n > 1
                else '<a href="#accueil"><small>← Accueil</small><b>Carte du chapitre</b></a>')
        nxt = (f'<a class="nx" href="#f{n+1}"><small>Fiche {n+1} →</small><b>{short[n+1]}</b></a>' if n < 9
               else '<a class="nx" href="#qcm"><small>S’entraîner →</small><b>QCM du bac</b></a>')
        secs.append(f'''<section class="view fiche c{n}" id="f{n}" hidden>
<div class="fgrid">
<header class="fhead"><div class="spec"><span class="tagn">Fiche {n:02d}</span><span class="meta">≈ {f["minutes"]} min · étape {pos[n]} sur 9</span></div><h2>{f["title"]}</h2><svg class="ico" viewBox="0 0 64 64" aria-hidden="true">{f["icon"]}</svg><div class="acts"><label class="done"><input type="checkbox" data-f="{n}" id="done{n}"> Maîtrisée</label></div></header>
<article class="fcol"><details class="toc-m"><summary>Dans cette fiche</summary></details><div class="fbody">{body}</div><nav class="pn" aria-label="Fiche précédente ou suivante">{prev}{nxt}</nav><p class="swipehint">← glisse pour changer de fiche →</p></article>
<nav class="toc" aria-label="Dans cette fiche"></nav>
</div>
</section>''')

    page = rd(S, 'template.html')
    rep = {
        'CSS': rd(S, 'style.css'),
        'JS': rd(S, 'app.js'),
        'DATA': json.dumps(data, ensure_ascii=False, separators=(',', ':')),
        'MAP': recolor_map(clean_svg(rd(C, 'carte.svg'))),
        'SIDE_FICHES': side,
        'DRAWER': drawer,
        'VEILLE': rd(C, 'veille.html'),
        'HOME_CARDS': home,
        'FICHES': '\n'.join(secs),
        **ICONS,
    }
    for k, v in rep.items():
        page = page.replace('{{' + k + '}}', v)
    left = re.findall(r'\{\{[A-Z_]+\}\}', page)
    assert not left, left
    with open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(page)
    with open(os.path.join(ROOT, 'qcm.js'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('window.QCM_DATA=' + json.dumps(qcm, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print(f'index.html : {len(page)//1024} Ko')


if __name__ == '__main__':
    main()
