"""Construit tools/content/fiche7.html (génétique humaine) à partir de tools/content/fiche7.src.html
en remplaçant chaque {{F:id}} par la figure recadrée du livre « Génétique humaine » (gen-img/).
Les recadrages sont décrits dans tools/content/gen_figs.json (produit par tools/crop_gen.py)."""
import json,re,sys,html
from pathlib import Path
R=Path(__file__).resolve().parent.parent
figs={f['id']:f for f in json.load(open(R/'tools/content/gen_figs.json',encoding='utf-8'))}
src=(R/'tools/content/fiche7.src.html').read_text(encoding='utf-8')
def cap(c):
    c=re.sub(r'\s*\[[^\]]*\]','',c).strip()
    c=re.sub(r'^(Fig\.|Tab\.) \S+\s*','',c)
    return html.escape(c,quote=False)
def fig(m):
    ids=m.group(1).split(',');cls=m.group(2) or ''
    out=[]
    for i in ids:
        f=figs[i.strip()]
        out.append(f'<figure class="gfig"><button type="button" data-zoom="{f["src"]}" aria-label="Agrandir la figure {f["id"]}"><img src="{f["src"]}" width="{f["w"]}" height="{f["h"]}" alt="{cap(f["cap"])}" loading="lazy"></button><figcaption><b>Fig. {f["id"]}</b> {cap(f["cap"])}</figcaption></figure>')
    return f'<div class="gfigs{(" "+cls) if cls else ""}">'+''.join(out)+'</div>' if len(out)>1 or cls else out[0]
out=re.sub(r'\{\{F:([^}|]+)(?:\|([a-z ]+))?\}\}',fig,src)
out=re.sub(r'>\s+<','><',out).strip()
(R/'tools/content/fiche7.html').write_text(out,encoding='utf-8')
print('fiche7.html',len(out)//1024,'Ko,',len(re.findall('class="gfig"',out)),'figures')
