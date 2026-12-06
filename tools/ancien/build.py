import figs
from weasyprint import HTML

CSS = r"""
@page { size: A4; margin: 18mm 16mm 16mm 16mm;
  @top-left { content: "Résumé · Reproduction et génétique humaines"; font: 500 7.5pt 'Fira Sans'; color:#8a94a0; letter-spacing:.08em; text-transform: uppercase; vertical-align: bottom; padding-bottom: 3mm; }
  @top-right { content: string(sec, start); font: 500 7.5pt 'Fira Sans'; color:#2c5d8f; letter-spacing:.08em; text-transform: uppercase; vertical-align: bottom; padding-bottom: 3mm; }
  @bottom-right { content: counter(page); font: 600 9pt 'Fira Sans'; color:#2c5d8f; }
}
@page :left { margin: 18mm 16mm 16mm 16mm;
  @top-left { content: string(sec, start); color:#2c5d8f; }
  @top-right { content: "Résumé · Reproduction et génétique humaines"; color:#8a94a0; }
  @bottom-right { content: none; }
  @bottom-left { content: counter(page); font: 600 9pt 'Fira Sans'; color:#2c5d8f; }
}
@page cover { margin: 0; @top-left{content:none} @top-right{content:none} @bottom-right{content:none} @bottom-left{content:none} }
html { font-family: 'Fira Sans'; font-size: 10pt; line-height: 1.42; color:#1f2d3d; font-variant-numeric: lining-nums; }
body { margin:0; }

/* ---------- cover ---------- */
.cover { string-set: sec "Fondations"; page: cover; width: 210mm; height: 297mm; position: relative; box-sizing: border-box; padding: 30mm 24mm 22mm 26mm; }
.cover .frame { position:absolute; left: 12mm; top: 12mm; right: 12mm; bottom: 12mm; border: 0.6pt solid #c9d1da; }
.cover .bar { position:absolute; left: 12mm; top: 12mm; bottom: 12mm; width: 0; border-left: 2.5pt solid #2c5d8f; }
.kicker { letter-spacing: .22em; text-transform: uppercase; font-size: 8.5pt; color:#2c5d8f; font-weight:600; }
.cover h1 { font-family:'Lora'; font-weight:400; font-size: 54pt; line-height:1; margin: 22mm 0 0; color:#1f2d3d; letter-spacing:-.01em; }
.cover .course { font-weight:300; font-size: 23pt; line-height:1.15; color:#1b7a8c; margin-top: 5mm; }
.cover .sub { font-size: 10.5pt; color:#4a5866; margin-top: 7mm; max-width: 135mm; }
.cover .rule { width: 26mm; border-top: 1.6pt solid #d0532c; margin: 12mm 0 7mm; }
.cover .tochead { font-size: 8pt; letter-spacing:.2em; text-transform:uppercase; color:#8a94a0; font-weight:600; margin-bottom: 2mm; }
.toc { columns: 2; column-gap: 9mm; font-size: 9.4pt; }
.toc div { break-inside: avoid; padding: 1.5mm 0; border-bottom: 0.5pt solid #e3e8ee; display:flex; gap: 2.5mm; }
.toc b { color:#2c5d8f; font-weight:600; min-width: 8mm; }
.toc .s b { color:#b0662a; }
.legendbox { margin-top:9mm; font-size: 8.6pt; color:#4a5866; display:flex; gap: 6mm; }
.legendbox span { white-space: nowrap; display:flex; align-items:center; gap: 1.8mm; }
.sw { display:inline-block; width: 5mm; height: 3mm; border: 1pt solid; border-radius: 1pt; }
.cover .author { position:absolute; left: 26mm; bottom: 24mm; font-weight:600; font-size:11.5pt; }
.cover .author span { display:block; font-weight:400; font-size:8.6pt; color:#8a94a0; margin-top: 1mm; }

/* ---------- parts & headings ---------- */
.part { break-before: page; margin: 0 0 7mm; padding: 3mm 0 3mm; border-top: 0.6pt solid #c9d1da; border-bottom: 0.6pt solid #c9d1da; display:flex; align-items: baseline; gap: 4mm; }
.part .pn { font-family:'Lora'; font-size: 22pt; color:#2c5d8f; line-height:1; }
.part .pt { font-size: 9pt; letter-spacing:.2em; text-transform: uppercase; font-weight: 600; color:#4a5866; }
.part + h2 { margin-top: 0; break-before: avoid; }
h2 { margin: 8mm 0 3mm; break-after: avoid; display:flex; align-items: center; gap: 3.5mm; font-size: 16pt; font-weight: 600; line-height:1.15; }
h2 .n { flex: none; display:inline-block; min-width: 9.5mm; height: 9.5mm; line-height: 9.5mm; text-align:center; border: 1.1pt solid #2c5d8f; border-radius: 50%; color:#2c5d8f; font-size: 11.5pt; font-weight: 600; padding: 0 .6mm; box-sizing: border-box; }
h2 { string-set: sec attr(data-t); }
h2 .tt { border-bottom: 0.8pt solid #c9d1da; padding-bottom: 1.2mm; flex: 1; }
.pb { break-before: page; }
h3 { font-size: 10.8pt; font-weight:600; margin: 4.5mm 0 1.6mm; color:#1f2d3d; break-after: avoid; }
h3:before { content:""; display:inline-block; width: 2.2mm; height: 2.2mm; border: 1pt solid #2c5d8f; transform: rotate(45deg); margin: 0 2.6mm .4mm .5mm; }
p { margin: 1.2mm 0 2mm; }
.lead { font-family: 'Lora'; font-size: 11pt; line-height: 1.45; color:#1f2d3d; margin: 0 0 3mm; padding-left: 3.5mm; border-left: 1pt solid #c9d1da; }
ul, ol { margin: 1mm 0 2.5mm; padding-left: 5mm; }
li { margin: 0.7mm 0; }
ul li::marker { color:#2c5d8f; }
ol li::marker { color:#2c5d8f; font-weight:600; }
b { font-weight: 600; }

/* ---------- tables ---------- */
table { width:100%; border-collapse: collapse; margin: 2.5mm 0 3.5mm; font-size: 9.1pt; line-height: 1.35; }
th { text-align:left; font-weight:600; font-size: 7.6pt; letter-spacing:.09em; text-transform: uppercase; color:#2c5d8f; border-top: 1pt solid #1f2d3d; border-bottom: 0.6pt solid #1f2d3d; padding: 1.5mm 1.8mm 1.3mm; }
td { border-bottom: 0.5pt solid #dfe5eb; padding: 1.3mm 1.8mm; vertical-align: top; }
tbody tr:last-child td { border-bottom: 1pt solid #1f2d3d; }
td:first-child { font-weight: 500; }
tr { break-inside: avoid; }
table.keep { break-inside: avoid; }

/* ---------- callouts ---------- */
.bac, .box, .trap { position: relative; border: 0.8pt solid; border-radius: 2.5mm; padding: 4.2mm 4mm 2.8mm; margin: 5mm 0 3.5mm; break-inside: avoid; }
.bac { border-color:#b0662a; }
.box { border-color:#9db5cc; }
.trap { border-color:#c98a8a; }
.bac .t, .box .t, .trap .t { position:absolute; top: -2.1mm; left: 3.5mm; background: white; padding: 0 1.8mm; font-size: 7.4pt; letter-spacing:.14em; text-transform:uppercase; font-weight:700; line-height: 1.2; }
.bac .t { color:#b0662a; } .box .t { color:#2c5d8f; } .trap .t { color:#a33a3a; }
.bac p { margin: 0 0 1mm; font-family:'Lora'; font-size: 10.1pt; line-height:1.5; }
.box p, .trap p { margin: 0; }
.box ul, .trap ul { margin: 0; }
.chain { font-weight:500; border:0.7pt dashed #8a94a0; border-radius: 2.5mm; padding: 2.2mm 3.5mm; margin: 2.5mm 0; break-inside:avoid; text-align: center; }

/* ---------- figures, legends ---------- */
figure { margin: 4mm 0; break-inside: avoid; }
figcaption { font-size: 8.3pt; color:#6b7684; margin-top: 1.2mm; padding-left: 3mm; border-left: 1pt solid #c9d1da; }
.legend { columns: 2; column-gap: 7mm; font-size: 9.1pt; }
.legend div { break-inside: avoid; padding: .5mm 0; border-bottom: 0.4pt dotted #dfe5eb; }
.num { display:inline-block; min-width: 6.5mm; font-weight:700; color:#2c5d8f; }
.two { display:flex; gap: 7mm; }
.two > div { flex:1; }
.q li { margin: 1.6mm 0; }
.answers { columns: 2; column-gap: 8mm; font-size: 8.6pt; color:#4a5866; }
.check { padding-left: 0; }
.check li { list-style: none; margin: 1.8mm 0; padding-left: 7mm; position: relative; }
.check li:before { content:""; position:absolute; left: 0; top: .6mm; width: 3.4mm; height: 3.4mm; border: 1pt solid #2c5d8f; border-radius: .8mm; }
.small { font-size: 8.5pt; color:#6b7684; }
.figwrap { break-inside: avoid; }
.figleg { break-inside: avoid; margin: 3mm 0 0; text-align: center; }
.figleg h3 { text-align:left; }
.figleg .legend { text-align:left; columns: 3; margin-top: 2.5mm; }
.figleg.side { display:flex; gap: 6mm; text-align:left; align-items: flex-start; }
.figleg.side .fi { flex: 0 0 52%; }
.figleg.side .fl { flex: 1; }
.figleg.side .fl h3 { margin-top: 0; }
.figleg.side .legend { columns: 1; }
.cap { font-size: 8.3pt; color:#333; margin: 1.5mm 0 5mm; }

.th { --c:#2c5d8f; --t:#eef3f8; }
.fond { --c:#3d4fa3; --t:#eef0fa; }
.male { --c:#1b7a8c; --t:#e9f5f7; }
.fem  { --c:#b0386b; --t:#fbedf3; }
.fec  { --c:#d0532c; --t:#fdf0eb; }
.gro  { --c:#7a4fb0; --t:#f3eefa; }
.gen  { --c:#2f8a57; --t:#ebf6ef; }
.rev  { --c:#b5780f; --t:#fbf4e6; }
.th h2 .n { background: var(--c); border-color: var(--c); color: white; }
.th h2 .tt { border-bottom: 1.4pt solid var(--c); color:#1f2d3d; }
.th h3 { color: var(--c); }
.th h3:before { border-color: var(--c); background: var(--c); }
.th .lead { border-left: 2.2pt solid var(--c); }
.th th { color: var(--c); border-top: 1.4pt solid var(--c); background: var(--t); }
.th tbody tr:last-child td { border-bottom: 1pt solid var(--c); }
.th td:first-child { color:#1f2d3d; }
.th ul li::marker, .th ol li::marker { color: var(--c); }
.th .box { border-color: var(--c); border-left-width: 2.5pt; }
.th .box .t { color: var(--c); }
.th .bac { border-color:#c8902a; border-left-width: 2.5pt; }
.th .bac .t { color:#a8721a; }
.th .trap { border-color:#c0504d; border-left-width: 2.5pt; }
.th .chain { border-color: var(--c); color: var(--c); }
.th .num { color: var(--c); }
.th .part { border-top: 2pt solid var(--c); border-bottom: 0.6pt solid var(--c); }
.th .part .pn { color: var(--c); }
.th .part .pt { color: var(--c); }
.th b { color: inherit; }
.th .lead b { color: var(--c); }
.th figcaption { border-left-color: var(--c); }
.th .check li:before { border-color: var(--c); }
.cover .bar { border-left: none; width: 3pt; display:flex; flex-direction: column; }
.cover .bar i { flex: 1; display:block; }
.toc b { font-weight:700; }

/* plain black text for highlighting */
html { color:#111; }
.th h3 { color:#111; }
.th th { color:#111; background: none; }
.th .chain { color:#111; }
.th .num { color:#111; }
.th .lead b { color:#111; }
.lead { color:#111; }
td { color:#111; }
.th td:first-child { color:#111; }
figcaption, .small, .answers { color:#333; }
.legendbox, .cover .sub { color:#333; }
.th .box .t { color: var(--c); } .th .bac .t { color:#a8721a; } .th .trap .t { color:#a33a3a; }
"""

def bac(t, *paras):
    return '<div class="bac"><div class="t">Rédaction type bac · %s</div>%s</div>' % (t, "".join(f"<p>{p}</p>" for p in paras))
def box(t, html, kind="box"):
    return f'<div class="{kind}"><div class="t">{t}</div>{html}</div>'
def tbl(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    cls = ' class="keep"' if len(rows) <= 8 else ""
    return f"<table{cls}><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>"
def leg(items):
    return '<div class="legend">' + "".join(f'<div><span class="num">{n}</span>{s}</div>' for n, s in items) + "</div>"

H = []
# ---------------- COVER ----------------
H.append("""
<section class="cover"><div class="frame"></div><div class="bar"><i style="background:#3d4fa3"></i><i style="background:#1b7a8c"></i><i style="background:#b0386b"></i><i style="background:#d0532c"></i><i style="background:#7a4fb0"></i><i style="background:#2f8a57"></i><i style="background:#b5780f"></i></div>
<div class="kicker">SVT · 4e année · Sciences expérimentales · DS 1</div>
<h1>Résumé</h1>
<div class="course"><span style="color:#b0386b">Reproduction humaine et santé</span><br><span style="color:#2f8a57">Génétique humaine</span></div>
<div class="sub">Tout ce qu’il faut savoir par cœur : définitions, mécanismes, rédactions type bac, schémas à refaire, légendes, chiffres et pièges.</div>
<div class="rule"></div>
<div class="tochead">Sommaire</div>
<div class="toc">
<div><b style="color:#3d4fa3">0</b>Fondations : chromosomes, méiose, hormones</div>
<div><b style="color:#1b7a8c">1</b>Fonction reproductrice masculine</div>
<div><b style="color:#b0386b">2</b>Fonction reproductrice féminine</div>
<div><b style="color:#b0386b">3</b>Déterminisme hormonal de l’ovulation</div>
<div><b style="color:#d0532c">4</b>Conditions de la fécondation</div>
<div><b style="color:#d0532c">5</b>Étapes de la fécondation</div>
<div><b style="color:#d0532c">6</b>Conséquences de la fécondation</div>
<div><b style="color:#7a4fb0">7</b>Grossesse, pilule, PMA</div>
<div><b style="color:#2f8a57">8</b>Génétique : méthode et électrophorèse</div>
<div><b style="color:#2f8a57">9</b>Consanguinité et diagnostic prénatal</div>
<div><b style="color:#2f8a57">10</b>Étapes de l’analyse de l’ADN</div>
<div><b style="color:#b5780f">11</b>Légendes de schémas à connaître</div>
<div><b style="color:#b5780f">12</b>Pièges et chiffres</div>
<div><b style="color:#b5780f">13</b>Teste-toi et check-list de la veille</div>
</div>
<div class="legendbox"><span><i class="sw" style="border-color:#c8902a"></i>Rédaction type bac</span><span><i class="sw" style="border-color:#1b7a8c"></i>À maîtriser</span><span><i class="sw" style="border-color:#c0504d"></i>Piège</span></div>
<div class="author">Abdelwadoud Ben Kridis<span>D’après mes cours de SVT · décembre 2026</span></div>
</section>
""")


# ---------------- 0 ----------------
H.append('<div class="th fond">')
H.append('<div class="part"><span class="pn">I</span><span class="pt">Reproduction humaine et santé</span></div>')
H.append('<h2 data-t="Fondations"><span class="n">0</span><span class="tt">Fondations</span></h2>')
H.append('<p class="lead">Méiose et fécondation assurent la stabilité du caryotype : la méiose divise le nombre de chromosomes par deux, la fécondation le rétablit.</p>')
H.append('<div class="chain">Parent 2n = 46 → méiose → gamète n = 23 + gamète n = 23 → fécondation → œuf 2n = 46 → mitoses → individu</div>')
H.append('<h3>Définitions</h3><ul>'
 '<li><b>Cellule diploïde (2n)</b> : chromosomes par paires d’homologues (2n = 46). <b>Haploïde (n)</b> : un seul chromosome de chaque paire (n = 23).</li>'
 '<li><b>Chromosome simple</b> = 1 chromatide. <b>Chromosome double</b> = 2 chromatides sœurs unies au centromère, après réplication (phase S).</li>'
 '<li><b>Hormone</b> : substance chimique sécrétée par des cellules endocrines, déversée dans le sang, qui agit à distance sur des cellules cibles possédant des récepteurs spécifiques.</li>'
 '<li><b>Neurohormone</b> : hormone sécrétée par des neurones (GnRH). <b>Hormone analogue</b> : structure voisine, même récepteur, même effet (HCG ≈ LH ; pilule ≈ E2 + P).</li>'
 '<li><b>Rétrocontrôle négatif</b> : le taux élevé d’une hormone sécrétée par une glande entraîne la diminution de l’activité de la glande qui la commande → stabilisation.</li>'
 '<li><b>Rétrocontrôle positif</b> : le taux élevé d’une hormone entraîne l’augmentation de l’activité de la glande qui la commande → pic.</li>'
 '<li><b>Levée du rétrocontrôle</b> : on supprime le frein (castration, ovariectomie, ménopause) → les hormones du CHH augmentent. Ce n’est pas une stimulation.</li></ul>')
H.append(box("Haploïde ≠ chromosomes simples", "<p>On compte les chromosomes par les <b>centromères</b> : leur nombre ne change pas à la réplication. Le spermatocyte II, l’ovocyte II et le 1er globule polaire sont <b>haploïdes à chromosomes doubles</b>. Au bac, donne toujours le nombre (n ou 2n) <i>et</i> l’état (simples ou doubles).</p>"))
H.append(tbl(["Cellule", "Chromosomes", "Chromatides", "Q d’ADN"], [
 ["Spermatogonie · ovogonie", "2n = 46 simples", "46", "2q"],
 ["Spermatocyte I · ovocyte I", "2n = 46 doubles", "92", "4q"],
 ["Spermatocyte II · ovocyte II · 1er globule polaire", "n = 23 doubles", "46", "2q"],
 ["Spermatide · spermatozoïde · ovotide · 2e globule polaire", "n = 23 simples", "23", "q"]]))
H.append(f'<figure>{figs.dna_fig()}<figcaption>Quantité d’ADN par cellule au cours de la méiose. Allure à savoir tracer de mémoire ; durées non à l’échelle.</figcaption></figure>')
H.append(tbl(["", "Mitose", "Méiose"], [
 ["Divisions", "1", "2 (DR puis DE), sans réplication entre les deux"],
 ["Résultat", "1 cellule 2n → 2 cellules 2n identiques", "1 cellule 2n → 4 cellules n"],
 ["Ce qui se sépare", "Les chromatides", "DR : les homologues (appariés en bivalents) · DE : les chromatides"],
 ["Rôle", "Multiplication des gonies ; segmentation de l’œuf", "Formation des gamètes ; brassage génétique"]]))
H.append('<h3>Reconnaître une phase sur une figure</h3><ul>'
 '<li><b>Prophase I / métaphase I</b> : homologues appariés deux à deux (bivalents) ; en métaphase I, les bivalents sont sur le plan équatorial.</li>'
 '<li><b>Anaphase I</b> : chaque pôle reçoit des chromosomes <i>doubles</i>, un de chaque paire.</li>'
 '<li><b>Métaphase II</b> : n chromosomes doubles, non appariés, sur le plan équatorial.</li>'
 '<li><b>Anaphase II</b> : les chromatides sœurs se séparent ; chaque pôle reçoit n chromosomes simples.</li>'
 '<li><b>Métaphase de mitose</b> : 2n chromosomes doubles, non appariés.</li></ul>')
H.append('<p>Toute action hormonale : synthèse → transport par le sang → fixation sur les récepteurs → réponse de la cellule cible. Une bonne réponse nomme <b>l’hormone, son origine (organe + cellules), sa cible et son effet</b>. Hormones peptidiques (GnRH, FSH, LH, inhibine) : récepteurs membranaires. Stéroïdes (testostérone, œstradiol, progestérone) : récepteurs intracellulaires.</p>')

# ---------------- 1 ----------------
H.append('</div>')
H.append('<div class="th male">')
H.append('<h2 data-t="Fonction reproductrice masculine"><span class="n">1</span><span class="tt">Fonction reproductrice masculine</span></h2>')
H.append('<p class="lead">Le testicule est une glande mixte : les tubes séminifères produisent les spermatozoïdes (exocrine, fertilité) ; les cellules de Leydig du tissu interstitiel sécrètent la testostérone (endocrine, virilité).</p>')
H.append('<p><b>Trajet des spermatozoïdes</b> : tubes séminifères → épididyme (maturation : mobilité + pouvoir fécondant) → canal déférent → urètre → orifice uro-génital. Les vésicules séminales (liquide riche en fructose), la prostate (liquide laiteux riche en enzymes) et les glandes de Cowper (diluent le sperme) ajoutent le liquide séminal. <b>Sperme</b> = spermatozoïdes + liquide séminal (100 à 180 millions de spz/mL).</p>')
H.append(tbl(["Observation", "Ce qu’elle montre"], [
 ["Eunuques (ablation des testicules)", "Stériles + pas d’apparition ou de maintien des CS II → le testicule a deux fonctions (dualité fonctionnelle)."],
 ["Cryptorchidie bilatérale (testicules restés dans l’abdomen)", "Stériles mais CS II normaux → une fonction peut manquer sans l’autre : deux structures différentes (dualité structurale)."],
 ["Greffe de testicule au cou d’un castrat", "CS II rétablis mais animal stérile : seule la fonction endocrine est rétablie."]]))
H.append(bac("Dualité du testicule", "Le testicule est une glande mixte. Sa fonction exocrine, la production de spermatozoïdes, est assurée par la paroi des tubes séminifères ; sa fonction endocrine, la sécrétion de testostérone responsable de l’apparition et du maintien des caractères sexuels, est assurée par les cellules de Leydig du tissu interstitiel. La cryptorchidie le montre : les tubes atrophiés entraînent la stérilité, alors que le tissu interstitiel intact maintient des caractères sexuels secondaires normaux."))
H.append('<h3>Spermatozoïde (≈ 60 µm)</h3>')
H.append(tbl(["Structure", "Rôle dans la fécondation"], [
 ["Tête : noyau haploïde (23,X ou 23,Y, simples)", "Apporte l’information génétique paternelle"],
 ["Tête : acrosome riche en enzymes", "Perfore la zone pellucide (pénétration)"],
 ["Pièce intermédiaire : mitochondries en hélice, centriole", "ATP pour le mouvement du flagelle"],
 ["Flagelle ; forme allongée, cytoplasme réduit", "Propulsion, cellule légère et mobile"]]))
H.append('<h3>Spermatogenèse — paroi du tube séminifère, de la périphérie vers la lumière, 74 jours</h3>')
H.append(tbl(["Phase", "Ce qui se passe", "Cellules obtenues", "Durée"], [
 ["Multiplication", "Mitoses des spermatogonies", "Spermatogonies 2n simples", "≈ 27 j"],
 ["Accroissement", "Légère croissance, réplication de l’ADN", "Spermatocyte I, 2n doubles", "—"],
 ["Maturation (méiose)", "DR puis DE ; réduction du nombre de chromosomes à la DR", "Spermatocytes II (n doubles) → spermatides (n simples)", "DR ≈ 23 j · DE ≈ 1 j"],
 ["Différenciation (spermiogenèse)", "Sans division : acrosome, flagelle, pièce intermédiaire, réduction du cytoplasme", "Spermatozoïdes n simples", "≈ 23 j"]]))
H.append('<p>1 spermatocyte I → 2 spermatocytes II → 4 spermatides → 4 spermatozoïdes. Les <b>cellules de Sertoli</b> (somatiques, de la membrane basale à la lumière) nourrissent, soutiennent et sécrètent (ABP, inhibine).</p>')
H.append('<h3>Régulation</h3>')
H.append(tbl(["Hormone", "Origine", "Cible", "Action"], [
 ["GnRH (neurohormone)", "Neurones hypothalamiques → capillaires de la tige pituitaire", "Cellules gonadotropes de l’hypophyse antérieure", "Stimule LH et FSH ; pulsatile ≈ 1 pulse / 90 min"],
 ["LH", "Hypophyse antérieure", "Cellules de Leydig", "Sécrétion de testostérone"],
 ["FSH", "Hypophyse antérieure", "Cellules de Sertoli", "Synthèse d’ABP et d’inhibine"],
 ["Testostérone", "Cellules de Leydig", "Organes des CS ; cellules germinales (avec ABP) ; CHH", "CS I et II ; stimule directement la spermatogenèse ; RC (−) sur GnRH et LH"],
 ["Inhibine", "Cellules de Sertoli", "Hypophyse antérieure", "RC (−) sur la FSH seule"]]))
H.append(f'<figure>{figs.reg_male()}<figcaption>Axe hypothalamo-hypophyso-testiculaire. Traits pleins : commande (⊕). Tirets orange : rétrocontrôles négatifs (⊖). À redessiner de mémoire.</figcaption></figure>')
H.append(tbl(["Expérience", "Résultat", "Conclusion"], [
 ["Hypophysectomie", "Atrophie des testicules, arrêt spz + testostérone", "L’hypophyse commande le testicule par des hormones"],
 ["FSH seule / LH seule / FSH + LH (hypophysectomisé)", "Tubes se développent / Leydig fonctionnelles / spermatogenèse rétablie", "FSH → Sertoli ; LH → Leydig ; il faut les deux"],
 ["Lésion de l’hypothalamus ou section de la tige", "FSH, LH ↓ ; testicules atrophiés", "L’hypothalamus commande l’hypophyse (GnRH)"],
 ["Castration", "FSH et LH ↑", "Levée du RC (−) testiculaire"],
 ["Testostérone injectée au castrat", "LH ↓, FSH reste élevée", "Testostérone : RC (−) sur la LH"],
 ["Injection d’inhibine", "FSH ↓, LH inchangée", "Inhibine : RC (−) sur la FSH"],
 ["GnRH en perfusion continue", "LH et FSH s’effondrent", "C’est la pulsatilité qui est indispensable"],
 ["Testostérone injectée longtemps (sujet normal)", "GnRH, LH, FSH ↓ → spermatogenèse ↓", "RC (−) renforcé"]]))
H.append(bac("Régulation de la fonction testiculaire", "L’hypothalamus sécrète de façon pulsatile une neurohormone, la GnRH, déversée dans les capillaires de la tige pituitaire. La GnRH stimule les cellules gonadotropes de l’hypophyse antérieure, qui sécrètent de façon pulsatile deux gonadostimulines. La LH se fixe sur des récepteurs des cellules de Leydig et stimule la sécrétion de testostérone, responsable de l’apparition et du maintien des caractères sexuels. La FSH se fixe sur des récepteurs des cellules de Sertoli et stimule la synthèse de l’ABP et de l’inhibine ; la testostérone, fixée à l’ABP, stimule la spermatogenèse. La testostérone exerce un rétrocontrôle négatif sur l’hypothalamus et l’hypophyse et l’inhibine un rétrocontrôle négatif sur l’hypophyse (FSH) : le taux de testostérone et la production de spermatozoïdes restent ainsi stables."))

# ---------------- 2 ----------------
H.append('</div>')
H.append('<div class="th fem">')
H.append('<h2 data-t="Fonction reproductrice féminine"><span class="n">2</span><span class="tt">Fonction reproductrice féminine</span></h2>')
H.append('<p class="lead">L’ovaire fonctionne de façon cyclique (≈ 28 j, de la puberté vers 11–12 ans à la ménopause vers 50 ans) : un ovocyte II par cycle et des sécrétions d’œstradiol (E2) et de progestérone (P) qui commandent l’utérus. J1 = 1er jour des règles.</p>')
H.append(tbl(["Organe", "Rôle"], [
 ["Ovaires", "Ovocytes II + sécrétion d’œstrogènes et de progestérone"],
 ["Pavillons", "Captent l’ovocyte II à l’ovulation (l’ovaire n’est pas en continuité avec la trompe)"],
 ["Trompes (oviductes)", "Lieu de la fécondation ; conduisent l’œuf vers l’utérus"],
 ["Utérus = endomètre + myomètre", "Nidation et grossesse"],
 ["Vagin", "Reçoit le sperme"]]))
H.append('<h3>Ovocyte II (≈ 100 µm) — ce n’est pas un « ovule »</h3>')
H.append('<p>Cellule sphérique, immobile, cytoplasme abondant riche en réserves, granules corticaux, zone pellucide, corona radiata, 1er globule polaire. <b>n = 23 chromosomes doubles (23,X), bloqué en métaphase II</b>. Il apporte la moitié de l’information génétique et les réserves des premières divisions.</p>')
H.append(tbl(["", "Spermatozoïde", "Ovocyte II"], [
 ["Taille, forme", "≈ 60 µm, allongé", "≈ 100 µm, sphérique"],
 ["Cytoplasme", "Réduit, sans réserves", "Abondant, riche en réserves"],
 ["Mobilité", "Mobile (flagelle)", "Immobile"],
 ["Chromosomes", "23,X ou 23,Y, simples", "23,X, doubles (métaphase II)"],
 ["Durée de vie", "3 à 5 j", "1 à 2 j (fécondable ≈ 24 h)"],
 ["Production", "Continue, très nombreux", "Cyclique, un par cycle"]]))
H.append('<h3>Folliculogenèse (zone corticale de l’ovaire)</h3>')
H.append(tbl(["Follicule", "Comment le reconnaître"], [
 ["Primordial", "Ovocyte I + quelques cellules folliculaires aplaties"],
 ["Primaire", "Une couche continue de cellules folliculaires"],
 ["Secondaire", "Plusieurs couches (granulosa), zone pellucide, apparition des thèques interne et externe"],
 ["Tertiaire (cavitaire)", "Granulosa creusée de plusieurs cavités de liquide folliculaire"],
 ["Mûr (de De Graaf, ≈ 2 cm)", "Une seule grande cavité (antrum), ovocyte sur le cumulus oophorus, entouré de la corona radiata"]]))
H.append(box("Identifier un stade en 3 questions", "<p>1. Combien de couches de cellules ? 2. Y a-t-il des thèques (dès le secondaire) ? 3. Des cavités (plusieurs → tertiaire ; un antrum → mûr) ? Pendant toute la folliculogenèse, la cellule reste un <b>ovocyte I bloqué en prophase I</b> ; elle ne devient ovocyte II que dans le follicule mûr, juste avant l’ovulation.</p>"))
H.append('<h3>Ovogenèse (discontinue, commence avant la naissance)</h3>')
H.append(tbl(["Période", "Événement", "Stock"], [
 ["Vie fœtale", "Multiplication des ovogonies (stock définitif) ; ovocytes I bloqués en <b>prophase I</b>, dans des follicules primordiaux", "≈ 7 M (7e mois) → 1 M (naissance)"],
 ["Naissance → puberté", "Repos ; dégénérescence de nombreux follicules", "≈ 40 000 à la puberté"],
 ["Chaque cycle", "Pic de LH (≈ 36 h avant l’ovulation) → reprise de la méiose ; DR achevée <b>quelques heures avant l’ovulation</b> → ovocyte II + 1er globule polaire ; blocage en <b>métaphase II</b>", "≈ 10 follicules recrutés, 1 seul mûr"],
 ["Fécondation (trompe)", "Fin de la DE → ovotide + 2e globule polaire", "—"],
 ["Ménopause", "Stock épuisé", "≈ 400 ovulations dans la vie"]]))
H.append(tbl(["", "Spermatogenèse", "Ovogenèse"], [
 ["Début", "Puberté", "Avant la naissance"],
 ["Accroissement", "Faible", "Important (réserves)"],
 ["Méiose", "Continue → 4 gamètes", "Discontinue (2 blocages) → 1 gamète + globules polaires"],
 ["Différenciation", "Oui (spermiogenèse)", "Non"],
 ["Lieu", "Entièrement dans la gonade", "Fin de la méiose dans la trompe"],
 ["Rythme", "Continu, de la puberté à la mort", "Cyclique, de la puberté à la ménopause"]]))
H.append('<h3>Cycle ovarien</h3><ul>'
 '<li><b>Phase folliculaire</b> (J1 → J14, durée variable) : croissance d’une dizaine de follicules tertiaires ; un seul follicule dominant devient mûr ; les autres subissent l’atrésie.</li>'
 '<li><b>Ovulation</b> (≈ J14) : rupture du follicule mûr et expulsion de l’ovocyte II bloqué en métaphase II.</li>'
 '<li><b>Phase lutéale</b> (J15 → J28, ≈ 14 j constants) : le follicule rompu devient le <b>corps jaune</b> (cellules de la granulosa → cellules lutéiniques, thèques conservées, très vascularisé : glande endocrine temporaire), maximal vers J21. Sans fécondation → corps blanc. Avec fécondation → corps jaune gestatif.</li></ul>')
H.append('<h3>Cycle utérin et autres manifestations</h3>')
H.append(tbl(["Phase", "Endomètre", "Myomètre", "Glaire", "Température"], [
 ["Menstruelle J1–J4/5", "Destruction partielle (≈ 2/3) ; la couche basale persiste", "Contractions", "Dense", "< 37 °C"],
 ["Postmenstruelle J5–J14", "Régénération, 1 → 3 mm, glandes en tubes droites, vaisseaux", "Contractions", "Filante vers J14", "< 37 °C"],
 ["Prémenstruelle J14–J28", "Jusqu’à ≈ 7 mm ; artérioles spiralées ; glandes sinueuses qui sécrètent mucus et glycogène : <b>dentelle utérine</b>", "Silence utérin", "Dense, imperméable", "> 37 °C (plateau)"]]))
H.append(box("Glaire cervicale", "<p>Autour de l’ovulation (≈ 3 j avant à 2 j après) : abondante, filante, transparente, pH basique, maillage lâche → <b>perméable</b> aux spermatozoïdes. Le reste du cycle : épaisse, maillage serré, pH acide → imperméable.</p>"))
H.append('<h3>Déterminisme du cycle utérin : les hormones ovariennes</h3>')
H.append(tbl(["Expérience (ratte)", "Résultat", "Conclusion"], [
 ["Ablation de l’utérus", "Cycle ovarien inchangé", "L’utérus ne contrôle pas l’ovaire"],
 ["Ovariectomie", "Arrêt du cycle utérin, atrophie de l’utérus", "L’ovaire contrôle l’utérus"],
 ["Greffe d’un fragment d’utérus sous la peau", "Même cycle que l’utérus en place", "Action à distance, par le sang (hormones)"],
 ["Extraits ovariens injectés en continu à une ovariectomisée", "Endomètre restauré, sans cycle", "C’est la variation des taux qui fait le cycle"],
 ["E2 seul / P seule / E2 puis P (femelle castrée)", "Prolifération / aucun effet / dentelle utérine", "P n’agit que sur un endomètre préparé par E2"]]))
H.append(tbl(["", "Œstradiol (E2)", "Progestérone (P)"], [
 ["Origine", "Thèque interne + granulosa des follicules ; puis corps jaune", "Cellules lutéiniques du corps jaune"],
 ["Profil", "2 pics : ≈ 250 pg·mL⁻¹ vers J12–13 ; ≈ 150 pg·mL⁻¹ vers J21", "≈ 0 avant J14 ; 1 pic ≈ 15 ng·mL⁻¹ vers J21"],
 ["Endomètre", "Prolifération ; forme les récepteurs à P", "Dentelle utérine (avec E2)"],
 ["Myomètre", "Contractions", "Silence utérin"],
 ["Glaire", "Filante, perméable (forte dose)", "Dense, imperméable"],
 ["Température", "Pas d’effet thermogène", "Thermogène : hausse après l’ovulation"]]))
H.append(bac("Action combinée E2 + P", "En phase lutéale, le corps jaune sécrète simultanément de l’œstradiol et de la progestérone. L’œstradiol ayant préparé l’endomètre, la progestérone y provoque la spiralisation des vaisseaux et le développement de glandes sinueuses sécrétrices : c’est l’action combinée des deux hormones qui forme la dentelle utérine."))
H.append(box("Méthode du calendrier", "<p><b>Durée du cycle</b> = d’un 1er jour de règles au suivant. <b>Ovulation</b> = jour (durée − 14). <b>Corps jaune maximal</b> ≈ 7 j après l’ovulation. Exemple : cycle de 29 j → ovulation à J15. La courbe de température <b>confirme</b> une ovulation passée, elle ne la prévoit pas.</p>"))

# ---------------- 3 ----------------
H.append('<h2 data-t="Déterminisme hormonal de l’ovulation"><span class="n">3</span><span class="tt">Déterminisme hormonal de l’ovulation</span></h2>')
H.append('<p class="lead">L’ovulation est déclenchée par un pic de LH (décharge ovulatoire, ≈ 25 ng·mL⁻¹, avec un petit pic de FSH), provoqué par le rétrocontrôle positif d’un taux élevé d’œstradiol sécrété par le follicule mûr.</p>')
H.append(bac("Déterminisme de l’ovulation", "À la fin de la phase folliculaire, le follicule mûr sécrète de fortes doses d’œstradiol. Ce taux élevé, dépassant un seuil et maintenu suffisamment longtemps, exerce un rétrocontrôle positif sur le complexe hypothalamo-hypophysaire : il stimule la sécrétion de GnRH et provoque une sécrétion brutale de LH (et de FSH), la décharge ovulatoire. Ce pic de LH déclenche la reprise de la méiose puis, environ 36 h après le début du pic, la rupture du follicule mûr, avec expulsion de l’ovocyte II : c’est l’ovulation."))
H.append(f'<figure>{figs.cycle_fig()}<figcaption>Allure des hormones au cours d’un cycle de 28 jours, et type de rétrocontrôle à chaque période. Les courbes sont des allures : lis toujours les valeurs et les unités sur le document du sujet (E2 en pg·mL⁻¹, P en ng·mL⁻¹ ; 1 ng = 1 000 pg).</figcaption></figure>')
H.append('<h3>Rôles de la FSH et de la LH chez la femme</h3><ul>'
 '<li><b>FSH</b> : croissance des follicules et leur sécrétion d’E2 ; recrutement de nouveaux follicules en fin de cycle.</li>'
 '<li><b>LH</b> : reprise de la méiose de l’ovocyte I ; son <b>pic déclenche l’ovulation</b> ; transforme le follicule rompu en corps jaune (lutéinisation) ; stimule la sécrétion d’E2 et de P par le corps jaune.</li></ul>')
H.append(tbl(["Expérience (guenons)", "Résultat", "Conclusion"], [
 ["Ovariectomie", "LH élevée et constante (≈ 20 ng·mL⁻¹)", "Les ovaires exercent un RC (−) : ablation = levée"],
 ["E2 à faible dose (≈ 60 pg·mL⁻¹)", "LH chute (≈ 5–10 ng·mL⁻¹)", "E2 faible : RC (−)"],
 ["E2 à forte dose (≈ 500 pg·mL⁻¹)", "Pic de LH (≈ 35 ng·mL⁻¹)", "E2 fort, au-dessus d’un seuil : <b>RC (+)</b>"],
 ["E2 forte dose + P maintenue élevée", "LH faible et constante", "La progestérone annule le RC (+)"]]))
H.append(tbl(["Jours", "Hormones ovariennes (origine)", "Gonadostimulines", "Rétrocontrôle"], [
 ["J1–J5", "E2 faible (follicules tertiaires), pas de P", "FSH ↑", "Levée du frein"],
 ["J5–J11", "E2 faible et croissant (follicule dominant)", "FSH ↓ → atrésie", "RC (−)"],
 ["J12–J14", "E2 élevé, 1er pic (follicule mûr)", "Pic de LH (+ petit pic de FSH) → ovulation", "<b>RC (+)</b>"],
 ["J14–J26", "E2 (2e pic) + P (corps jaune)", "LH et FSH ↓", "RC (−) ; P bloque le RC (+)"],
 ["J26–J28", "Chute de E2 et P (régression du corps jaune)", "FSH ↑", "Levée du RC (−)"]]))
H.append(f'<figure>{figs.reg_female()}<figcaption>Régulation du cycle chez la femme : un même œstradiol freine (faible dose, ou avec P) ou stimule (forte dose). CHH → ovaire → utérus : FSH et LH ne commandent pas l’utérus directement.</figcaption></figure>')
H.append(bac("Déterminisme de la menstruation", "En l’absence de fécondation, le corps jaune régresse à la fin du cycle, ce qui entraîne une chute des taux plasmatiques d’œstradiol et de progestérone. Privée de ces hormones, la dentelle utérine n’est plus entretenue : ses vaisseaux spiralés se contractent, sa partie superficielle se nécrose et se détache, et la rupture des vaisseaux provoque l’écoulement sanguin des règles."))
H.append(bac("Déterminisme de l’atrésie folliculaire", "Le follicule tertiaire dominant sécrète de l’œstradiol à faibles doses, qui exerce un rétrocontrôle négatif sur le complexe hypothalamo-hypophysaire et inhibe la sécrétion de FSH. La baisse du taux de FSH qui en résulte ne permet plus la croissance des autres follicules recrutés, moins sensibles : ils dégénèrent, c’est l’atrésie folliculaire."))
H.append(bac("Régulation du cycle sexuel (synthèse)", "L’hypothalamus sécrète de façon pulsatile la GnRH, qui stimule la sécrétion de FSH et de LH par l’hypophyse antérieure. En phase folliculaire, la FSH stimule la croissance des follicules et leur sécrétion d’œstradiol ; l’œstradiol à faible dose exerce un rétrocontrôle négatif. Juste avant l’ovulation, le follicule mûr sécrète un taux élevé d’œstradiol qui exerce un rétrocontrôle positif : la décharge de LH déclenche l’ovulation. En phase lutéale, la LH transforme le follicule rompu en corps jaune qui sécrète œstradiol et progestérone ; ces deux hormones exercent un rétrocontrôle négatif. À la fin du cycle, la régression du corps jaune fait chuter les hormones ovariennes : c’est la menstruation, et la levée du rétrocontrôle négatif permet la remontée de la FSH et le début d’un nouveau cycle."))
H.append(box("Pièges sur l’ovulation", "<ul><li>Pic de LH, pas chute. Les règles ne sont pas déclenchées par la LH ou la FSH mais par la chute de E2 + P.</li><li>Pas de 2e ovulation en phase lutéale malgré le 2e pic d’E2 : la progestérone bloque le RC (+).</li><li>LH constante et <b>élevée</b> = ménopausée ou ovariectomisée. LH constante et <b>faible</b> = enceinte ou sous pilule.</li><li>Le corps jaune sécrète E2 <i>et</i> P.</li></ul>", "trap"))

# ---------------- 4 ----------------
H.append('</div>')
H.append('<div class="th fec">')
H.append('<h2 data-t="Conditions de la fécondation"><span class="n">4</span><span class="tt">Conditions de la fécondation</span></h2>')
H.append('<p class="lead">La fécondation — rencontre d’un spermatozoïde et d’un ovocyte II puis fusion de leurs noyaux, dans le tiers supérieur de la trompe — n’est possible que si quatre conditions sont réunies.</p>')
H.append('<h3>1. Un sperme normal (fécondant) : le spermogramme</h3>')
H.append(tbl(["Critère", "Valeur normale", "Anomalie"], [
 ["Volume", "3 à 5 mL par éjaculation", "—"],
 ["pH, viscosité", "Alcalin ≈ 7,2 à 7,8 ; viscosité normale", "—"],
 ["Numération", "> 60 millions de spz/mL", "Oligospermie (trop peu) · azoospermie (aucun)"],
 ["Mobilité", "> 50 % mobiles après 1 h", "Spermatozoïdes peu ou pas mobiles"],
 ["Morphologie", "> 60 % de formes normales", "Tératospermie (> 40 % de formes atypiques)"]]))
H.append('<h3>2. Des spermatozoïdes capacités</h3>')
H.append(tbl(["Lieu de prélèvement", "Fécondants ?", "Pourquoi"], [
 ["Tubes séminifères", "Non", "Immobiles, sans antigène de reconnaissance"],
 ["Épididyme", "Oui", "<b>Capacitation</b> : mobilité + antigène membranaire glycoprotéique de reconnaissance"],
 ["Urètre", "Non", "<b>Décapacitation</b> : antigène masqué par un facteur des sécrétions des glandes annexes"],
 ["Trompes", "Oui", "Facteur décroché en traversant la glaire filante : pouvoir fécondant retrouvé"]]))
H.append('<h3>3. Un rapport sexuel pendant la période de fécondité</h3><ul>'
 '<li>Date de l’ovulation : 14 jours avant les règles suivantes.</li>'
 '<li>Durée de vie dans les voies féminines : spermatozoïdes ≈ 3 j ; ovocyte ≈ 2 j.</li>'
 '<li>Glaire cervicale perméable seulement autour de l’ovulation (pic d’E2) ; elle filtre : seuls les spermatozoïdes normaux et mobiles passent.</li></ul>')
H.append(box("Calculer la période de fécondité", "<p>1) Ovulation = durée du cycle − 14. 2) Période = de 3 j avant (survie des spz) à 2 j après (survie de l’ovocyte). 3) Conclure par une période, pas une date. <i>Exemple</i> : cycle de 28 j commencé le 5/9 → ovulation le 18/9 → fécondité du 15 au 20 septembre.</p>"))
H.append('<h3>4. Des voies génitales féminines saines</h3><p>Trompes perméables (non obstruées) et sécrétions vaginales pas trop acides, sinon les spermatozoïdes meurent avant la rencontre.</p>')
H.append(bac("Conditions de la fécondation", "La fécondation exige : un sperme normal (volume, pH, numération, mobilité et morphologie normaux) ; des spermatozoïdes capacités, qui ont acquis leur pouvoir fécondant dans l’épididyme et l’ont retrouvé en traversant la glaire cervicale ; un rapport sexuel pendant la période de fécondité, autour de l’ovulation, quand la glaire est filante et perméable ; des voies génitales féminines saines et perméables."))
H.append(box("Piège", "<p>La décapacitation ne se fait pas dans l’épididyme : capacitation dans l’épididyme, décapacitation dans l’urètre, restauration après la glaire cervicale.</p>", "trap"))

# ---------------- 5 ----------------
H.append('<h2 data-t="Étapes de la fécondation"><span class="n">5</span><span class="tt">Étapes de la fécondation</span></h2>')
H.append('<p class="lead">Dans le tiers supérieur de la trompe, peu après l’ovulation, toujours dans cet ordre : rencontre → reconnaissance → réaction acrosomique → fusion → réaction corticale → fin de la méiose → pronucléi → caryogamie.</p>')
H.append(tbl(["Stade", "Étape", "Ce qui se passe"], [
 ["A", "Rencontre", "L’ovocyte II descend la trompe (contractions, courant liquidien) ; les spermatozoïdes remontent à contre-courant ; piégés dans la corona radiata, qui se rétracte et les amène sur la zone pellucide."],
 ["B", "Reconnaissance", "L’antigène membranaire (glycoprotéines) du spermatozoïde se fixe sur des récepteurs spécifiques de la zone pellucide → gamètes de la même espèce."],
 ["C", "Réaction acrosomique", "Les enzymes de l’acrosome hydrolysent localement la zone pellucide → pénétration jusqu’à l’espace périovocytaire."],
 ["D", "Fusion des membranes", "Les membranes plasmiques fusionnent ; le noyau et le centriole proximal du spermatozoïde entrent dans l’ovocyte."],
 ["E", "Réaction corticale", "Les granules corticaux libèrent par exocytose des enzymes qui détruisent les récepteurs de la zone pellucide → <b>monospermie</b>."],
 ["F", "Réveil physiologique", "Activation : synthèse de protéines à partir des réserves ; reprise de la DE."],
 ["G", "Fin de la méiose", "Achèvement de la DE et expulsion du <b>2e globule polaire</b>."],
 ["H", "Pronucléi", "Les noyaux gonflent : pronucléus mâle (n) et femelle (n) ; aster issu du centriole ; réplication de l’ADN ; rapprochement."],
 ["I", "Caryogamie", "Fusion des pronucléi → cellule-œuf 2n = 46 chromosomes déjà dupliqués."],
 ["J", "1re mitose", "L’œuf se divise en 2 cellules."]]))
H.append(bac("La fécondation en quatre lignes", "La fécondation a lieu dans le tiers supérieur de la trompe. Un spermatozoïde capacité reconnaît l’ovocyte II grâce à son antigène membranaire, qui se lie aux récepteurs de la zone pellucide ; les enzymes de l’acrosome perforent la zone pellucide et les membranes fusionnent. La réaction corticale assure la monospermie. L’ovocyte achève sa méiose et expulse le 2e globule polaire ; les deux pronucléi répliquent leur ADN puis fusionnent (caryogamie) : l’œuf est diploïde."))
H.append(box("Ne pas confondre", "<ul><li>Enzymes de l’<b>acrosome</b> → perforent la zone pellucide. Enzymes des <b>granules corticaux</b> → détruisent les récepteurs (monospermie). La <b>reconnaissance</b> = antigène + récepteur, pas des enzymes.</li><li><b>1er globule polaire</b> : avant l’ovulation (fin de DR). <b>2e globule polaire</b> : à la fécondation (fin de DE) ; il porte le même allèle que l’ovule fécondé.</li><li>Réaction acrosomique = spermatozoïde. Réaction corticale = ovocyte.</li></ul>", "trap"))

# ---------------- 6 ----------------
H.append('<h2 data-t="Conséquences de la fécondation"><span class="n">6</span><span class="tt">Conséquences de la fécondation</span></h2>')
H.append('<p class="lead">La fécondation rétablit la diploïdie, fixe le sexe génétique, crée un individu génétiquement unique et déclenche le développement de l’œuf.</p>')
H.append(tbl(["Conséquence", "Explication"], [
 ["<b>Rétablissement de la diploïdie</b>", "n = 23 + n = 23 → œuf 2n = 46. Avec la méiose, elle maintient le caryotype de l’espèce constant d’une génération à l’autre."],
 ["<b>Détermination du sexe génétique</b>", "L’ovocyte II apporte toujours un X ; le spermatozoïde apporte X ou Y. 23,X + 23,X → 46,XX (fille) ; 23,X + 23,Y → 46,XY (garçon). C’est le gamète mâle qui fixe le sexe."],
 ["<b>Nouvelle combinaison génétique</b>", "Union au hasard de deux gamètes déjà différents (brassage de la méiose) → œuf unique, moitié paternel, moitié maternel : diversité des individus."],
 ["<b>Activation de l’ovocyte</b>", "Réveil physiologique, synthèse de protéines, achèvement de la méiose (2e globule polaire)."],
 ["<b>Monospermie</b>", "La réaction corticale empêche l’entrée d’autres spermatozoïdes (pas de polyspermie)."],
 ["<b>Début du développement</b>", "1re mitose, segmentation, nidation au 7e jour."],
 ["<b>Début de la grossesse</b>", "HCG du trophoblaste → corps jaune gestatif maintenu → E2 + P élevées → pas de règles et RC (−) sur le CHH (pas d’ovulation)."]]))
H.append('<p class="small">Tes cours ne regroupent pas ces conséquences dans un seul encadré : cette liste rassemble ce qu’ils disent en 0.1, 3.2 et 3.3. Vérifie la liste exacte attendue par ta professeure.</p>')

# ---------------- 7 ----------------
H.append('</div>')
H.append('<div class="th gro">')
H.append('<h2 data-t="Grossesse, pilule, PMA"><span class="n">7</span><span class="tt">Grossesse, pilule, PMA</span></h2>')
H.append('<p class="lead">L’œuf se segmente dans la trompe, s’implante au 7e jour ; l’HCG puis le placenta maintiennent la grossesse.</p>')
H.append(tbl(["Moment", "Stade", "Lieu"], [
 ["12e–24e h", "Fécondation → cellule-œuf", "Tiers supérieur de la trompe"],
 ["36e h · 2e j · 60e h", "2 · 4 · 8 cellules (mitoses de segmentation, sans croissance)", "Trompe"],
 ["4e j", "Morula (≈ 64 cellules)", "Arrivée dans l’utérus"],
 ["5e j", "Blastocyste : cavité, bouton embryonnaire, couche périphérique", "Cavité utérine"],
 ["7e j", "<b>Nidation</b> : le trophoblaste sécrète des enzymes qui creusent l’endomètre", "Dentelle utérine"]]))
H.append('<h3>Placenta : trois rôles</h3><ul>'
 '<li><b>Nutritif</b> : eau, glucose, acides aminés, sels minéraux, vitamines et O₂ vers le fœtus ; CO₂ et urée vers la mère. Les deux sangs ne se mélangent pas (échanges à travers les villosités).</li>'
 '<li><b>Protecteur</b> : laisse passer les anticorps maternels ; arrête beaucoup de bactéries et de toxiques. Barrière imparfaite : virus, alcool, nicotine, cocaïne, caféine, sulfamides, antibiotiques la traversent.</li>'
 '<li><b>Endocrine</b> : le trophoblaste sécrète l’<b>HCG</b> (action voisine de la LH) → maintient le corps jaune → corps jaune gestatif qui sécrète E2 + P. À partir de la <b>11e semaine</b>, le placenta sécrète lui-même E2 + P ; l’HCG diminue.</li></ul>')
H.append(bac("Ovariectomie pendant la grossesse", "Avant la 11e semaine, l’avortement s’explique par la destruction de la dentelle utérine, suite à la chute des hormones ovariennes provoquée par l’ovariectomie : les œstrogènes et la progestérone sont alors sécrétés par le corps jaune gestatif sous l’effet de l’HCG. Après la 11e semaine, la gestation se poursuit : c’est le placenta, issu du trophoblaste, qui sécrète lui-même les œstrogènes et la progestérone jusqu’à l’accouchement."))
H.append('<p><b>Pas de règles pendant la grossesse</b> : E2 + P élevées maintiennent la dentelle et exercent un RC (−) permanent sur le CHH → ni croissance folliculaire ni ovulation.</p>')
H.append('<h3>Pilule combinée</h3><p>Éthinylœstradiol 0,035 mg + progestatif 2 mg ; 21 comprimés dès J1, à heure fixe, puis 7 jours d’arrêt.</p><ul>'
 '<li><b>CHH</b> : RC (−) permanent → pas de pic de FSH (pas de croissance folliculaire) ni de pic de LH → <b>pas d’ovulation</b> (anti-ovulatoire).</li>'
 '<li><b>Utérus</b> : progestatif dès le début du cycle → muqueuse impropre à la nidation (anti-nidatoire) ; glaire épaisse imperméable.</li>'
 '<li>Les « règles » à l’arrêt = <b>hémorragie de privation</b>. La pilule ne fait pas avorter et ne rend pas stérile.</li></ul>')
H.append(bac("Mode d’action de la pilule", "La pilule combinée, formée d’œstrogènes et d’un progestatif de synthèse, agit à deux niveaux. Sur le complexe hypothalamo-hypophysaire, elle exerce un rétrocontrôle négatif permanent qui freine la sécrétion de FSH et de LH : pas de croissance folliculaire et pas de pic de LH, donc pas d’ovulation (effet anti-ovulatoire). Sur l’utérus, le progestatif pris dès le début du cycle rend la muqueuse impropre à la nidation (effet anti-nidatoire)."))
H.append('<h3>Stérilité et FIVETE</h3>')
H.append(tbl(["Stérilité masculine", "Stérilité féminine"], [
 ["Oligospermie · azoospermie · tératospermie · spermatozoïdes immobiles", "Trompes obstruées · cause ovarienne ou hormonale (CHH) · stérilité immunologique (anticorps anti-spz, glaire hostile)"]]))
H.append('<p><b>FIVETE</b> (fécondation in vitro et transfert d’embryon) : pour trompes obstruées, stérilité immunologique, oligospermie. Inutile en cas d’azoospermie.</p><ol>'
 '<li>Induction de l’ovulation par des analogues de la FSH et de la GnRH (plusieurs follicules mûrs).</li>'
 '<li>Prélèvement des ovocytes par ponction des follicules (échographie ou cœlioscopie).</li>'
 '<li>Traitement du sperme : capacitation et sélection.</li>'
 '<li>Mise en contact des gamètes dans un milieu de culture à 37 °C.</li>'
 '<li>Culture 48 h, sélection des embryons à 2–4 cellules.</li>'
 '<li>Transfert de l’embryon dans l’utérus par cathéter.</li></ol>')
H.append('<p class="small"><b>Hygiène de la grossesse</b> (manuel, à confirmer pour le DS) : ni tabac, ni alcool, ni drogues ; vaccination contre la rubéole ; certificat prénuptial ; pas de viande mal cuite ni de contact avec les chats (toxoplasme) ; contrôles médicaux réguliers ; sport léger (marche, natation).</p>')

# ---------------- 8 ----------------
H.append('</div>')
H.append('<div class="th gen">')
H.append('<div class="part"><span class="pn">II</span><span class="pt">Génétique humaine</span></div>')
H.append('<h2 data-t="Génétique humaine : méthode"><span class="n">8</span><span class="tt">Génétique humaine : méthode</span></h2>')
H.append('<p class="lead">Arbre (souvent + électrophorèse) : trouver la dominance, discuter la localisation hypothèse par hypothèse, puis écrire les génotypes.</p>')
H.append('<p><b>Difficultés de la génétique humaine</b> : croisements impossibles à diriger ; longue durée de génération et de grossesse, faible fécondité (pas de statistiques) ; garniture chromosomique complexe et nombreux gènes. Solutions : arbres généalogiques, caryotypes, analyse de l’ADN.</p>')
H.append('<ol><li><b>Dominance</b> : parents sains → enfant malade : l’allèle de la maladie est <b>récessif</b>. Parents malades → enfant sain : il est <b>dominant</b>. Puis écrire le couple d’allèles (ex. N, m avec N domine m).</li>'
 '<li><b>Localisation</b> : tester Y, puis X, puis autosome. Un seul contre-exemple suffit pour rejeter ; pour retenir, chaque individu doit avoir un génotype possible.</li>'
 '<li><b>Données moléculaires</b> : électrophorèse, nombre d’allèles, quantité d’ADN, caryotype du fœtus. Commencer par le génotype d’un parent.</li>'
 '<li><b>Génotypes et fœtus</b> : sexe (caryotype), ce qu’il reçoit de chaque parent.</li></ol>')
H.append(tbl(["Localisation", "Homme sain", "Homme malade", "Femme saine", "Femme malade"], [
 ["Autosome (A > a)", "A//A ou A//a", "a//a", "A//A ou A//a", "a//a"],
 ["Lié à X (A > a)", "X<sup>A</sup>//Y", "X<sup>a</sup>//Y", "X<sup>A</sup>//X<sup>A</sup> ou X<sup>A</sup>//X<sup>a</sup>", "X<sup>a</sup>//X<sup>a</sup>"],
 ["Lié à Y", "X//Y<sup>A</sup>", "X//Y<sup>a</sup>", "X//X", "—"]]))
H.append(tbl(["Hypothèse testée", "Rejetée si on voit…"], [
 ["Lié à Y", "Une femme atteinte ; ou un fils atteint de père sain"],
 ["Récessif lié à X", "Une fille atteinte de père sain ; ou une mère atteinte avec un fils sain"],
 ["Dominant lié à X", "Un fils atteint de mère saine ; ou un père atteint avec une fille saine"],
 ["Dominant autosomal", "Deux parents sains avec un enfant atteint"],
 ["Récessif autosomal", "Jamais par l’arbre seul : il faut une donnée (« ne possède pas l’allèle », électrophorèse)"]]))
H.append(bac("Rejeter / retenir", "Rejet : « Dans ce cas, III2 malade aurait hérité l’allèle de la maladie de son père II2, qui devrait être malade ; or ce n’est pas le cas : II2 est sain. Hypothèse à rejeter. »", "Retenue : « I2 et II4 sains doivent être hétérozygotes S//m parce qu’ils ont donné l’allèle m à leurs enfants malades II3 et III3, ce qui est possible. Hypothèse à retenir. »"))
H.append(tbl(["Mode (exemples)", "Signature sur l’arbre"], [
 ["Autosomal récessif (albinisme, phénylcétonurie, drépanocytose)", "Garçons = filles ; saute des générations ; parents sains hétérozygotes"],
 ["Autosomal dominant (polydactylie)", "Tout atteint a un parent atteint ; malades souvent hétérozygotes"],
 ["Récessif lié à X (myopathie de Duchenne, hémophilie, daltonisme)", "Surtout des garçons, nés de mères conductrices saines"],
 ["Dominant lié à X (hypophosphatémie)", "Père atteint → toutes ses filles atteintes, aucun fils"],
 ["Lié à Y (hypertrichose des oreilles)", "Seuls les hommes ; tous les fils d’un père atteint"]]))
H.append('<h3>Lire une électrophorèse (une bande = un allèle)</h3>')
H.append(tbl(["Observation", "Déduction"], [
 ["Malade avec un seul allèle", "Cet allèle est l’allèle de la maladie"],
 ["Sain avec un seul allèle", "Cet allèle est l’allèle normal"],
 ["Hétérozygote sain / hétérozygote malade", "Maladie récessive / dominante"],
 ["Homme (ou fœtus XY) avec 2 allèles différents", "Gène autosomal"],
 ["Parent à un seul allèle et enfant qui ne l’a pas", "Pas autosomal ; un fils sans l’allèle de son père a reçu Y → lié à X"],
 ["Homme avec un seul exemplaire (≈ moitié de la quantité d’ADN)", "Lié à X ou à Y"],
 ["Fille avec 0 exemplaire / fille qui possède un allèle", "Lié à Y / pas lié à Y"],
 ["Allèle présent chez tous alors que certains seulement sont malades", "Cet allèle est récessif"]]))
H.append('<p>Nombre d’exemplaires : autosome → 2 chez ♂ et ♀ ; X → ♂ 1, ♀ 2 ; Y → ♂ 1, ♀ 0.</p>')
H.append(box("Pièges", "<ul><li>« Dominant » ne veut pas dire « homozygote » : un malade issu d’un parent sain est hétérozygote.</li><li>Relis toujours l’énoncé pour une donnée du type « II5 ne porte pas l’allèle muté » : c’est elle qui rejette l’autosome.</li><li>Commence par chercher le génotype d’un parent. Le barème « accepte tout autre raisonnement correct ».</li></ul>", "trap"))

# ---------------- 9 ----------------
H.append('<h2 data-t="Consanguinité et diagnostic prénatal"><span class="n">9</span><span class="tt">Consanguinité et diagnostic prénatal</span></h2>')
H.append('<p><b>Mariage consanguin</b> : union de deux individus apparentés ayant au moins un ancêtre commun. Il augmente le risque d’enfants atteints d’une maladie récessive présente dans la famille, en augmentant la probabilité de rencontre des allèles récessifs (rapprochement des hétérozygotes).</p>')
H.append(tbl(["Couple", "Calcul du risque d’enfant a//a"], [
 ["Non apparentés (hétérozygotes 1/50)", "1/50 × 1/50 × 1/4 = <b>1/10 000</b>"],
 ["Cousins germains, un oncle atteint", "Parent sain hétérozygote : 2/3 ; transmet a : 1/2 → cousin porteur 1/3 ; risque = 1/3 × 1/3 × 1/4 = <b>1/36</b>"]]))
H.append('<p><b>Diagnostic prénatal</b> : détecte avant la naissance une anomalie <b>chromosomique</b> (nombre ou structure) ou <b>génique</b> (séquence d’ADN). Conseillé aux couples à risque : femme âgée, mariage consanguin, antécédents familiaux.</p>')
H.append(tbl(["Technique", "Prélèvement", "Moment"], [
 ["Villosités choriales", "Cellules fœtales par le col de l’utérus", "8e–10e semaine (le plus précoce)"],
 ["Amniocentèse", "Liquide amniotique avec cellules fœtales (aiguille, sous échographie)", "17e semaine ; résultats 3 semaines après"],
 ["Sang fœtal", "Sang du cordon (fœtoscopie)", "18e–20e semaine"]]))
H.append('<p>Cellules cultivées à 37 °C, puis : <b>caryotype</b> pour les anomalies chromosomiques ; électrophorèse des protéines ou <b>sonde moléculaire</b> pour les maladies géniques.</p>')
H.append('<p><b>Caryotype</b> : colchicine (bloque en métaphase, chromosomes condensés à 2 chromatides) → photographie → classement par paires (taille, forme, centromère). Homme 46 = 44 + XY ; femme 46 = 44 + XX.</p>')
H.append('<p><b>Trisomie 21</b> : 47 chromosomes (45 + XY ou 45 + XX). Cause : <b>non-disjonction</b> des deux chromosomes 21 lors de la méiose d’un parent (souvent la mère âgée), à la DR ou à la DE → gamète à deux chromosomes 21 + gamète normal → œuf à trois chromosomes 21. Elle ne se discute pas sur un arbre.</p>')
H.append(bac("Électrophorèse de l’hémoglobine", "Soit le couple d’allèles (N, m), N domine m. L’électrophorèse montre que chaque parent possède HbA et HbS : ils sont hétérozygotes N//m. Le fœtus ne possède que HbS : il est malade, m//m. (HbA, plus électronégative, migre plus vite que HbS.)"))

# ---------------- 10 ----------------
H.append('<h2 data-t="Étapes de l’analyse de l’ADN"><span class="n">10</span><span class="tt">Étapes de l’analyse de l’ADN</span></h2>')
H.append('<p class="lead">On recherche un gène défectueux en découpant l’ADN, en séparant les fragments puis en repérant le gène avec une sonde radioactive complémentaire.</p>')
H.append('<ul><li><b>Sonde moléculaire</b> : séquence de nucléotides marquée radioactivement, qui s’hybride par complémentarité avec le gène recherché.</li>'
 '<li><b>Enzyme de restriction</b> : enzyme bactérienne qui coupe l’ADN au niveau de séquences précises.</li></ul>')
H.append(tbl(["", "Étape", "Ce qu’on fait"], [
 ["1", "<b>Extraction et fragmentation</b>", "On extrait l’ADN des cellules (fœtales) et on le coupe par des enzymes de restriction"],
 ["2", "<b>Électrophorèse</b>", "Séparation des fragments d’ADN selon leur taille"],
 ["3", "<b>Transfert</b>", "Les fragments sont transférés sur une feuille de nitrocellulose"],
 ["4", "<b>Dénaturation + sonde</b>", "Séparation des deux brins (chaleur ou NaOH), puis incubation avec la sonde radioactive, qui s’hybride au gène complémentaire"],
 ["5", "<b>Autoradiographie</b>", "Révélation des bandes où la sonde s’est fixée (couple gène–sonde)"]]))
H.append('<div class="chain">Mémo : <b>E</b>xtraire-couper → <b>É</b>lectrophorèse → <b>T</b>ransfert → <b>D</b>énaturer + sonde → <b>A</b>utoradiographie</div>')
H.append('<p><b>Exploiter le résultat</b> : chaque bande = un allèle ; compare les bandes du fœtus à celles des parents (tableau de la section 8). Quantité d’ADN : un individu à la moitié de la quantité des autres n’a qu’un allèle (chez un homme : gène lié à X) ; une hétérozygote a la somme des deux (1,3 kb + 1 kb = 2,3 kb). Conclusion attendue : fœtus sain, porteur ou malade.</p>')

# ---------------- 11 legends ----------------
H.append('</div>')
H.append('<div class="th rev">')
H.append('<div class="part"><span class="pn">III</span><span class="pt">Révision</span></div>')
H.append('<h2 data-t="Légendes de schémas à connaître"><span class="n">11</span><span class="tt">Légendes de schémas à connaître</span></h2>')
H.append('<p class="lead">Au DS, on te demande souvent d’annoter un schéma. Les numéros changent d’un sujet à l’autre : apprends les noms et repère-les par leur position. Cache la liste et récite-la en regardant la figure.</p>')
def fig_leg(img, title, items, cap, w="100%", side=False, extra=""):
    lg = leg(items) if items else ""
    if side:
        return f'<div class="figwrap"><div class="figleg side"><div class="fi"><img src="file:///home/claude/build/img/{img}" style="width:100%"></div><div class="fl"><h3>{title}</h3>{lg}{extra}</div></div><p class="cap">{cap}</p></div>'
    return f'<div class="figwrap"><div class="figleg"><h3>{title}</h3><img src="file:///home/claude/build/img/{img}" style="width:{w}">{lg}{extra}</div><p class="cap">{cap}</p></div>'
H.append(fig_leg("p18-000.png","Appareil génital masculin (a face · b profil)",[(1,"testicule"),(2,"épididyme"),(3,"canal déférent"),(4,"urètre (canal uro-génital)"),(5,"vésicule séminale"),(6,"vessie"),(7,"prostate"),(8,"glande de Cowper"),(9,"corps caverneux"),(10,"corps spongieux"),(11,"gland"),(12,"prépuce"),(13,"pénis (verge)")],"Fig. — Appareil génital de l’homme [cours, fig. 7 ; manuel, doc. 3, p. 9]. Version légendée en toutes lettres : livre, fig. 1.3.","92%"))
H.append(fig_leg("p36-000.png","Appareil génital féminin (a face · b profil)",[(1,"ovaire"),(2,"pavillon"),(3,"trompe (oviducte)"),(4,"endomètre"),(5,"myomètre"),(6,"col de l’utérus"),(7,"vulve"),(8,"orifice génital"),(9,"petite lèvre"),(10,"grande lèvre"),(11,"vagin"),(12,"utérus")],"Fig. — Appareil génital de la femme [cours, fig. 26].","92%"))
H.append(fig_leg("p23-000.png","Spermatozoïde (≈ 60 µm)",[("T","tête : acrosome + noyau haploïde"),("PI","pièce intermédiaire : centrosome + mitochondries"),("Q","queue : flagelle + membrane plasmique")],"Fig. — Structure du spermatozoïde [cours, fig. 16 ; manuel, doc. 8].","88%"))
H.append(fig_leg("p25-000.png","Paroi du tube séminifère",[("a","spermatogonie (2n = 46)"),("b","spermatocyte I (2n = 46, doubles)"),("c","spermatocyte II (n = 23, doubles)"),("d","spermatide (n = 23)"),("e","spermatozoïde (n = 23)"),("·","cellule de Sertoli · enveloppe conjonctive")],"Fig. — Coupe de tube séminifère : photo (× 1000) et schéma d’interprétation [cours, fig. 17 ; manuel, doc. 9]. De la périphérie vers la lumière : a → e.","92%"))
H.append(fig_leg("p37-001.png","Ovocyte II (≈ 100 µm)",[(1,"cellules folliculaires (corona radiata)"),(2,"zone pellucide"),(3,"cytoplasme"),(4,"1er globule polaire"),(5,"matériel nucléaire bloqué en métaphase II"),(6,"espace périovocytaire"),(7,"granules corticaux")],"Fig. — Ovocyte II : photo (× 400) et schéma [cours, fig. 28].",side=True))
H.append(fig_leg("p45-002.png","Endomètre au cours du cycle",[(1,"endomètre"),(2,"dentelle utérine en destruction (règles)"),(3,"couche basale (persiste)"),(4,"glande en tube droite"),(5,"vaisseau sanguin"),(6,"glandes en tubes sinueuses"),(7,"dentelle utérine")],"Fig. — Modifications de l’endomètre, légendées en classe [cours, fig. 38]. Phases : menstruelle J1–5 · postmenstruelle J5–14 · prémenstruelle J14–28.",side=True))
H.append(fig_leg("p39-000.png","Les étapes de la folliculogenèse",[],"Fig. — Follicules primordial, primaire, secondaire, tertiaire et mûr : photos et schémas [cours, fig. 30].",side=True,extra='<div class="legend" style="columns:1">'+''.join(f'<div><span class="num">{n}</span>{s}</div>' for n,s in [("1","primordial : ovocyte I + cellules aplaties"),("2","primaire : 1 couche continue"),("3","secondaire : granulosa, zone pellucide, thèques"),("4","tertiaire : cavités folliculaires"),("5","mûr (De Graaf) : antrum, cumulus oophorus, corona radiata")])+'</div><p style="margin-top:3mm"><b>À légender</b> : thèque externe · thèque interne · granulosa · zone pellucide · ovocyte I · cavité folliculaire (antrum) · cumulus oophorus.</p><p><b>Corps jaune</b> : thèques conservées, grandes cellules lutéiniques (ex-granulosa), nombreux vaisseaux, pas d’ovocyte ni d’antrum.</p>'))

# ---------------- 12 ----------------
H.append('<h2 data-t="Pièges et chiffres"><span class="n">12</span><span class="tt">Pièges et chiffres</span></h2>')
H.append(tbl(["Faux", "Juste"], [
 ["« Après castration, la LH augmente donc le testicule stimule l’hypophyse. »", "La castration lève un RC (−) : le testicule freinait l’hypophyse."],
 ["« Le RC (−) stimule l’hypothalamus. »", "Un RC (−) freine toujours."],
 ["« Les œstrogènes exercent un RC (−). »", "RC (−) à faible dose ; RC (+) à forte dose (seuil + durée) sans progestérone."],
 ["« L’ovulation est déclenchée par une chute de LH. »", "Par un pic de LH."],
 ["« FSH et LH contrôlent l’utérus. »", "CHH → ovaire (FSH, LH) → utérus (E2, P)."],
 ["« La progestérone vient du follicule. »", "Du corps jaune (cellules lutéiniques)."],
 ["« La FSH stimule directement la spermatogenèse. »", "Elle agit sur Sertoli ; testostérone + ABP agit directement."],
 ["« Les gonadostimulines viennent des gonades. »", "De l’hypophyse ; elles agissent sur les gonades."],
 ["« L’ovulation a toujours lieu à J14. »", "14 jours avant les règles suivantes."],
 ["« L’ovule est expulsé. »", "Un ovocyte II bloqué en métaphase II."],
 ["« Le spermatocyte II a 23 chromosomes simples. »", "23 chromosomes doubles."],
 ["« La réduction chromatique a lieu à la différenciation. »", "À la DR."],
 ["« La spermatogenèse a lieu dans la lumière du tube. »", "Dans la paroi."],
 ["« Les règles détruisent tout l’endomètre ; elles terminent le cycle. »", "La couche basale persiste ; les règles marquent J1."],
 ["« La température permet de prévoir l’ovulation. »", "Elle confirme une ovulation passée."],
 ["« Le pic de P est plus haut que celui d’E2. »", "Unités différentes : 1 ng = 1 000 pg."],
 ["« L’œuf subit la méiose en descendant la trompe. »", "Des mitoses (segmentation)."],
 ["« La pilule fait avorter. »", "Elle empêche l’ovulation et la nidation."],
 ["« L’autosomal récessif est rejeté par l’arbre. »", "Il faut une donnée moléculaire."]]))
H.append(tbl(["Donnée", "Valeur"], [
 ["Puberté", "♂ 12–13 ans · ♀ 11–12 ans · ménopause ≈ 50 ans (45–55)"],
 ["Testicule", "200–300 lobules × 1–4 tubes séminifères"],
 ["Spermatogenèse", "74 j (27 + 23 + 1 + 23) ; 1 spermatocyte I → 4 spz"],
 ["Spermatozoïde / ovocyte II", "≈ 60 µm / ≈ 100 µm"],
 ["Sperme normal", "3–5 mL ; pH 7,2–7,8 ; > 60 M spz/mL ; > 50 % mobiles à 1 h ; > 60 % normaux"],
 ["Survie des gamètes", "spz ≈ 3 j (3–5) ; ovocyte ≈ 1–2 j"],
 ["GnRH", "≈ 1 pulse / 90 min"],
 ["Testostéronémie", "≈ 7 ng·mL⁻¹"],
 ["Stock ovocytaire", "7 M (7e mois fœtal) → 1 M (naissance) → 40 000 (puberté) ; ≈ 400 ovulations"],
 ["Pic de LH", "≈ 25 ng·mL⁻¹, ≈ 36 h avant l’ovulation"],
 ["E2 / P", "pics ≈ 250 et 150 pg·mL⁻¹ / ≈ 15 ng·mL⁻¹ à J21"],
 ["Phase lutéale", "≈ 14 j ; corps jaune max ≈ J21"],
 ["Endomètre", "1 → 3 mm (postmenstruel) ; jusqu’à ≈ 7 mm"],
 ["Développement", "Morula J4 (64 cellules) ; blastocyste J5 ; nidation J7"],
 ["Relais placentaire", "11e semaine"],
 ["Pilule", "21 j + 7 j d’arrêt"],
 ["Risque récessif", "1/10 000 (non apparentés) ; 1/36 (cousins germains)"],
 ["Prélèvements fœtaux", "Villosités 8–10 sem ; amniocentèse 17 sem ; sang fœtal 18–20 sem"],
 ["Trisomie 21", "47 chromosomes (45 + XX ou XY)"]]))
H.append(box("Méthode d’analyse d’un document", "<p>Commence par « le document montre », découpe en périodes avec <b>chiffres et unités</b>, compare au témoin (seulement les différences), puis écris « donc » + la déduction. Une analyse sans déduction perd des points ; une déduction sans chiffres aussi. Donne exactement le nombre d’éléments demandé, dans la forme demandée (tableau, schéma).</p>"))

# ---------------- 13 ----------------
H.append('<h2 class="pb" data-t="Teste-toi"><span class="n">13</span><span class="tt">Teste-toi</span></h2>')
H.append('<p class="lead">Réponds à voix haute ou sur une feuille, sans regarder. Les réponses sont en bas de la page.</p>')
Q = [
 ("Combien de chromosomes et de chromatides a un spermatocyte II ? Une spermatide ?", "23 doubles, 46 chromatides ; 23 simples, 23 chromatides."),
 ("Où a lieu la réduction du nombre de chromosomes ?", "À la division réductionnelle (DR) de la méiose."),
 ("Quelle hormone, sécrétée par quelles cellules, freine la seule FSH chez l’homme ?", "L’inhibine, cellules de Sertoli."),
 ("Pourquoi la FSH seule ne rétablit-elle pas la spermatogenèse ?", "Sans LH, pas de testostérone : l’ABP n’a rien à concentrer."),
 ("À quel stade est bloquée la méiose dans un follicule primordial ? Dans l’ovocyte expulsé ?", "Prophase I ; métaphase II."),
 ("Quand est émis le 1er globule polaire ? Le 2e ?", "Quelques heures avant l’ovulation ; pendant la fécondation."),
 ("Cycle de 32 jours : jour de l’ovulation ?", "J18 (32 − 14)."),
 ("Quel type de rétrocontrôle entre J12 et J14 ? Exercé par quoi ?", "RC (+) d’un taux élevé d’œstradiol (follicule mûr)."),
 ("Pourquoi pas de 2e ovulation en phase lutéale ?", "La progestérone bloque le RC (+) de l’œstradiol."),
 ("Qu’est-ce qui déclenche les règles ?", "La chute de E2 et de P due à la régression du corps jaune."),
 ("Où se fait la capacitation ? La décapacitation ?", "Épididyme ; urètre (levée en traversant la glaire)."),
 ("Quelles enzymes assurent la monospermie ?", "Celles des granules corticaux (réaction corticale)."),
 ("Ordre : caryogamie, réaction acrosomique, 2e globule polaire, reconnaissance.", "Reconnaissance → réaction acrosomique → 2e globule polaire → caryogamie."),
 ("Qui détermine le sexe de l’enfant et pourquoi ?", "Le spermatozoïde : il apporte X ou Y ; l’ovocyte apporte toujours X."),
 ("Ovariectomie à la 13e semaine de grossesse : conséquence ?", "Aucune : le placenta sécrète E2 + P depuis la 11e semaine."),
 ("Les 5 étapes de l’analyse de l’ADN ?", "Extraction-fragmentation, électrophorèse, transfert, dénaturation + sonde, autoradiographie."),
 ("Une fille atteinte a un père sain : quelle hypothèse est rejetée ?", "Récessive liée à X (et liée à Y)."),
 ("Un homme sain possède deux allèles différents : que conclure ?", "Le gène est autosomal."),
 ("Risque pour un enfant de deux cousins germains dont un oncle est atteint ?", "1/36."),
 ("Origine de la trisomie 21 ?", "Non-disjonction des chromosomes 21 lors de la méiose d’un parent."),
]
H.append('<ol class="q">' + "".join(f"<li>{q}</li>" for q, a in Q) + '</ol>')
H.append('<h3>Réponses</h3><ol class="q answers">' + "".join(f"<li>{a}</li>" for q, a in Q) + '</ol>')
H.append('<h2 data-t="Check-list de la veille"><span class="n">✓</span><span class="tt">Check-list de la veille</span></h2><ul class="check">'
 '<li>Je récite les définitions : hormone, RC (−), RC (+), glande mixte, spermatogenèse, ovogenèse, ovulation.</li>'
 '<li>Je trace de mémoire la courbe de Q d’ADN (mâle et femelle).</li>'
 '<li>Je trace les 4 courbes du cycle (FSH, LH, E2, P) avec le type de RC sous chaque période.</li>'
 '<li>Je redessine les schémas de régulation homme et femme.</li>'
 '<li>J’écris sans regarder : ovulation, menstruation, atrésie, conditions et étapes de la fécondation.</li>'
 '<li>Je cite les conséquences de la fécondation.</li>'
 '<li>J’annote les appareils génitaux, l’ovocyte II, le tube séminifère, l’endomètre.</li>'
 '<li>Je récite les 5 étapes de l’analyse de l’ADN et les 3 techniques de prélèvement.</li>'
 '<li>Je refais un arbre de la partie M de mon livre de génétique, hypothèse par hypothèse.</li>'
 '<li>Je relis la section 12 (pièges + chiffres).</li></ul>')

H.append('</div>')
html = f"<!doctype html><html lang='fr'><head><meta charset='utf-8'><title>Résumé · Reproduction humaine et génétique humaine</title><style>{CSS}</style></head><body>{''.join(H)}</body></html>"
open("resume.html", "w").write(html)
HTML(string=html).write_pdf("Résumé Reproduction humaine et Génétique humaine.pdf")
print("ok")
