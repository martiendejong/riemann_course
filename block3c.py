# -*- coding: utf-8 -*-
"""Block 3, lesson 3.7: the idea behind theorem A. Source at the pinned commit (header comments read as text; nothing built;
proofs not worked through): New/Columns/LocalStatement.lean, New/Curve/JetDivisibility.lean, New/TwistedHecke/ElementaryDivisors.lean,
New/Endgame/ShortAndEnough.lean (header and Data.short_forms), New/Endgame/PrimeError.lean (header).
The share of the code (9.7 %) is my own module-level count of 2026-12-15."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    STATUS3 = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. Deze les geeft weer wat de koppen van de Lean-bestanden zeggen (commit <code>72fead1</code>, gelezen als tekst, niets gebouwd). De bewijzen heb ik niet doorgewerkt; het rekenvoorbeeld is een illustratie. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. This lesson reports what the headers of the Lean files say (commit <code>72fead1</code>, read as text, nothing built). I have not worked through the proofs; the worked example is an illustration. No mathematician has read this.")))

    def src(a, b, *args):
        return '<p class="src">%s</p>' % N(a % args, b % args)

    b = ""
    b += subject(1, "Wat stelling A moet leveren", "What theorem A has to deliver",
        P("Stelling A (les 3.3) levert een familie vormen met een <b>kleine lift</b> en een <b>kleine index</b>. De kop van het bestand noemt dat de twee kanten van de productformule (les 3.4): de <b>grootte</b> en de <b>deelbaarheid</b>. Een vorm die door veel priemgetallen deelbaar is en toch klein blijft, is precies wat de sandwich van les 1.4 nodig heeft als plafond.",
          "Theorem A (lesson 3.3) delivers a family of forms with a <b>small lift</b> and a <b>small index</b>. The header of the file calls these the two sides of the product formula (lesson 3.4): <b>size</b> and <b>divisibility</b>. A form that is divisible by many primes and still stays small is exactly what the sandwich of lesson 1.4 needs as its ceiling.")
        + src('<a href="%sNew/Columns/LocalStatement.lean">LocalStatement.lean, de kop</a> · zelf gelezen', '<a href="%sNew/Columns/LocalStatement.lean">LocalStatement.lean, the header</a> · read by me', GH))
    b += subject(2, "Waar de priemgetallen binnenkomen", "Where the primes come in",
        P("De deelbaarheid komt uit afgeleiden van theta-functies, in de bron <b>jets</b> genoemd. De kop van <code>JetDivisibility.lean</code> zegt: bij een priemgetal <i>p</i> dat niet splitst (les 1.3) is zo'n jet deelbaar door een macht van <i>p</i> met een exponent van ongeveer (<i>a</i>/<i>p</i> − <i>w</i>)₊, waarbij <i>a</i> de orde is en <i>w</i> de orde van een partner. Het plusteken betekent: negatieve waarden tellen als nul.",
          "The divisibility comes from derivatives of theta functions, called <b>jets</b> in the source. The header of <code>JetDivisibility.lean</code> says: at a prime <i>p</i> that does not split (lesson 1.3) such a jet is divisible by a power of <i>p</i> with an exponent of about (<i>a</i>/<i>p</i> − <i>w</i>)₊, where <i>a</i> is the order and <i>w</i> the order of a partner. The plus sign means: negative values count as zero.")
        + P("En dan staat er: <b>‘this is the weight of the prime sum’</b>. Dat is de brug naar blok 1. De priemsom van les 1.3 weegt elke priemmacht <i>ν</i> met (<i>a</i>/<i>ν</i> − <i>a</i>/<i>z</i>)₊. Diezelfde vorm komt hier als deelbaarheid tevoorschijn: de priemsom <i>telt</i> hoeveel deelbaarheid de vormen samen hebben.",
            "And then it says: <b>‘this is the weight of the prime sum’</b>. That is the bridge to block 1. The prime sum of lesson 1.3 weighs each prime power <i>ν</i> by (<i>a</i>/<i>ν</i> − <i>a</i>/<i>z</i>)₊. The same shape appears here as divisibility: the prime sum <i>counts</i> how much divisibility the forms have together.")
        + P("Probeer het: bij welke priemgetallen levert de formule iets op?", "Try it: at which primes does the formula yield something?")
        + """<div class="figure"><div class="controls"><label>a <input id="ja" type="range" min="10" max="200" step="5" value="60" oninput="jet()"> <b id="jav">60</b></label>
        <label>w <input id="jw" type="range" min="1" max="10" step="1" value="2" oninput="jet()"> <b id="jwv">2</b></label></div>
        <div id="jout"></div><p class="caption">%s</p></div>""" % N(
            "Alleen ter illustratie: de bron zegt ‘ongeveer’, en de formule geldt alleen voor priemgetallen die niet splitsen. Hier staan alle priemgetallen.",
            "Illustration only: the source says ‘about’, and the formula holds only for primes that do not split. All primes are shown here.")
        + src('<a href="%sNew/Curve/JetDivisibility.lean">JetDivisibility.lean, de kop</a> · <a href="%sNew/Endgame/PrimeError.lean">PrimeError.lean, de kop</a> · zelf gelezen', '<a href="%sNew/Curve/JetDivisibility.lean">JetDivisibility.lean, the header</a> · <a href="%sNew/Endgame/PrimeError.lean">PrimeError.lean, the header</a> · read by me', GH, GH))
    b += subject(3, "De deelbaarheid lekt, en wordt gerepareerd", "The divisibility leaks, and is repaired",
        P("Elke lift in de keten (les 3.5) kan deelbaarheid <b>verliezen</b> bij zo'n priemgetal. Volgens de kop herstellen <b>geschaalde Hecke-operatoren</b> dat: buiten een dunne verzameling priemgetallen krijgt de keten de voorspelde macht van <i>p</i> terug, op ongeveer het verlies van één lift na. Daarvoor is nodig dat een ‘Frobenius-getwiste Hecke-operator’ kleine elementaire delers heeft; dat is het onderwerp van de map <code>TwistedHecke</code>.",
          "Each lift in the chain (lesson 3.5) can <b>lose</b> divisibility at such a prime. According to the header <b>scaled Hecke operators</b> repair that: outside a sparse set of primes the chain regains the predicted power of <i>p</i>, up to about one lift's loss. That requires a ‘Frobenius-twisted Hecke operator’ to have small elementary divisors; that is the subject of the folder <code>TwistedHecke</code>.")
        + P("De fouten per priemgetal, elk maal log <i>p</i>, hebben volgens de kop samen een kleine som. Dat is wat in stelling A de ‘kleine index’ wordt.",
            "The errors per prime, each times log <i>p</i>, have a small sum together according to the header. That is what becomes the ‘small index’ in theorem A.")
        + src('<a href="%sNew/TwistedHecke/ElementaryDivisors.lean">ElementaryDivisors.lean, de kop</a> · zelf gelezen', '<a href="%sNew/TwistedHecke/ElementaryDivisors.lean">ElementaryDivisors.lean, the header</a> · read by me', GH))
    b += subject(4, "De grootte, en het priemgetal dat de rekening betaalt", "The size, and the prime that pays the bill",
        P("Voor de grootte zegt de kop: de kolommen worden opgespannen door vormen die bij alle priemgetallen geheel zijn en waarvan alle conjugaten klein zijn, en de keten vergroot de normen met hoogstens een expliciete factor. Dat korte vormen bestaan, komt uit de meetkunde van getallen (korte roosterbases, Minkowski en Mahler).",
          "For the size the header says: the columns are spanned by forms that are integral at all primes and all of whose conjugates are small, and the chain enlarges the norms by at most an explicit factor. That short forms exist comes from the geometry of numbers (short lattice bases, Minkowski and Mahler).")
        + P("Dan de laatste zet, uit de kop van <code>ShortAndEnough.lean</code>. De liften zijn iets groter dan hun deelbaarheid rechtvaardigt. Dat overschot wordt opgevangen door het <b>niveau</b>: een priemgetal <i>N</i>, gezocht in een kort venster, waarvan de logaritme bijna precies het totale overschot is. Daardoor is de grens voor de grootte: de hoofdgrootte <b>min de priemsom</b>, op een kleine fout na. Zo komt de restfout uit les 1.3 in stelling A terecht. Eén kanttekening: W. D. Banks beschrijft twee overschotten, één dat door een rationaal getal wordt weggedeeld en één dat het niveau opvangt, en zijn exponent is een som over oneven machten; deze les noemt alleen het tweede en vereenvoudigt de exponent. Dat heb ik niet in de Lean-tekst nagelopen.",
            "Then the last move, from the header of <code>ShortAndEnough.lean</code>. The lifts are slightly larger than their divisibility justifies. That excess is absorbed by the <b>level</b>: a prime <i>N</i>, found in a short window, whose logarithm is almost exactly the total excess. As a result the bound for the size is: the main amount <b>minus the prime sum</b>, up to a small error. That is how the remainder from lesson 1.3 ends up in theorem A. One caveat: W. D. Banks describes two excesses, one divided out by a rational number and one absorbed by the level, and his exponent is a sum over odd powers; this lesson names only the second and simplifies the exponent. I have not traced that in the Lean text.")
        + src('<a href="%sNew/Endgame/ShortAndEnough.lean#L1-L16">ShortAndEnough.lean, de kop</a> · zelf gelezen', '<a href="%sNew/Endgame/ShortAndEnough.lean#L1-L16">ShortAndEnough.lean, the header</a> · read by me', GH))
    b += subject(5, "Bekend en nieuw, en hoe groot het is", "Known and new, and how large it is",
        P("De koppen noemen als bekend: deelbaarheid van jets bij inerte priemgetallen over een imaginair kwadratisch lichaam (Katz 1981 en anderen), Hecke-operatoren die door theta-liften heen gaan (Rallis 1982), en algebraïsche modulaire vormen als waarden op roosterklassen (Gross 1999). Of het samenstel nieuw is, kan ik niet beoordelen.",
          "The headers name as known: divisibility of jets at inert primes over an imaginary quadratic field (Katz 1981 and others), Hecke operators passing through theta lifts (Rallis 1982), and algebraic modular forms as values on lattice classes (Gross 1999). Whether the assembly is new I cannot judge.")
        + P("In mijn telling (les 5.5) valt ongeveer 9,7 procent van de code weg als je de mappen van stelling A weghaalt: <code>Curve</code>, <code>Columns</code>, <code>TwistedHecke</code>, <code>Core</code> en <code>Seesaw</code>.",
            "In my count (lesson 5.5) about 9.7 per cent of the code falls away if you remove the folders of theorem A: <code>Curve</code>, <code>Columns</code>, <code>TwistedHecke</code>, <code>Core</code> and <code>Seesaw</code>.", "caption"))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Welke twee kanten van de productformule levert stelling A?", "Which two sides of the product formula does theorem A deliver?", "a",
         [("grootte en deelbaarheid", "size and divisibility"), ("links en rechts van de lijn", "left and right of the line"), ("rijen en kolommen", "rows and columns")]),
        ("Wat zegt de bron over de exponent (a/p − w)₊?", "What does the source say about the exponent (a/p − w)₊?", "c",
         [("dat hij altijd nul is", "that it is always zero"), ("dat hij niets met priemgetallen te maken heeft", "that it has nothing to do with primes"), ("dat dit het gewicht van de priemsom is", "that this is the weight of the prime sum")]),
        ("Wat vangt het overschot van de liften op?", "What absorbs the excess of the lifts?", "b",
         [("de quiz", "the quiz"), ("het niveau: een priemgetal N in een kort venster", "the level: a prime N in a short window"), ("de Galois-representaties", "the Galois representations")])]))
    js = """function jet(){var a=parseInt(document.getElementById('ja').value,10),w=parseInt(document.getElementById('jw').value,10);
document.getElementById('jav').textContent=a;document.getElementById('jwv').textContent=w;
var ps=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47],h='<table class="nice"><tr><th>p</th>',r='<tr><td>(a/p − w)₊</td>',n=0;
for(var i=0;i<ps.length;i++){var v=Math.max(a/ps[i]-w,0);if(v>0)n++;h+='<th>'+ps[i]+'</th>';r+='<td>'+(v>0?v.toFixed(1):'0')+'</td>';}
document.getElementById('jout').innerHTML=h+'</tr>'+r+'</tr></table><p class="caption"><span class="nl">'+n+' van de 15 priemgetallen dragen bij: alleen die kleiner dan a/w = '+(a/w).toFixed(1)+'.</span><span class="en">'+n+' of the 15 primes contribute: only those smaller than a/w = '+(a/w).toFixed(1)+'.</span></p>';}
document.addEventListener('DOMContentLoaded',jet);"""
    L["l3-7"] = page("3.7", "l3-6.html", "l3-8.html",
        ("Het idee achter stelling A", "The idea behind theorem A"),
        ("Waar de deelbaarheid vandaan komt, hoe ze gerepareerd wordt, en hoe de priemsom in het plafond terechtkomt.", "Where the divisibility comes from, how it is repaired, and how the prime sum ends up in the ceiling."),
        b, js, end=("Volgende: het idee achter stelling C", "Next: the idea behind theorem C"), status=STATUS3)
    return L
