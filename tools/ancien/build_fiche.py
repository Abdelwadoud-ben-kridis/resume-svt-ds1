exec(open('fiche_head.py').read())
CSS += r"""
.top { border-top: 2.5pt solid #1f2d3d; padding-top: 3mm; margin-bottom: 3mm; display:flex; justify-content: space-between; align-items: flex-end; }
.top h1 { font-family:'Lora'; font-weight:400; font-size: 24pt; margin:0; line-height:1.05; }
.top h1 span { display:block; font-family:'Fira Sans'; font-weight:300; font-size: 12.5pt; color:#1b7a8c; margin-top: 1.5mm; }
.top .who { text-align:right; font-size: 8.5pt; color:#333; }
.top .who b { display:block; font-size: 10pt; color:#111; }
.intro { font-size: 9.4pt; margin: 0 0 2mm; }
.map svg { width: 100% !important; }
.lien { border: 0.9pt dashed var(--c); border-radius: 2.5mm; padding: 3.8mm 3.5mm 2mm; margin: 4mm 0 2.5mm; position: relative; break-inside: avoid; }
.lien .t { position:absolute; top:-2.1mm; left:3.5mm; background:white; padding: 0 1.8mm; font-size:7.4pt; letter-spacing:.14em; text-transform:uppercase; font-weight:700; color: var(--c); }
.lien ul { margin: 0; }
.ess { font-weight: 600; }
.ref { color: var(--c); font-weight: 700; font-size: 8pt; }
.figleg.side .fi { flex: 0 0 46%; }
.figleg.side .legend { columns: 2; column-gap: 4mm; }
h2 .kick { font-size: 7.5pt; letter-spacing:.16em; text-transform: uppercase; color: var(--c); font-weight:700; display:block; margin-bottom: .6mm; }
"""
def lien(items):
    return '<div class="lien"><div class="t">Ce qui relie</div><ul>' + "".join(f"<li>{i}</li>" for i in items) + "</ul></div>"
def fiche(n, title, theme, pb=False):
    cls = ' class="pb"' if pb else ''
    return f'<h2{cls} data-t="{title}"><span class="n">{n}</span><span class="tt">{title}</span></h2>'
def R(n): return f'<span class="ref">→ F{n}</span>'

H = []
# ================= PAGE 1 : carte =================
H.append('<div class="th fond">')
H.append('<div class="top"><h1>Résumé<span>Reproduction humaine et santé · Génétique humaine</span></h1><div class="who"><b>Abdelwadoud Ben Kridis</b>SVT · 4e Sc. exp. · DS 1</div></div>')
H.append('<p class="intro"><b>Une seule histoire.</b> L’hypothalamus commande l’hypophyse, qui commande les gonades ; les gonades fabriquent les gamètes par méiose et freinent ou stimulent leur propre commande. Les deux gamètes se rejoignent dans la trompe : l’œuf rétablit 2n, s’implante et entretient lui-même la grossesse. La génétique relit la même méiose et la même fécondation au niveau des allèles. Les fiches suivent ce fil ; <span class="ref">→ F3</span> renvoie à la fiche 3.</p>')
H.append(f'<div class="map">{figs.concept_map()}</div>')
H.append('</div>')

# ================= F1 méiose =================
H.append('<div class="th fond">')
H.append(fiche(1, "La méiose : le point de départ", "fond", pb=True))
H.append('<p class="lead">Tout part de la méiose : elle fait passer de 2n à n chromosomes, sépare les allèles, et la fécondation rétablit 2n. Le caryotype reste stable de génération en génération.</p>')
H.append('<div class="chain">Parent 2n = 46 → méiose → gamètes n = 23 → fécondation → œuf 2n = 46 → mitoses</div>')
H.append('<ul>'
 '<li><b>Diploïde (2n)</b> : chromosomes par paires d’homologues. <b>Haploïde (n)</b> : un chromosome de chaque paire.</li>'
 '<li><b>Chromosome simple</b> = 1 chromatide ; <b>double</b> = 2 chromatides sœurs unies au centromère (après réplication). On compte les chromosomes par les centromères.</li>'
 '<li><b>DR</b> (division réductionnelle) : sépare les <b>homologues</b> → 2n devient n (chromosomes encore doubles). <b>DE</b> (équationnelle) : sépare les <b>chromatides</b> → n reste n, chromosomes simples. Pas de réplication entre DR et DE.</li></ul>')
H.append(tbl(["Cellule (lignée mâle · femelle)", "Chromosomes", "Q d’ADN"], [
 ["Spermatogonie · ovogonie", "2n = 46 simples", "2q"],
 ["Spermatocyte I · ovocyte I", "2n = 46 doubles", "4q"],
 ["Spermatocyte II · ovocyte II · 1er globule polaire", "n = 23 doubles", "2q"],
 ["Spermatide · spermatozoïde · ovotide · 2e globule polaire", "n = 23 simples", "q"]]))
H.append(f'<figure>{figs.dna_fig()}<figcaption>Une montée (réplication), deux chutes de moitié (DR, DE). Chez la femme, deux paliers : blocage en prophase I, puis en métaphase II.</figcaption></figure>')
H.append(lien([
 f"Méiose dans le testicule (continue) et dans l’ovaire (bloquée deux fois) {R(3)}.",
 f"La méiose de l’ovocyte ne se termine qu’à la fécondation : 2e globule polaire {R(5)}.",
 f"La DR sépare les deux allèles d’un gène : chaque gamète n’en reçoit qu’un {R(7)}.",
 f"Une erreur de séparation (non-disjonction) donne la trisomie 21 {R(7)}."]))
H.append('</div>')

# ================= F2 commande hormonale =================
H.append('<div class="th male">')
H.append(fiche(2, "Une même commande chez l’homme et la femme", "male"))
H.append('<p class="lead">Même schéma dans les deux sexes : hypothalamus → GnRH → hypophyse → FSH et LH → gonade → hormones sexuelles, qui rétroagissent sur le complexe hypothalamo-hypophysaire (CHH). Seule différence : chez la femme, l’œstradiol à forte dose exerce un RC positif, d’où le cycle.</p>')
H.append('<ul>'
 '<li><b>Hormone</b> : substance sécrétée par des cellules endocrines dans le sang, qui agit à distance sur des cellules cibles possédant des récepteurs spécifiques. <b>Neurohormone</b> : sécrétée par des neurones (GnRH).</li>'
 '<li><b>RC (−)</b> : le taux élevé d’une hormone diminue l’activité de la glande qui la commande → stabilité. <b>RC (+)</b> : il l’augmente → pic.</li>'
 '<li><b>Levée du RC</b> : on supprime le frein (castration, ovariectomie, ménopause) → FSH et LH augmentent. Ce n’est pas une stimulation.</li></ul>')
H.append(tbl(["", "Homme", "Femme"], [
 ["Commande", "GnRH pulsatile (≈ 1 / 90 min) → FSH + LH", "Idem"],
 ["LH agit sur", "Cellules de Leydig → testostérone", "Follicule mûr (ovulation) puis corps jaune (E2 + P)"],
 ["FSH agit sur", "Cellules de Sertoli → ABP + inhibine", "Follicules → croissance + œstradiol"],
 ["Rétrocontrôles", "Testostérone : RC (−) sur GnRH et LH · inhibine : RC (−) sur FSH", "E2 faible : RC (−) · E2 fort : <b>RC (+)</b> · E2 + P : RC (−)"],
 ["Rythme", "Continu, taux stable (≈ 7 ng·mL⁻¹)", "Cyclique (≈ 28 j)"],
 ["Ablation de la gonade", "Castration → FSH, LH ↑ (levée)", "Ovariectomie / ménopause → FSH, LH ↑ (levée)"],
 ["Organe commandé", "Caractères sexuels, spermatogenèse", "Utérus : FSH et LH n’agissent pas sur lui"]]))
H.append(f'<figure>{figs.reg_male()}<figcaption>Homme. Tirets : rétrocontrôles négatifs.</figcaption></figure>')
H.append(f'<figure>{figs.reg_female()}<figcaption>Femme : le même œstradiol freine (faible dose, ou avec P) ou stimule (forte dose).</figcaption></figure>')
H.append(tbl(["Expérience", "Résultat", "Conclusion"], [
 ["Castration (♂) · ovariectomie (♀)", "FSH et LH ↑", "Levée du RC (−) des gonades"],
 ["Testostérone au castrat", "LH ↓, FSH reste élevée", "Testostérone : RC (−) sur LH"],
 ["Inhibine", "FSH ↓ seulement", "Inhibine : RC (−) sur FSH"],
 ["E2 faible (60 pg·mL⁻¹) à une guenon ovariectomisée", "LH ↓", "RC (−)"],
 ["E2 fort (500 pg·mL⁻¹)", "Pic de LH", "RC (+) au-dessus d’un seuil"],
 ["E2 fort + P élevée", "LH faible et constante", "P bloque le RC (+)"],
 ["GnRH en perfusion continue", "FSH et LH s’effondrent", "La pulsatilité est indispensable"]]))
H.append(bac("Régulation de la fonction testiculaire", "La GnRH, sécrétée de façon pulsatile par l’hypothalamus, stimule la sécrétion de LH et de FSH par l’hypophyse antérieure. La LH stimule la sécrétion de testostérone par les cellules de Leydig ; la FSH stimule la synthèse d’ABP et d’inhibine par les cellules de Sertoli. La testostérone, concentrée par l’ABP, stimule la spermatogenèse. La testostérone exerce un rétrocontrôle négatif sur l’hypothalamus et l’hypophyse, l’inhibine sur la sécrétion de FSH : le taux de testostérone et la production de spermatozoïdes restent stables."))
H.append(lien([
 f"HCG de l’embryon ≈ LH : elle maintient le corps jaune {R(6)}.",
 f"Pilule = E2 + P de synthèse : elle impose le RC (−) de la phase lutéale en permanence {R(6)}.",
 f"Le pic d’E2 qui déclenche le pic de LH rend aussi la glaire filante : ovulation et fécondité coïncident {R(4)} {R(5)}.",
 "LH constante élevée = ménopause / ovariectomie ; LH constante faible = grossesse / pilule."]))
H.append('</div>')

# ================= F3 gamètes =================
H.append('<div class="th fem">')
H.append(fiche(3, "Les gonades fabriquent les gamètes", "fem"))
H.append('<p class="lead">Testicule et ovaire sont des glandes mixtes : ils produisent des gamètes par méiose et des hormones. Le testicule produit en continu ; l’ovaire libère un ovocyte II par cycle.</p>')
H.append('<p><b>Testicule</b> : tubes séminifères → spermatozoïdes (exocrine) ; cellules de Leydig du tissu interstitiel → testostérone (endocrine). Preuve : cryptorchidie bilatérale → stérile mais caractères sexuels normaux. <b>Trajet</b> : tubes → épididyme (maturation, capacitation) → canal déférent → urètre. Liquide séminal : vésicules séminales (fructose), prostate, glandes de Cowper.</p>')
H.append(tbl(["Spermatogenèse (paroi du tube, périphérie → lumière, 74 j)", "Ce qui se passe", "Cellules"], [
 ["Multiplication (≈ 27 j)", "Mitoses", "Spermatogonies 2n simples"],
 ["Accroissement", "Réplication de l’ADN", "Spermatocyte I 2n doubles"],
 ["Maturation : DR (≈ 23 j) puis DE (≈ 1 j)", "Méiose", "Spermatocytes II n doubles → spermatides n simples"],
 ["Différenciation (≈ 23 j)", "Acrosome, flagelle, perte de cytoplasme", "Spermatozoïdes n simples"]]))
H.append(tbl(["Spermatozoïde (≈ 60 µm)", "Sert à…"], [
 ["Acrosome (enzymes)", f"Perforer la zone pellucide {R(5)}"],
 ["Noyau haploïde 23,X ou 23,Y", f"Apporter n chromosomes et fixer le sexe {R(5)}"],
 ["Pièce intermédiaire (mitochondries) + flagelle", "Fournir l’ATP et se déplacer"]]))
H.append(tbl(["Follicule", "Reconnaissance"], [
 ["Primordial", "Ovocyte I + cellules folliculaires aplaties"],
 ["Primaire", "Une couche continue de cellules folliculaires"],
 ["Secondaire", "Plusieurs couches (granulosa), zone pellucide, thèques"],
 ["Tertiaire (cavitaire)", "Plusieurs cavités de liquide folliculaire"],
 ["Mûr (De Graaf, ≈ 2 cm)", "Un antrum, cumulus oophorus, corona radiata"]]))
H.append(tbl(["Ovogenèse", "Événement"], [
 ["Vie fœtale", "Ovogonies multipliées (stock définitif : 7 M au 7e mois → 1 M à la naissance → 40 000 à la puberté) ; ovocytes I bloqués en <b>prophase I</b>"],
 ["Chaque cycle", "Pic de LH → reprise de la méiose ; DR achevée juste avant l’ovulation → ovocyte II + 1er globule polaire, bloqué en <b>métaphase II</b>"],
 ["Fécondation", "Fin de la DE → 2e globule polaire"]]))
H.append('<p><b>Ovocyte II (≈ 100 µm)</b> : 23,X à chromosomes doubles, immobile, riche en réserves ; corona radiata, zone pellucide (récepteurs), granules corticaux, 1er globule polaire. Ce n’est pas un « ovule ».</p>')
H.append(tbl(["", "Spermatogenèse", "Ovogenèse"], [
 ["Début · rythme", "Puberté · continu jusqu’à la mort", "Avant la naissance · cyclique jusqu’à la ménopause"],
 ["Méiose", "Continue → 4 gamètes", "Bloquée 2 fois → 1 gamète + globules polaires"],
 ["Fin", "Dans le testicule", "Dans la trompe, si fécondation"]]))
H.append(lien([
 f"Chaque phase du follicule correspond à une phase du cycle et à un taux d’E2 {R(4)}.",
 f"Les granules corticaux et les récepteurs de la zone pellucide servent à la fécondation {R(5)}.",
 f"Un sperme anormal (oligo-, azoo-, tératospermie) empêche la fécondation {R(5)}."]))
H.append('</div>')

# ================= F4 cycle =================
H.append('<div class="th fem">')
H.append(fiche(4, "Le cycle : un seul calendrier", "fem"))
H.append('<p class="lead">Ovaire, hormones et utérus suivent le même calendrier de 28 jours : chaque événement de l’ovaire change les hormones, qui changent le CHH et l’utérus. J1 = 1er jour des règles ; l’ovulation a lieu 14 jours avant les règles suivantes.</p>')
H.append(tbl(["Jours", "Ovaire", "Hormones ovariennes", "CHH", "Utérus", "Glaire · T°"], [
 ["J1–J5", "≈ 10 follicules tertiaires recrutés", "E2 faible, P ≈ 0", "Levée : FSH ↑", "Règles : 2/3 détruits, couche basale conservée", "Dense · < 37 °C"],
 ["J5–J11", "Un follicule dominant ; atrésie des autres", "E2 ↑ progressivement", "RC (−) : FSH ↓", "Régénération 1 → 3 mm, glandes droites", "Dense · < 37 °C"],
 ["J12–J14", "Follicule mûr ; ovocyte II", "1er pic d’E2 (≈ 250 pg·mL⁻¹)", "<b>RC (+) : pic de LH</b>", "Prolifération", "Filante, perméable"],
 ["J14", "<b>Ovulation</b> (≈ 36 h après le début du pic)", "—", "—", "—", "—"],
 ["J15–J26", "Corps jaune (max J21)", "E2 (2e pic) + P (≈ 15 ng·mL⁻¹)", "RC (−) ; P bloque le RC (+)", "Dentelle utérine (≈ 7 mm), silence utérin", "Dense · > 37 °C"],
 ["J26–J28", "Régression du corps jaune", "Chute E2 + P", "Levée : FSH ↑", "Nécrose → règles", "Baisse de T°"]]))
H.append(f'<figure class="wide">{figs.cycle_fig()}<figcaption>Allures à savoir tracer ; lis toujours les unités du sujet (E2 en pg·mL⁻¹, P en ng·mL⁻¹ ; 1 ng = 1 000 pg).</figcaption></figure>')
H.append(tbl(["", "Œstradiol (E2)", "Progestérone (P)"], [
 ["Origine", "Thèque interne + granulosa ; puis corps jaune", "Corps jaune (cellules lutéiniques)"],
 ["Endomètre", "Prolifération ; crée les récepteurs à P", "Dentelle utérine (sur endomètre préparé par E2)"],
 ["Myomètre · glaire · T°", "Contractions · filante (forte dose) · aucun effet", "Silence · dense · hausse"]]))
H.append(bac("Déterminisme de l’ovulation", "À la fin de la phase folliculaire, le follicule mûr sécrète de fortes doses d’œstradiol. Ce taux élevé, dépassant un seuil et maintenu suffisamment longtemps, exerce un rétrocontrôle positif sur le complexe hypothalamo-hypophysaire : il stimule la sécrétion de GnRH et provoque une sécrétion brutale de LH (et de FSH), la décharge ovulatoire. Ce pic de LH déclenche la reprise de la méiose puis, environ 36 h après le début du pic, la rupture du follicule mûr et l’expulsion de l’ovocyte II : c’est l’ovulation."))
H.append(bac("Déterminisme de la menstruation", "En l’absence de fécondation, le corps jaune régresse à la fin du cycle : les taux d’œstradiol et de progestérone chutent. La dentelle utérine n’est plus entretenue ; ses vaisseaux spiralés se contractent, sa partie superficielle se nécrose et se détache, et la rupture des vaisseaux provoque les règles."))
H.append(bac("Déterminisme de l’atrésie folliculaire", "Le follicule dominant sécrète de l’œstradiol à faibles doses, qui exerce un rétrocontrôle négatif sur le complexe hypothalamo-hypophysaire et fait baisser la FSH. Les autres follicules recrutés, moins sensibles, ne peuvent plus croître et dégénèrent."))
H.append(bac("Formation de la dentelle utérine", "En phase lutéale, le corps jaune sécrète simultanément œstradiol et progestérone. L’œstradiol ayant préparé l’endomètre, la progestérone y provoque la spiralisation des vaisseaux et le développement de glandes sinueuses sécrétrices : c’est l’action combinée des deux hormones qui forme la dentelle utérine."))
H.append(lien([
 f"Ovulation (J14) + survie des gamètes = période de fécondité ; le même pic d’E2 rend la glaire perméable {R(5)}.",
 f"La dentelle utérine prépare la nidation ; si l’embryon s’implante, l’HCG empêche la chute d’E2 + P, donc les règles {R(6)}.",
 "La température confirme une ovulation passée (effet de P), elle ne la prévoit pas."]))
H.append('</div>')

# ================= F5 fécondation =================
H.append('<div class="th fec">')
H.append(fiche(5, "La fécondation : tout se rejoint", "fec"))
H.append('<p class="lead">Dans le tiers supérieur de la trompe, un spermatozoïde capacité et un ovocyte II se reconnaissent, fusionnent, et l’ovocyte achève sa méiose : l’œuf obtenu est diploïde, de sexe déterminé et génétiquement unique.</p>')
H.append('<h3>Conditions — chacune vient d’une fiche</h3>')
H.append(tbl(["Condition", "Détail", "Vient de"], [
 ["Sperme normal", "3–5 mL ; pH 7,2–7,8 ; > 60 M spz/mL ; > 50 % mobiles à 1 h ; > 60 % normaux. Anomalies : oligospermie, azoospermie, tératospermie", "Spermatogenèse " + R(3)],
 ["Spermatozoïdes capacités", "Épididyme : capacitation (mobilité + antigène) · urètre : décapacitation (glandes annexes) · glaire : capacité retrouvée", "Épididyme " + R(3)],
 ["Rapport pendant la période de fécondité", "De J−3 à J+2 de l’ovulation (survie spz ≈ 3 j, ovocyte ≈ 2 j) ; glaire filante, perméable, pH basique", "Ovulation + pic d’E2 " + R(4)],
 ["Voies féminines saines", "Trompes perméables, sécrétions vaginales pas trop acides", "—"]]))
H.append(bac("Conditions de la fécondation", "La fécondation exige : un sperme normal (volume, pH, numération, mobilité et morphologie normaux) ; des spermatozoïdes capacités, qui ont acquis leur pouvoir fécondant dans l’épididyme et l’ont retrouvé en traversant la glaire cervicale ; un rapport sexuel pendant la période de fécondité, autour de l’ovulation, quand la glaire est filante et perméable ; des voies génitales féminines saines et perméables."))
H.append('<h3>Étapes</h3>')
H.append(tbl(["Étape", "Ce qui se passe", "Structure en jeu"], [
 ["1. Rencontre", "Ovocyte II descend la trompe ; spz remontent ; piégés par la corona radiata", "Corona radiata"],
 ["2. Reconnaissance", "L’antigène du spz se fixe sur les récepteurs de la zone pellucide (même espèce)", "Antigène (capacitation) + récepteurs"],
 ["3. Réaction acrosomique", "Enzymes de l’acrosome → perforation de la zone pellucide", "Acrosome"],
 ["4. Fusion", "Fusion des membranes ; noyau + centriole du spz entrent", "Membranes plasmiques"],
 ["5. Réaction corticale", "Enzymes des granules corticaux détruisent les récepteurs → <b>monospermie</b>", "Granules corticaux"],
 ["6. Activation + fin de méiose", "Réveil (synthèses) ; fin de la DE → <b>2e globule polaire</b>", "Ovocyte bloqué en métaphase II " + R(1)],
 ["7. Pronucléi", "Pronucléus ♂ (n) et ♀ (n) ; réplication de l’ADN ; rapprochement", "Noyaux"],
 ["8. Caryogamie", "Fusion des pronucléi → œuf 2n = 46 → 1re mitose", "—"]]))
H.append(bac("Étapes de la fécondation", "Un spermatozoïde capacité reconnaît l’ovocyte II grâce à son antigène membranaire, qui se lie aux récepteurs de la zone pellucide ; les enzymes de l’acrosome perforent la zone pellucide et les membranes fusionnent. La réaction corticale assure la monospermie. L’ovocyte achève sa méiose et expulse le 2e globule polaire ; les deux pronucléi répliquent leur ADN puis fusionnent (caryogamie) : l’œuf est diploïde."))
H.append('<h3>Conséquences</h3>')
H.append(tbl(["Conséquence", "Pourquoi", "Lien"], [
 ["Rétablissement de la diploïdie", "n + n → 2n = 46 ; caryotype stable", R(1)],
 ["Détermination du sexe", "Ovocyte : toujours X · spz : X ou Y → XX ou XY", R(3)],
 ["Individu génétiquement unique", "Union au hasard de gamètes déjà différents (brassage de la méiose)", R(7)],
 ["Activation + monospermie", "Réveil de l’ovocyte, fin de la méiose ; réaction corticale", "—"],
 ["Début du développement et de la grossesse", "Segmentation, nidation, HCG → corps jaune maintenu", R(6)]]))
H.append('<p class="small">Les cours ne regroupent pas les conséquences dans un encadré : vérifie la liste attendue par ta professeure.</p>')
H.append('</div>')

# ================= F6 après =================
H.append('<div class="th gro">')
H.append(fiche(6, "Après la fécondation : grossesse, pilule, PMA", "gro"))
H.append('<p class="lead">L’embryon prend le contrôle hormonal : son HCG maintient le corps jaune, puis le placenta sécrète lui-même E2 + P. La pilule et la FIVETE détournent ces mêmes mécanismes.</p>')
H.append(tbl(["Quand", "Événement", "Où"], [
 ["12–24 h", "Fécondation", "Tiers supérieur de la trompe"],
 ["36 h → 60 h", "2, 4, 8 cellules (mitoses de segmentation)", "Trompe"],
 ["J4 · J5", "Morula (≈ 64 cellules) · blastocyste", "Entrée dans l’utérus"],
 ["J7", "<b>Nidation</b> : le trophoblaste creuse la dentelle utérine", "Endomètre"],
 ["Dès la nidation", "Trophoblaste → <b>HCG</b> (≈ LH) → corps jaune gestatif → E2 + P", "Ovaire"],
 ["11e semaine", "Le placenta sécrète E2 + P ; l’HCG diminue", "Placenta"]]))
H.append('<p><b>Placenta</b> : <b>nutritif</b> (eau, glucose, acides aminés, O₂ → fœtus ; CO₂, urée → mère ; sangs non mélangés) · <b>protecteur</b> (anticorps ; barrière imparfaite : virus, alcool, nicotine, drogues, médicaments passent) · <b>endocrine</b> (HCG, puis E2 + P). Pendant la grossesse, E2 + P élevées : dentelle maintenue (pas de règles) et RC (−) permanent (pas d’ovulation).</p>')
H.append(bac("Ovariectomie pendant la grossesse", "Avant la 11e semaine, l’ovariectomie provoque un avortement : les œstrogènes et la progestérone, alors sécrétés par le corps jaune gestatif sous l’effet de l’HCG, chutent et la dentelle utérine est détruite. Après la 11e semaine, la grossesse se poursuit : le placenta sécrète lui-même ces hormones."))
H.append(bac("Mode d’action de la pilule", "La pilule combinée (œstrogène + progestatif de synthèse, 21 jours puis 7 jours d’arrêt) exerce un rétrocontrôle négatif permanent sur le complexe hypothalamo-hypophysaire : pas de croissance folliculaire ni de pic de LH, donc pas d’ovulation. Le progestatif pris dès le début du cycle rend aussi la muqueuse impropre à la nidation et la glaire imperméable. Les règles à l’arrêt sont une hémorragie de privation."))
H.append(tbl(["FIVETE : étape", "Ce qu’elle remplace"], [
 ["1. Analogues de FSH et de GnRH → plusieurs follicules mûrs", "La croissance folliculaire " + R(4)],
 ["2. Ponction des ovocytes (échographie / cœlioscopie)", "L’ovulation et le passage dans la trompe"],
 ["3. Capacitation et sélection du sperme", "La capacitation naturelle " + R(5)],
 ["4. Gamètes mis en contact à 37 °C", "La rencontre dans la trompe"],
 ["5. Culture 48 h → embryon 2–4 cellules", "La segmentation dans la trompe"],
 ["6. Transfert dans l’utérus par cathéter", "La descente vers l’utérus"]]))
H.append('<p>Indications : trompes obstruées, stérilité immunologique, oligospermie (pas l’azoospermie).</p>')
H.append('</div>')

# ================= F7 génétique =================
H.append('<div class="th gen">')
H.append(fiche(7, "Génétique : méiose et fécondation vues par les allèles", "gen", pb=True))
H.append('<p class="lead">Chaque parent a deux allèles d’un gène ; la DR les sépare, chaque gamète en emporte un, la fécondation en réunit deux. Un arbre se lit avec cette seule règle ; l’électrophorèse et la sonde montrent directement les allèles.</p>')
H.append('<ol><li><b>Dominance</b> : parents sains → enfant malade : allèle de la maladie <b>récessif</b> ; parents malades → enfant sain : <b>dominant</b>. Écrire le couple d’allèles (N, m ; N domine m).</li>'
 '<li><b>Localisation</b> : tester Y, puis X, puis autosome. Un contre-exemple suffit pour rejeter ; pour retenir, chaque individu doit avoir un génotype possible.</li>'
 '<li><b>Données moléculaires</b> puis <b>génotypes</b> (commencer par un parent) et prévision pour le fœtus.</li></ol>')
H.append(tbl(["Gène porté par", "Homme", "Femme", "Exemplaires ♂ / ♀"], [
 ["Autosome", "A//A, A//a, a//a", "A//A, A//a, a//a", "2 / 2"],
 ["X", "X<sup>A</sup>//Y, X<sup>a</sup>//Y", "X<sup>A</sup>//X<sup>A</sup>, X<sup>A</sup>//X<sup>a</sup>, X<sup>a</sup>//X<sup>a</sup>", "1 / 2"],
 ["Y", "X//Y<sup>A</sup>", "X//X", "1 / 0"]]))
H.append(tbl(["Hypothèse", "Rejetée si…"], [
 ["Liée à Y", "Une femme atteinte, ou un fils atteint de père sain"],
 ["Récessive liée à X", "Une fille atteinte de père sain, ou une mère atteinte avec un fils sain"],
 ["Dominante liée à X", "Un fils atteint de mère saine, ou un père atteint avec une fille saine"],
 ["Dominante autosomale", "Deux parents sains avec un enfant atteint"],
 ["Récessive autosomale", "Jamais par l’arbre seul : il faut une donnée (« ne porte pas l’allèle », électrophorèse)"]]))
H.append(bac("Rejeter / retenir", "Rejet : « Dans ce cas, III2 malade aurait reçu l’allèle de la maladie de son père II2, qui devrait être malade ; or II2 est sain. Hypothèse à rejeter. »", "Retenue : « I2 et II4 sains doivent être hétérozygotes N//m car ils ont transmis m à leurs enfants malades, ce qui est possible. Hypothèse à retenir. »"))
H.append(tbl(["Électrophorèse : on voit…", "On déduit…"], [
 ["Malade / sain avec un seul allèle", "Cet allèle est celui de la maladie / l’allèle normal"],
 ["Hétérozygote sain / malade", "Maladie récessive / dominante"],
 ["Homme avec 2 allèles différents", "Gène autosomal"],
 ["Homme avec 1 seul exemplaire (½ quantité d’ADN)", "Gène lié à X (ou Y)"],
 ["Fils qui n’a pas l’allèle unique de son père", "Il a reçu Y : gène lié à X"],
 ["Fille avec 0 exemplaire", "Gène lié à Y"]]))
H.append('<p><b>Mariage consanguin</b> (ancêtre commun) : augmente le risque de maladie récessive en rapprochant les hétérozygotes. Non apparentés : 1/50 × 1/50 × 1/4 = <b>1/10 000</b> · cousins germains (oncle atteint) : 1/3 × 1/3 × 1/4 = <b>1/36</b>.</p>')
H.append(tbl(["Diagnostic prénatal", "Prélèvement", "Semaine"], [
 ["Villosités choriales", "Cellules fœtales par le col", "8–10 (le plus tôt)"],
 ["Amniocentèse", "Liquide amniotique (aiguille, échographie)", "17 (résultat 3 sem. après)"],
 ["Sang fœtal", "Sang du cordon", "18–20"]]))
H.append('<p>Cellules cultivées, puis <b>caryotype</b> (colchicine → métaphase, chromosomes classés par paires ; ♂ 44 + XY, ♀ 44 + XX) pour les anomalies chromosomiques, ou <b>sonde</b> pour les maladies géniques. <b>Trisomie 21</b> : 47 chromosomes ; <b>non-disjonction</b> des chromosomes 21 à la DR ou à la DE chez un parent (souvent mère âgée) → gamète à 2 chromosomes 21.</p>')
H.append('<h3>Analyse de l’ADN par sonde moléculaire</h3>')
H.append('<p><b>Sonde</b> : séquence de nucléotides radioactive, complémentaire du gène recherché. <b>Enzyme de restriction</b> : enzyme bactérienne qui coupe l’ADN à des séquences précises.</p>')
H.append('<ol><li><b>Extraction et fragmentation</b> de l’ADN par des enzymes de restriction.</li><li><b>Électrophorèse</b> : séparation des fragments selon leur taille.</li><li><b>Transfert</b> sur une feuille de nitrocellulose.</li><li><b>Dénaturation</b> (séparation des brins) puis <b>hybridation</b> avec la sonde radioactive.</li><li><b>Autoradiographie</b> : les bandes révèlent le gène ; 1 bande = 1 allèle → fœtus sain, porteur ou malade.</li></ol>')
H.append(lien([
 f"Gamète = 1 allèle, œuf = 2 allèles : c’est la méiose et la fécondation des fiches 1 et 5 {R(1)} {R(5)}.",
 f"Les dates de prélèvement se lisent sur le calendrier de la grossesse {R(6)}.",
 "La dénaturation marche parce que l’ADN est double brin et complémentaire ; la sonde s’hybride au brin complémentaire."]))
H.append('</div>')

# ================= F8 légendes =================
H.append('<div class="th rev">')
H.append(fiche(8, "Légendes à connaître", "rev"))
def fig_leg(img, title, items, cap):
    return f'<div class="figwrap"><div class="figleg side"><div class="fi"><img src="file:///home/claude/build/img/{img}" style="width:100%"></div><div class="fl"><h3>{title}</h3>{leg(items)}</div></div><p class="cap">{cap}</p></div>'
H.append(fig_leg("p18-000.png","Appareil génital masculin",[(1,"testicule"),(2,"épididyme"),(3,"canal déférent"),(4,"urètre"),(5,"vésicule séminale"),(6,"vessie"),(7,"prostate"),(8,"glande de Cowper"),(9,"corps caverneux"),(10,"corps spongieux"),(11,"gland"),(12,"prépuce"),(13,"pénis")],"Cours, fig. 7."))
H.append(fig_leg("p36-000.png","Appareil génital féminin",[(1,"ovaire"),(2,"pavillon"),(3,"trompe"),(4,"endomètre"),(5,"myomètre"),(6,"col de l’utérus"),(7,"vulve"),(8,"orifice génital"),(9,"petite lèvre"),(10,"grande lèvre"),(11,"vagin"),(12,"utérus")],"Cours, fig. 26."))
H.append(fig_leg("p37-001.png","Ovocyte II",[(1,"corona radiata"),(2,"zone pellucide"),(3,"cytoplasme"),(4,"1er globule polaire"),(5,"chromosomes en métaphase II"),(6,"espace périovocytaire"),(7,"granules corticaux")],"Cours, fig. 28."))
H.append(fig_leg("p45-002.png","Endomètre",[(1,"endomètre"),(2,"dentelle en destruction"),(3,"couche basale"),(4,"glande en tube droite"),(5,"vaisseau sanguin"),(6,"glandes sinueuses"),(7,"dentelle utérine")],"Cours, fig. 38."))
H.append('<div class="two"><div><h3>Spermatozoïde</h3>'+leg([("T","tête : acrosome + noyau"),("PI","pièce intermédiaire : centrosome + mitochondries"),("Q","queue : flagelle")])+'</div><div><h3>Tube séminifère (périphérie → lumière)</h3>'+leg([("a","spermatogonie"),("b","spermatocyte I"),("c","spermatocyte II"),("d","spermatide"),("e","spermatozoïde"),("·","Sertoli · Leydig")])+'</div></div>')

# ================= F9 pièges + chiffres =================
H.append(fiche(9, "Pièges et chiffres", "rev"))
H.append(tbl(["Faux", "Juste"], [
 ["« Après castration, LH ↑ : le testicule stimule l’hypophyse. »", "Levée d’un RC (−) : le testicule la freinait."],
 ["« Les œstrogènes exercent un RC (−). »", "RC (−) à faible dose, RC (+) à forte dose sans P."],
 ["« L’ovulation suit une chute de LH. »", "Elle suit un pic de LH."],
 ["« FSH et LH agissent sur l’utérus. »", "CHH → ovaire → utérus (E2, P)."],
 ["« La FSH stimule directement la spermatogenèse. »", "Elle agit sur Sertoli ; testostérone + ABP agit directement."],
 ["« La progestérone vient du follicule. »", "Du corps jaune."],
 ["« L’ovulation a lieu à J14. »", "14 jours avant les règles suivantes."],
 ["« L’ovule est expulsé. »", "Un ovocyte II bloqué en métaphase II."],
 ["« Le spermatocyte II a 23 chromosomes simples. »", "23 chromosomes doubles."],
 ["« La réduction chromatique a lieu à la DE. »", "À la DR."],
 ["« Le pic de P est plus haut que celui d’E2. »", "Unités différentes : 1 ng = 1 000 pg."],
 ["« L’œuf fait une méiose dans la trompe. »", "Des mitoses (segmentation)."],
 ["« Récessif autosomal rejeté par l’arbre. »", "Il faut une donnée moléculaire."]]))
H.append(tbl(["Chiffre", "Valeur"], [
 ["Spermatogenèse", "74 j · 1 spermatocyte I → 4 spz · spz ≈ 60 µm"],
 ["Ovocyte II", "≈ 100 µm · stock 7 M → 1 M → 40 000 · ≈ 400 ovulations"],
 ["GnRH · testostérone", "1 pulse / 90 min · ≈ 7 ng·mL⁻¹"],
 ["Pics", "LH ≈ 25 ng·mL⁻¹ (36 h avant ovulation) · E2 ≈ 250 puis 150 pg·mL⁻¹ · P ≈ 15 ng·mL⁻¹ (J21)"],
 ["Endomètre", "1 → 3 mm · jusqu’à ≈ 7 mm"],
 ["Survie", "spz ≈ 3 j · ovocyte ≈ 1–2 j"],
 ["Développement", "Morula J4 · blastocyste J5 · nidation J7 · placenta 11e semaine"],
 ["Pilule", "21 j + 7 j d’arrêt"],
 ["Génétique", "1/10 000 · 1/36 · T21 = 47 chromosomes"]]))
H.append('</div>')

html = f"<!doctype html><html lang='fr'><head><meta charset='utf-8'><title>Résumé · Reproduction humaine et génétique humaine</title><style>{CSS}</style></head><body>{''.join(H)}</body></html>"
HTML(string=html).write_pdf("Résumé Reproduction humaine et Génétique humaine (fiches).pdf")
print("ok")
