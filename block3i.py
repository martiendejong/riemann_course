# -*- coding: utf-8 -*-
"""Lesson 3.13: Landau's lemma, the idea and how the Lean proof sets it up.
Source at the pinned commit 72fead1, read by me: Lib/Analytic/Landau/PolarLandau.lean lines 3-6 (file header),
31-36 (IsPolar), 84-93 (statement of IsPolar.landau and the first four lines of its proof).
The Lean proof is about forty lines of complex analysis that I did not follow. The lesson explains the classical idea
(a transform of a non-negative function must become singular at a real point), shows it on two functions whose
transforms can be written down by hand, and points out where the first lines of the Lean proof build exactly the
non-negative function the idea needs. The reading of how the argument then runs is mine. Nothing was built."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    status = ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>'
              + P("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Het lemma van Landau is bekende wiskunde (de bron noemt een artikel van Landau uit 1905) en verwijst ervoor naar de boeken van Montgomery en Vaughan en van Widder. Deze les geeft het <b>idee</b> en laat zien hoe de eerste regels van het Lean-bewijs (commit <code>72fead1</code>) dat idee opzetten. Het Lean-bewijs zelf, ongeveer veertig regels complexe analyse, heb ik niet gevolgd. Door AI geschreven.",
                  "Not a proof of the Riemann hypothesis, and not checked by a human. Landau's lemma is known mathematics (the source names a paper by Landau from 1905) and for it refers to the books of Montgomery and Vaughan and of Widder. This lesson gives the <b>idea</b> and shows how the first lines of the Lean proof (commit <code>72fead1</code>) set that idea up. The Lean proof itself, about forty lines of complex analysis, I have not followed. Written by AI.")
              + '</div>')
    PL = GH + "Lib/Analytic/Landau/PolarLandau.lean"

    b = ""
    b += subject(1, "De vraag", "The question",
        P("Les 3.12 gebruikte het lemma van Landau als doos: een <b>bovengrens</b> voor de restfout is genoeg om nulpunten uit te sluiten. Dat is vreemd. Een nulpunt zou de restfout laten schommelen, soms omhoog en soms omlaag. Waarom is het dan genoeg om alleen de uitschieters omhoog te verbieden? Deze les legt het idee uit.",
          "Lesson 3.12 used Landau's lemma as a box: an <b>upper bound</b> for the remainder is enough to exclude zeros. That is odd. A zero would make the remainder oscillate, sometimes up and sometimes down. Why then is it enough to forbid only the excursions upward? This lesson explains the idea."))
    b += subject(2, "Een functie samenvatten in één formule", "Summarising a function in one formula",
        P("Neem een functie <i>f</i>(<i>v</i>) en maak er een nieuwe functie van door haar tegen een dalende e-macht te wegen en op te tellen: <i>F</i>(<i>s</i>) = ∫ <i>f</i>(<i>v</i>) · e<sup>−<i>s</i><i>v</i></sup> d<i>v</i>. Dat heet de Laplace-getransformeerde. Voor grote <i>s</i> bestaat de som; maak je <i>s</i> kleiner, dan loopt ze op een gegeven moment uit de hand. De groei van <i>f</i> bepaalt waar.",
          "Take a function <i>f</i>(<i>v</i>) and make a new function from it by weighing it against a decaying exponential and adding up: <i>F</i>(<i>s</i>) = ∫ <i>f</i>(<i>v</i>) · e<sup>−<i>s</i><i>v</i></sup> d<i>v</i>. That is called the Laplace transform. For large <i>s</i> the sum exists; make <i>s</i> smaller, and at some point it gets out of hand. The growth of <i>f</i> determines where.")
        + P("Twee voorbeelden die je met de hand kunt uitrekenen. Beide groeien als e<sup><i>c</i><i>v</i></sup>:", "Two examples you can work out by hand. Both grow like e<sup><i>c</i><i>v</i></sup>:")
        + '<ol><li>' + N("<i>f</i>(<i>v</i>) = e<sup><i>c</i><i>v</i></sup>, <b>nergens negatief</b>. Dan is <i>F</i>(<i>s</i>) = 1/(<i>s</i> − <i>c</i>). Die wordt oneindig in het <b>reële</b> punt <i>s</i> = <i>c</i>.", "<i>f</i>(<i>v</i>) = e<sup><i>c</i><i>v</i></sup>, <b>nowhere negative</b>. Then <i>F</i>(<i>s</i>) = 1/(<i>s</i> − <i>c</i>). It becomes infinite at the <b>real</b> point <i>s</i> = <i>c</i>.") + '</li><li>'
        + N("<i>f</i>(<i>v</i>) = e<sup><i>c</i><i>v</i></sup> · cos(<i>t</i><i>v</i>), <b>schommelend</b> tussen plus en min. Dan is <i>F</i>(<i>s</i>) = (<i>s</i> − <i>c</i>)/((<i>s</i> − <i>c</i>)² + <i>t</i>²). In het reële punt <i>s</i> = <i>c</i> is die gewoon 0. Ze wordt wel oneindig, maar in twee <b>niet-reële</b> punten, <i>c</i> ± <i>t</i>i.", "<i>f</i>(<i>v</i>) = e<sup><i>c</i><i>v</i></sup> · cos(<i>t</i><i>v</i>), <b>oscillating</b> between plus and minus. Then <i>F</i>(<i>s</i>) = (<i>s</i> − <i>c</i>)/((<i>s</i> − <i>c</i>)² + <i>t</i>²). At the real point <i>s</i> = <i>c</i> it is simply 0. It does become infinite, but at two <b>non-real</b> points, <i>c</i> ± <i>t</i>i.") + '</li></ol>'
        + """<div class="figure"><div class="controls"><label>s − c = <input id="ld" type="range" min="1" max="200" value="40" oninput="lap()"> <b id="ldv"></b></label>
        <label>t = <input id="lt" type="range" min="1" max="20" value="5" oninput="lap()"> <b id="ltv"></b></label></div>
        <div id="lout"></div><p class="caption">""" + N("Schuif s naar c toe. De getransformeerde van de functie zonder mintekens schiet omhoog; die van de schommelende functie blijft rustig.", "Slide s towards c. The transform of the function without minus signs shoots up; that of the oscillating function stays calm.") + "</p></div>")
    b += subject(3, "Het lemma", "The lemma",
        P("Dat is geen toeval. Het lemma van Landau zegt: is <i>f</i> <b>nergens negatief</b>, dan zit het eerste punt waar de getransformeerde stukloopt altijd <b>op de reële as</b>. Zonder mintekens kan er niets tegen elkaar wegvallen, dus de som moet daar echt oneindig worden.",
          "That is no coincidence. Landau's lemma says: if <i>f</i> is <b>nowhere negative</b>, then the first point where the transform breaks down always lies <b>on the real axis</b>. Without minus signs nothing can cancel, so the sum really has to become infinite there.")
        + P("Draai het om. Weet je dat er op de reële as rechts van <i>β</i> <b>niets</b> misgaat, dan gaat er rechts van <i>β</i> nergens iets mis, ook niet in de niet-reële punten. En een nulpunt van een L-functie zou precies zo'n punt zijn waar het misgaat (les 3.12).",
            "Turn it around. If you know that on the real axis to the right of <i>β</i> <b>nothing</b> goes wrong, then nothing goes wrong anywhere to the right of <i>β</i>, not at the non-real points either. And a zero of an L-function would be exactly such a point where it goes wrong (lesson 3.12)."))
    b += subject(4, "Waar de bovengrens voor dient", "What the upper bound is for",
        P("De restfout zelf is niet ‘nergens negatief’. Maar de aanname is een bovengrens: de restfout is hoogstens <i>x</i><sup><i>β</i>−1</sup>. Dan is het <b>verschil</b> ‘bovengrens min restfout’ wél nergens negatief. De eerste regels van het Lean-bewijs bouwen precies dat verschil:",
          "The remainder itself is not ‘nowhere negative’. But the assumption is an upper bound: the remainder is at most <i>x</i><sup><i>β</i>−1</sup>. Then the <b>difference</b> ‘upper bound minus remainder’ is nowhere negative. The first lines of the Lean proof build exactly that difference:")
        + '<pre>  let μ := (volume.restrict (Ioi 0)).withDensity fun v ↦ (K * (β * v).exp - E v * v.exp).toNNReal\n  let S := integrableExpSet (-|·|) μ; let Ψ s := K / (s - β) - Φ s</pre>'
        + P("Lees het zo. <code>K * (β * v).exp</code> is de bovengrens, <code>E v * v.exp</code> de restfout, en het verschil wordt als gewicht <code>μ</code> genomen. De getransformeerde van dat verschil is <code>Ψ</code>: de getransformeerde van de bovengrens, <i>K</i>/(<i>s</i> − <i>β</i>), min die van de restfout, <code>Φ</code>.",
            "Read it like this. <code>K * (β * v).exp</code> is the upper bound, <code>E v * v.exp</code> the remainder, and the difference is taken as a weight <code>μ</code>. The transform of that difference is <code>Ψ</code>: the transform of the upper bound, <i>K</i>/(<i>s</i> − <i>β</i>), minus that of the remainder, <code>Φ</code>.")
        + P("Daarmee is dit waarom <b>één kant genoeg is</b>: een bovengrens maakt een functie zonder mintekens, en meer vraagt het lemma niet. Een ondergrens erbij zou niets toevoegen.",
            "That is why <b>one side is enough</b>: an upper bound makes a function without minus signs, and the lemma asks no more. A lower bound on top would add nothing.")
        + src('<a href="' + PL + '#L84-L93">PolarLandau.lean, regels 84 tot 93</a> · letterlijk aangehaald; de lezing is van mij', '<a href="' + PL + '#L84-L93">PolarLandau.lean, lines 84 to 93</a> · quoted verbatim; the reading is mine'))
    b += subject(5, "Het slot, in grote lijnen", "The ending, in outline",
        P("Hoe het daarna loopt, zoals ik het lees. De polen van <code>Φ</code> zijn de punten waar het mis kan gaan, en hun sterkte is het residu uit les 3.12. Op de reële as rechts van <i>β</i> is dat residu niet negatief (dat is de aanname van het lemma). Een pool daar zou <code>Ψ</code> naar <b>min</b> oneindig trekken, terwijl de getransformeerde van een gewicht zonder mintekens alleen naar <b>plus</b> oneindig kan gaan. Dat botst. Dus loopt <code>Ψ</code> rechts van <i>β</i> nergens stuk, en heeft <code>Φ</code> daar geen polen: het residu is overal nul.",
          "How it runs after that, as I read it. The poles of <code>Φ</code> are the points where things can go wrong, and their strength is the residue from lesson 3.12. On the real axis to the right of <i>β</i> that residue is not negative (that is the assumption of the lemma). A pole there would pull <code>Ψ</code> to <b>minus</b> infinity, whereas the transform of a weight without minus signs can only go to <b>plus</b> infinity. That clashes. So <code>Ψ</code> breaks down nowhere to the right of <i>β</i>, and <code>Φ</code> has no poles there: the residue is zero everywhere.")
        + P("Dit is mijn samenvatting van hoe zulke bewijzen lopen en van wat ik in de opzet van het Lean-bewijs herken. De regels zelf (het bewijs is 47 regels, zie <a href=\"l8-4.html\">les 8.4</a>), met het voortzetten van functies over het complexe vlak, heb ik niet gevolgd.",
            "This is my summary of how such proofs run and of what I recognise in the set-up of the Lean proof. The forty lines themselves, with the continuation of functions over the complex plane, I have not followed.", "caption")
        + src('<a href="' + PL + '#L3-L6">de kop van het bestand, regels 3 tot 6</a>: ‘Known result: Landau\'s lemma on Dirichlet integrals of one sign’, met als bron Montgomery en Vaughan, lemma 15.1, en Widder', '<a href="' + PL + '#L3-L6">the file header, lines 3 to 6</a>: ‘Known result: Landau\'s lemma on Dirichlet integrals of one sign’, with as source Montgomery and Vaughan, Lemma 15.1, and Widder'))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Waar loopt de getransformeerde van een functie zonder mintekens het eerst stuk?", "Where does the transform of a function without minus signs break down first?", "a",
         [("in een reëel punt", "at a real point"), ("in een niet-reëel punt", "at a non-real point"), ("nergens", "nowhere")]),
        ("Hoe maakt het bewijs een functie zonder mintekens?", "How does the proof make a function without minus signs?", "c",
         [("door de restfout te kwadrateren", "by squaring the remainder"), ("door de priemgetallen weg te laten", "by leaving out the primes"), ("door de restfout van haar bovengrens af te trekken", "by subtracting the remainder from its upper bound")]),
        ("Waarom is een ondergrens niet nodig?", "Why is a lower bound not needed?", "b",
         [("omdat de restfout altijd positief is", "because the remainder is always positive"), ("omdat de bovengrens alleen al een functie zonder mintekens oplevert, en meer vraagt het lemma niet", "because the upper bound alone already yields a function without minus signs, and the lemma asks no more"), ("omdat Lean dat niet kan", "because Lean cannot do that")])]))
    js = """function lap(){var d=parseInt(document.getElementById('ld').value,10)/100,t=parseInt(document.getElementById('lt').value,10);
document.getElementById('ldv').textContent=d.toFixed(2);document.getElementById('ltv').textContent=t;
var a=1/d,b=d/(d*d+t*t);
document.getElementById('lout').innerHTML='<table class="nice">'
+'<tr><td>f = e<sup>cv</sup></td><td>F(s) = 1/(s \\u2212 c)</td><td><b>'+a.toFixed(2)+'</b></td></tr>'
+'<tr><td>f = e<sup>cv</sup> cos(tv)</td><td>F(s) = (s \\u2212 c)/((s \\u2212 c)\\u00b2 + t\\u00b2)</td><td><b>'+b.toFixed(4)+'</b></td></tr></table>';}
document.addEventListener('DOMContentLoaded',lap);"""
    L["l3-13"] = page("3.13", "l3-12.html", "l4-1.html",
        ("Het lemma van Landau: waarom één kant genoeg is", "Landau's lemma: why one side is enough"),
        ("Een functie zonder mintekens kan zich niet verstoppen: haar getransformeerde loopt het eerst stuk op de reële as.", "A function without minus signs cannot hide: its transform breaks down first on the real axis."),
        b, js, end=("Volgende: blok 4, de prijs van deelbaarheid", "Next: block 4, the price of divisibility"), status=status)
    return L
