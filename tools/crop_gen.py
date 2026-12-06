"""Recadre les figures du livre « Génétique humaine » en WebP (gen-img/).

Usage : python tools/crop_gen.py sources/SVT_Genetique_humaine_Ben_Kridis.pdf

Les rectangles (en points PDF, page numérotée à partir de 1) sont dans
tools/content/gen_figs.json ; ils ont été repérés d'après les légendes « Fig. »
puis ajustés à l'œil sur une planche contact.
"""
import json, sys
from pathlib import Path
import pymupdf
from PIL import Image

R = Path(__file__).resolve().parent.parent
meta = R / 'tools/content/gen_figs.json'
figs = json.load(open(meta, encoding='utf-8'))
doc = pymupdf.open(sys.argv[1])
(R / 'gen-img').mkdir(exist_ok=True)
for f in figs:
    pix = doc[f['page'] - 1].get_pixmap(dpi=200, clip=pymupdf.Rect(f['rect']))
    im = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    f['src'] = 'gen-img/fig' + f['id'].replace('.', '-').lower() + '.webp'
    f['w'], f['h'] = im.size
    im.save(R / f['src'], 'WEBP', quality=82, method=6)
json.dump(figs, open(meta, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(figs), 'figures')
