# -*- coding: utf-8 -*-
"""Block 3, lesson 3.8: the idea behind theorem C. Source at the pinned commit (header comments and the comments inside
Data.heightLe_volume_ratio_sq read as text; nothing built; proofs not worked through): New/Endgame/LongForms.lean,
New/Rows/LiftVolumeHeight.lean, New/Rows/HeckeValueHeight.lean, New/Rows/RowVolume.lean, New/Exchange/CrudeRows.lean,
New/Exchange/ExchangeTheorem.lean, New/Trace/GoodFormTransfer.lean. The share of the code (11.0 %) is my own count of 2026-12-15."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    STATUS3 = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. Deze les geeft weer wat de koppen en het commentaar in de Lean-bestanden zeggen (commit <code>72fead1</code>, gelezen als tekst, niets gebouwd). De bewijzen heb ik niet doorgewerkt; de rekensom is een illustratie van de boekhouding, niet van de wiskunde. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. This lesson reports what the headers and comments in the Lean files say (commit <code>72fead1</code>, read as text, nothing built). I have not worked through the proofs; the sum is an illustration of the bookkeeping, not of the mathematics. No mathematician has read this.")))

    def src(a, b, *args):
        return '<p class="src">%s</p>' % N(a % args, b % args)

    b = ""
    b += subject(1, "Wat stelling C moet leveren", "What theorem C has to deliver",
        P("Stelling C is de <b>vloer</b> van de sandwich: vormen die aan een gehelen-eis voldoen, kunnen niet klein zijn (les 3.3). Les 3.4 liet de slotzet zien: twee grootheden met product 1, hun hoogten tellen op, en de hoogte van 1 is niet negatief. Deze les gaat over de vraag daarvóór: <b>welke twee grootheden, en waar komt hun hoogte vandaan?</b>",
          "Theorem C is the <b>floor</b> of the sandwich: forms that satisfy an integrality requirement cannot be small (lesson 3.3). Lesson 3.4 showed the final move: two quantities with product 1, their heights add, and the height of 1 is not negative. This lesson is about the question before that: <b>which two quantities, and where does their height come from?</b>"))
    b += subject(2, "Twee volumes: ongetwist en getwist", "Two volumes: untwisted and twisted",
        P("De twee grootheden zijn verhoudingen van <b>volumes</b> van de keten van liften: het volume zonder twist, in de bron <code>\U0001d537(1)</code>, en het volume met de gekozen twist, <code>\U0001d537(θ)</code> (de twists komen uit les 4.1). Eén verhouding is ongetwist gedeeld door getwist, de andere is het omgekeerde. Samen geven ze dus precies 1.",
          "The two quantities are ratios of <b>volumes</b> of the chain of lifts: the volume without twist, <code>\U0001d537(1)</code> in the source, and the volume with the chosen twist, <code>\U0001d537(θ)</code> (the twists come from lesson 4.1). One ratio is untwisted divided by twisted, the other is the reverse. So together they give exactly 1.")
        + P("Waarom een twist? Mijn lezing van de koppen: het ongetwiste volume is het getal waar het om gaat, en de getwiste versie is de <b>meetlat</b>. Van de getwiste keten weet men dat ze geheel is bij de priemgetallen buiten de geleider, en van de ongetwiste dat al haar conjugaten begrensd zijn (<code>crude_rows</code>).",
            "Why a twist? My reading of the headers: the untwisted volume is the number that matters, and the twisted version is the <b>yardstick</b>. Of the twisted chain one knows it is integral at the primes outside the conductor, and of the untwisted one that all its conjugates are bounded (<code>crude_rows</code>).")
        + src('<a href="%sNew/Endgame/LongForms.lean#L17-L33">LongForms.lean, heightLe_volume_ratio_sq</a> · <a href="%sNew/Exchange/CrudeRows.lean">CrudeRows.lean, de kop</a> · zelf gelezen', '<a href="%sNew/Endgame/LongForms.lean#L17-L33">LongForms.lean, heightLe_volume_ratio_sq</a> · <a href="%sNew/Exchange/CrudeRows.lean">CrudeRows.lean, the header</a> · read by me', GH, GH))
    b += subject(3, "Het volume valt uiteen in losse liften", "The volume splits into single lifts",
        P("Het volume van de hele keten is een beheersbare factor maal de volumes van de <i>m</i> losse liften. In het commentaar in de bron staat het als een formule: <code>\U0001d537 ϑ = ‖c ϑ‖ ^ D ∏ⱼ λⱼ ϑ</code>. Daardoor mag men per lift rekenen en aan het eind optellen, want hoogten tellen op bij een product (les 3.4).",
          "The volume of the whole chain is a controlled factor times the volumes of the <i>m</i> single lifts. In the comment in the source it stands as a formula: <code>\U0001d537 ϑ = ‖c ϑ‖ ^ D ∏ⱼ λⱼ ϑ</code>. That allows one to compute per lift and add up at the end, because heights add under a product (lesson 3.4).")
        + src('<a href="%sNew/Rows/RowVolume.lean#L37">RowVolume.lean, regel 37</a> · zelf gelezen', '<a href="%sNew/Rows/RowVolume.lean#L37">RowVolume.lean, line 37</a> · read by me', GH))
    b += subject(4, "Elke lift betaalt zijn kosten terug", "Each lift repays its cost",
        P("De kop van <code>LiftVolumeHeight.lean</code> heet letterlijk: ‘The rows repay the cost of the idle directions’. Per lift heeft de verhouding ongetwist tegenover getwist een hoogte van hoogstens <i>D</i> maal (een kleine fout <b>min</b> de kosten van <i>k</i> richtingen). En de kop van <code>HeckeValueHeight.lean</code> zegt waar dat vandaan komt: elke verhouding van Hecke-waarden betaalt <b>één richting</b> terug, dus <i>k</i> verhoudingen betalen <i>k</i> · <i>U</i>.",
          "The header of <code>LiftVolumeHeight.lean</code> is literally called: ‘The rows repay the cost of the idle directions’. Per lift the ratio of untwisted against twisted has a height of at most <i>D</i> times (a small error <b>minus</b> the cost of <i>k</i> directions). And the header of <code>HeckeValueHeight.lean</code> says where that comes from: each ratio of Hecke values repays <b>one direction</b>, so <i>k</i> ratios repay <i>k</i> · <i>U</i>.")
        + P("Tel dat op over alle <i>m</i> liften en je krijgt <i>m</i> · <i>k</i> · <i>U</i>. Dat is precies de hoofdgrootte uit les 3.2. Het commentaar in de bron zegt het zo: ‘<code>m k B₀ = budget</code> and <code>m k U = h_main</code>’. Reken het na:",
            "Add that up over all <i>m</i> lifts and you get <i>m</i> · <i>k</i> · <i>U</i>. That is exactly the main amount from lesson 3.2. The comment in the source puts it like this: ‘<code>m k B₀ = budget</code> and <code>m k U = h_main</code>’. Check it:")
        + """<div class="figure"><div class="controls"><label>m <input id="bm" type="range" min="1" max="40" value="10" oninput="bk()"> <b id="bmv">10</b></label>
        <label>k <input id="bkk" type="range" min="1" max="20" value="4" oninput="bk()"> <b id="bkv">4</b></label>
        <label>U <input id="bu" type="range" min="1" max="9" value="3" oninput="bk()"> <b id="buv">3</b></label></div>
        <p id="bout" class="caption"></p></div>"""
        + P("Zo komt de hoofdgrootte <b>ook in de ondergrens</b> terecht. In het plafond (stelling A) stond ze al. Daarom valt ze weg als je plafond en vloer naast elkaar legt, en blijft alleen de priemsom over.",
            "That is how the main amount ends up <b>in the lower limit as well</b>. It was already in the ceiling (theorem A). That is why it cancels when you put ceiling and floor side by side, and only the prime sum remains.")
        + src('<a href="%sNew/Rows/LiftVolumeHeight.lean">LiftVolumeHeight.lean, de kop</a> · <a href="%sNew/Rows/HeckeValueHeight.lean">HeckeValueHeight.lean, de kop</a> · zelf gelezen', '<a href="%sNew/Rows/LiftVolumeHeight.lean">LiftVolumeHeight.lean, the header</a> · <a href="%sNew/Rows/HeckeValueHeight.lean">HeckeValueHeight.lean, the header</a> · read by me', GH, GH))
    b += subject(5, "Twee hulpstukken", "Two auxiliary pieces",
        "<ul><li>%s</li><li>%s</li></ul>" % (
            N("<b>De uitwisselstelling.</b> Theta-integralen over twee unitaire groepen van aanvullende rang komen op bij elkaar passende gegevens overeen, op een constante na (<code>New/Exchange</code>). Daarmee kan men een lift van de ene kant naar de andere overzetten.", "<b>The exchange theorem.</b> Theta integrals over two unitary groups of complementary rank agree on matched data, up to a constant (<code>New/Exchange</code>). That allows a lift to be moved from one side to the other."),
            N("<b>Goede vormen op verschillende groepen.</b> Goede vormen op de groep van de rijen en op de groepen van de losse liften hebben gelijke Hecke-sporen, dimensie en eigensystemen (<code>New/Trace</code>). Hier komen de Galois-representaties van les 4.4 binnen, ook voor de rijen.", "<b>Good forms on different groups.</b> Good forms on the group of the rows and on the groups of the single lifts have equal Hecke traces, dimension and eigensystems (<code>New/Trace</code>). This is where the Galois representations of lesson 4.4 come in, for the rows as well."))
        + src('<a href="%sNew/Exchange/ExchangeTheorem.lean">ExchangeTheorem.lean</a> · <a href="%sNew/Trace/GoodFormTransfer.lean">GoodFormTransfer.lean</a> · de koppen zelf gelezen', '<a href="%sNew/Exchange/ExchangeTheorem.lean">ExchangeTheorem.lean</a> · <a href="%sNew/Trace/GoodFormTransfer.lean">GoodFormTransfer.lean</a> · headers read by me', GH, GH))
    b += subject(6, "Bekend en nieuw, en hoe groot het is", "Known and new, and how large it is",
        P("De koppen noemen als bekend: de norm van een lift begrenzen met een gehele vorm en een congruentienoemer, voor één eigenvorm (verwant: Böcherer–Dummigan–Schulze-Pillot 2012, Hida 1981); normen van liften van Hecke-karakters als L-waarden (Prasanna 2006); en gehele theta-liften via seesaw-identiteiten (Harris 1999). Of het samenstel nieuw is, kan ik niet beoordelen.",
          "The headers name as known: bounding the norm of a lift by an integral form and a congruence denominator, for one eigenform (related: Böcherer–Dummigan–Schulze-Pillot 2012, Hida 1981); norms of lifts of Hecke characters as L-values (Prasanna 2006); and integral theta lifts via seesaw identities (Harris 1999). Whether the assembly is new I cannot judge.")
        + P("In mijn telling (les 5.5) valt ongeveer 11,0 procent van de code weg als je de mappen van de kern van stelling C weghaalt. De twists daaronder (blok 4) komen daar nog bij.",
            "In my count (lesson 5.5) about 11.0 per cent of the code falls away if you remove the folders of the core of theorem C. The twists underneath (block 4) come on top of that.", "caption"))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Welke twee grootheden hebben samen product 1?", "Which two quantities have product 1 together?", "b",
         [("plafond en vloer", "ceiling and floor"), ("de verhouding van ongetwist en getwist volume, en het omgekeerde", "the ratio of untwisted to twisted volume, and its reverse"), ("m en k", "m and k")]),
        ("Hoeveel betalen de m liften samen terug?", "How much do the m lifts repay together?", "c",
         [("niets", "nothing"), ("k · U", "k · U"), ("m · k · U, de hoofdgrootte", "m · k · U, the main amount")]),
        ("Waarom valt de hoofdgrootte weg in de sandwich?", "Why does the main amount cancel in the sandwich?", "a",
         [("ze staat in het plafond (A) en in de vloer (C)", "it is in the ceiling (A) and in the floor (C)"), ("Lean haalt haar weg", "Lean removes it"), ("ze is altijd nul", "it is always zero")])]))
    js = """function bk(){var m=parseInt(document.getElementById('bm').value,10),k=parseInt(document.getElementById('bkk').value,10),u=parseInt(document.getElementById('bu').value,10);
document.getElementById('bmv').textContent=m;document.getElementById('bkv').textContent=k;document.getElementById('buv').textContent=u;
document.getElementById('bout').innerHTML='<span class="nl">per lift: k · U = '+(k*u)+'. Over '+m+' liften: m · k · U = <b>'+(m*k*u)+'</b> = h_main.</span><span class="en">per lift: k · U = '+(k*u)+'. Over '+m+' lifts: m · k · U = <b>'+(m*k*u)+'</b> = h_main.</span>';}
document.addEventListener('DOMContentLoaded',bk);"""
    L["l3-8"] = page("3.8", "l3-7.html", "l4-1.html",
        ("Het idee achter stelling C", "The idea behind theorem C"),
        ("Welke twee volumes tegen elkaar worden gewogen, en hoe de hoofdgrootte ook in de vloer terechtkomt.", "Which two volumes are weighed against each other, and how the main amount ends up in the floor as well."),
        b, js, end=("Volgende: blok 4, de prijs van deelbaarheid", "Next: block 4, the price of divisibility"), status=STATUS3)
    return L
