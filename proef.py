# -*- coding: utf-8 -*-
"""Pilot (proef.html): commentary against statement for 18 declarations on the spine of the proof.
Lean's kernel checks proofs, not whether the docstring above a theorem says the same as its formal statement.
For each declaration I read the docstring and the statement in the pinned source (commit 72fead1) and compared the
numbers and the quantifiers. Done by an AI on 2026-12-16; not rechecked by a human. The verdicts are about the text
of the statement only, not about the proofs."""

OK, PART, NAME = "ok", "part", "name"

# name, path#lines, verdict, note nl, note en
ROWS = [
    ("New.grh", "New/Main.lean#L169-L174", OK,
     "De toelichting zegt: geen nulpunt bij reëel deel groter dan ½, de pool uitgezonderd. De uitspraak is een definitie uit Statements.lean die hetzelfde zegt.",
     "The docstring says: no zero with real part greater than ½, the pole excepted. The statement is a definition from Statements.lean that says the same."),
    ("New.zeta_zeros_on_line", "New/Main.lean#L198-L204", OK,
     "Toelichting en definitie noemen dezelfde uitzonderingen: s = 1 en de nulpunten −2, −4, …",
     "Docstring and definition name the same exceptions: s = 1 and the zeros −2, −4, …"),
    ("entireL_ne_zero_of_primeError_le", "New/Endgame/OneSidedCriterion.lean#L23-L30", OK,
     "Elk onderdeel van de toelichting staat in de uitspraak: β groter dan ½, de klasse een eenheid, elk priemgetal van de klasse 7 modulo 8 en onderling ondeelbaar met de modulus, de grens x^(β−1), en de conclusie voor elk karakter.",
     "Every part of the docstring is in the statement: β greater than ½, the class a unit, every prime of the class 7 modulo 8 and coprime to the modulus, the bound x^(β−1), and the conclusion for every character."),
    ("eventually_primeError_le_rpow", "New/Main.lean#L146-L150", OK,
     "De toelichting noemt de exponent 8ε − ½; de uitspraak schrijft 8ε + ½ − 1. Hetzelfde getal. De eis op ε is in beide 0 < ε < 1/100.",
     "The docstring names the exponent 8ε − ½; the statement writes 8ε + ½ − 1. The same number. The requirement on ε is 0 < ε < 1/100 in both."),
    ("star_inequality", "New/Main.lean#L120-L121", NAME,
     "De toelichting is alleen een naam (‘upper bound for weighted non-split primes’). De uitspraak is precies: m · rest ≤ (log b)² · budget. Er valt niets te vergelijken.",
     "The docstring is only a name (‘upper bound for weighted non-split primes’). The statement is precise: m · remainder ≤ (log b)² · budget. There is nothing to compare."),
    ("Data.remainder_eq", "New/Endgame/ShortAndEnough.lean#L84-L87", OK,
     "De formule in de toelichting staat term voor term in de uitspraak.",
     "The formula in the docstring is in the statement term by term."),
    ("IsPolar.exists_window_sub_mul_le", "New/Endgame/OneSidedCriterion.lean#L69-L75", OK,
     "Het venster [t, t²], de grens e^(−t) en het bereik van X (van 0 tot e^t) komen overeen.",
     "The window [t, t²], the bound e^(−t) and the range of X (from 0 to e^t) agree."),
    ("exists_data", "New/Data/DataExist.lean#L47-L51", OK,
     "De schalen komen overeen. Voor het aantal dikke plaatsen schrijft de toelichting ‘3^c 2^s / log b’ en de uitspraak ‘towerDeg s / log b’. In de definitie staat towerDeg s = 3^(log₃ s + 5) · 2^s, dus dat is hetzelfde met c = log₃ s + 5.",
     "The scales agree. For the number of thick places the docstring writes ‘3^c 2^s / log b’ and the statement ‘towerDeg s / log b’. The definition has towerDeg s = 3^(log₃ s + 5) · 2^s, so that is the same with c = log₃ s + 5."),
    ("Data.short_forms", "New/Endgame/ShortAndEnough.lean#L134-L141", OK,
     "Beide onderdelen komen overeen: de grens per lift met h_main − m · rest + budget · log b, en de index hoogstens |t| · dim(kolommen) · budget.",
     "Both parts agree: the bound per lift with h_main − m · remainder + budget · log b, and the index at most |t| · dim(columns) · budget."),
    ("Data.enough_forms", "New/Endgame/ShortAndEnough.lean#L170-L175", OK,
     "De getallen 5 · D · log(1 + b²) en (1 − 4/b²) · D staan zo in de uitspraak, net als dat kolommen en rijen niet nul zijn.",
     "The numbers 5 · D · log(1 + b²) and (1 − 4/b²) · D are in the statement as such, as is that columns and rows are non-zero."),
    ("Data.exists_family_covolumeSq_le", "New/Endgame/LongForms.lean#L75-L81", OK,
     "De drie eigenschappen (bijna volledig, kleine index, klein covolume) staan met dezelfde getallen in de uitspraak.",
     "The three properties (almost complete, small index, small covolume) are in the statement with the same numbers."),
    ("Data.integral_forms_long", "New/Endgame/LongForms.lean#L60-L64", OK,
     "De conclusie komt overeen: D · (h_main − 3 · f · a · log⁴ b) ≤ V + 2δ. De voorwaarden staan niet in de kop van het lemma maar bovenaan het bestand als gedeelde aannames (regel 13 en 14). Daar staan precies de vier uit de toelichting: onafhankelijk, n ≥ (1 − 4/b²) · D, index hoogstens δ, en covolume hoogstens e^V bij elke σ.",
     "The conclusion agrees: D · (h_main − 3 · f · a · log⁴ b) ≤ V + 2δ. The hypotheses are not in the header of the lemma but at the top of the file as shared assumptions (lines 13 and 14). They are exactly the four from the docstring: independent, n ≥ (1 − 4/b²) · D, index at most δ, and covolume at most e^V at every σ."),
    ("Data.abs_mainHeight_add_remainder_le", "New/Endgame/ShortAndEnough.lean#L72-L75", OK,
     "Letterlijk gelijk: |h_main| + m · |rest| ≤ b² · x⁹⁹.", "Literally the same: |h_main| + m · |remainder| ≤ b² · x⁹⁹."),
    ("IsPolar.landau", "Lib/Analytic/Landau/PolarLandau.lean#L84-L89", OK,
     "De twee voorwaarden (residuen met niet-negatief reëel deel rechts van β, en de grens e^((β−1)v)) en de conclusie komen overeen.",
     "The two hypotheses (residues with non-negative real part to the right of β, and the bound e^((β−1)v)) and the conclusion agree."),
    ("zero_density_quadTwist", "Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean#L142-L149", OK,
     "De exponent 1 − η/2, de lijn ½ + 9η, de hoogte y en de eisen aan d komen overeen.",
     "The exponent 1 − η/2, the line ½ + 9η, the height y and the requirements on d agree."),
    ("exists_entireL_quadTwist_ne_zero", "Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean#L189-L196", OK,
     "Komt overeen: één priemgetal in de klasse waarvoor geen twist een nulpunt heeft in het genoemde gebied.",
     "Agrees: one prime in the class for which no twist has a zero in the region named."),
    ("exists_mFoldTwist_selmerLengthLe", "New/Selmer/TwistForRows.lean#L8-L19", OK,
     "De grens 9 · crudeUnit staat in de uitspraak. De twee andere grenzen staan in definities waar de uitspraak naar verwijst, en daar kloppen ze: (10 · f · rang + 1) · crudeUnit in SelmerLengthLe, en de som hoogstens crudeUnit in IsAuxTwist. De begrippen dieper in die definities heb ik niet gelezen.",
     "The bound 9 · crudeUnit is in the statement. The two other bounds are in definitions the statement refers to, and they are right there: (10 · f · rank + 1) · crudeUnit in SelmerLengthLe, and the sum at most crudeUnit in IsAuxTwist. The notions deeper inside those definitions I have not read."),
    ("exists_isFitFamily", "New/Selmer/FitTwistsExist.lean#L19-L24", PART,
     "De uitspraak verwijst naar de definitie IsFitFamily (in FitTwists.lean). Twee van de drie onderdelen daarvan komen overeen met de toelichting: het niveau is onderling ondeelbaar met het priemgetal, en de omgekeerde verhoudingen hebben hoogte hoogstens x⁹⁹⁹. Bij het derde (de noemers) kon ik de factor r uit de toelichting en het bereik van j niet in de tekst terugvinden zonder nog dieper te lezen.",
     "The statement refers to the definition IsFitFamily (in FitTwists.lean). Two of its three parts agree with the docstring: the level is coprime to the prime, and the inverse ratios have height at most x⁹⁹⁹. For the third (the denominators) I could not find the factor r from the docstring and the range of j in the text without reading deeper still."),
]

LABEL = {OK: ("komt overeen", "agrees"), PART: ("deels vergeleken", "partly compared"), NAME: ("alleen een naam", "only a name")}


def build(N, P, GH):
    n_ok = sum(1 for r in ROWS if r[2] == OK)
    n_part = sum(1 for r in ROWS if r[2] == PART)
    n_name = sum(1 for r in ROWS if r[2] == NAME)
    rows = "".join('<tr><td><a href="%s%s" style="font-family:monospace;font-size:.9em">%s</a></td><td style="white-space:nowrap"><b>%s</b></td><td>%s</td></tr>' % (
        GH, p, name, N(*LABEL[v]), N(nl, en)) for name, p, v, nl, en in ROWS)
    return u"""<!DOCTYPE html>
<html lang="nl" data-lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Toelichting tegen uitspraak</title><link rel="stylesheet" href="style.css"><script src="lang.js"></script>
<style>.wide{max-width:1150px}.wide table.nice td{vertical-align:top;font-size:.94em}</style></head>
<body><div class="topbar"><div class="brand"><a href="index.html" style="color:inherit">RIEMANN<span class="dot">·</span>CURSUS</a></div>
<div class="langswitch"><button data-lang="nl">NL</button><button data-lang="en">EN</button></div></div>
<div class="wrap wide"><div class="lesson-header"><div class="crumbs"><a href="index.html">""" + N("Cursus", "Course") + u"""</a> › <a href="k7.html">""" + N("zin 7", "sentence 7") + u"""</a> › <b>""" + N("Proef", "Pilot") + u"""</b></div>
<h1 class="nl">Toelichting tegen uitspraak: een proef</h1><h1 class="en">Commentary against statement: a pilot</h1>
<p class="lead nl">Lean controleert bewijzen. Het controleert niet of de toelichting boven een stelling hetzelfde zegt als de formule eronder. Dat moet iemand lezen.</p>
<p class="lead en">Lean checks proofs. It does not check whether the commentary above a theorem says the same as the formula below it. Someone has to read that.</p></div>
<div class="callout warn"><div class="title">""" + N("Eerlijk vooraf", "Honest up front") + u"""</div>""" + P(
        "Een proef door een AI, niet nagekeken door een mens. Vergeleken zijn alleen de getallen, de voorwaarden en de conclusie in de tekst van de uitspraak, voor 18 stellingen op de hoofdlijn van het bewijs (gepinde bron, commit <code>72fead1</code>). Het zegt niets over of de bewijzen kloppen, en 18 van de ruim 10 000 declaraties is een kleine steekproef.",
        "A pilot by an AI, not checked by a human. Only the numbers, the hypotheses and the conclusion in the text of the statement were compared, for 18 theorems on the main line of the proof (pinned source, commit <code>72fead1</code>). It says nothing about whether the proofs are right, and 18 of over 10,000 declarations is a small sample.") + u"""</div>
<div class="subject"><h2>""" + N("Uitkomst", "Result") + u"""</h2>""" + P(
        "<b>Geen verschil gevonden.</b> Bij %d van de 18 komt de toelichting overeen met de uitspraak. Bij %d kon ik maar een deel vergelijken, omdat de uitspraak doorverwijst naar een definitie of naar aannames elders in het bestand. Bij %d is de toelichting alleen een naam." % (n_ok, n_part, n_name),
        "<b>No difference found.</b> In %d of the 18 the docstring agrees with the statement. In %d I could compare only part, because the statement refers on to a definition or to assumptions elsewhere in the file. In %d the docstring is only a name." % (n_ok, n_part, n_name)) + P(
        "Ter vergelijking: een artikel dat de hele compacte editie doornam (arXiv 2612.13303) meldt 32 onvolkomenheden in namen en toelichting, waarvan geen enkele een logische fout is. Dat ik er op de hoofdlijn geen vond, spreekt dat niet tegen: mijn steekproef is klein en betreft de meest gelezen stellingen.",
        "For comparison: a paper that went through the whole compact edition (arXiv 2612.13303) reports 32 issues in names and commentary, none of them a logical error. That I found none on the main line does not contradict that: my sample is small and concerns the most-read theorems.", "caption") + u"""
<div style="overflow-x:auto"><table class="nice"><tr><th>""" + N("Stelling", "Theorem") + u"""</th><th>""" + N("Oordeel", "Verdict") + u"""</th><th>""" + N("Wat ik vergeleek", "What I compared") + u"""</th></tr>""" + rows + u"""</table></div></div>
<div class="subject"><h2>""" + N("Wat dit leert", "What this teaches") + u"""</h2>""" + P(
        "Bij een deel van de stellingen stond de inhoud niet in de uitspraak zelf: de uitspraak is kort omdat het echte werk in een <b>definitie</b> zit, of de voorwaarden staan <b>elders in het bestand</b>. Waar ik die definitie of die aannames las, klopte het; bij \u00e9\u00e9n moest ik nog dieper. Wie het bewijs wil nalezen moet dus ook de definities lezen, niet alleen de stellingen.",
        "For part of the theorems the content was not in the statement itself: the statement is short because the real work is in a <b>definition</b>, or the hypotheses stand <b>elsewhere in the file</b>. Where I read that definition or those assumptions, it was right; in one I would have to go deeper still. So whoever wants to check the proof also has to read the definitions, not only the theorems.") + u"""</div>
<div class="lesson-nav"><a href="k7.html">← """ + N("zin 7", "sentence 7") + u"""</a><a href="wegwijzer.html">""" + N("De wegwijzer", "The signpost") + u""" →</a></div></div></body></html>
"""
