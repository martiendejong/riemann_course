# -*- coding: utf-8 -*-
"""The map (kaart.html): the proof divided into six parts, each with a 'contract': what it needs, what it delivers,
where the Lean statement is, which lessons belong to it. The interface statements and line numbers were read in the pinned
source (commit 72fead1); the shares are my own module-level count (2026-12-15); 'background' is my own estimate from the
section titles of riemann-rev's chapters. Nothing was compiled."""


def build(N, P, GH):
    def a(path, text):
        return '<a href="%s%s">%s</a>' % (GH, path, text)

    def les(*nums):
        return ", ".join('<a href="l%s.html">%s</a>' % (n.replace(".", "-"), n) for n in nums)

    parts = [
        ("T", "#4a9", "De top", "The top", "1,6 %", "1.6%",
         "De ongelijkheid (⋆), die uit A, B en C volgt.", "The inequality (⋆), which follows from A, B and C.",
         "Uit een kleine fout in een priemsom volgt: geen nulpunt rechts van ½. Daaruit volgen de vijf eindstellingen.",
         "From a small error in a prime sum it follows: no zero right of ½. The five final theorems follow from that.",
         a("New/Main.lean#L121", "star_inequality") + ", " + a("New/Main.lean#L174", "New.grh") + ", " + a("New/Endgame/OneSidedCriterion.lean#L28", "entireL_ne_zero_of_primeError_le"),
         "complexe getallen en priemgetallen op schoolniveau, plus het idee van een nulpunt", "complex numbers and primes at school level, plus the idea of a zero",
         les("1.1", "1.2", "1.3", "1.4", "1.5", "2.5", "3.2", "3.9", "3.10", "3.11", "3.12", "3.13")),
        ("A", "#49a", "Stelling A: korte vormen", "Theorem A: short forms", "9,7 %", "9.7%",
         "De gegevens (les 3.1) en de seesaw-identiteit.", "The data (lesson 3.1) and the seesaw identity.",
         "Een familie vormen met een kleine lift en een kleine index.", "A family of forms with a small lift and a small index.",
         a("New/Endgame/ShortAndEnough.lean#L138", "Data.short_forms"),
         "theta-functies van een elliptische kromme met complexe vermenigvuldiging; unitaire groepen", "theta functions of an elliptic curve with complex multiplication; unitary groups",
         les("3.3", "3.5", "3.7", "7.3", "7.4", "7.6")),
        ("B", "#49a", "Stelling B: genoeg vormen", "Theorem B: enough forms", "11,6 %", "11.6%",
         "De gegevens en dezelfde Poincaré-reeks die A gebruikt.", "The data and the same Poincaré series that A uses.",
         "Weinig verschuivingen vullen bijna alle rijen: minstens (1 − 4/b²) van de dimensie.", "A few shifts fill almost all rows: at least (1 − 4/b²) of the dimension.",
         a("New/Endgame/ShortAndEnough.lean#L173", "Data.enough_forms") + ", " + a("New/Filling/FillingTheorem.lean#L22", "Data.ramifiedColumns_fill_rows"),
         "lineaire algebra voor het makkelijke deel; Poincaré-reeksen en Bessel-functies voor het moeilijke", "linear algebra for the easy part; Poincaré series and Bessel functions for the hard part",
         les("3.3", "3.6", "7.1", "7.3")),
        ("C", "#49a", "Stelling C: gehele vormen zijn lang", "Theorem C: integral forms are long", "11,0 %", "11.0%",
         "Een twist per priemgetal met weinig congruenties (onderdeel ‘de twists’).", "A twist per prime with few congruences (the part ‘the twists’).",
         "Een ondergrens: zulke vormen kunnen niet klein zijn.", "A lower limit: such forms cannot be small.",
         a("New/Endgame/LongForms.lean#L63", "Data.integral_forms_long"),
         "p-adische groottes, hoogten en de productformule; de theta-correspondentie", "p-adic sizes, heights and the product formula; the theta correspondence",
         les("3.3", "3.4", "3.8", "7.2", "7.5")),
        ("W", "#a74", "De twists", "The twists", "9,3 %", "9.3%",
         "Galois-representaties bij de vormen (onderdeel ‘Galois-representaties’).", "Galois representations for the forms (the part ‘Galois representations’).",
         "Voor elk priemgetal en elke vergelijking een twist waarvan de eerste m machten weinig congruenties hebben.", "For every prime and every comparison a twist whose first m powers have few congruences.",
         a("New/Selmer/FitTwistsExist.lean#L24", "exists_isFitFamily"),
         "Galois-cohomologie en Selmer-groepen; p-adische Hodge-theorie voor de kleine priemgetallen", "Galois cohomology and Selmer groups; p-adic Hodge theory for the small primes",
         les("4.1", "4.2", "4.3")),
        ("G", "#a74", "Galois-representaties", "Galois representations", "23,1 %", "23.1%",
         "Meetkunde (Shimura-variëteiten) en cohomologie uit de achtergrondbibliotheek.", "Geometry (Shimura varieties) and cohomology from the background library.",
         "Bij elke vorm een representatie waarvan de Frobenius-polynomen l-adisch dicht bij de Hecke-polynomen liggen. Gebruikt door de twists, en ook bij het vastleggen van de rijen.", "For every form a representation whose Frobenius polynomials are l-adically close to the Hecke polynomials. Used by the twists, and also in pinning down the rows.",
         a("Lib/GaloisRep/Main/AvatarCompatibility.lean", "AvatarCompatibility.lean"),
         "algebraïsche meetkunde, étale cohomologie en automorfe vormen", "algebraic geometry, étale cohomology and automorphic forms",
         les("4.4")),
    ]
    cards = ""
    for key, col, nl, en, pn, pe, need_nl, need_en, give_nl, give_en, lean, bg_nl, bg_en, lessons in parts:
        cards += ('<div class="subject" id="p%s" style="border-left:6px solid %s"><h2>%s <span style="font-weight:400;font-size:.7em;opacity:.7">%s</span></h2>'
                  '<table class="nice"><tr><td><b>%s</b></td><td>%s</td></tr><tr><td><b>%s</b></td><td>%s</td></tr><tr><td><b>%s</b></td><td>%s</td></tr>'
                  '<tr><td><b>%s</b></td><td>%s</td></tr><tr><td><b>%s</b></td><td>%s</td></tr></table></div>\n') % (
            key, col, N(nl, en), N(pn + " van de code", pe + " of the code"),
            N("Heeft nodig", "Needs"), N(need_nl, need_en), N("Levert op", "Delivers"), N(give_nl, give_en),
            N("In Lean", "In Lean"), lean, N("Voorkennis", "Background"), N(bg_nl, bg_en), N("Lessen", "Lessons"), lessons)

    def box(x, y, w, key, col, nl, en):
        return ('<a href="#p%s"><rect x="%d" y="%d" width="%d" height="44" rx="8" fill="%s" fill-opacity=".25" stroke="%s" stroke-width="2"/>'
                '<text x="%d" y="%d" text-anchor="middle" font-size="13" fill="currentColor"><tspan class="nl">%s</tspan><tspan class="en">%s</tspan></text></a>'
                % (key, x, y, w, col, col, x + w // 2, y + 27, nl, en))

    def arrow(x1, y1, x2, y2):
        return '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="currentColor" stroke-opacity=".6" stroke-width="2" marker-end="url(#ah)"/>' % (x1, y1, x2, y2)

    svg = ('<svg viewBox="0 0 620 330" role="img" aria-label="map of the proof"><defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">'
           '<path d="M0,0 L8,4 L0,8 z" fill="currentColor" fill-opacity=".6"/></marker></defs>'
           + box(210, 8, 200, "T", "#4a9", "De top: RH", "The top: RH")
           + box(20, 110, 180, "A", "#49a", "A: korte vormen", "A: short forms")
           + box(220, 110, 180, "B", "#49a", "B: genoeg vormen", "B: enough forms")
           + box(420, 110, 180, "C", "#49a", "C: lange vormen", "C: long forms")
           + box(420, 195, 180, "W", "#a74", "De twists", "The twists")
           + box(420, 280, 180, "G", "#a74", "Galois-representaties", "Galois representations")
           + arrow(110, 110, 270, 54) + arrow(310, 110, 310, 54) + arrow(510, 110, 350, 54)
           + arrow(510, 195, 510, 156) + arrow(510, 280, 510, 241)
           + '</svg>')

    return u"""<!DOCTYPE html>
<html lang="nl" data-lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>De kaart van het bewijs</title><link rel="stylesheet" href="style.css"><script src="lang.js"></script></head>
<body><div class="topbar"><div class="brand"><a href="index.html" style="color:inherit">RIEMANN<span class="dot">·</span>CURSUS</a></div>
<div class="langswitch"><button data-lang="nl">NL</button><button data-lang="en">EN</button></div></div>
<div class="wrap"><div class="lesson-header"><div class="crumbs"><a href="index.html">%s</a> › <b>%s</b></div>
<h1 class="nl">De kaart: het bewijs in zes delen</h1><h1 class="en">The map: the proof in six parts</h1>
<p class="lead nl">Het hele bewijs is te veel om in één keer te begrijpen. Het bestaat uit zes delen die elkaar in de hoofdlijn via \u00e9\u00e9n uitspraak raken (op bestandsniveau lopen er meer verbindingen, zie onder). Kies één deel en neem de rest als gegeven aan. Liever eerst een paar zinnen? Zie <a href=\"kort.html\">het bewijs in het kort</a>.</p>
<p class="lead en">The whole proof is too much to understand in one go. It consists of six parts that touch each other, in the main line, through one statement (at file level there are more connections, see below). Pick one part and take the rest as given. Prefer a few sentences first? See <a href=\"kort.html\">the proof in brief</a>.</p></div>
<div class="callout warn"><div class="title">%s</div>%s</div>
<div class="subject"><h2>%s</h2>%s
<div class="figure">%s<p class="caption">%s</p></div></div>
%s
<div class="subject"><h2>%s</h2>%s%s</div>
<p class="src">%s</p>
<div class="lesson-nav"><a href="index.html">← %s</a><a href="l1-1.html">%s →</a></div></div></body></html>
""" % (
        N("Cursus", "Course"), N("Kaart", "Map"),
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. De uitspraken en regelnummers op deze kaart heb ik in de gepinde Lean-bron gelezen (commit <code>72fead1</code>); de aandelen zijn mijn eigen telling op bestandsniveau; de voorkennis is mijn inschatting. De verdeling in zes delen is mijn keuze: de gids van de bron noemt A, B, C en de twists, niet deze zes. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. I read the statements and line numbers on this map in the pinned Lean source (commit <code>72fead1</code>); the shares are my own count at file level; the background is my estimate. The division into six parts is my choice: the source's guide names A, B, C and the twists, not these six. No mathematician has read this."),
        N("Hoe de delen samenhangen", "How the parts fit together"),
        P("Een pijl betekent: dit deel levert iets aan het deel waar de pijl naar wijst. Klik op een deel om naar het contract te gaan.",
          "An arrow means: this part delivers something to the part the arrow points to. Click a part to go to its contract."),
        svg,
        N("Groen: de top. Blauw: de drie stellingen. Oranje: wat stelling C eronder nodig heeft.", "Green: the top. Blue: the three theorems. Orange: what theorem C needs underneath."),
        cards,
        N("Hoe gebruik je de kaart", "How to use the map"),
        P("Een <b>contract</b> zegt wat een deel nodig heeft en wat het oplevert. Wie stelling B wil begrijpen, hoeft van stelling C alleen het contract te kennen. Zo lezen wiskundigen een groot bewijs ook: je vertrouwt de uitspraak van het ene deel en verdiept je in het andere.",
          "A <b>contract</b> says what a part needs and what it delivers. Whoever wants to understand theorem B only needs to know the contract of theorem C. That is how mathematicians read a large proof too: you trust the statement of one part and go deep into another."),
        P("Het idee om het bewijs te verdelen staat niet op zichzelf: arXiv 2612.08225 beschrijft een opzet met 803 leeseenheden voor de leesbare editie (les 5.4). Deze kaart is veel grover en bedoeld voor wie geen specialist is.",
          "The idea of dividing the proof does not stand alone: arXiv 2612.08225 describes a set-up with 803 review units for the readable edition (lesson 5.4). This map is far coarser and meant for non-specialists.")
        + P("De pijlen tonen de <b>hoofdlijn</b>, zoals de kop van <code>New/Main.lean</code> haar beschrijft. Op bestandsniveau lopen er meer verbindingen: het bestand van A en B bereikt de Galois-representaties ook, via de rijen (<code>New/Rows</code>, <code>New/Trace</code>, <code>New/GaloisRep</code>), en het bestand van de seesaw-identiteit leest de vullingsstelling van B. De delen zijn dus niet volledig los van elkaar.",
          "The arrows show the <b>main line</b>, as the header of <code>New/Main.lean</code> describes it. At file level there are more connections: the file of A and B also reaches the Galois representations, through the rows (<code>New/Rows</code>, <code>New/Trace</code>, <code>New/GaloisRep</code>), and the file of the seesaw identity reads the filling theorem of B. So the parts are not completely separate.")
        + P("De aandelen tellen niet op tot 100 procent: ze geven aan hoeveel code wegvalt als je een deel weghaalt, en er is een grote gedeelde achtergrondbibliotheek die door alle delen wordt gebruikt (les 5.5). De lessen leggen de rol van elk deel uit, niet de bewijzen erin.",
          "The shares do not add up to 100 per cent: they say how much code falls away if you remove a part, and there is a large shared background library used by all parts (lesson 5.5). The lessons explain the role of each part, not the proofs inside it."),
        N("Wil je eerst het idee zien dat onder alle zes delen ligt? Begin dan bij <a href=\"l6-1.html\">les 6.1</a>. ", "Want to see the idea underneath all six parts first? Then start at <a href=\"l6-1.html\">lesson 6.1</a>. ") + N("Fout gevonden of iets onduidelijk? <a href=\"https://github.com/martiendejong/riemann_course/issues\">Meld het als issue</a>.", "Found a mistake or something unclear? <a href=\"https://github.com/martiendejong/riemann_course/issues\">Report it as an issue</a>."),
        N("Index", "Index"), N("Begin bij les 1.1", "Start at lesson 1.1"))
