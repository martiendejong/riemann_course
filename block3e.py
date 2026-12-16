# -*- coding: utf-8 -*-
"""Lesson 3.9: the middle step of the spine, from the inequality (*) to the one-sided bound for the prime error.
Everything stated here was read by me in the pinned source (commit 72fead1): New/Main.lean lines 146-168
(eventually_primeError_le_rpow and its comments), New/Data/DataExist.lean line 49 (exists_data),
New/Endgame/ShortAndEnough.lean line 86 (Data.remainder_eq), New/Endgame/OneSidedCriterion.lean line 73
(IsPolar.exists_window_sub_mul_le). Statements and docstrings only; the proofs were not followed and nothing was built.
The same four steps are described in the riemann-rev paper (Theorems 5.10, 6.2, 4.9 and the proof of 3.6), as reported
by an AI reading task."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    status = ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>'
              + P("Geen bewijs, en niet door een mens nagekeken. Deze les beschrijft vier stappen aan de hand van de <b>uitspraken</b> en de toelichting in de gepinde Lean-bron (commit <code>72fead1</code>), die ik zelf heb gelezen. De bewijzen van die stappen heb ik niet gevolgd, en er is niets gebouwd. Door AI geschreven.",
                  "Not a proof, and not checked by a human. This lesson describes four steps from the <b>statements</b> and the commentary in the pinned Lean source (commit <code>72fead1</code>), which I read myself. I did not follow the proofs of those steps, and nothing was built. Written by AI.")
              + '</div>')

    b = ""
    b += subject(1, "Het gat tussen (⋆) en de priemfout", "The gap between (⋆) and the prime error",
        P("Les 3.2 eindigde bij de hoofdongelijkheid (⋆): <i>m</i> keer de restterm is hoogstens een foutmarge. Les 1.3 heeft iets anders nodig: een bovengrens voor de <b>priemfout</b> <i>R</i>(<i>x</i>). Die twee zijn niet hetzelfde. De restterm in (⋆) hoort bij de gegevens van de constructie; de priemfout is een som over priemgetallen tot <i>x</i>. Deze les gaat over de stap ertussen. In de bron is dat één lemma van twintig regels.",
          "Lesson 3.2 ended at the main inequality (⋆): <i>m</i> times the remainder is at most an error margin. Lesson 1.3 needs something else: an upper bound for the <b>prime error</b> <i>R</i>(<i>x</i>). These two are not the same. The remainder in (⋆) belongs to the data of the construction; the prime error is a sum over primes up to <i>x</i>. This lesson is about the step in between. In the source that is one lemma of twenty lines.")
        + '<pre>lemma eventually_primeError_le_rpow (P : Parameters) {ε : ℝ} (h : 0 &lt; ε / 6 ∧ ε &lt; 1 / 100) :\n    ∀ᶠ x in atTop, primeError P.d P.N₀ x ≤ x ^ (8 * ε + 2⁻¹ - 1) := by</pre>'
        + P("In woorden: voor elke kleine <i>ε</i> (tussen 0 en 1/100) is de priemfout, voor alle grote <i>x</i>, hoogstens <i>x</i> tot de macht 8<i>ε</i> − ½.",
            "In words: for every small <i>ε</i> (between 0 and 1/100) the prime error is, for all large <i>x</i>, at most <i>x</i> to the power 8<i>ε</i> − ½.")
        + src('<a href="' + GH + 'New/Main.lean#L146-L168">New/Main.lean, regels 146 tot 168</a> · letterlijk aangehaald, zelf gelezen', '<a href="' + GH + 'New/Main.lean#L146-L168">New/Main.lean, lines 146 to 168</a> · quoted verbatim, read by me'))
    b += subject(2, "Stap 1: er bestaan gegevens bij elke grote x", "Step 1: data exist for every large x",
        P("De hoofdongelijkheid geldt voor ‘toelaatbare gegevens’: een pakket getallen en lichamen dat aan een lijst eisen voldoet (les 3.1). Het eerste wat nodig is: bij elke grote <i>x</i> <b>bestaat</b> zo'n pakket. Dat is het lemma <code>exists_data</code>. De toelichting zegt welke maten het pakket heeft: de schaal is <i>x</i>, de tweede schaal voldoet aan log <i>x</i>₁ = <i>x</i><sup><i>ε</i>/6</sup>, voor de derde geldt log log <i>b</i> = <i>ε</i> log <i>x</i> (dus log <i>b</i> = <i>x</i><sup><i>ε</i></sup>), en er zijn <b>veel dikke plaatsen</b>: minstens het aantal toppen gedeeld door log <i>b</i>.",
          "The main inequality holds for ‘admissible data’: a package of numbers and fields that meets a list of requirements (lesson 3.1). The first thing needed: for every large <i>x</i> such a package <b>exists</b>. That is the lemma <code>exists_data</code>. The docstring says what sizes the package has: the scale is <i>x</i>, the second scale satisfies log <i>x</i>₁ = <i>x</i><sup><i>ε</i>/6</sup>, for the third log log <i>b</i> = <i>ε</i> log <i>x</i> (so log <i>b</i> = <i>x</i><sup><i>ε</i></sup>), and there are <b>many thick places</b>: at least the number of tops divided by log <i>b</i>.")
        + P("Waarom de dikke plaatsen ertoe doen zie je in stap 2: zij dragen de gewenste priemfout. Hoe het pakket gebouwd wordt (het bestand bevat onder meer een duiventilprincipe in een klassengroep) heb ik niet gevolgd.",
            "Why the thick places matter shows in step 2: they carry the prime error that is wanted. How the package is built (the file contains, among other things, a pigeonhole principle in a class group) I have not followed.", "caption")
        + src('<a href="' + GH + 'New/Data/DataExist.lean#L47-L51">DataExist.lean, regels 47 tot 51</a> · zelf gelezen', '<a href="' + GH + 'New/Data/DataExist.lean#L47-L51">DataExist.lean, lines 47 to 51</a> · read by me'))
    b += subject(3, "Stap 2: de restterm is een mengsel van drie priemfouten", "Step 2: the remainder is a mixture of three prime errors",
        '<pre>lemma Data.remainder_eq : D.remainder = D.a * (#D.thick *\n  (primeError P.d P.N₀ D.x - primeError P.d P.N₀ D.x₁) + #D.tops * primeError P.d 1 D.x₁) := by</pre>'
        + P("In woorden: de restterm is <i>a</i> maal een som van twee stukken. Het eerste stuk telt per dikke plaats de priemfout bij <i>x</i> <b>min</b> de priemfout bij de tweede schaal <i>x</i>₁. Het tweede stuk telt per top een priemfout bij <i>x</i>₁ voor de modulus 1.",
            "In words: the remainder is <i>a</i> times a sum of two pieces. The first piece counts, per thick place, the prime error at <i>x</i> <b>minus</b> the prime error at the second scale <i>x</i>₁. The second piece counts, per top, a prime error at <i>x</i>₁ for the modulus 1.")
        + P("Er zitten dus <b>drie</b> priemfouten in: één die we willen begrenzen (bij <i>x</i>) en twee die in de weg zitten (bij <i>x</i>₁). Los je de gelijkheid op naar de gewenste, dan krijg je:",
            "So there are <b>three</b> prime errors in it: one we want to bound (at <i>x</i>) and two that are in the way (at <i>x</i>₁). Solving the equality for the wanted one gives:")
        + '<p style="text-align:center"><i>R</i>(<i>x</i>) = <span style="white-space:nowrap">rest / (<i>a</i> · #dik)</span> + [ <i>R</i>(<i>x</i>₁) − (#top / #dik) · <i>R</i>₁(<i>x</i>₁) ]</p>'
        + P("Het eerste deel wordt begrensd door (⋆). Het deel tussen de rechte haken is het probleem van stap 3. Zo staat het ook in de rekenregel van het lemma zelf.",
            "The first part is bounded by (⋆). The part in square brackets is the problem of step 3. That is also how it stands in the calculation line of the lemma itself.", "caption")
        + src('<a href="' + GH + 'New/Endgame/ShortAndEnough.lean#L84-L87">ShortAndEnough.lean, regels 84 tot 87</a> · letterlijk aangehaald; de omgeschreven formule is mijn weergave van regel 160 tot 162 van Main.lean', '<a href="' + GH + 'New/Endgame/ShortAndEnough.lean#L84-L87">ShortAndEnough.lean, lines 84 to 87</a> · quoted verbatim; the rearranged formula is my rendering of lines 160 to 162 of Main.lean'))
    b += subject(4, "Stap 3: een goed punt in elk lang venster", "Step 3: a good point in every long window",
        P("Je zou verwachten dat je de twee storende fouten elk apart moet begrenzen. Dat gebeurt niet. De bron gebruikt een ander idee: de tweede schaal <i>x</i>₁ mag <b>verschoven</b> worden, en in elk lang venster ligt een punt waar de storende combinatie piepklein is. De toelichting van het lemma zegt het zo, in mijn vertaling: voor alle grote <i>t</i> en elke <i>X</i> tussen 0 en e<sup><i>t</i></sup> is er een <i>u</i> tussen <i>t</i> en <i>t</i>² met <i>E</i>(<i>u</i>) − <i>X</i> · <i>E′</i>(<i>u</i>) ≤ e<sup>−<i>t</i></sup>.",
          "You might expect that each of the two disturbing errors has to be bounded separately. That does not happen. The source uses another idea: the second scale <i>x</i>₁ may be <b>moved</b>, and in every long window there is a point where the disturbing combination is tiny. The docstring of the lemma says, in my rendering: for all large <i>t</i> and every <i>X</i> between 0 and e<sup><i>t</i></sup> there is a <i>u</i> between <i>t</i> and <i>t</i>² with <i>E</i>(<i>u</i>) − <i>X</i> · <i>E′</i>(<i>u</i>) ≤ e<sup>−<i>t</i></sup>.")
        + P("In het lemma is het venster [<i>t</i>, <i>t</i>²] met <i>t</i> = 10⁶ · log <i>x</i>, en de storende combinatie wordt daar hoogstens <i>x</i><sup>−10⁶</sup>. Dat is zo klein dat het er verder niet toe doet. Stap 1 gaf een log <i>x</i>₁ van minstens <i>t</i>²; het lemma verlaagt die tweede schaal naar het goede punt <i>u</i> in het venster.",
            "In the lemma the window is [<i>t</i>, <i>t</i>²] with <i>t</i> = 10⁶ · log <i>x</i>, and the disturbing combination is at most <i>x</i><sup>−10⁶</sup> there. That is so small that it no longer matters. Step 1 gave a log <i>x</i>₁ of at least <i>t</i>²; the lemma lowers that second scale to the good point <i>u</i> in the window.")
        + P("Waarom zo'n punt moet bestaan heb ik niet gevolgd. De voorwaarde is dat beide functies ‘polair’ zijn (<code>IsPolar</code>), dezelfde eigenschap die het lemma van Landau gebruikt (les 2.5).",
            "Why such a point must exist I have not followed. The condition is that both functions are ‘polar’ (<code>IsPolar</code>), the same property that Landau's lemma uses (lesson 2.5).", "caption")
        + src('<a href="' + GH + 'New/Endgame/OneSidedCriterion.lean#L69-L75">OneSidedCriterion.lean, regels 69 tot 75</a> · <a href="' + GH + 'New/Main.lean#L156-L158">Main.lean, regels 156 tot 158</a> · zelf gelezen', '<a href="' + GH + 'New/Endgame/OneSidedCriterion.lean#L69-L75">OneSidedCriterion.lean, lines 69 to 75</a> · <a href="' + GH + 'New/Main.lean#L156-L158">Main.lean, lines 156 to 158</a> · read by me'))
    b += subject(5, "Stap 4: delen, en de wortel komt eruit", "Step 4: divide, and the square root comes out",
        P("Nu de slotrekening. Volgens (⋆) is <i>m</i> · rest hoogstens (log <i>b</i>)² maal het budget. Deel door <i>m</i>, door <i>a</i> en door het aantal dikke plaatsen. De toelichting in de bron geeft de uitkomst: de eerste term is <i>f</i> · log⁵ <i>b</i> / (<i>m</i> · #dik), en dat is hoogstens φ(<i>N</i>₀) · log⁶ <i>b</i> / √<i>x</i>.",
          "Now the final calculation. By (⋆), <i>m</i> · remainder is at most (log <i>b</i>)² times the budget. Divide by <i>m</i>, by <i>a</i> and by the number of thick places. The comment in the source gives the outcome: the first term is <i>f</i> · log⁵ <i>b</i> / (<i>m</i> · #thick), and that is at most φ(<i>N</i>₀) · log⁶ <i>b</i> / √<i>x</i>.")
        + P("Hier zie je de twee dingen samenkomen. De <b>wortel</b> komt van <i>m</i> ≥ √<i>x</i> (les 1.4). De zesde macht van log <i>b</i> komt deels van de dikke plaatsen: er zijn er minstens #top / log <i>b</i>, dus delen door hun aantal kost één factor log <i>b</i>. En omdat log <i>b</i> = <i>x</i><sup><i>ε</i></sup>, is log⁶ <i>b</i> = <i>x</i><sup>6<i>ε</i></sup>. Samen: ongeveer <i>x</i><sup>6<i>ε</i> − ½</sup>, en het lemma rondt dat af naar <i>x</i><sup>8<i>ε</i> − ½</sup>.",
            "Here you see the two things come together. The <b>square root</b> comes from <i>m</i> ≥ √<i>x</i> (lesson 1.4). The sixth power of log <i>b</i> comes partly from the thick places: there are at least #tops / log <i>b</i> of them, so dividing by their number costs one factor log <i>b</i>. And because log <i>b</i> = <i>x</i><sup><i>ε</i></sup>, log⁶ <i>b</i> = <i>x</i><sup>6<i>ε</i></sup>. Together: about <i>x</i><sup>6<i>ε</i> − ½</sup>, and the lemma rounds that to <i>x</i><sup>8<i>ε</i> − ½</sup>.")
        + P("Schuif <i>ε</i> en zie welke grens eruit komt, en tot welke lijn de nulpunten daarmee worden uitgesloten (les 1.3: een grens <i>x</i><sup><i>β</i>−1</sup> sluit nulpunten rechts van <i>β</i> uit).",
            "Slide <i>ε</i> and see which bound comes out, and up to which line the zeros are thereby excluded (lesson 1.3: a bound <i>x</i><sup><i>β</i>−1</sup> excludes zeros to the right of <i>β</i>).")
        + """<div class="figure"><div class="controls"><label>ε = <input id="ee" type="range" min="1" max="99" value="50" oninput="eps()"> <b id="ev"></b></label></div>
        <div id="eout"></div></div>"""
        + P("Dat de rekenregel zo loopt staat in de bron. De uitleg waarom er precies een zesde macht staat is mijn eigen narekening van die ene regel, niet iets wat de bron uitlegt.",
            "That the calculation runs like this is in the source. The explanation of why it is exactly a sixth power is my own recomputation of that one line, not something the source explains.", "caption")
        + src('<a href="' + GH + 'New/Main.lean#L160-L168">Main.lean, regels 160 tot 168</a> · zelf gelezen', '<a href="' + GH + 'New/Main.lean#L160-L168">Main.lean, lines 160 to 168</a> · read by me'))
    b += subject(6, "Wat je nu hebt", "What you have now",
        P("De keten van blok 3 is hiermee rond: de stellingen A, B en C geven (⋆) (les 3.2); de vier stappen van deze les maken van (⋆) een bovengrens voor de priemfout; en het lemma van Landau maakt daarvan een gebied zonder nulpunten (les 1.3 en 2.5). Het artikel van riemann-rev beschrijft dezelfde vier stappen in gewone wiskundige taal; dat artikel is door AI geschreven en niet door referenten beoordeeld.",
          "With this the chain of block 3 is closed: theorems A, B and C give (⋆) (lesson 3.2); the four steps of this lesson turn (⋆) into an upper bound for the prime error; and Landau's lemma turns that into a region without zeros (lessons 1.3 and 2.5). The riemann-rev paper describes the same four steps in ordinary mathematical language; that paper is written by AI and not refereed."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Hoeveel priemfouten zitten er in de restterm van (⋆)?", "How many prime errors are in the remainder of (⋆)?", "c",
         [("één", "one"), ("twee", "two"), ("drie: één gewenste en twee storende", "three: one wanted and two disturbing")]),
        ("Hoe raakt het bewijs de twee storende fouten kwijt?", "How does the proof get rid of the two disturbing errors?", "a",
         [("het verschuift de tweede schaal naar een punt in een venster waar hun combinatie piepklein is", "it moves the second scale to a point in a window where their combination is tiny"), ("het begrenst ze elk apart met een bekende stelling", "it bounds each separately by a known theorem"), ("het negeert ze", "it ignores them")]),
        ("Waar komt de factor 1/√x vandaan?", "Where does the factor 1/√x come from?", "b",
         [("uit het venster", "from the window"), ("uit het delen door het aantal liften m, dat minstens √x is", "from dividing by the number of lifts m, which is at least √x"), ("uit de dikke plaatsen", "from the thick places")])]))
    js = """function eps(){var v=parseInt(document.getElementById('ee').value,10),e=v/10000;document.getElementById('ev').textContent=e.toFixed(4);
var ex=8*e-0.5,be=8*e+0.5;
document.getElementById('eout').innerHTML='<table class="nice">'
+'<tr><td><span class="nl">grens voor de priemfout</span><span class="en">bound for the prime error</span></td><td>x<sup>'+ex.toFixed(4)+'</sup></td></tr>'
+'<tr><td><span class="nl">geen nulpunt rechts van</span><span class="en">no zero to the right of</span></td><td>β = '+be.toFixed(4)+'</td></tr>'
+'<tr><td><span class="nl">afstand tot de lijn ½</span><span class="en">distance to the line ½</span></td><td>'+(8*e).toFixed(4)+'</td></tr></table>';}
document.addEventListener('DOMContentLoaded',eps);"""
    L["l3-9"] = page("3.9", "l3-8.html", "l3-10.html",
        ("Van (⋆) naar de priemfout", "From (⋆) to the prime error"),
        ("De middelste stap van de ruggengraat: gegevens die bestaan, een mengsel van drie fouten, een goed punt in elk venster, en delen.", "The middle step of the spine: data that exist, a mixture of three errors, a good point in every window, and dividing."),
        b, js, end=("Volgende: het bewijs van (⋆), regel voor regel", "Next: the proof of (⋆), line by line"), status=status)
    return L
