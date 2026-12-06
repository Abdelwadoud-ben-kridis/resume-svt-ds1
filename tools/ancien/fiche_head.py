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

/* ---- short edition: compact ---- */
html { font-size: 9.4pt; line-height: 1.32; }
@page { margin: 15mm 14mm 13mm 14mm; }
@page :left { margin: 15mm 14mm 13mm 14mm; }
.part { break-before: auto; margin: 5mm 0 4mm; padding: 2mm 0; }
h2 { margin: 5mm 0 2mm; font-size: 14pt; }
h2 .n { min-width: 8mm; height: 8mm; line-height: 8mm; font-size: 10pt; }
h3 { margin: 3mm 0 1.2mm; font-size: 10pt; }
.lead { font-size: 10pt; margin-bottom: 2mm; }
table { font-size: 8.6pt; margin: 1.5mm 0 2.5mm; }
td { padding: .9mm 1.5mm; } th { padding: 1.1mm 1.5mm 1mm; }
.bac, .box, .trap { margin: 4mm 0 2.5mm; padding: 3.6mm 3.5mm 2.2mm; }
.bac p { font-size: 9.4pt; line-height: 1.42; }
figure { margin: 2mm auto; }
figure svg { width: 82% !important; display:block; margin: 0 auto; }
figure.wide svg { width: 100% !important; }
.figleg .legend { columns: 2; }
.cap { margin: 1mm 0 3mm; }
ul, ol { margin: .6mm 0 1.6mm; } li { margin: .4mm 0; }
p { margin: .8mm 0 1.4mm; }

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

