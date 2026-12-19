# -*- coding: utf-8 -*-
"""Lesson 3.12: inside the one-sided criterion (entireL_ne_zero_of_primeError_le).
Source at the pinned commit 72fead1, read by me: New/Endgame/OneSidedCriterion.lean lines 23-36 (statement and the
nine-line proof), New/Endgame/PrimeError.lean lines 66-71 (isPolar_primeError), Lib/Analytic/Landau/PolarLandau.lean
lines 31-36 and 84-89 (IsPolar, IsPolar.landau), Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean lines 189-196.
The lesson follows which three ingredients the proof calls and in what order. The last lines of the proof are one long
automatic simplification that I did not follow; the explanation of the signs is my own reading of the residue formula.
The three ingredients themselves are taken as given. Nothing was built."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    status = ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>'
              + P("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Deze les kijkt in het criterium uit les 1.3: welke drie bouwstenen het bewijs aanroept en in welke volgorde (gepinde bron, commit <code>72fead1</code>). De bouwstenen zelf zijn als gegeven genomen. De laatste regels van het Lean-bewijs zijn één lange automatische vereenvoudiging die ik niet heb gevolgd; de uitleg over de tekens is mijn eigen lezing van de formule. Door AI geschreven.",
                  "Not a proof of the Riemann hypothesis, and not checked by a human. This lesson looks inside the criterion from lesson 1.3: which three ingredients the proof calls and in what order (pinned source, commit <code>72fead1</code>). The ingredients themselves are taken as given. The last lines of the Lean proof are one long automatic simplification that I did not follow; the explanation of the signs is my own reading of the formula. Written by AI.")
              + '</div>')
    CRIT = GH + "New/Endgame/OneSidedCriterion.lean#L23-L36"

    b = ""
    b += subject(1, "Wat het criterium belooft", "What the criterion promises",
        P("Les 3.11 gebruikte het criterium als een doos: stop er een bovengrens voor de priemsom in, en er komt ‘geen nulpunt rechts van <i>β</i>’ uit. In de bron is het bewijs van het criterium negen regels. Die regels roepen drie bouwstenen aan. Deze les loopt ze langs.",
          "Lesson 3.11 used the criterion as a box: put in an upper bound for the prime sum, and ‘no zero to the right of <i>β</i>’ comes out. In the source the proof of the criterion is nine lines. Those lines call three ingredients. This lesson walks through them.")
        + src('<a href="' + CRIT + '">OneSidedCriterion.lean, regels 23 tot 36</a> · zelf gelezen', '<a href="' + CRIT + '">OneSidedCriterion.lean, lines 23 to 36</a> · read by me'))
    b += subject(2, "Bouwsteen 1: de priemsom kent de nulpunten", "Ingredient 1: the prime sum knows the zeros",
        '<pre>lemma isPolar_primeError (hd : d % 8 = 7) (h : M.Coprime d) : IsPolar (primeError d M ·.exp) fun s ↦\n    (∑ ξ, (analyticOrderNatAt (@entireL M _ ξ) s - analyticOrderNatAt (entireL (quadTwist ξ d))\n  s : ℂ)) / φ M / (s * (1 - s)) := by</pre>'
        + P("In woorden: maak van de restfout een functie van een complex getal <i>s</i> (een soort gemiddelde over alle <i>x</i>). Die functie heeft ‘polen’, punten waar ze oneindig wordt, en de sterkte van de pool in <i>s</i> (het residu) is:",
            "In words: turn the remainder into a function of a complex number <i>s</i> (a kind of average over all <i>x</i>). That function has ‘poles’, points where it becomes infinite, and the strength of the pole at <i>s</i> (the residue) is:")
        + '<p style="text-align:center">[ ' + N("aantal nulpunten van de gewone L-functies in <i>s</i>", "number of zeros of the plain L-functions at <i>s</i>") + ' <b>−</b> ' + N("aantal nulpunten van de twists in <i>s</i>", "number of zeros of the twists at <i>s</i>") + ' ] / ( φ(<i>M</i>) · <i>s</i> · (1 − <i>s</i>) )</p>'
        + P("Dit is de precieze vorm van ‘priemgetallen en nulpunten zijn dezelfde boekhouding’. Let op het <b>minteken</b>: de twists tellen met het omgekeerde teken. Dat komt van de factor 1 − χ<sub><i>d</i></sub> in de gewichten (les 1.3).",
            "This is the precise form of ‘primes and zeros are the same bookkeeping’. Note the <b>minus sign</b>: the twists count with the opposite sign. That comes from the factor 1 − χ<sub><i>d</i></sub> in the weights (lesson 1.3).")
        + src('<a href="' + GH + 'New/Endgame/PrimeError.lean#L66-L71">PrimeError.lean, regels 66 tot 71</a> · letterlijk aangehaald; de formule in woorden is mijn weergave', '<a href="' + GH + 'New/Endgame/PrimeError.lean#L66-L71">PrimeError.lean, lines 66 to 71</a> · quoted verbatim; the formula in words is my rendering'))
    b += subject(3, "Bouwsteen 2: het lemma van Landau", "Ingredient 2: Landau's lemma",
        '<pre>lemma IsPolar.landau {r} (h : IsPolar E r) {β : ℝ} (hβ : 0 &lt; β) (hr : ∀ x, β &lt; x → 0 ≤ (r x).re)\n    (hw : ∀ᶠ v in atTop, E v ≤ ((β - 1) * v).exp) {ρ} (hρ : β &lt; ρ.re) : r ρ = 0 := by</pre>'
        + P("In woorden. Stel twee dingen: (1) op de <b>reële</b> punten rechts van <i>β</i> is het residu niet negatief, en (2) de functie zelf is van boven begrensd door <i>x</i><sup><i>β</i>−1</sup>. Dan is het residu <b>nul in elk punt</b> rechts van <i>β</i>, ook in de niet-reële.",
            "In words. Suppose two things: (1) at the <b>real</b> points to the right of <i>β</i> the residue is not negative, and (2) the function itself is bounded from above by <i>x</i><sup><i>β</i>−1</sup>. Then the residue is <b>zero at every point</b> to the right of <i>β</i>, the non-real ones too.")
        + P("Dit is waarom één kant genoeg is: eis (2) is alleen een bovengrens. De prijs is eis (1), een voorwaarde op het teken. En daar zit het minteken van bouwsteen 1 in de weg: een nulpunt van een twist op de reële as zou het residu negatief maken.",
            "This is why one side is enough: requirement (2) is only an upper bound. The price is requirement (1), a condition on the sign. And there the minus sign of ingredient 1 is in the way: a zero of a twist on the real axis would make the residue negative.")
        + src('<a href="' + GH + 'Lib/Analytic/Landau/PolarLandau.lean#L84-L89">PolarLandau.lean, regels 84 tot 89</a> · letterlijk aangehaald. De bron noemt dit ‘Known result: Landau\'s lemma on Dirichlet integrals of one sign’.', '<a href="' + GH + 'Lib/Analytic/Landau/PolarLandau.lean#L84-L89">PolarLandau.lean, lines 84 to 89</a> · quoted verbatim. The source calls this ‘Known result: Landau\'s lemma on Dirichlet integrals of one sign’.'))
    b += subject(4, "Bouwsteen 3: een priemgetal waarvoor de twists zwijgen", "Ingredient 3: a prime for which the twists are silent",
        '<pre>  let ⟨d, e, hZ⟩ := exists_entireL_quadTwist_ne_zero |ρ.im| hβ ha (by grind)</pre>'
        + P("Dit is de eerste regel van het bewijs. Er is een priemgetal <i>d</i> in de klasse waarvoor <b>geen enkele twist</b> een nulpunt heeft in het gebied rechts van <i>β</i> tot op de hoogte van <i>ρ</i>, het punt waar we een nulpunt willen uitsluiten. Voor die <i>d</i> valt de tweede term in het residu daar weg, en is het minteken onschadelijk.",
            "This is the first line of the proof. There is a prime <i>d</i> in the class for which <b>no twist at all</b> has a zero in the region to the right of <i>β</i> up to the height of <i>ρ</i>, the point where we want to exclude a zero. For that <i>d</i> the second term in the residue vanishes there, and the minus sign is harmless.")
        + P("Hier zie je waarom het criterium de grens voor <b>elk</b> priemgetal van de klasse vraagt: welke <i>d</i> gekozen wordt hangt af van de hoogte van <i>ρ</i>. Dat zo'n <i>d</i> bestaat komt uit twee ingrediënten (les 8.5). Eerst een telling: onder de priemgetallen <i>d</i> ≤ <i>x</i> met <i>d</i> ≡ 7 mod 8 en ondeelbaar met <i>N</i> heeft er voor elk vast karakter <i>ξ</i> modulo <i>N</i> slechts O(<i>x</i><sup>1−η/2</sup>) een twist met een nulpunt in het gebied. Daarna het feit dat de som van log <i>p</i> / <i>p</i> over de priemgetallen in de klasse divergeert (<code>not_summable_residueClass_prime_div</code>): dan kunnen die weinige uitzonderingen niet alle priemgetallen van de klasse zijn. De bron verwijst voor de telling naar een artikel van Jutila uit 1975; of dat de Lean-uitspraak werkelijk bewijst is niet vastgesteld (les 8.5), en volgens het artikel van riemann-rev is dit de plek waar een onafhankelijke controle van het analytische deel zou moeten beginnen (les 2.5).",
            "Here you see why the criterion asks for the bound for <b>every</b> prime of the class: which <i>d</i> is chosen depends on the height of <i>ρ</i>. That such a <i>d</i> exists comes from two ingredients (lesson 8.5). First a count: among the primes <i>d</i> ≤ <i>x</i> with <i>d</i> ≡ 7 mod 8 and coprime to <i>N</i>, for each fixed character <i>ξ</i> modulo <i>N</i> only O(<i>x</i><sup>1−η/2</sup>) have a twist with a zero in the region. Then the fact that the sum of log <i>p</i> / <i>p</i> over the primes in the class diverges (<code>not_summable_residueClass_prime_div</code>): so those few exceptions cannot be all primes of the class. For the count the source refers to a paper by Jutila from 1975; whether that really proves the Lean statement has not been established (lesson 8.5), and according to the riemann-rev paper this is the place where an independent check of the analytic part should begin (lesson 2.5).")
        + src('<a href="' + GH + 'Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean#L189-L196">ZeroFreeTwist.lean, regels 189 tot 196</a> · zelf gelezen', '<a href="' + GH + 'Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean#L189-L196">ZeroFreeTwist.lean, lines 189 to 196</a> · read by me'))
    b += subject(5, "De drie samen", "The three together",
        '<ol><li>' + N("Kies <i>d</i> met bouwsteen 3: rechts van <i>β</i>, tot de hoogte van <i>ρ</i>, hebben de twists geen nulpunten.", "Choose <i>d</i> with ingredient 3: to the right of <i>β</i>, up to the height of <i>ρ</i>, the twists have no zeros.") + '</li><li>'
        + N("Controleer eis (1) van Landau op de reële punten. Tussen <i>β</i> en 1 is <i>s</i> · (1 − <i>s</i>) positief en telt de teller alleen gewone nulpunten: het residu is niet negatief.", "Check Landau's requirement (1) at the real points. Between <i>β</i> and 1 the product <i>s</i> · (1 − <i>s</i>) is positive and the numerator counts only plain zeros: the residue is not negative.") + '</li><li>'
        + N("Eis (2) is precies de aanname van het criterium: de restfout is hoogstens <i>x</i><sup><i>β</i>−1</sup>.", "Requirement (2) is exactly the assumption of the criterion: the remainder is at most <i>x</i><sup><i>β</i>−1</sup>.") + '</li><li>'
        + N("Landau geeft: het residu in <i>ρ</i> is nul. De twists dragen daar niets bij (stap 1), dus het aantal gewone nulpunten in <i>ρ</i> is nul. Geen nulpunt in <i>ρ</i>.", "Landau gives: the residue at <i>ρ</i> is zero. The twists contribute nothing there (step 1), so the number of plain zeros at <i>ρ</i> is zero. No zero at <i>ρ</i>.") + '</li></ol>'
        + P("Probeer het teken van de noemer op de reële as:", "Try the sign of the denominator on the real axis:")
        + """<div class="figure"><div class="controls"><label>s = <input id="ss" type="range" min="50" max="200" value="80" oninput="sgn()"> <b id="ssv"></b></label></div>
        <p id="sout" class="caption"></p></div>"""
        + P("Stap 2 en het geval rechts van 1 (waar de noemer negatief is en de L-functies geen nulpunten hebben) zijn mijn lezing van hoe de tekens uitkomen. In het Lean-bewijs zit dit in de laatste regels, een automatische vereenvoudiging met een lange lijst hulpfeiten, die ik niet stap voor stap heb gevolgd.",
            "Step 2 and the case to the right of 1 (where the denominator is negative and the L-functions have no zeros) are my reading of how the signs come out. In the Lean proof this is in the last lines, an automatic simplification with a long list of auxiliary facts, which I have not followed step by step.", "caption"))
    b += subject(6, "Waar de top nu staat", "Where the top now stands",
        P("Met deze les is elke schakel van de top ten minste naverteld uit de bron: het criterium (deze les), de eindstelling (les 3.11), de grens voor de priemsom (les 3.9) en de hoofdongelijkheid (les 3.10). Twee daarvan zijn regel voor regel gevolgd. Wat als gegeven is genomen: het lemma van Landau, de telling voor de twists, en de stellingen A, B en C.",
          "With this lesson every link of the top has at least been retold from the source: the criterion (this lesson), the final theorem (lesson 3.11), the bound for the prime sum (lesson 3.9) and the main inequality (lesson 3.10). Two of them have been followed line by line. What is taken as given: Landau's lemma, the count for the twists, and theorems A, B and C."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat staat er in de teller van het residu?", "What is in the numerator of the residue?", "b",
         [("het aantal priemgetallen tot x", "the number of primes up to x"), ("gewone nulpunten min nulpunten van de twists", "plain zeros minus zeros of the twists"), ("alleen de nulpunten van de twists", "only the zeros of the twists")]),
        ("Waarom moet d zorgvuldig gekozen worden?", "Why must d be chosen carefully?", "a",
         [("omdat een nulpunt van een twist het residu het verkeerde teken zou geven", "because a zero of a twist would give the residue the wrong sign"), ("omdat d anders te groot wordt", "because d would become too large otherwise"), ("omdat Lean dat eist", "because Lean demands it")]),
        ("Wat levert het lemma van Landau op?", "What does Landau's lemma deliver?", "c",
         [("een ondergrens voor de priemsom", "a lower bound for the prime sum"), ("een nulpunt rechts van β", "a zero to the right of β"), ("dat het residu nul is in elk punt rechts van β", "that the residue is zero at every point to the right of β")])]))
    js = """function sgn(){var v=parseInt(document.getElementById('ss').value,10),s=v/100;document.getElementById('ssv').textContent=s.toFixed(2);
var p=s*(1-s),o=document.getElementById('sout');
var nl=p>0?'positief: een gewoon nulpunt hier zou een positief residu geven':(p<0?'negatief, maar rechts van 1 hebben de L-functies geen nulpunten: het residu is daar nul':'nul');
var en=p>0?'positive: a plain zero here would give a positive residue':(p<0?'negative, but to the right of 1 the L-functions have no zeros: the residue is zero there':'zero');
o.innerHTML='s · (1 − s) = '+p.toFixed(4)+' → <span class="nl">'+nl+'</span><span class="en">'+en+'</span>';}
document.addEventListener('DOMContentLoaded',sgn);"""
    L["l3-12"] = page("3.12", "l3-11.html", "l3-13.html",
        ("Het criterium van binnen", "Inside the criterion"),
        ("De drie bouwstenen van het eenzijdige criterium: de priemsom kent de nulpunten, het lemma van Landau, en een priemgetal waarvoor de twists zwijgen.", "The three ingredients of the one-sided criterion: the prime sum knows the zeros, Landau's lemma, and a prime for which the twists are silent."),
        b, js, end=("Volgende: blok 4, de prijs van deelbaarheid", "Next: block 4, the price of divisibility"), status=status)
    return L
