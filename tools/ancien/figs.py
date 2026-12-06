# SVG figure generators (low-ink line drawings)
INK="#1f2d3d"; ACC="#2c5d8f"; WARM="#b0662a"; GREY="#8a94a0"; LIGHT="#c9d1da"

def smooth(pts):
    """Catmull-Rom -> cubic bezier path"""
    d=f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(len(pts)-1):
        p0=pts[i-1] if i>0 else pts[i]; p1=pts[i]; p2=pts[i+1]; p3=pts[i+2] if i+2<len(pts) else pts[i+1]
        c1=(p1[0]+(p2[0]-p0[0])/6, p1[1]+(p2[1]-p0[1])/6)
        c2=(p2[0]-(p3[0]-p1[0])/6, p2[1]-(p3[1]-p1[1])/6)
        d+=f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d

def txt(x,y,s,size=9,anchor="middle",color=INK,weight="400",style="normal"):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}" font-weight="{weight}" font-style="{style}" font-family="Fira Sans">{s}</text>'

def cycle_fig():
    W,H=640,330; x0,x1=60,620
    X=lambda d: x0+(d-1)/27*(x1-x0)
    out=[f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" width="100%">']
    out.append('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="%s"/></marker></defs>'%INK)
    # phase bands (lines only)
    for d in (14,):
        out.append(f'<line x1="{X(d)}" y1="18" x2="{X(d)}" y2="300" stroke="{GREY}" stroke-dasharray="3,3" stroke-width="0.8"/>')
    out.append(txt(X(14),12,"ovulation ≈ J14",8.5,color=GREY))
    out.append(txt((X(1)+X(14))/2,30,"phase folliculaire",9,color=GREY,style="italic"))
    out.append(txt((X(14)+X(28))/2,30,"phase lutéale (≈ 14 j constants)",9,color=GREY,style="italic"))
    # panel 1: LH FSH (y 40..140)
    def panel(yt,yb,label):
        out.append(f'<line x1="{x0}" y1="{yb}" x2="{x1}" y2="{yb}" stroke="{INK}" stroke-width="0.8"/>')
        out.append(f'<line x1="{x0}" y1="{yt}" x2="{x0}" y2="{yb}" stroke="{INK}" stroke-width="0.8"/>')
        out.append(f'<text x="14" y="{(yt+yb)/2}" font-size="9" fill="{INK}" font-family="Fira Sans" font-weight="600" transform="rotate(-90 14 {(yt+yb)/2})" text-anchor="middle">{label}</text>')
    panel(40,140,"Hypophyse"); panel(175,285,"Ovaire")
    Y1=lambda v: 140-v*(95/30)
    LH=[(1,5),(5,5),(9,5.5),(11,7),(12.5,14),(13.5,25),(14.5,12),(16,6),(21,4.5),(26,4),(28,5)]
    FSH=[(1,6),(3,8),(5,7.5),(7,5.5),(10,5.5),(12.5,8),(13.5,11),(14.5,6.5),(18,4),(24,3.5),(26.5,5),(28,7)]
    out.append(f'<path d="{smooth([(X(d),Y1(v)) for d,v in LH])}" fill="none" stroke="{ACC}" stroke-width="1.8"/>')
    out.append(f'<path d="{smooth([(X(d),Y1(v)) for d,v in FSH])}" fill="none" stroke="{ACC}" stroke-width="1.3" stroke-dasharray="5,3"/>')
    out.append(txt(X(13.5)+20,Y1(25)+12,"pic de LH",9,"start",ACC,"600"))
    out.append(txt(X(3),Y1(8)-6,"FSH",8.5,"middle",ACC))
    out.append(txt(X(22),Y1(4.5)-6,"LH",8.5,"middle",ACC))
    # panel 2: E2 P
    Y2=lambda v: 285-v*(100/260)
    E2=[(1,30),(5,40),(8,60),(10,120),(12,230),(12.7,250),(13.6,160),(14.5,60),(16,80),(19,135),(21,150),(24,120),(27,40),(28,30)]
    P=[(1,4),(13,4),(14.5,12),(17,90),(21,175),(24,130),(27,20),(28,4)]
    out.append(f'<path d="{smooth([(X(d),Y2(v)) for d,v in E2])}" fill="none" stroke="{WARM}" stroke-width="1.8"/>')
    out.append(f'<path d="{smooth([(X(d),Y2(v)) for d,v in P])}" fill="none" stroke="{WARM}" stroke-width="1.3" stroke-dasharray="5,3"/>')
    out.append(txt(X(12.7)-6,Y2(250)-4,"1er pic E2",8.5,"end",WARM,"600"))
    out.append(txt(X(21),Y2(175)-16,"pic P (J21)",8.5,"middle",WARM,"600"))
    out.append(txt(X(21),268,"2e pic E2 (J21) sous le pic de P",8.5,"middle",WARM))
    out.append(txt(X(5),Y2(40)-6,"E2 faible",8.5,"middle",WARM))
    for d in (1,7,14,21,28):
        out.append(f'<line x1="{X(d)}" y1="285" x2="{X(d)}" y2="289" stroke="{INK}" stroke-width="0.8"/>')
        out.append(txt(X(d),300,f"J{d}",8.5))
    # RC labels row
    rc=[(1,5,"levée"),(5,11.5,"RC (−)"),(11.5,14,"RC (+)"),(14,26,"RC (−) E2 + P"),(26,28,"levée")]
    for a,b,s in rc:
        out.append(f'<line x1="{X(a)+2}" y1="314" x2="{X(b)-2}" y2="314" stroke="{INK}" stroke-width="0.7"/>')
        out.append(txt((X(a)+X(b))/2,326,s,8.5,weight="600" if "+" in s else "400"))
    out.append(txt(30,326,"Type :",8.5,"middle",GREY))
    # legend
    out.append(f'<line x1="470" y1="52" x2="490" y2="52" stroke="{ACC}" stroke-width="1.8"/>'+txt(494,55,"LH",8.5,"start"))
    out.append(f'<line x1="530" y1="52" x2="550" y2="52" stroke="{ACC}" stroke-width="1.3" stroke-dasharray="5,3"/>'+txt(554,55,"FSH",8.5,"start"))
    out.append(f'<line x1="470" y1="187" x2="490" y2="187" stroke="{WARM}" stroke-width="1.8"/>'+txt(494,190,"œstradiol",8.5,"start"))
    out.append(f'<line x1="545" y1="187" x2="565" y2="187" stroke="{WARM}" stroke-width="1.3" stroke-dasharray="5,3"/>'+txt(569,190,"progestérone",8.5,"start"))
    out.append('</svg>'); return "".join(out)

def dna_fig():
    W,H=640,200; x0=50
    out=[f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" width="100%">']
    def axes(xa,xb,title):
        out.append(f'<line x1="{xa}" y1="160" x2="{xb}" y2="160" stroke="{INK}" stroke-width="0.8"/><line x1="{xa}" y1="30" x2="{xa}" y2="160" stroke="{INK}" stroke-width="0.8"/>')
        for q,y in (("q",140),("2q",110),("4q",50)):
            out.append(f'<line x1="{xa-3}" y1="{y}" x2="{xa}" y2="{y}" stroke="{INK}" stroke-width="0.8"/>'+txt(xa-6,y+3,q,8.5,"end"))
        out.append(txt((xa+xb)/2,18,title,9.5,weight="600"))
    # male
    axes(50,300,"Lignée mâle (spermatogenèse)")
    pts="50,110 90,110 120,50 170,50 175,110 225,110 230,140 295,140"
    out.append(f'<polyline points="{pts}" fill="none" stroke="{ACC}" stroke-width="1.8"/>')
    for x,s in ((70,"gonie"),(145,"sperm. I"),(200,"sperm. II"),(262,"spermatide")):
        out.append(txt(x,176,s,8))
    out.append(txt(100,72,"réplication",8,"end",GREY,style="italic"))
    out.append(txt(178,93,"DR",8.5,"start",INK,"600")); out.append(txt(233,128,"DE",8.5,"start",INK,"600"))
    # female
    axes(370,630,"Lignée femelle (ovogenèse)")
    pts="370,110 400,110 425,50 520,50 525,110 590,110 595,140 628,140"
    out.append(f'<polyline points="{pts}" fill="none" stroke="{WARM}" stroke-width="1.8"/>')
    out.append(txt(472,34,"blocage prophase I",7.8,color=GREY)+txt(472,43,"(vie fœtale → cycle)",7.8,color=GREY))
    out.append(txt(557,122,"blocage",7.8,color=GREY)+txt(557,131,"métaphase II",7.8,color=GREY))
    out.append(txt(528,93,"DR",8.5,"start",INK,"600")); out.append(txt(598,128,"DE",8.5,"start",INK,"600"))
    for x,s in ((385,"ovogonie"),(472,"ovocyte I"),(557,"ovocyte II"),(612,"ovotide")):
        out.append(txt(x,176,s,8))
    out.append(txt(500,194,"fin DR : avant l’ovulation · fin DE : si fécondation",8,color=GREY,style="italic"))
    out.append(txt(175,194,"une montée (réplication), deux chutes de moitié",8,color=GREY,style="italic"))
    out.append('</svg>'); return "".join(out)

def box(x,y,w,h,label,sub=None,color=INK,bold=True):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="none" stroke="{color}" stroke-width="1.1"/>'
    if sub:
        s+=txt(x+w/2,y+h/2-2,label,9.5,color=color,weight="600")+txt(x+w/2,y+h/2+10,sub,8,color=GREY)
    else:
        s+=txt(x+w/2,y+h/2+3.5,label,9.5,color=color,weight="600" if bold else "400")
    return s

def arrow(x1,y1,x2,y2,color=INK,dash=False,label=None,lx=None,ly=None,anchor="start",mid="ah"):
    da=' stroke-dasharray="4,3"' if dash else ''
    s=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.2"{da} marker-end="url(#{mid})"/>'
    if label: s+=txt(lx,ly,label,8.5,anchor,color,"600")
    return s

def path_arrow(d,color,mid,label=None,lx=0,ly=0,anchor="middle"):
    s=f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.2" stroke-dasharray="4,3" marker-end="url(#{mid})"/>'
    if label:
        w=len(label)*4.7+6; x={"middle":lx-w/2,"start":lx-3,"end":lx-w+3}[anchor]
        s+=f'<rect x="{x}" y="{ly-9}" width="{w}" height="12" fill="white"/>'+txt(lx,ly,label,8.5,anchor,color,"600")
    return s

def markers():
    m=""
    for nm,c in (("ah",INK),("ahr",WARM),("ahb",ACC)):
        m+=f'<marker id="{nm}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
    return f"<defs>{m}</defs>"

def reg_male():
    out=[f'<svg viewBox="-30 0 670 300" xmlns="http://www.w3.org/2000/svg" width="100%">',markers()]
    out.append(box(240,10,160,36,"Hypothalamus","neurones → GnRH"))
    out.append(box(240,86,160,36,"Hypophyse antérieure","cellules gonadotropes"))
    out.append(box(120,176,150,40,"Cellules de Leydig","tissu interstitiel"))
    out.append(box(370,176,150,40,"Cellules de Sertoli","tube séminifère"))
    out.append(box(30,256,170,32,"Caractères sexuels I et II",bold=False))
    out.append(box(300,256,190,32,"Spermatogenèse",bold=True))
    out.append(arrow(320,46,320,84,label="⊕ GnRH (pulsatile)",lx=328,ly=68))
    out.append(arrow(285,122,210,174,label="⊕ LH",lx=222,ly=146,anchor="end"))
    out.append(arrow(355,122,430,174,label="⊕ FSH",lx=418,ly=146))
    out.append(arrow(160,216,120,254,label="testostérone",lx=128,ly=240,anchor="end"))
    out.append(arrow(240,216,330,254,label="T",lx=292,ly=232))
    out.append(arrow(420,216,400,254,label="ABP + T",lx=416,ly=242))
    # feedback
    out.append(path_arrow("M130,176 C40,150 60,40 236,28",WARM,"ahr"))
    out.append(txt(60,104,"⊖ testostérone",8.5,"end",WARM,"600")+txt(60,115,"(GnRH, LH)",8,"end",WARM))
    out.append(path_arrow("M135,176 C110,140 170,110 236,104",WARM,"ahr"))
    out.append(path_arrow("M520,190 C600,160 560,110 404,104",WARM,"ahr"))
    out.append(txt(574,146,"⊖ inhibine",8.5,"start",WARM,"600")+txt(574,157,"(FSH seule)",8,"start",WARM))
    out.append('</svg>'); return "".join(out)

def reg_female():
    out=[f'<svg viewBox="0 0 640 310" xmlns="http://www.w3.org/2000/svg" width="100%">',markers()]
    cx=360
    out.append(box(cx-80,10,160,36,"Hypothalamus","GnRH pulsatile"))
    out.append(box(cx-80,86,160,36,"Hypophyse antérieure","FSH, LH"))
    out.append(box(cx-95,166,190,44,"Ovaire","follicules → corps jaune"))
    out.append(box(cx-95,256,190,40,"Utérus","endomètre, myomètre, col"))
    out.append(arrow(cx,46,cx,84,label="⊕ GnRH",lx=cx+8,ly=68))
    out.append(arrow(cx,122,cx,164,label="⊕ FSH, LH",lx=cx+8,ly=146))
    out.append(arrow(cx,210,cx,254,label="œstradiol, progestérone",lx=cx+8,ly=236))
    # RC(-) loops on the left (nested, no crossing)
    out.append(path_arrow(f"M{cx-95},200 C150,200 150,28 {cx-84},28",WARM,"ahr"))
    out.append(path_arrow(f"M{cx-95},178 C215,178 215,104 {cx-84},104",WARM,"ahr"))
    out.append(txt(150,96,"⊖ RC (−)",9,"end",WARM,"700"))
    out.append(txt(150,109,"E2 faible (J5–J11)",8.3,"end",WARM))
    out.append(txt(150,120,"E2 + P (phase lutéale)",8.3,"end",WARM))
    # RC(+) loop on the right
    out.append(path_arrow(f"M{cx+95},188 C560,188 560,28 {cx+84},28",ACC,"ahb"))
    out.append(txt(552,96,"⊕ RC (+)",9,"start",ACC,"700"))
    out.append(txt(552,109,"E2 fort (J12–J14)",8.3,"start",ACC))
    out.append(txt(552,120,"→ pic de LH",8.3,"start",ACC))
    out.append('</svg>'); return "".join(out)

HREFS={}
KEYS={}
def mbox(x,y,w,title,lines,color=INK,tsize=10,lsize=9,href=None):
    h=20+12*len(lines)
    href=href or next((v for k,v in HREFS.items() if title.startswith(k)),None)
    s=(f'<a href="{href}" class="node" data-k="{KEYS.get(title,"")}">' if href else "")+f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="white" stroke="{color}" stroke-width="1.2"/>'
    s+=txt(x+w/2,y+14,title,tsize,"middle",color,"700")
    for i,l in enumerate(lines):
        s+=txt(x+w/2,y+28+12*i,l,lsize,"middle","#111")
    if href: s+="</a>"
    return s

def concept_map():
    MALE="#1b7a8c"; FEM="#b0386b"; FEC="#d0532c"; GRO="#7a4fb0"; GEN="#2f8a57"; CHH="#3d4fa3"
    out=[f'<svg viewBox="0 0 680 836" xmlns="http://www.w3.org/2000/svg" width="100%">',markers()]
    # column headers
    out.append(txt(122,150,"HOMME",8.5,"middle",MALE,"700"))
    out.append(txt(550,150,"FEMME",8.5,"middle",FEM,"700"))
    # CHH
    out.append(mbox(250,8,180,"Hypothalamus",["GnRH pulsatile (≈ 1 / 90 min)"],CHH))
    out.append(mbox(250,78,180,"Hypophyse antérieure",["FSH · LH"],CHH))
    out.append(arrow(340,40,340,76,label="⊕ GnRH",lx=346,ly=62))
    # gonads
    out.append(mbox(20,160,220,"Testicule (glande mixte)",["LH → Leydig → testostérone","FSH → Sertoli → ABP + inhibine","testostérone + ABP → spermatogenèse"],MALE))
    out.append(mbox(440,160,220,"Ovaire (cyclique)",["FSH → follicules → œstradiol","pic de LH → ovulation (J14)","LH → corps jaune → E2 + P"],FEM))
    out.append(arrow(290,110,172,158,label="⊕ LH, FSH",lx=238,ly=128,anchor="end"))
    out.append(arrow(390,110,508,158,label="⊕ FSH, LH",lx=442,ly=128))
    # RC loops
    out.append(path_arrow("M30,160 C30,60 110,24 246,24",WARM,"ahr"))
    out.append(txt(150,80,"⊖ testostérone",8.6,"middle",WARM,"700")+txt(150,92,"⊖ inhibine (FSH)",8.6,"middle",WARM,"700"))
    out.append(path_arrow("M650,160 C650,60 570,24 434,24",WARM,"ahr"))
    out.append(txt(530,80,"⊖ E2 faible · E2 + P",8.6,"middle",WARM,"700")+txt(530,92,"⊕ E2 fort → pic de LH",8.6,"middle",ACC,"700"))
    # male line
    out.append(mbox(20,246,220,"Spermatogenèse (74 j)",["méiose : 2n → n à la DR","spz 23,X ou 23,Y"],MALE))
    out.append(arrow(130,216,130,244))
    out.append(mbox(20,318,220,"Épididyme",["capacitation : mobilité + antigène"],MALE))
    out.append(arrow(130,290,130,316))
    # female line
    out.append(mbox(440,246,150,"Ovocyte II",["23,X · bloqué en métaphase II"],FEM))
    out.append(arrow(515,216,515,244))
    out.append(f'<line x1="650" y1="216" x2="650" y2="546" stroke="{FEM}" stroke-width="1.2" marker-end="url(#ah)"/>')
    out.append(txt(644,300,"E2, P",8.6,"end",FEM,"700"))
    # fécondation
    out.append(mbox(225,400,230,"Fécondation · tiers sup. de la trompe",["reconnaissance → réaction acrosomique → fusion","réaction corticale (monospermie) → 2e GP","pronucléi → caryogamie"],FEC))
    out.append(arrow(180,350,262,398))
    out.append(txt(232,366,"spz capacité",8.4,"start",MALE)+txt(232,377,"(glaire filante ← E2)",8.4,"start",MALE))
    out.append(arrow(515,278,420,398))
    out.append(txt(470,350,"ovulation",8.4,"start",FEM))
    # conditions + side notes
    out.append(mbox(20,430,195,"4 conditions",["sperme normal (spermogramme)","spermatozoïdes capacités","rapport de J−3 à J+2 de l’ovulation","trompes perméables"],FEC))
    out.append(mbox(20,530,195,"Pilule = E2 + P de synthèse",["RC (−) permanent → pas d’ovulation","muqueuse impropre à la nidation"],GRO))
    out.append(mbox(20,600,195,"FIVETE",["contourne trompes, spz peu nombreux"],GRO))
    # after
    out.append(mbox(250,490,180,"Œuf 2n = 46",["sexe fixé par le spz : XX ou XY"],FEC))
    out.append(arrow(340,456,340,488))
    out.append(mbox(250,556,180,"Segmentation → nidation J7",["morula J4 · blastocyste J5"],GRO))
    out.append(arrow(340,522,340,554))
    out.append(mbox(470,548,190,"Utérus",["E2 → prolifération","E2 + P → dentelle ; chute → règles"],FEM))
    out.append(arrow(430,572,468,572))
    out.append(mbox(250,624,180,"Trophoblaste → HCG (≈ LH)",["maintient le corps jaune gestatif"],GRO))
    out.append(arrow(340,588,340,622))
    out.append(f'<path d="M430,640 L672,640 L672,190 L664,190" fill="none" stroke="{GRO}" stroke-width="1.2" stroke-dasharray="4,3" marker-end="url(#ah)"/>')
    out.append(txt(440,634,"HCG → corps jaune → E2 + P maintenues",8.4,"start",GRO,"700"))
    out.append(mbox(250,690,180,"Placenta (dès la 11e semaine)",["E2 + P → pas de règles ni d’ovulation"],GRO))
    out.append(arrow(340,656,340,688))
    # genetics band
    out.append(f'<line x1="20" y1="748" x2="660" y2="748" stroke="{GEN}" stroke-width="0.8"/>')
    out.append(txt(340,766,"GÉNÉTIQUE : la même méiose et la même fécondation, vues par les allèles",8.8,"middle",GEN,"700"))
    G=[("Méiose (DR)",["sépare les homologues :","1 allèle par gamète"]),("Fécondation",["réunit 2 allèles :","génotype de l’enfant"]),("Arbre + électrophorèse",["1 bande = 1 allèle","dominance, localisation"]),("Diagnostic prénatal",["caryotype · sonde ADN","T21 = non-disjonction"])]
    for i,(t,l) in enumerate(G):
        x=20+i*165
        out.append(mbox(x,778,150,t,l,GEN))
        if i<3: out.append(arrow(x+150,800,x+163,800))
    out.append('</svg>'); return "".join(out)
