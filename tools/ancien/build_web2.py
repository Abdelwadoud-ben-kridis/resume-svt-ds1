import re, html as _h, json
import figs
T=["Hypothalamus","Hypophyse antérieure","Testicule (glande mixte)","Ovaire (cyclique)","Spermatogenèse (74 j)","Épididyme","Ovocyte II","Fécondation · tiers sup. de la trompe","4 conditions","Pilule = E2 + P de synthèse","FIVETE","Œuf 2n = 46","Segmentation → nidation J7","Utérus","Trophoblaste → HCG (≈ LH)","Placenta (dès la 11e semaine)","Méiose (DR)","Fécondation","Arbre + électrophorèse","Diagnostic prénatal"]
IDS=["hyt","hyp","tes","ova","spg","epi","ovo","fec","cond","pil","fiv","oeuf","seg","ute","hcg","pla","gmei","gfec","garb","gdpn"]
figs.KEYS=dict(zip(T,IDS))
HREF={"hyt":"#f2","hyp":"#f2","tes":"#f3","ova":"#f4","spg":"#f3","epi":"#f5","ovo":"#f3","fec":"#f5","cond":"#f5","pil":"#f6","fiv":"#f6","oeuf":"#f5","seg":"#f6","ute":"#f4","hcg":"#f6","pla":"#f6","gmei":"#f1","gfec":"#f7","garb":"#f7","gdpn":"#f7"}
figs.HREFS={t:HREF[i] for t,i in zip(T,IDS)}
# exact-title lookup (avoid prefix clash between the two "Fécondation" boxes)
_orig=figs.mbox
def mbox(x,y,w,title,lines,color=figs.INK,tsize=10,lsize=9,href=None):
    return _orig(x,y,w,title,lines,color,tsize,lsize,href=figs.HREFS.get(title))
figs.mbox=mbox

def bac(t,*paras): return '<div class="bac"><div class="t">Rédaction type bac · %s</div>%s<button type="button" class="trous-btn">À trous</button></div>'%(t,"".join(f'<p class="rv">{p}</p>' for p in paras))
def box(t,h,kind="box"): return f'<div class="{kind}"><div class="t">{t}</div>{h}</div>'
def tbl(head,rows):
    wordy=len(head)>=3
    h="".join(f"<th>{c}</th>" for c in head)
    lab=lambda i:_h.escape(re.sub('<[^>]+>','',head[i]),quote=True)
    pie=head==["Faux","Juste"]
    r="".join("<tr>"+"".join(f'<td data-l="{lab(i)}"{" class=rv" if pie and i==1 else ""}>{c}</td>' for i,c in enumerate(row))+"</tr>" for row in rows)
    return f'<div class="tw"><table class="{"stack" if wordy else ""}"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'
def leg(items): return '<div class="legend">'+"".join(f'<div><b>{n}</b><span class="rv" data-a="{_h.escape(re.sub("<[^>]+>","",s),quote=True)}">{s}</span></div>' for n,s in items)+'</div>'
def lien(items): return '<div class="lien"><div class="t">Ce qui relie</div><ul>'+"".join(f"<li>{i}</li>" for i in items)+"</ul></div>"
def R(n): return f'<a class="ref" href="#f{n}">→ fiche {n}</a>'
def fiche(n,title,theme,pb=False): return f'@@F{n}|{theme}|{title}@@'

src=open('build_fiche.py').read()
body=src[src.index('# ================= F1'):src.index('html = f"')]
body=body.replace('file:///home/claude/build/img/','img/').replace('{img}"','{img[:3]}.webp"')
H=[]
exec(body)
H=[x for x in H if not re.fullmatch(r'<div class="th \w+">|</div>',x)]
content="".join(H)
content=content.replace('<figure>','<figure class="paper">').replace('<figure class="wide">','<figure class="paper wide">')

ICON={
1:'<path d="M20 12c8 10 16 30 24 40M44 12c-8 10-16 30-24 40"/><circle cx="32" cy="32" r="3"/>',
2:'<rect x="18" y="6" width="28" height="12" rx="4"/><rect x="18" y="26" width="28" height="12" rx="4"/><path d="M32 18v8M24 38l-10 12M40 38l10 12"/><rect x="4" y="50" width="20" height="10" rx="3"/><rect x="40" y="50" width="20" height="10" rx="3"/>',
3:'<ellipse cx="18" cy="32" rx="9" ry="7"/><path d="M27 32c6 0 6-6 12-6s6 6 12 6 6-6 10-6"/>',
4:'<circle cx="32" cy="32" r="22"/><path d="M32 10v6M32 48v6M10 32h6M48 32h6"/><circle cx="32" cy="32" r="6"/>',
5:'<circle cx="38" cy="36" r="18"/><circle cx="38" cy="36" r="13"/><ellipse cx="12" cy="14" rx="5" ry="4"/><path d="M16 17l8 7"/>',
6:'<path d="M14 54c0-16 8-26 18-26s18 10 18 26"/><circle cx="32" cy="18" r="8"/><path d="M24 40c4 4 12 4 16 0"/>',
7:'<path d="M20 6c0 13 24 13 24 26s-24 13-24 26M44 6c0 13-24 13-24 26s24 13 24 26M22 14h20M22 50h20M26 32h12"/>',
8:'<path d="M8 12h30l18 20-18 20H8z"/><circle cx="20" cy="32" r="4"/>',
9:'<path d="M32 8l26 46H6z"/><path d="M32 26v14M32 46v2"/>'}
TIME={1:10,2:20,3:20,4:25,5:20,6:15,7:25,8:10,9:10}
WID={1:'<div class="widget" id="w-meiose"></div>',3:'<div class="frise" data-frise="ovo"></div>',4:'<div class="widget" id="w-cycle"></div>',5:'<div class="widget" id="w-fec"></div>',6:'<div class="frise" data-frise="gro"></div>',7:'<div class="frise" data-frise="dpn"></div>',8:'<div class="widget" id="w-leg"><p>Clique « Quiz » sur un schéma pour cacher les noms et les écrire toi-même. Le site corrige.</p></div>'}
parts=re.split(r'@@F(\d+)\|(\w+)\|(.*?)@@',content)
secs=[]; titles={}
for i in range(1,len(parts),4):
    n=int(parts[i]); th=parts[i+1]; title=parts[i+2]; chunk=parts[i+3]
    titles[n]=title
    if n in WID:
        li=chunk.find('class="lead"')
        k=chunk.find('</p>',li)+4 if li>=0 else 0
        chunk=chunk[:k]+WID[n]+chunk[k:]
    prev=f'<a href="#f{n-1}">← Fiche {n-1}</a>' if n>1 else '<a href="#accueil">← Carte</a>'
    nxt=f'<a href="#f{n+1}">Fiche {n+1} →</a>' if n<9 else '<a href="#cartes">Cartes-mémoire →</a>'
    secs.append((n,th,title,f'''<section class="view fiche th {th}" id="f{n}" hidden>
<header class="fhead"><svg class="ico" viewBox="0 0 64 64" aria-hidden="true">{ICON[n]}</svg><div class="fht"><p class="fmeta">Fiche {n} · environ {TIME[n]} min</p><h2>{title}</h2></div><label class="done"><input type="checkbox" data-f="{n}" id="done{n}"> Maîtrisée</label></header>
<div class="fbody">{chunk}</div>
<nav class="pn">{prev}{nxt}</nav>
</section>'''))
fichesHTML="".join(s for *_,s in secs)
navf="".join(f'<a href="#f{n}" class="pill {th}" data-nav="f{n}"><span class="n">{n}</span><span class="lbl">{t.split(":")[0]}</span><i data-ok="{n}"></i></a>' for n,th,t,_ in secs)
order=[1,2,4,3,5,6,7,8,9]
homelist="".join(f'<a href="#f{n}" class="{dict((a,b) for a,b,*_ in secs)[n]}"><span class="n">{n}</span><span class="lbl">{titles[n]}</span><span class="tm">{TIME[n]} min</span><i data-ok="{n}"></i></a>' for n in order)

bsrc=open('build.py').read()
qs=bsrc[bsrc.index('Q = ['):bsrc.index(']\n',bsrc.index('Q = ['))+2]
exec(qs)
DEF=[("Définis une hormone.","Substance sécrétée par des cellules endocrines dans le sang, qui agit à distance sur des cellules cibles possédant des récepteurs spécifiques."),
("Qu’est-ce qu’un rétrocontrôle négatif ?","Le taux élevé d’une hormone diminue l’activité de la glande qui la commande : le taux se stabilise."),
("Qu’est-ce qu’un rétrocontrôle positif ?","Le taux élevé d’une hormone augmente l’activité de la glande qui la commande : il provoque un pic."),
("Que signifie « levée du rétrocontrôle » ?","On supprime le frein (castration, ovariectomie, ménopause) : FSH et LH augmentent ; ce n’est pas une stimulation."),
("Pourquoi le testicule est-il une glande mixte ?","Exocrine : spermatozoïdes (tubes séminifères) ; endocrine : testostérone (cellules de Leydig)."),
("Qu’est-ce que la capacitation ?","Acquisition du pouvoir fécondant dans l’épididyme : mobilité + antigène de reconnaissance."),
("Définis une sonde moléculaire.","Séquence de nucléotides marquée radioactivement, complémentaire du gène recherché, qui s’hybride avec lui."),
("Définis une enzyme de restriction.","Enzyme bactérienne qui coupe l’ADN au niveau de séquences précises."),
("Qu’est-ce qu’un mariage consanguin ?","Union de deux individus apparentés ayant au moins un ancêtre commun ; il augmente le risque de maladie récessive."),
("Cellule diploïde / haploïde ?","Diploïde : chromosomes par paires (2n = 46). Haploïde : un chromosome de chaque paire (n = 23)."),
("Rôles de la HCG ?","Sécrétée par le trophoblaste, action voisine de la LH : maintient le corps jaune, qui continue à sécréter E2 + P."),
("Les 3 rôles du placenta ?","Nutritif (échanges), protecteur (anticorps ; barrière imparfaite), endocrine (HCG puis E2 + P dès la 11e semaine).")]
CARDS=[{"q":q,"a":a} for q,a in list(Q)+DEF]
VF=[("Après une castration, la LH augmente car le testicule stimule l’hypophyse.",0,"Faux : la castration lève un rétrocontrôle négatif ; le testicule freinait l’hypophyse."),
("L’ovulation est déclenchée par un pic de LH.",1,"Vrai : le pic de LH (RC + de l’œstradiol) déclenche l’ovulation ≈ 36 h après."),
("L’œstradiol exerce toujours un rétrocontrôle négatif.",0,"Faux : RC (−) à faible dose, RC (+) à forte dose sans progestérone."),
("La progestérone est sécrétée par le corps jaune.",1,"Vrai : par ses cellules lutéiniques, en phase lutéale."),
("FSH et LH agissent directement sur l’utérus.",0,"Faux : CHH → ovaire → utérus ; ce sont E2 et P qui agissent sur l’utérus."),
("Le spermatocyte II possède 23 chromosomes à deux chromatides.",1,"Vrai : haploïde, chromosomes encore doubles."),
("La réduction du nombre de chromosomes a lieu à la division équationnelle.",0,"Faux : elle a lieu à la division réductionnelle (DR)."),
("L’ovocyte expulsé à l’ovulation est bloqué en métaphase II.",1,"Vrai : c’est un ovocyte II, pas un ovule."),
("La capacitation se fait dans l’urètre.",0,"Faux : capacitation dans l’épididyme ; décapacitation dans l’urètre."),
("La réaction corticale assure la monospermie.",1,"Vrai : les enzymes des granules corticaux détruisent les récepteurs de la zone pellucide."),
("Le 1er globule polaire est émis pendant la fécondation.",0,"Faux : le 1er juste avant l’ovulation (fin de DR) ; le 2e à la fécondation."),
("Une ovariectomie à la 13e semaine de grossesse provoque un avortement.",0,"Faux : dès la 11e semaine, le placenta sécrète lui-même E2 + P."),
("L’HCG a une action voisine de celle de la LH.",1,"Vrai : elle maintient le corps jaune gestatif."),
("Un homme sain qui possède deux allèles différents prouve que le gène est autosomal.",1,"Vrai : un homme n’a qu’un X ; deux allèles = deux exemplaires = autosome."),
("La courbe de température permet de prévoir l’ovulation.",0,"Faux : elle la confirme après coup (effet thermogène de P)."),
("La pilule empêche l’ovulation par un rétrocontrôle négatif permanent.",1,"Vrai : pas de croissance folliculaire ni de pic de LH."),
("La trisomie 21 vient d’une non-disjonction pendant la méiose d’un parent.",1,"Vrai : à la DR ou à la DE → gamète à 2 chromosomes 21."),
("L’œuf subit une méiose en descendant la trompe.",0,"Faux : ce sont des mitoses (segmentation)."),
("La FSH stimule directement la spermatogenèse.",0,"Faux : elle agit sur Sertoli (ABP) ; testostérone + ABP agit directement."),
("Le spermatozoïde détermine le sexe de l’enfant.",1,"Vrai : il apporte X ou Y ; l’ovocyte apporte toujours X.")]
VFJ=[{"s":s,"v":v,"e":e} for s,v,e in VF]

page=open('web_template2.html').read()
page=(page.replace('{{NAV}}',navf).replace('{{HOMELIST}}',homelist).replace('{{MAP}}',figs.concept_map())
      .replace('{{FICHES}}',fichesHTML).replace('{{CARDS}}',json.dumps(CARDS,ensure_ascii=False)).replace('{{VF}}',json.dumps(VFJ,ensure_ascii=False)))
open('/home/claude/web/index.html','w').write(page)
print(len(page), len(CARDS), len(VFJ))
