# -*- coding: utf-8 -*-
"""Block 3, lesson 3.6: the idea behind theorem B. Source at the pinned commit (read as text; nothing built; proofs not worked through):
New/Heights/OneDeterminant.lean (IsSpread, exists_few_translates), New/Filling/FillingTheorem.lean (ramifiedColumns_fill_rows),
header comments of New/Filling/{Moments,CrudeEnergy}.lean and New/RealPlace/LocalTheorem.lean, New/Endgame/ShortAndEnough.lean
(Data.enough_forms). The share of the code (11.6 %) is my own module-level count of 2026-12-15."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    STATUS3 = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. Deze les beschrijft wat de Lean-tekst zegt (commit <code>72fead1</code>, gelezen als tekst, niets gebouwd). De twee uitspraken in stap 2 en 3 heb ik letterlijk gelezen; van het zware deel (stap 4) geef ik alleen weer wat de koppen van de bestanden zeggen. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. This lesson describes what the Lean text says (commit <code>72fead1</code>, read as text, nothing built). I read the two statements in steps 2 and 3 literally; of the heavy part (step 4) I only report what the headers of the files say. No mathematician has read this.")))

    def src(a, b, *args):
        return '<p class="src">%s</p>' % N(a % args, b % args)

    b = ""
    b += subject(1, "Wat stelling B moet leveren", "What theorem B has to deliver",
        P("Stelling B (les 3.3) zegt: met niet te veel operatoren bereik je <b>bijna alle rijen</b>. De operatoren zijn verschoven kopieën (‘translaties’) van één Poincaré-reeks. De vraag is dus: hoeveel verschuivingen heb je nodig om een ruimte bijna helemaal te vullen? Het bewijs splitst dat in een <b>makkelijk</b> en een <b>moeilijk</b> deel.",
          "Theorem B (lesson 3.3) says: with not too many operators you reach <b>almost all rows</b>. The operators are shifted copies (‘translates’) of one Poincaré series. So the question is: how many shifts do you need to fill a space almost completely? The proof splits this into an <b>easy</b> and a <b>hard</b> part."))
    b += subject(2, "Het makkelijke deel: gespreid betekent snel vullen", "The easy part: spread means filling fast",
        P("De bron noemt een familie afbeeldingen <b>gespreid</b> (<code>IsSpread</code>) als geen enkele deelruimte alle verschuivingen tegelijk kan opslokken. Precies: voor elke deelruimte <i>F</i> van de doelruimte <i>W</i>, met aandeel <i>φ</i> = dim <i>F</i> / dim <i>W</i>, is er een verschuiving <i>s</i> waarvan hoogstens het deel (1 + <i>φ</i>)/2 + <i>η</i> van de bronruimte <i>V</i> in <i>F</i> terechtkomt. Ruwweg: minstens de helft van wat nog ontbreekt, wordt door een geschikte verschuiving geraakt.",
          "The source calls a family of maps <b>spread</b> (<code>IsSpread</code>) if no subspace can swallow all the shifts at once. Precisely: for every subspace <i>F</i> of the target space <i>W</i>, with share <i>φ</i> = dim <i>F</i> / dim <i>W</i>, there is a shift <i>s</i> of which at most the part (1 + <i>φ</i>)/2 + <i>η</i> of the source space <i>V</i> lands in <i>F</i>. Roughly: at least half of what is still missing is hit by a suitable shift.")
        + P("Daaruit volgt met gewone lineaire algebra het lemma <code>exists_few_translates</code>: is de familie gespreid, dan is er een verzameling <i>t</i> van verschuivingen met #<i>t</i> · dim <i>V</i> ≤ 5 · dim <i>W</i> · log(1 + 1/<i>η</i>), waarvan de beelden samen minstens (1 − 4<i>η</i>) · dim <i>W</i> opspannen. Probeer wat dat geeft:",
            "From that, ordinary linear algebra gives the lemma <code>exists_few_translates</code>: if the family is spread, there is a set <i>t</i> of shifts with #<i>t</i> · dim <i>V</i> ≤ 5 · dim <i>W</i> · log(1 + 1/<i>η</i>), whose images together span at least (1 − 4<i>η</i>) · dim <i>W</i>. Try what that gives:")
        + """<div class="figure"><div class="controls"><label>η = 1/<input id="ft" type="number" min="5" max="1000000" value="100" style="width:7em" oninput="few()"></label></div>
        <div class="stat-row"><div class="stat">%s <b id="fc">–</b></div><div class="stat">%s <b id="ff">–</b></div></div>
        <p class="caption">%s</p></div>""" % (
            N("gevuld: minstens", "filled: at least"), N("kosten: hoogstens", "cost: at most"),
            N("De kosten zijn het getal #t · dim V gedeeld door dim W. Maak η kleiner: de vulling gaat naar 100 %, de kosten groeien maar heel langzaam (een logaritme).", "The cost is the number #t · dim V divided by dim W. Make η smaller: the filling goes to 100 %, the cost grows only very slowly (a logarithm)."))
        + src('<a href="%sNew/Heights/OneDeterminant.lean#L88-L99">OneDeterminant.lean, 88–99</a> · zelf gelezen', '<a href="%sNew/Heights/OneDeterminant.lean#L88-L99">OneDeterminant.lean, 88–99</a> · read by me', GH))
    b += subject(3, "Zo ontstaat stelling B", "This is how theorem B arises",
        P("Het bewijs kiest <i>η</i> = 1/<i>b</i>², met <i>b</i> de grootste schaal uit les 3.1. Vul dat in het lemma in en je krijgt precies de getallen van stelling B: hoogstens 5 · <i>D</i> · log(1 + <i>b</i>²) aan kosten en minstens (1 − 4/<i>b</i>²) · <i>D</i> gevuld. In Lean is het bewijs van <code>Data.enough_forms</code> daardoor maar een paar regels: het past het lemma toe op de stelling uit stap 4.",
          "The proof chooses <i>η</i> = 1/<i>b</i>², with <i>b</i> the largest scale from lesson 3.1. Put that into the lemma and you get exactly the numbers of theorem B: at most 5 · <i>D</i> · log(1 + <i>b</i>²) in cost and at least (1 − 4/<i>b</i>²) · <i>D</i> filled. In Lean the proof of <code>Data.enough_forms</code> is therefore only a few lines: it applies the lemma to the theorem from step 4.")
        + src('<a href="%sNew/Endgame/ShortAndEnough.lean#L170-L178">Data.enough_forms</a> · zelf gelezen', '<a href="%sNew/Endgame/ShortAndEnough.lean#L170-L178">Data.enough_forms</a> · read by me', GH))
    b += subject(4, "Het moeilijke deel: bewijzen dat de familie gespreid is", "The hard part: proving that the family is spread",
        P("Dat is de <b>vullingsstelling</b> (<code>Data.ramifiedColumns_fill_rows</code>): de verschuivingen van de geprojecteerde Poincaré-reeks zijn gespreid, met <i>η</i> = 1/<i>b</i>². De koppen van de bestanden beschrijven de weg:",
          "That is the <b>filling theorem</b> (<code>Data.ramifiedColumns_fill_rows</code>): the shifts of the projected Poincaré series are spread, with <i>η</i> = 1/<i>b</i>². The headers of the files describe the road:")
        + "<ol><li>%s</li><li>%s</li><li>%s</li><li>%s</li></ol>" % (
            N("<b>Een tweede moment.</b> Men meet het gemiddelde, over alle verschuivingen, van de ‘overlap’ tussen de reeks en haar verschuiving. Dat gemiddelde is hoogstens bijna (kolommen)² / (verwachte rijen). Een variantie-ongelijkheid maakt daarvan: een of andere verschuiving heeft grote rang, modulo elke deelruimte.", "<b>A second moment.</b> One measures the average, over all shifts, of the ‘overlap’ between the series and its shift. That average is at most nearly (columns)² / (expected rows). A variance inequality turns that into: some shift has large rank, modulo any subspace."),
            N("<b>Uitvouwen.</b> Het tweede moment wordt een som over paren rationale elementen.", "<b>Unfolding.</b> The second moment becomes a sum over pairs of rational elements."),
            N("<b>De hoofdterm.</b> De hoofdtermen worden scherp begrensd door lokale Bessel-kernen bij eindig veel priemgetallen.", "<b>The main term.</b> The main terms are sharply bounded by local Bessel kernels at finitely many primes."),
            N("<b>De rest is verwaarloosbaar.</b> ‘Incoherente en gedegenereerde paren’ dragen bijna niets bij; dat vraagt tellingen in roosters, een gewogen Schur-test en een ‘torenmethode’ die verdieping voor verdieping schat.", "<b>The rest is negligible.</b> ‘Incoherent and degenerate pairs’ contribute almost nothing; that takes lattice counts, a weighted Schur test and a ‘tower method’ that estimates floor by floor."))
        + src('<a href="%sNew/Filling/FillingTheorem.lean">FillingTheorem.lean</a> · <a href="%sNew/Filling/Moments.lean">Moments.lean</a> · <a href="%sNew/Filling/CrudeEnergy.lean">CrudeEnergy.lean</a> · <a href="%sNew/RealPlace/LocalTheorem.lean">LocalTheorem.lean</a> · de koppen zelf gelezen', '<a href="%sNew/Filling/FillingTheorem.lean">FillingTheorem.lean</a> · <a href="%sNew/Filling/Moments.lean">Moments.lean</a> · <a href="%sNew/Filling/CrudeEnergy.lean">CrudeEnergy.lean</a> · <a href="%sNew/RealPlace/LocalTheorem.lean">LocalTheorem.lean</a> · headers read by me', GH, GH, GH, GH))
    b += subject(5, "Bekend en nieuw, en hoe groot het is", "Known and new, and how large it is",
        P("Volgens de bron is bekend: dat Poincaré-reeksen een ruimte van vormen opspannen (Petersson 1932, Muić 2010) en het verband tussen een kleinste tweede moment en ‘strakke frames’ (Benedetto–Fickus 2003). Voor de schattingen noemt ze onder meer Michel–Ramakrishnan–Yang (2023), Jacquet–Ye (1999) en Siegel (1935). Of het samenstel nieuw is, kan ik niet beoordelen.",
          "According to the source the following is known: that Poincaré series span a space of forms (Petersson 1932, Muić 2010) and the link between a least second moment and ‘tight frames’ (Benedetto–Fickus 2003). For the estimates it names, among others, Michel–Ramakrishnan–Yang (2023), Jacquet–Ye (1999) and Siegel (1935). Whether the assembly is new I cannot judge.")
        + P("In mijn telling (les 5.5) valt ongeveer 11,6 procent van de code weg als je de mappen van stelling B weghaalt: <code>Filling</code>, <code>RealPlace</code> en <code>DiscreteSeries</code>. Het makkelijke deel uit stap 2 is daarvan een lemma van 15 regels; bijna alles zit in stap 4.",
            "In my count (lesson 5.5) about 11.6 per cent of the code falls away if you remove the folders of theorem B: <code>Filling</code>, <code>RealPlace</code> and <code>DiscreteSeries</code>. The easy part from step 2 is a lemma of 15 lines of that; almost everything is in step 4.", "caption"))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat betekent het dat een familie gespreid is?", "What does it mean for a family to be spread?", "b",
         [("alle verschuivingen zijn gelijk", "all shifts are equal"), ("geen deelruimte kan alle verschuivingen tegelijk opslokken", "no subspace can swallow all the shifts at once"), ("de ruimte is leeg", "the space is empty")]),
        ("Welke waarde van η kiest het bewijs?", "Which value of η does the proof choose?", "c",
         [("η = 1/2", "η = 1/2"), ("η = b", "η = b"), ("η = 1/b²", "η = 1/b²")]),
        ("Waar zit bijna al het werk van stelling B?", "Where is almost all the work of theorem B?", "a",
         [("in het bewijs dat de familie gespreid is (het tweede moment)", "in proving that the family is spread (the second moment)"), ("in het lemma over weinig verschuivingen", "in the lemma on few translates"), ("in de quiz", "in the quiz")])]))
    js = """function few(){var k=parseFloat(document.getElementById('ft').value);if(!(k>=5)){k=5;}
var eta=1/k,cov=(1-4*eta)*100,cost=5*Math.log(1+k);
document.getElementById('fc').textContent=cov.toFixed(k>=1000?4:2)+' %';document.getElementById('ff').textContent=cost.toFixed(1)+' × dim W';}
document.addEventListener('DOMContentLoaded',few);"""
    L["l3-6"] = page("3.6", "l3-5.html", "l4-1.html",
        ("Het idee achter stelling B", "The idea behind theorem B"),
        ("Waarom weinig verschuivingen van één reeks bijna alles vullen, en waar het zware werk zit.", "Why a few shifts of one series fill almost everything, and where the heavy work is."),
        b, js, end=("Volgende: blok 4, de prijs van deelbaarheid", "Next: block 4, the price of divisibility"), status=STATUS3)
    return L
