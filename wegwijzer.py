# -*- coding: utf-8 -*-
"""Signpost (wegwijzer.html): where each part of the proof is treated in this course, in the pinned Lean source and
in three other projects that make the proof readable. Built from the reading notes of 2026-12-16.
How each source was read: Banks (arXiv 2612.09198) from the real text of the arXiv HTML; the riemann-rev paper from
the PDF; arXiv 2612.13303 through a tool that renders each section with a small model. Section and theorem numbers
of the other projects are therefore 'as noted by an AI reading task', not rechecked by a human.
Banks follows the readable edition, so his Lean names and constants differ from the compact edition of this course."""

# topic nl, topic en, [(href, label)], [(lean path, name)], banks nl, banks en, rr nl, rr en, breakdown nl, breakdown en
ROWS = [
    ("Het criterium: een bovengrens geeft geen nulpunt", "The criterion: an upper bound gives no zero",
     [("l1-3.html", "1.3"), ("l3-12.html", "3.12"), ("l2-5.html", "2.5"), ("k2.html", "zin 2")], [("New/Endgame/OneSidedCriterion.lean#L23-L30", "entireL_ne_zero_of_primeError_le")],
     "§3: lemma 3.1 en propositie 3.2", "§3: Lemma 3.1 and Proposition 3.2", "stelling 3.7; §4", "Theorem 3.7; §4", "vak 7 (stelling 1)", "box 7 (theorem 1)"),
    ("De gewichten en de restterm", "The weights and the remainder",
     [("l1-3.html", "1.3"), ("k2.html", "zin 2")], [("New/Endgame/PrimeError.lean#L23-L39", "lambdaClass, primeError")],
     "§1.2", "§1.2", "definitie 3.3", "Definition 3.3", "", ""),
    ("De eindstelling: de stukken aan elkaar", "The final theorem: putting the pieces together",
     [("l3-11.html", "3.11"), ("l1-2.html", "1.2"), ("k1.html", "zin 1")], [("New/Main.lean#L169-L204", "New.grh")],
     "§3, slot: van stelling 1.2 naar 1.1", "§3, end: from Theorem 1.2 to 1.1", "stelling 1.2 en haar bewijs", "Theorem 1.2 and its proof", "de wortel van de boom", "the root of the tree"),
    ("De hoofdongelijkheid: plafond tegen vloer", "The main inequality: ceiling against floor",
     [("l3-2.html", "3.2"), ("l3-10.html", "3.10"), ("k4.html", "zin 4")], [("New/Main.lean#L121-L145", "star_inequality")],
     "§2.1 (het roostermodel)", "§2.1 (the lattice model)", "stelling 6.3; §7.5", "Theorem 6.3; §7.5", "vak 4", "box 4"),
    ("Waarom ongeveer √x stappen", "Why about √x steps",
     [("l1-4.html", "1.4"), ("l3-5.html", "3.5"), ("k5.html", "zin 5")], [("New/Main.lean#L94", "Main.lean, de schalen")],
     "§8 en §9.1, opmerking 9.1", "§8 and §9.1, Remark 9.1", "opmerking na stelling 3.6", "remark after Theorem 3.6", "vak 5", "box 5"),
    ("Van de restterm naar de priemsom", "From the remainder to the prime sum",
     [("l3-9.html", "3.9"), ("k5.html", "zin 5")], [("New/Main.lean#L146-L168", "eventually_primeError_le_rpow"), ("New/Endgame/ShortAndEnough.lean#L84-L87", "Data.remainder_eq"), ("New/Data/DataExist.lean#L47-L51", "exists_data")],
     "stelling 1.2; in zijn editie zonder het venster", "Theorem 1.2; without the window in his edition", "stellingen 5.10, 6.2, 4.9 en 3.6", "Theorems 5.10, 6.2, 4.9 and 3.6", "vak 6", "box 6"),
    ("Stelling A: korte vormen", "Theorem A: short forms",
     [("l3-3.html", "3.3"), ("l7-4.html", "7.4"), ("l3-7.html", "3.7"), ("k6.html", "zin 6")], [("New/Endgame/ShortAndEnough.lean#L134-L141", "Data.short_forms")],
     "§6.2 en §7.1", "§6.2 and §7.1", "Fact 8 (aangehaald, niet bewezen)", "Fact 8 (quoted, not proved)", "vak 1 (stelling 2, 26 stellingen)", "box 1 (theorem 2, 26 theorems)"),
    ("Stelling B: genoeg vormen", "Theorem B: enough forms",
     [("l3-6.html", "3.6"), ("l7-1.html", "7.1"), ("k6.html", "zin 6")], [("New/Endgame/ShortAndEnough.lean#L173", "Data.enough_forms")],
     "", "", "Facts 9 en 10 (aangehaald)", "Facts 9 and 10 (quoted)", "vak 2 (stelling 3, 18 stellingen)", "box 2 (theorem 3, 18 theorems)"),
    ("Stelling C: gehele vormen zijn lang", "Theorem C: integral forms are long",
     [("l3-8.html", "3.8"), ("l7-2.html", "7.2"), ("l3-4.html", "3.4"), ("k6.html", "zin 6")], [("New/Endgame/LongForms.lean#L63", "Data.integral_forms_long"), ("New/Heights/Heights.lean#L21-L28", "HeightLe")],
     "§4 (hoogten) en §9.1", "§4 (heights) and §9.1", "stelling 7.7; Facts 11 tot 14", "Theorem 7.7; Facts 11 to 14", "vak 3 (stelling 4, 67 stellingen)", "box 3 (theorem 4, 67 theorems)"),
    ("De twists per priemgetal", "The twists per prime",
     [("l4-1.html", "4.1"), ("l4-3.html", "4.3")], [("New/Selmer/FitTwistsExist.lean#L24", "exists_isFitFamily")],
     "in zijn editie heet dit exists_isRegularFamily", "in his edition this is called exists_isRegularFamily", "Fact 12 (aangehaald)", "Fact 12 (quoted)", "tak 4.1 onder stelling 4", "branch 4.1 under theorem 4"),
    ("Galois-representaties", "Galois representations",
     [("l4-4.html", "4.4"), ("l5-3.html", "5.3")], [("Lib/GaloisRep", "Lib/GaloisRep")],
     "§1.5: een van vier blokken bekende theorie", "§1.5: one of four blocks of known theory", "niet uitgeschreven", "not written out", "geen vak", "no box"),
    ("Het idee: klein tegen deelbaar, en de vergelijking met krommen", "The idea: small against divisible, and the comparison with curves",
     [("l6-1.html", "6.1"), ("l6-2.html", "6.2"), ("l6-4.html", "6.4")], [("New/Main.lean#L5-L13", "Main.lean, de kop")],
     "§2.2 (woordenboek van acht regels) en §2.3 (speelgoedvoorbeeld)", "§2.2 (dictionary of eight rows) and §2.3 (toy example)", "", "", "een markering bij vak 4 en 5", "a marker at boxes 4 and 5"),
]

OTHERS = [
    ("https://arxiv.org/abs/2612.09198", "W. D. Banks, arXiv 2612.09198",
     "een uiteenzetting van 39 pagina's door een wiskundige. Volgt de leesbare editie; schetst A, B en C heuristisch.", "a 39-page exposition by a mathematician. Follows the readable edition; sketches A, B and C heuristically."),
    ("https://github.com/nasqret/riemann-rev/tree/main/writeup/paper", "riemann-rev, het artikel",
     "de top van het bewijs als gewone wiskunde, door AI geschreven, volledig op 15 aangehaalde uitspraken na. Volgt de compacte editie.", "the top of the proof as ordinary mathematics, written by AI, complete up to 15 quoted statements. Follows the compact edition."),
    ("https://josephzz.github.io/Understanding-the-Riemann-Hypothesis-Proof/", "arXiv 2612.13303, de routekaart",
     "het hoofddeel in 113 stellingen en een routekaart van zeven vakken. Werkt op de compacte editie.", "the main part in 113 theorems and a roadmap of seven boxes. Works on the compact edition."),
    ("https://github.com/gleaner-project/gleaner", "arXiv 2612.18066, Gleaner",
     "een doorzoekbare catalogus van de eerste, grote versie van het bewijs: ruim 81 000 stellingen met een beschrijving in gewone taal. Bruikbaar voor lezers: <a href=\"https://github.com/gleaner-project/gleaner/blob/main/results/ATLAS.md\">het bewijs in vogelvlucht</a>, <a href=\"https://github.com/gleaner-project/gleaner/blob/main/results/riemann-hypothesis-first-release/main_line.md\">de hoofdlijn in 52 niveaus</a> en <a href=\"https://github.com/gleaner-project/gleaner/blob/main/results/riemann-hypothesis-first-release/published/statements.md\">de 460 gepubliceerde resultaten die het bewijs bij naam noemt</a>. Gaat niet over de compacte editie van deze cursus, dus namen komen meestal niet overeen. Ongeveer een op de tien beschrijvingen is door een tweede model als niet getrouw beoordeeld.", "a searchable catalogue of the first, large version of the proof: over 81,000 theorems with a description in plain words. Useful for readers: <a href=\"https://github.com/gleaner-project/gleaner/blob/main/results/ATLAS.md\">the proof at a glance</a>, <a href=\"https://github.com/gleaner-project/gleaner/blob/main/results/riemann-hypothesis-first-release/main_line.md\">the main line in 52 levels</a> and <a href=\"https://github.com/gleaner-project/gleaner/blob/main/results/riemann-hypothesis-first-release/published/statements.md\">the 460 published results the proof names</a>. It is not about the compact edition of this course, so names mostly do not match. About one in ten descriptions was judged unfaithful by a second model. Release v1.0.0 of 16 December."),
    ("https://arxiv.org/abs/2612.00887", "arXiv 2612.00887, Askianakis",
     "volgt 58 stappen van het Lean-bewijs en meldt dat elke stap leunt op een eerder gedocumenteerde techniek; de reconstructie blijft voorwaardelijk op één gedeelde schatting van gewogen priemmachten. Een analyse, geen verificatie. Alleen de samenvatting gezien, niet zelf gelezen.", "follows 58 steps of the Lean proof and reports that each relies on a previously documented technique; the reconstruction stays conditional on one shared weighted prime-power estimate. An analysis, not a verification. Only the abstract seen, not read by me in full."),
    ("https://ahmadhassant.github.io/riemann-proof-atlas/", "arXiv 2612.08225, de Atlas",
     "verdeelt het nalezen door mensen in 803 eenheden. Gaat over de leesbare editie; per onderdeel heb ik daar geen verwijzing van.", "divides the human reading into 803 units. Concerns the readable edition; I have no per-part reference for it."),
]


def build(N, P, GH):
    def cell(nl, en):
        return N(nl, en) if nl else '<span style="opacity:.5">' + N("niet genoteerd", "not noted") + '</span>'
    rows = []
    for tn, te, les, lean, bn, be, rn, re_, an, ae in ROWS:
        rows.append('<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
            N(tn, te),
            " · ".join('<a href="%s">%s</a>' % (h, l if not l.startswith("zin") else N(l, l.replace("zin", "sentence"))) for h, l in les),
            "<br>".join('<a href="%s%s" style="font-family:monospace;font-size:.88em">%s</a>' % (GH, p, n) for p, n in lean),
            cell(bn, be), cell(rn, re_), cell(an, ae)))
    others = "".join('<li><a href="%s">%s</a>: %s</li>' % (u, t, N(a, b)) for u, t, a, b in OTHERS)
    return u"""<!DOCTYPE html>
<html lang="nl" data-lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Wegwijzer</title><link rel="stylesheet" href="style.css"><script src="lang.js"></script>
<style>.wide{max-width:1250px}.wide table.nice td{vertical-align:top;font-size:.93em}</style></head>
<body><div class="topbar"><div class="brand"><a href="index.html" style="color:inherit">RIEMANN<span class="dot">·</span>CURSUS</a></div>
<div class="langswitch"><button data-lang="nl">NL</button><button data-lang="en">EN</button></div></div>
<div class="wrap wide"><div class="lesson-header"><div class="crumbs"><a href="index.html">""" + N("Cursus", "Course") + u"""</a> › <b>""" + N("Wegwijzer", "Signpost") + u"""</b></div>
<h1 class="nl">Wegwijzer</h1><h1 class="en">Signpost</h1>
<p class="lead nl">Waar staat elk onderdeel van het bewijs: in deze cursus, in de Lean-bron, en in drie andere projecten die het bewijs leesbaar maken.</p>
<p class="lead en">Where each part of the proof is found: in this course, in the Lean source, and in three other projects that make the proof readable.</p></div>
<div class="callout warn"><div class="title">""" + N("Eerlijk vooraf", "Honest up front") + u"""</div>""" + P(
        "De kolommen voor deze cursus en de Lean-bron zijn nagelopen: elke les en elk regelnummer bestaat. De sectie- en stellingnummers van de andere projecten komen uit leesnotities van een AI en zijn niet door een mens gecontroleerd. De projecten volgen niet allemaal dezelfde editie, dus namen en constanten kunnen verschillen. Door AI gemaakt.",
        "The columns for this course and the Lean source have been checked: every lesson and every line number exists. The section and theorem numbers of the other projects come from reading notes by an AI and have not been checked by a human. The projects do not all follow the same edition, so names and constants can differ. Made by AI.") + u"""</div>
<div class="subject"><div style="overflow-x:auto"><table class="nice"><tr><th>""" + N("Onderdeel", "Part") + u"""</th><th>""" + N("Deze cursus", "This course") + u"""</th><th>""" + N("Lean-bron (compact)", "Lean source (compact)") + u"""</th><th>Banks</th><th>riemann-rev</th><th>""" + N("Routekaart (113 stellingen)", "Roadmap (113 theorems)") + u"""</th></tr>
""" + "\n".join(rows) + u"""</table></div></div>
<div class="subject"><h2>""" + N("De andere projecten", "The other projects") + u"""</h2><ul>""" + others + u"""</ul>
""" + P("Meer over wat er bestaat en hoe je kunt bijdragen staat in <a href=\"l5-4.html\">les 5.4</a>.", "More on what exists and how you can contribute is in <a href=\"l5-4.html\">lesson 5.4</a>.") + u"""</div>
<div class="lesson-nav"><a href="index.html">← """ + N("Cursus", "Course") + u"""</a><a href="kaart.html">""" + N("De kaart", "The map") + u""" →</a></div></div></body></html>
"""
