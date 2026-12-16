# -*- coding: utf-8 -*-
"""Lesson 7.4: inside theorem A. Size minus divisibility, and the level prime that pays the excess.
Source at the pinned commit 72fead1, read by me: New/Endgame/ShortAndEnough.lean lines 5-9 (file header), 19-27
(exists_rat_log_eq_and_padic_norm_eq), 29-44 (mainHeight, mainAsk, remainder), 46-71 (heightPerRow_le and its
calculation), 142-152 (the start of the proof of short_forms); New/Columns/SizeEstimates.lean lines 23-26
(heightPerRow) and 80-88 (allowedLoss and its sum); New/Data/AdmissibleData.lean lines 136-151 (primeSum, jetSize,
dirCost); New/Seesaw/IndexTypes.lean lines 136-157 (logLevelTarget, log_N_mem_window).
The lesson follows the calculation of heightPerRow_le line by line; I redid the two rewriting steps by hand.
That the forms really have the divisibility that the prime sum counts (the jets, the repairs, the seesaw) is taken as
given: that is the heavy part of theorem A. Nothing was built."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    status = ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>'
              + P("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Deze les volgt één rekening uit de gepinde Lean-bron (commit <code>72fead1</code>): hoe de grens van stelling A ontstaat uit ‘grootte min deelbaarheid’. De aangehaalde regels staan letterlijk in de bron, en de twee omschrijvingen heb ik met de hand overgedaan. Dat de vormen werkelijk zo deelbaar zijn als de rekening aanneemt is het zware deel van stelling A; dat is als gegeven genomen. Door AI geschreven.",
                  "Not a proof of the Riemann hypothesis, and not checked by a human. This lesson follows one calculation from the pinned Lean source (commit <code>72fead1</code>): how the bound of theorem A arises from ‘size minus divisibility’. The quoted lines stand verbatim in the source, and I redid the two rewritings by hand. That the forms really are as divisible as the calculation assumes is the heavy part of theorem A; that is taken as given. Written by AI.")
              + '</div>')
    SE = GH + "New/Endgame/ShortAndEnough.lean"
    AD = GH + "New/Data/AdmissibleData.lean"

    b = ""
    b += subject(1, "De vraag", "The question",
        P("Stelling A zegt dat elke lift kort is: zijn kwadraatnorm is hoogstens exp(<i>h</i>_main − <i>m</i> · rest + …). In die grens staat de restterm van de priemsom. Hoe komt een som over priemgetallen in de <b>lengte van een vorm</b> terecht? Dat is de plek waar de priemgetallen het bewijs binnenkomen, en deze les volgt de rekening.",
          "Theorem A says that every lift is short: its squared norm is at most exp(<i>h</i>_main − <i>m</i> · remainder + …). That bound contains the remainder of the prime sum. How does a sum over primes end up in the <b>length of a form</b>? That is the place where the primes enter the proof, and this lesson follows the calculation."))
    b += subject(2, "Twee getallen: grootte en deelbaarheid", "Two numbers: size and divisibility",
        P("De bron houdt van elke bouwsteen twee dingen bij.", "The source keeps track of two things for every building block.")
        + '<ol><li>' + N("<b>Grootte</b> (<code>jetSize</code>): hoe groot een afgeleide van orde <i>j</i> hoogstens is. De formule is log <i>j</i>! min een vaste term; de faculteit komt van het differentiëren.", "<b>Size</b> (<code>jetSize</code>): how large a derivative of order <i>j</i> is at most. The formula is log <i>j</i>! minus a fixed term; the factorial comes from differentiating.") + '</li><li>'
        + N("<b>Deelbaarheid</b> (<code>primeSum</code>): door welke priemmachten die afgeleide deelbaar is, opgeteld over alle priemgetallen.", "<b>Divisibility</b> (<code>primeSum</code>): by which prime powers that derivative is divisible, added over all primes.") + '</li></ol>'
        + '<pre>def primeSum σ := ∑ ν ∈ .Icc 1 D.a,\n  lambdaClass P.d 1 ν * (y / ν - D.nominalWeight (D.placeOfInt (-ν) * σ))⁺</pre>'
        + P("Herken je de vorm? <code>lambdaClass</code> is het gewicht uit les 1.3: alleen priemgetallen die niet splitsen tellen mee. De factor erachter is de <b>exponent</b>: bij orde <i>y</i> is de afgeleide ongeveer <i>y</i>/<i>ν</i> keer deelbaar, min een drempel, en nooit minder dan nul. De priemsom van het bewijs is dus letterlijk een telling van deelbaarheid.",
            "Do you recognise the shape? <code>lambdaClass</code> is the weight from lesson 1.3: only primes that do not split count. The factor behind it is the <b>exponent</b>: at order <i>y</i> the derivative is divisible about <i>y</i>/<i>ν</i> times, minus a threshold, and never less than zero. So the prime sum of the proof is literally a count of divisibility.")
        + src('<a href="' + AD + '#L136-L151">AdmissibleData.lean, regels 136 tot 151</a> · letterlijk aangehaald; de uitleg van de exponent volgt de toelichting in de bron en les 3.7', '<a href="' + AD + '#L136-L151">AdmissibleData.lean, lines 136 to 151</a> · quoted verbatim; the explanation of the exponent follows the commentary in the source and lesson 3.7'))
    b += subject(3, "Van deelbaar naar klein: delen door één getal", "From divisible to small: dividing by one number",
        '<pre>/-- For a finite set T of primes and integers g_l vanishing outside T, there is a rational q > 0\nwith log q = ∑_{l∈T} g_l log l and l-adic absolute value |l|^{g_l} at every prime l. -/</pre>'
        + P("Hier zit de truc van stelling A. Is iets deelbaar door bekende priemmachten, <b>deel die er dan uit</b>. Het lemma maakt daarvoor één gewoon getal <i>q</i>: het product van die priemmachten. Bij elk priemgetal heeft <i>q</i> precies de voorgeschreven deelbaarheid, en als gewoon getal is het precies zo groot als al die deelbaarheid samen (log <i>q</i> is de som). Delen door <i>q</i> ruilt dus deelbaarheid bij de priemgetallen in voor kleinheid als gewoon getal.",
            "Here is the trick of theorem A. If something is divisible by known prime powers, <b>divide them out</b>. For that the lemma makes one ordinary number <i>q</i>: the product of those prime powers. At each prime <i>q</i> has exactly the prescribed divisibility, and as an ordinary number it is exactly as large as all that divisibility together (log <i>q</i> is the sum). So dividing by <i>q</i> trades divisibility at the primes for smallness as an ordinary number.")
        + """<div class="figure"><div class="controls">
        <label>2: <input id="g2" type="number" value="3" min="-6" max="6" style="width:4em" oninput="qq()"></label>
        <label>3: <input id="g3" type="number" value="1" min="-6" max="6" style="width:4em" oninput="qq()"></label>
        <label>5: <input id="g5" type="number" value="0" min="-6" max="6" style="width:4em" oninput="qq()"></label>
        <label>7: <input id="g7" type="number" value="2" min="-6" max="6" style="width:4em" oninput="qq()"></label></div>
        <div id="qout"></div><p class="caption">""" + N("Kies de exponenten. De onderste regel is de productformule: gewone grootte maal alle priemgroottes is altijd 1.", "Choose the exponents. The bottom row is the product formula: ordinary size times all prime sizes is always 1.") + "</p></div>"
        + '<pre>  -- `q` divides out the gains, less the allowed losses</pre>'
        + P("In het bewijs van stelling A is dit de eerste regel: <i>q</i> deelt de ‘winst’ weg (de deelbaarheid die de keten zou moeten hebben), min een toegestaan verlies per priemgetal. Dat verlies is wat blok 4 begrenst; opgeteld blijft het binnen het budget.",
            "In the proof of theorem A this is the first line: <i>q</i> divides out the ‘gain’ (the divisibility the chain is supposed to have), minus an allowed loss per prime. That loss is what block 4 bounds; added up it stays within the budget.")
        + src('<a href="' + SE + '#L19-L27">ShortAndEnough.lean, regels 19 tot 27</a> en <a href="' + SE + '#L142-L145">142 tot 145</a> · letterlijk aangehaald', '<a href="' + SE + '#L19-L27">ShortAndEnough.lean, lines 19 to 27</a> and <a href="' + SE + '#L142-L145">142 to 145</a> · quoted verbatim'))
    b += subject(4, "De rekening per rij", "The account per row",
        '<pre>noncomputable def heightPerRow := D.m * (∑ τ ∈ D.tops,\n  (D.jetSize D.a - D.primeSum D.a τ) + D.k * D.dirCost) - #D.tops * D.a * .log D.N</pre>'
        + P("Dit is de balans na het wegdelen: <b>grootte min deelbaarheid</b>, <i>m</i> keer (voor elke lift in de keten één keer), en daar gaat nog een term met log <i>N</i> vanaf. <i>N</i> is het ‘niveau’, een priemgetal dat de constructie mag kiezen. De stelling die bewezen moet worden:",
            "This is the balance after dividing out: <b>size minus divisibility</b>, <i>m</i> times (once for every lift in the chain), and a term with log <i>N</i> is subtracted. <i>N</i> is the ‘level’, a prime the construction is free to choose. The statement to be proved:")
        + '<pre>lemma Data.heightPerRow_le : D.heightPerRow ≤ D.mainHeight - D.m * D.remainder + D.budget := by</pre>'
        + P("De eerste stap is alleen omschrijven. De hoofdgrootheid is per definitie <i>m</i> · <i>k</i> · 𝖴, en de restterm is de priemsom min haar verwachte waarde (<code>mainAsk</code>), opgeteld over de toppen. Vul dat in en er staat:",
            "The first step is only rewriting. The main amount is by definition <i>m</i> · <i>k</i> · 𝖴, and the remainder is the prime sum minus its expected value (<code>mainAsk</code>), added over the tops. Fill that in and it reads:")
        + '<pre>  calc D.heightPerRow = D.mainHeight - D.m * D.remainder + #_ *\n      (D.m * (D.jetSize D.a - D.mainAsk) - D.a * log D.N) := by</pre>'
        + P("Hier staat de restterm met een <b>minteken</b> en met de factor <i>m</i>: precies zoals hij in stelling A verschijnt. Wat overblijft, tussen de haken, is per top: <i>m</i> keer (grootte min <b>verwachte</b> deelbaarheid), min <i>a</i> · log <i>N</i>.",
            "Here the remainder stands with a <b>minus sign</b> and with the factor <i>m</i>: exactly as it appears in theorem A. What remains, in the brackets, is per top: <i>m</i> times (size minus <b>expected</b> divisibility), minus <i>a</i> · log <i>N</i>.")
        + src('<a href="' + GH + 'New/Columns/SizeEstimates.lean#L23-L26">SizeEstimates.lean, regels 23 tot 26</a> · <a href="' + SE + '#L46-L71">ShortAndEnough.lean, regels 46 tot 71</a> · letterlijk aangehaald; de omschrijving heb ik met de hand nagerekend', '<a href="' + GH + 'New/Columns/SizeEstimates.lean#L23-L26">SizeEstimates.lean, lines 23 to 26</a> · <a href="' + SE + '#L46-L71">ShortAndEnough.lean, lines 46 to 71</a> · quoted verbatim; I rechecked the rewriting by hand'))
    b += subject(5, "Het niveau betaalt de rekening", "The level pays the bill",
        P("De grootte is iets groter dan de verwachte deelbaarheid rechtvaardigt. Het bewijs schat dat overschot af met de formule van Stirling voor de faculteit: het is hoogstens <i>a</i> · (<i>w</i> + <i>G</i>) plus een kleine term, met <i>w</i> en <i>G</i> twee vaste getallen uit de gegevens.",
          "The size is slightly larger than the expected divisibility justifies. The proof estimates that excess with Stirling's formula for the factorial: it is at most <i>a</i> · (<i>w</i> + <i>G</i>) plus a small term, with <i>w</i> and <i>G</i> two fixed numbers from the data.")
        + P("Nu de keuze van het niveau. <i>N</i> wordt gezocht in een kort venster, zo dat log <i>N</i> minstens <i>m</i> · (<i>w</i> + <i>G</i>) is, op een kleine term na. Dan staat er tussen de haken:",
            "Now the choice of the level. <i>N</i> is sought in a short window, such that log <i>N</i> is at least <i>m</i> · (<i>w</i> + <i>G</i>), up to a small term. Then the brackets contain:")
        + '<p style="text-align:center"><i>m</i> · [ <i>a</i>(<i>w</i> + <i>G</i>) + klein ] − <i>a</i> · [ <i>m</i>(<i>w</i> + <i>G</i>) − klein ]</p>'
        + '<pre>    -- `m a (w + G)` cancels</pre>'
        + P("De grote term <i>m</i> · <i>a</i> · (<i>w</i> + <i>G</i>) staat er één keer met plus en één keer met min, en <b>valt weg</b>. Wat overblijft zijn alleen de kleine termen, en die passen samen binnen het budget. Zo staat het in de kop van het bestand: het niveau betaalt het overschot, zodat de grens ‘de hoofdgrootheid min de priemsom’ wordt, op een kleine fout na.",
            "The large term <i>m</i> · <i>a</i> · (<i>w</i> + <i>G</i>) appears once with plus and once with minus, and <b>cancels</b>. What remains are only the small terms, and together they fit within the budget. That is how the header of the file puts it: the level pays the excess, so that the bound becomes ‘the main amount minus the prime sum’, up to a small error.")
        + src('<a href="' + SE + '#L5-L9">ShortAndEnough.lean, de kop, regels 5 tot 9</a> · <a href="' + GH + 'New/Seesaw/IndexTypes.lean#L136-L157">IndexTypes.lean, regels 136 tot 157 (het venster)</a> · zelf gelezen; ‘klein’ staat voor termen die ik niet heb uitgeschreven', '<a href="' + SE + '#L5-L9">ShortAndEnough.lean, the header, lines 5 to 9</a> · <a href="' + GH + 'New/Seesaw/IndexTypes.lean#L136-L157">IndexTypes.lean, lines 136 to 157 (the window)</a> · read by me; ‘small’ stands for terms I have not written out'))
    b += subject(6, "Wat je nu weet, en wat niet", "What you know now, and what not",
        P("Je weet nu hoe de priemsom in stelling A komt: de lengte van een lift is <b>grootte min deelbaarheid</b>, de deelbaarheid is een som over priemgetallen, en de verwachte waarde van die som wordt weggestreept tegen de grootte, met het niveau als sluitpost. Wat overblijft is het verschil tussen de priemsom en haar verwachte waarde: de restterm.",
          "You now know how the prime sum gets into theorem A: the length of a lift is <b>size minus divisibility</b>, the divisibility is a sum over primes, and the expected value of that sum is struck off against the size, with the level as the balancing item. What remains is the difference between the prime sum and its expected value: the remainder.")
        + P("Dit is het idee van les 6.1 in het groot: daar maakte vermenigvuldigen met een kleinste gemeen veelvoud een klein getal geheel; hier maakt delen door <i>q</i> een deelbaar ding klein.",
            "This is the idea of lesson 6.1 at large: there multiplying by a least common multiple made a small number integral; here dividing by <i>q</i> makes a divisible thing small.", "caption")
        + '<p><b>' + N("Als gegeven genomen:", "Taken as given:") + '</b></p><ol><li>'
        + N("dat de vormen werkelijk zo deelbaar zijn als de priemsom telt (de ‘jets’, en reparaties waar het tekortschiet);", "that the forms really are as divisible as the prime sum counts (the ‘jets’, and repairs where it falls short);") + '</li><li>'
        + N("dat de grootte werkelijk hoogstens <code>jetSize</code> is;", "that the size really is at most <code>jetSize</code>;") + '</li><li>'
        + N("de zaagschommel-identiteit, die de keten aan de kolommenkant uitrekent (les 3.5);", "the seesaw identity, which computes the chain on the column side (lesson 3.5);") + '</li><li>'
        + N("dat de toegestane verliezen samen binnen het budget blijven (blok 4).", "that the allowed losses together stay within the budget (block 4).") + '</li></ol>')
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat telt de priemsom in dit bewijs?", "What does the prime sum count in this proof?", "a",
         [("deelbaarheid: door welke priemmachten de afgeleiden deelbaar zijn", "divisibility: by which prime powers the derivatives are divisible"), ("het aantal vormen", "the number of forms"), ("de dimensie van de rijen", "the dimension of the rows")]),
        ("Wat doet het getal q?", "What does the number q do?", "c",
         [("het telt de priemgetallen", "it counts the primes"), ("het kiest het niveau", "it chooses the level"), ("het ruilt deelbaarheid bij de priemgetallen in voor kleinheid als gewoon getal", "it trades divisibility at the primes for smallness as an ordinary number")]),
        ("Waarom wordt het niveau N in een venster gekozen?", "Why is the level N chosen in a window?", "b",
         [("zodat N even is", "so that N is even"), ("zodat log N het overschot van grootte boven verwachte deelbaarheid precies betaalt", "so that log N exactly pays the excess of size over expected divisibility"), ("zodat er meer liften zijn", "so that there are more lifts")])]))
    js = """function qq(){var ps=[2,3,5,7],num=1n,den=1n,lg=0,rows='',prod=1;
for(var i=0;i<4;i++){var g=parseInt(document.getElementById('g'+ps[i]).value,10);if(isNaN(g))g=0;if(g>6)g=6;if(g<-6)g=-6;
if(g>=0)num*=BigInt(ps[i])**BigInt(g);else den*=BigInt(ps[i])**BigInt(-g);lg+=g*Math.log(ps[i]);
var nr=Math.pow(ps[i],-g);prod*=nr;rows+='<tr><td>|q|<sub>'+ps[i]+'</sub></td><td>'+ps[i]+'<sup>'+(-g)+'</sup> = '+(nr>=1?nr:nr.toPrecision(3))+'</td></tr>';}
var val=Math.exp(lg);prod*=val;
document.getElementById('qout').innerHTML='<table class="nice"><tr><td>q</td><td>'+num+(den>1n?' / '+den:'')+'</td></tr><tr><td>log q</td><td>'+lg.toFixed(3)+'</td></tr>'+rows
+'<tr><td>|q| \\u00b7 |q|<sub>2</sub> \\u00b7 |q|<sub>3</sub> \\u00b7 |q|<sub>5</sub> \\u00b7 |q|<sub>7</sub></td><td><b>'+prod.toFixed(6)+'</b></td></tr></table>';}
document.addEventListener('DOMContentLoaded',qq);"""
    L["l7-4"] = page("7.4", "l7-3.html", "l7-5.html",
        ("Stelling A van binnen: grootte min deelbaarheid", "Inside theorem A: size minus divisibility"),
        ("Waar de priemgetallen het bewijs binnenkomen: deelbaarheid wordt weggedeeld, en het niveau betaalt het overschot.", "Where the primes enter the proof: divisibility is divided out, and the level pays the excess."),
        b, js, end=("Volgende: de eerste hoogtegrens onder stelling C", "Next: the first height bound under theorem C"), status=status)
    return L
