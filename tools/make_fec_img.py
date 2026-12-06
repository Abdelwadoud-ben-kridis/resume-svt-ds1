"""Images du widget « La fécondation en 8 images » (fiche 5) → fec-img/*.webp

Sources (Wikimedia Commons, licences libres ; crédits repris sous chaque image) :
  1  Blausen 0404 Fertilization.png      BruceBlaus, CC BY 3.0
  2-4 2901 Sperm Fertilization.jpg        OpenStax Anatomy & Physiology, CC BY 3.0
  6,8 Gray8.png                           H. V. Carter (Gray's Anatomy, d'après Sobotta), domaine public
  7  Эмбрион человека первые сутки развития.png   NinaSes, CC BY-SA 4.0
  5  schéma redessiné pour ce site (tools/content/fec5.svg)
Les étiquettes anglaises sont effacées et remplacées par des étiquettes françaises.

Usage : python tools/make_fec_img.py   (télécharge les originaux dans sources/fec/ s'ils manquent)
"""
import json
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path(__file__).resolve().parent.parent
SRC = R / 'sources' / 'fec'
OUT = R / 'fec-img'
UA = {'User-Agent': 'SVTRevisionSite/1.0 (student study site; python-urllib)'}
FILES = {
    'blausen.png': 'https://upload.wikimedia.org/wikipedia/commons/7/79/Blausen_0404_Fertilization.png',
    'openstax.jpg': 'https://upload.wikimedia.org/wikipedia/commons/6/60/2901_Sperm_Fertilization.jpg',
    'gray8.png': 'https://upload.wikimedia.org/wikipedia/commons/b/b5/Gray8.png',
    'zygote.png': 'https://upload.wikimedia.org/wikipedia/commons/7/77/'
                  '%D0%AD%D0%BC%D0%B1%D1%80%D0%B8%D0%BE%D0%BD_%D1%87%D0%B5%D0%BB%D0%BE%D0%B2%D0%B5%D0%BA%D0%B0_'
                  '%D0%BF%D0%B5%D1%80%D0%B2%D1%8B%D0%B5_%D1%81%D1%83%D1%82%D0%BA%D0%B8_%D1%80%D0%B0%D0%B7%D0%B2'
                  '%D0%B8%D1%82%D0%B8%D1%8F.png',
}
CREDITS = {
    1: ('BruceBlaus (Blausen Medical)', 'CC BY 3.0', 'https://commons.wikimedia.org/wiki/File:Blausen_0404_Fertilization.png'),
    2: ('OpenStax, Anatomy & Physiology', 'CC BY 3.0', 'https://commons.wikimedia.org/wiki/File:2901_Sperm_Fertilization.jpg'),
    3: ('OpenStax, Anatomy & Physiology', 'CC BY 3.0', 'https://commons.wikimedia.org/wiki/File:2901_Sperm_Fertilization.jpg'),
    4: ('OpenStax, Anatomy & Physiology', 'CC BY 3.0', 'https://commons.wikimedia.org/wiki/File:2901_Sperm_Fertilization.jpg'),
    5: ('Schéma redessiné pour ce site', '', ''),
    6: ('H. V. Carter, Gray’s Anatomy (ovule de souris, d’après Sobotta)', 'domaine public', 'https://commons.wikimedia.org/wiki/File:Gray8.png'),
    7: ('NinaSes, zygote humain au 1er jour (photo au microscope)', 'CC BY-SA 4.0', 'https://commons.wikimedia.org/wiki/File:%D0%AD%D0%BC%D0%B1%D1%80%D0%B8%D0%BE%D0%BD_%D1%87%D0%B5%D0%BB%D0%BE%D0%B2%D0%B5%D0%BA%D0%B0_%D0%BF%D0%B5%D1%80%D0%B2%D1%8B%D0%B5_%D1%81%D1%83%D1%82%D0%BA%D0%B8_%D1%80%D0%B0%D0%B7%D0%B2%D0%B8%D1%82%D0%B8%D1%8F.png'),
    8: ('H. V. Carter, Gray’s Anatomy (ovule de souris, d’après Sobotta)', 'domaine public', 'https://commons.wikimedia.org/wiki/File:Gray8.png'),
}
FONT = 'C:/Windows/Fonts/segoeui.ttf'
FONTB = 'C:/Windows/Fonts/segoeuib.ttf'


def fetch():
    SRC.mkdir(parents=True, exist_ok=True)
    for name, url in FILES.items():
        p = SRC / name
        if not p.exists():
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA)) as r:
                p.write_bytes(r.read())


def inpaint(im, mask, it=150):
    """Remplit les pixels masqués par la moyenne de leurs voisins connus (itératif)."""
    a = np.asarray(im.convert('RGB')).astype(float)
    mask = mask.copy()
    for _ in range(it):
        if not mask.any():
            break
        known = ~mask
        acc = np.zeros_like(a)
        cnt = np.zeros(mask.shape)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dy == dx == 0:
                    continue
                k = np.roll(np.roll(known, dy, 0), dx, 1)
                acc += np.roll(np.roll(a, dy, 0), dx, 1) * k[..., None]
                cnt += k
        fill = mask & (cnt > 0)
        a[fill] = acc[fill] / cnt[fill][:, None]
        mask &= ~fill
    return Image.fromarray(a.clip(0, 255).astype('uint8'))


def label(d, xy, text, size, bold=False, anchor='la', halo=False, light=False):
    f = ImageFont.truetype(FONTB if bold else FONT, size)
    if light:      # texte blanc cerné de noir, pour les fonds sombres (photo)
        d.text(xy, text, font=f, fill='#fff', anchor=anchor, stroke_width=max(3, size // 8), stroke_fill='#000')
    elif halo:
        d.text(xy, text, font=f, fill='#000', anchor=anchor, stroke_width=max(3, size // 7), stroke_fill='#fff')
    else:
        d.text(xy, text, font=f, fill='#000', anchor=anchor)


def pad(im, l=0, t=0, r=0, b=0):
    out = Image.new('RGB', (im.width + l + r, im.height + t + b), 'white')
    out.paste(im, (l, t))
    return out


def step1(blausen):
    t = 3300 / 960
    im = blausen.convert('RGB').crop(tuple(round(v * t) for v in (493, 65, 775, 272)))
    W, H = im.size
    yy, xx = np.mgrid[0:H, 0:W]
    mask = np.zeros((H, W), bool)
    for k, c, x0 in ((-0.281, 386.5, 578), (0.142, 304.2, 538)):   # traits des étiquettes « Sperm », « Egg »
        mask |= (np.abs(yy - (k * xx + c)) / np.sqrt(1 + k * k) < 8) & (xx >= x0)
    im = inpaint(im, mask).crop((60, 40, 840, 690))
    d = ImageDraw.Draw(im)
    label(d, (395, 596), 'ovocyte II entouré de la corona radiata', 32, True, 'ma', light=True)
    label(d, (395, 18), 'trompe : tiers supérieur', 32, True, 'ma', light=True)
    label(d, (205, 196), 'spermatozoïde', 28, True, 'ma', light=True)
    return im


def openstax(o, box):
    s = 1910 / 960
    return o.convert('RGB').crop(tuple(round(v * s) for v in box))


def step2(o):
    im = openstax(o, (226, 0, 400, 268))
    im = pad(im, r=250)
    d = ImageDraw.Draw(im)
    x0 = im.width - 240
    for (px, py), ty, txt in (((214, 70), 70, 'spermatozoïdes'), ((284, 208), 175, 'corona radiata'),
                              ((279, 250), 255, 'zone pellucide'), ((192, 300), 340, 'ovocyte II')):
        d.line([(px, py), (x0 - 8, ty)], fill='#000', width=3)
        label(d, (x0, ty), txt, 30, anchor='lm')
    return im


def step3(o):
    im = openstax(o, (405, 330, 600, 560))
    im = pad(im, r=230)
    d = ImageDraw.Draw(im)
    x0 = im.width - 222
    d.line([(388, 80), (x0 - 8, 80)], fill='#000', width=3)          # prolonge le trait « Acrosome » d'origine
    label(d, (x0, 80), 'acrosome', 30, anchor='lm')
    return im


def step4(o):
    im = pad(openstax(o, (600, 330, 945, 562)), r=60)
    W, H = im.size
    # efface les étiquettes anglaises : colonne de droite (fond blanc) et « Sperm nucleus » (sur le cytoplasme)
    d = ImageDraw.Draw(im)
    d.rectangle([358, 0, W, H], fill='white')
    m = np.zeros((H, W), bool)
    m[100:190, 96:240] = True
    a = np.asarray(im).mean(2)
    m &= a < 120                                                     # seulement les lettres sombres
    m[5:85, 0:210] |= a[5:85, 0:210] < 175                           # « Acrosome » + son trait (texte lissé)
    m = np.asarray(Image.fromarray((m * 255).astype('uint8')).resize((W, H))) > 0
    from PIL import ImageFilter
    m = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5))) > 0
    im = inpaint(im, m)
    d = ImageDraw.Draw(im)
    for y, txt in ((62, 'cytoplasme de l’ovocyte'), (140, 'membrane plasmique'), (205, 'récepteurs des spz'),
                   (318, 'zone pellucide'), (392, 'corona radiata')):
        label(d, (362, y), txt, 30, anchor='lm')
    label(d, (168, 140), 'noyau du', 28, anchor='ma', halo=True)
    label(d, (168, 170), 'spermatozoïde', 28, anchor='ma', halo=True)
    return im


def step7(z):
    im = z.resize((z.width * 2, z.height * 2), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    d.line([(382, 360), (560, 120)], fill='#000', width=3)
    d.line([(462, 412), (580, 120)], fill='#000', width=3)
    label(d, (560, 106), '2 pronucléi (n + n)', 30, True, 'ma', halo=True)
    d.line([(140, 425), (90, 560)], fill='#000', width=3)
    d.line([(250, 615), (120, 690)], fill='#000', width=3)
    label(d, (24, 600), 'globules', 30, True, 'la', halo=True)
    label(d, (24, 634), 'polaires', 30, True, 'la', halo=True)
    label(d, (640, 740), 'zone pellucide', 28, True, 'ma', halo=True)
    return im


def gray(g, box, erase, labels, scale=3):
    im = g.convert('RGB').crop(box)
    d = ImageDraw.Draw(im)
    for r in erase:
        d.rectangle(r, fill='white')
    im = im.resize((im.width * scale, im.height * scale), Image.LANCZOS)
    im = pad(im, b=10)
    d = ImageDraw.Draw(im)
    for (x, y), txt, anchor in labels:
        label(d, (x, y), txt, 34, anchor=anchor)
    return im


def main():
    fetch()
    OUT.mkdir(exist_ok=True)
    b = Image.open(SRC / 'blausen.png')
    o = Image.open(SRC / 'openstax.jpg')
    g = Image.open(SRC / 'gray8.png')
    z = Image.open(SRC / 'zygote.png').convert('RGB')
    imgs = {
        1: step1(b),
        2: step2(o),
        3: step3(o),
        4: step4(o),
        # panneau 1 de Gray : globules polaires + pronucléi encore petits ; coordonnées dans Gray8.png
        6: gray(g, (0, 8, 235, 132), [(40, 4, 136, 22), (14, 30, 116, 48), (24, 68, 116, 86)],
                [((300, 30), 'globules polaires', 'rm'), ((300, 112), 'pronucléus femelle', 'rm'),
                 ((300, 226), 'pronucléus mâle', 'rm')]),
        7: step7(z),
        # panneau 4 : pronucléi en fusion
        8: gray(g, (262, 140, 492, 292), [(134, 74, 230, 96), (172, 12, 192, 28)],
                [((418, 240), 'pronucléi qui', 'lm'), ((418, 276), 'fusionnent', 'lm')]),
    }
    meta = {}
    for n, im in imgs.items():
        im.thumbnail((900, 900), Image.LANCZOS)
        name = f'fec{n}.webp'
        im.save(OUT / name, 'WEBP', quality=84, method=6)
        meta[n] = {'src': f'fec-img/{name}', 'w': im.width, 'h': im.height}
    meta[5] = {'src': 'fec-img/fec5.svg', 'w': 900, 'h': 620}
    (OUT / 'fec5.svg').write_text((R / 'tools/content/fec5.svg').read_text(encoding='utf-8'), encoding='utf-8')
    for n, (who, lic, url) in CREDITS.items():
        meta[n].update(credit=who, license=lic, url=url)
    (R / 'tools/content/fec_imgs.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(meta), 'images')


if __name__ == '__main__':
    main()
