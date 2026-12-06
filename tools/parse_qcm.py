"""Construit qcm.json et qcm-img/ à partir des deux tomes de QCM (PDF).

Usage : python tools/parse_qcm.py [dossier_sources] [dossier_sortie]

Pourquoi PyMuPDF et pas pdfplumber : plusieurs pages du Tome I ont été
corrigées par collage de fragments découpés (chemins de détourage). pdfplumber
lit aussi le texte masqué ; PyMuPDF avec TEXT_CLIP ne garde que le texte visible.

Mise en page : deux colonnes, marges alternées (recto/verso) : la colonne
gauche commence à x = 26 ou 57 pt (Tome I) / 37 ou 57 pt (Tome II), la colonne
droite ~258 pt plus loin. C'était le bug du premier parseur (colonnes fixes
50–305 / 305–570 : tout le texte des pages à marge 26 était perdu ou mélangé).
"""
import io
import json
import os
import re
import sys

import pymupdf
from PIL import Image

SRC = sys.argv[1] if len(sys.argv) > 1 else 'sources'
OUT = sys.argv[2] if len(sys.argv) > 2 else '.'
T1 = os.path.join(SRC, 'Collection_QCM_SVT_-_Tome_I_Exercices.pdf')
T2 = os.path.join(SRC, 'Collection_QCM_SVT_-_Tome_II_Corriges.pdf')

KEEP = list(range(1, 252)) + list(range(263, 333))
THEMES = [
    ('1.1', 'Appareil génital et gamétogenèse', 1, 65),
    ('1.2', 'Cycle sexuel féminin et régulation hormonale', 66, 124),
    ('1.3', 'Fonction testiculaire et sa régulation', 125, 186),
    ('1.4', 'Fécondation, nidation, grossesse et placenta', 187, 230),
    ('1.5', 'Maîtrise de la procréation', 231, 251),
    ('2.1', 'Méiose et brassage génétique', 263, 276),
    ('2.2', 'Anomalies chromosomiques et caryotype', 277, 305),
    ('2.3', 'Transmission des caractères héréditaires chez l\'Homme', 306, 332),
]
FLAGS = pymupdf.TEXT_CLIP | pymupdf.TEXT_MEDIABOX_CLIP | pymupdf.TEXT_PRESERVE_IMAGES
HY = '‐'  # trait d'union de coupure utilisé dans le Tome II


def is_bold(s):
    return bool(s['flags'] & 16) or 'Bold' in s['font']


def page_items(page, top_min=28, top_max=812):
    """Lignes (par colonne) et images visibles d'une page, triées colonne puis y."""
    D = page.get_text('dict', flags=FLAGS)
    W, H = page.rect.width, page.rect.height
    spans, imgs = [], []
    for b in D['blocks']:
        x0, y0, x1, y1 = b['bbox']
        if b['type'] == 1:
            if x1 - x0 > 8 and y1 - y0 > 8 and x0 >= 0 and y0 >= 0 and x1 <= W and y1 <= H:
                imgs.append((x0, y0, x1, y1))
            continue
        for l in b['lines']:
            for s in l['spans']:
                if not s['text'].strip():
                    continue
                sx0, sy0, sx1, sy1 = s['bbox']
                if sx0 < 20 or sx0 > 575 or sy0 < top_min or sy0 > top_max:
                    continue
                spans.append(dict(x0=sx0, top=sy0, x1=sx1, bottom=sy1, text=s['text'],
                                  bold=is_bold(s), size=s['size'], font=s['font']))
    if not spans:
        return [], 0, 0
    xs = [s['x0'] for s in spans if s['x0'] < 70]
    m = 57 if not xs or min(xs) > 50 else min(xs)
    split = m + 250
    imgs = sorted(set((round(a, 1), round(b, 1), round(c, 1), round(d, 1)) for a, b, c, d in imgs))
    items = []
    for ci in (0, 1):
        cs = sorted([s for s in spans if (s['x0'] < split) == (ci == 0)], key=lambda s: (s['top'], s['x0']))
        L = []
        for s in cs:
            if L and abs(L[-1]['top'] - s['top']) < 4:
                L[-1]['spans'].append(s)
                L[-1]['top'] = min(L[-1]['top'], s['top'])
            else:
                L.append({'top': s['top'], 'spans': [s]})
        for l in L:
            l['spans'].sort(key=lambda s: s['x0'])
            l.update(kind='line', col=ci, x0=l['spans'][0]['x0'], x1=max(s['x1'] for s in l['spans']),
                     bottom=max(s['bottom'] for s in l['spans']),
                     text=' '.join(s['text'].strip() for s in l['spans']))
            items.append(l)
        for im in imgs:
            if (im[0] < split) == (ci == 0):
                items.append(dict(kind='img', col=ci, x0=im[0], top=im[1], x1=im[2], bottom=im[3]))
    items.sort(key=lambda it: (it['col'], it['top']))
    return items, m, split


def join_lines(parts):
    out = ''
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if not out:
            out = p
        elif out.endswith(HY):
            out = out[:-1] + p
        elif out.endswith('-') and not out.endswith(' -'):
            out = out + p
        else:
            out = out + ' ' + p
    return re.sub(r'\s+', ' ', out).replace(' ,', ',').strip()


SKIP_RE = [
    re.compile(r'^\d\.\d \S.*QCM'),          # bandeau de sous-chapitre
    re.compile(r'^(\d+ ?· ?)?\d+ questions$'),
    re.compile(r'^\d+ questions'),
    re.compile(r'^Chapitre \d'),
    re.compile(r'^Tome I'),
    re.compile(r'^\d+ QCM · QCM'),
]


def parse_tome1():
    doc = pymupdf.open(T1)
    Q = {}
    cur = None
    banner = False  # bandeau de sous-chapitre (peut tenir sur 2-3 lignes)
    for pi in range(3, 36):
        page = doc[pi]
        items, m, split = page_items(page)
        for it in items:
            if it['kind'] == 'img':
                if cur:
                    it['page'] = pi
                    it['colx'] = (m, split) if it['col'] == 0 else (split, page.rect.width - (m if m < 40 else 26))
                    cur['imgs'].append(it)
                continue
            t = it['text']
            if it['spans'][0]['bold'] and re.match(r'^\d\.\d\s', it['spans'][0]['text'].strip()):
                banner = True
            if banner:
                if 'question' in t:
                    banner = False
                continue
            mh = re.match(r'^QCM (\d+)$', it['spans'][0]['text'].strip())
            if mh and it['spans'][0]['bold']:
                n = int(mh.group(1))
                code = it['spans'][-1]['text'].strip() if len(it['spans']) > 1 else ''
                cur = Q.setdefault(n, dict(n=n, code=code, lines=[], imgs=[], page=pi))
                continue
            if any(r.match(t) for r in SKIP_RE):
                continue
            if cur is None:
                continue
            it['page'] = pi
            cur['lines'].append(it)
    return doc, Q


def build_q(doc, q, imgdir):
    lines = q['lines']
    # 1) ligne source
    src = ''
    if lines and lines[0]['text'].startswith('Bac '):
        src = lines.pop(0)['text']
    if not q['code'] and lines and re.match(r'^SVT-\d{4}', lines[0]['text']):
        q['code'] = lines.pop(0)['text']
    # 2) étiquettes de documents : lignes situées dans la bande verticale d'une image
    figs = []
    for im in q['imgs']:
        box = [im['x0'], im['top'], im['x1'], im['bottom']]
        figs.append(dict(page=im['page'], col=im['col'], box=box, colx=im['colx']))
    label_ids = set()
    changed = True
    while changed:
        changed = False
        for f in figs:
            for i, l in enumerate(lines):
                if i in label_ids or l['page'] != f['page'] or l['col'] != f['col']:
                    continue
                y0, y1 = f['box'][1], f['box'][3]
                if l['top'] >= y0 - 3 and l['bottom'] <= y1 + 3 and not re.match(r'^[A-D]\. ', l['text']):
                    label_ids.add(i)
                    f['box'] = [min(f['box'][0], l['x0']), min(y0, l['top']), max(f['box'][2], l['x1']), max(y1, l['bottom'])]
                    changed = True
    # fusionner les images proches (même page/colonne, écart < 14 pt)
    figs.sort(key=lambda f: (f['page'], f['col'], f['box'][1]))
    merged = []
    for f in figs:
        if merged and merged[-1]['page'] == f['page'] and merged[-1]['col'] == f['col'] and f['box'][1] - merged[-1]['box'][3] < 14:
            b = merged[-1]['box']
            merged[-1]['box'] = [min(b[0], f['box'][0]), min(b[1], f['box'][1]), max(b[2], f['box'][2]), max(b[3], f['box'][3])]
        else:
            merged.append(f)
    text_lines = [l for i, l in enumerate(lines) if i not in label_ids]
    # 3) énoncé / propositions
    stem, props, cur = [], {}, None
    for l in text_lines:
        segs = []  # (lettre|None, texte)
        for s in l['spans']:
            st = s['text'].strip()
            mm = re.match(r'^([A-D])\.$', st)
            if mm and s['bold']:
                segs.append([mm.group(1), ''])
            elif segs:
                segs[-1][1] += ' ' + st
            else:
                segs.append([None, st])
        for letter, txt in segs:
            if letter:
                cur = letter
                props[cur] = [txt]
            elif cur:
                props[cur].append(txt)
            else:
                stem.append(txt)
    # 4) images
    out_imgs = []
    for k, f in enumerate(merged):
        page = doc[f['page']]
        x0, y0, x1, y1 = f['box']
        cx0, cx1 = f['colx']
        x0 = max(cx0 - 2, x0 - 6)
        x1 = min(cx1 + 2, x1 + 6)
        rect = pymupdf.Rect(x0, y0 - 1.5, x1, y1 + 1.5)
        pix = page.get_pixmap(clip=rect, dpi=200)
        im = Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGB')
        name = f"q{q['n']}{'' if k == 0 else '-' + str(k + 1)}.webp"
        im.save(os.path.join(imgdir, name), 'WEBP', quality=80, method=6)
        out_imgs.append(dict(src='qcm-img/' + name, w=im.width, h=im.height))
    msrc = re.match(r'^Bac (\d{4}) · (.+?) · (Session .+)$', src)
    return dict(
        n=q['n'], code=q['code'],
        year=int(msrc.group(1)) if msrc else None,
        section=msrc.group(2) if msrc else '',
        session=msrc.group(3) if msrc else '',
        stem=join_lines(stem),
        props={k: join_lines(v) for k, v in sorted(props.items())},
        imgs=out_imgs,
    )


def parse_tome2():
    doc = pymupdf.open(T2)
    grid = {}
    for pi in range(2, 5):
        for n, a in re.findall(r'(?<!\d)(\d{1,3}) ([A-D]{1,2})(?![A-Za-z])', doc[pi].get_text()):
            grid.setdefault(int(n), a)
    C = {}
    cur = None
    sect = None
    for pi in range(5, 30):
        items, m, split = page_items(doc[pi], top_min=45, top_max=805)
        for it in items:
            if it['kind'] != 'line':
                continue
            sp = it['spans']
            t = it['text']
            mh = re.match(r'^QCM (\d+)$', sp[0]['text'].strip())
            if mh and sp[0]['bold'] and abs(sp[0]['size'] - 9.3) < .3:
                n = int(mh.group(1))
                letters = ''.join(s['text'].strip() for s in sp[1:])
                cur = C.setdefault(n, dict(n=n, letters=letters, expl=[], pieges=[], remarque=[], document=[], meme=''))
                sect = 'expl'
                continue
            if any(abs(x['size'] - 7.5) < .2 for x in sp) or (sp[0]['bold'] and abs(sp[0]['size'] - 9.3) < .3):
                continue  # bandeau de sous-chapitre
            if cur is None or 'Inter-Display' in sp[0]['font'] or 'Inter-Bold' in sp[0]['font'] or sp[0]['size'] < 7.7 and 'Inter' not in sp[0]['font']:
                continue
            first = sp[0]['text'].strip()
            if 'Inter-Semi' in sp[0]['font'] and first in ('PIÈGES', 'REMARQUE', 'DOCUMENT'):
                sect = {'PIÈGES': 'pieges', 'REMARQUE': 'remarque', 'DOCUMENT': 'document'}[first]
                cur[sect].append(' '.join(s['text'].strip() for s in sp[1:]))
                continue
            if 'Italic' in sp[0]['font'] and t.startswith('Même question'):
                cur['meme'] = t
                continue
            cur[sect].append(t)
    for c in C.values():
        for k in ('expl', 'pieges', 'remarque', 'document'):
            c[k] = join_lines(c[k])
    return grid, C


def main():
    imgdir = os.path.join(OUT, 'qcm-img')
    os.makedirs(imgdir, exist_ok=True)
    for f in os.listdir(imgdir):
        if f.endswith('.webp'):
            os.remove(os.path.join(imgdir, f))
    doc, Q = parse_tome1()
    grid, C = parse_tome2()
    out, problems = [], []
    for n in KEEP:
        if n not in Q:
            problems.append(f'QCM {n} absente du Tome I')
            continue
        q = build_q(doc, Q[n], imgdir)
        q['theme'] = next(t[0] for t in THEMES if t[2] <= n <= t[3])
        ans = grid.get(n, '')
        c = C.get(n)
        if not ans:
            problems.append(f'QCM {n} : pas de réponse dans la grille')
        if c and c['letters'] != ans:
            problems.append(f'QCM {n} : grille {ans} / corrigé {c["letters"]}')
        if not c:
            problems.append(f'QCM {n} : pas de corrigé')
        if sorted(q['props']) != ['A', 'B', 'C', 'D'] or not all(q['props'].values()):
            problems.append(f'QCM {n} : propositions {sorted(q["props"])}')
        if not q['stem']:
            problems.append(f'QCM {n} : énoncé vide')
        if not q['year']:
            problems.append(f'QCM {n} : source illisible')
        q['answer'] = ans
        if c:
            q['expl'] = c['expl']
            for k in ('pieges', 'remarque', 'document', 'meme'):
                if c[k]:
                    q[k] = c[k]
        out.append(q)
    data = dict(
        title='QCM du bac — Reproduction humaine et génétique humaine',
        source='Collection complète de QCM SVT, Tomes I et II',
        themes=[dict(id=t[0], name=t[1], first=t[2], last=t[3]) for t in THEMES],
        questions=out,
    )
    with open(os.path.join(OUT, 'qcm.json'), 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print(f'{len(out)} QCM écrites, {sum(1 for q in out if q["imgs"])} avec document, '
          f'{sum(len(q["imgs"]) for q in out)} images')
    print('\n'.join(problems) or 'aucun problème détecté')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()
