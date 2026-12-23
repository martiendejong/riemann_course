# -*- coding: utf-8 -*-
"""Block 6: where the idea comes from. Four lessons.
6.1 a complete elementary proof of the 'size against divisibility' kind (the integral of x^n(1-x)^n and lcm(1..2n+1));
    the derivation was recomputed by me for n = 1..30 (exact fractions). Attribution (Gelfond-Schnirelman; Nair, Amer. Math.
    Monthly 89 (1982) 126-129) from a web search, not from the papers themselves.
6.2 curves over finite fields (Hasse, Weil, Stepanov, Bombieri): described from general knowledge and a search summary; the
    point counts in the widget are brute force and were checked against the Hasse bound on 216 curves.
6.3 one real Lean proof followed step by step: HeightLe.mul in New/Heights/Heights.lean at the pinned commit (quoted verbatim).
6.4 a comparison of the miniature with the big proof: my own reading, not a statement of the source.
The pointer from the Lean proof to these topics is the header of New/Main.lean ('Prime sums bounded by size against
divisibility are known (Chebyshev-order bounds, conditional CM heights, curves over F_q)')."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def status(nl, en):
        return '<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>' + P(nl, en) + '</div>'

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    def ol(*items):
        return "<ol>" + "".join("<li>" + N(a, b) + "</li>" for a, b in items) + "</ol>"

    MAIN = '<a href="' + GH + 'New/Main.lean#L5-L13">New/Main.lean</a>'
    HEI = GH + "New/Heights/Heights.lean"

    # ------------------------------------------------------------------ 6.1
    b = ""
    b += subject(1, "Waarom dit blok", "Why this block",
        P("De vorige blokken vertelden wat het bewijs doet. Dit blok laat het <b>idee</b> zien dat eronder ligt, in een vorm die je helemaal zelf kunt narekenen. De Lean-tekst wijst er zelf naar: in de kop van " + MAIN + " staat dat priemsommen begrenzen met \u2018grootte tegen deelbaarheid\u2019 bekend is, met als voorbeelden \u2018Chebyshev-order bounds\u2019 en \u2018curves over F_q\u2019. Deze les is het eerste voorbeeld, de volgende het tweede.",
          "The previous blocks told what the proof does. This block shows the <b>idea</b> underneath, in a form you can check entirely by yourself. The Lean text itself points to it: the header of " + MAIN + " says that bounding prime sums by \u2018size against divisibility\u2019 is known, with \u2018Chebyshev-order bounds\u2019 and \u2018curves over F_q\u2019 as examples. This lesson is the first example, the next one the second."))
    b += subject(2, "Een klein getal", "A small number",
        P("Neem de functie <i>x</i>(1 \u2212 <i>x</i>) tussen 0 en 1. Ze is nergens groter dan \u00bc (het maximum ligt bij <i>x</i> = \u00bd). Neem de <i>n</i>-de macht en de oppervlakte eronder:",
          "Take the function <i>x</i>(1 \u2212 <i>x</i>) between 0 and 1. It is nowhere larger than \u00bc (the maximum is at <i>x</i> = \u00bd). Take the <i>n</i>-th power and the area under it:")
        + '<p style="text-align:center"><i>I</i><sub><i>n</i></sub> = \u222b<sub>0</sub><sup>1</sup> <i>x</i><sup><i>n</i></sup>(1 \u2212 <i>x</i>)<sup><i>n</i></sup> d<i>x</i></p>'
        + P("Omdat de functie hoogstens (\u00bc)<sup><i>n</i></sup> is en niet negatief, geldt <b>0 &lt; <i>I</i><sub><i>n</i></sub> \u2264 4<sup>\u2212<i>n</i></sup></b>. Dat is het <b>plafond</b>: het getal is klein.",
            "Because the function is at most (\u00bc)<sup><i>n</i></sup> and not negative, <b>0 &lt; <i>I</i><sub><i>n</i></sub> \u2264 4<sup>\u2212<i>n</i></sup></b>. That is the <b>ceiling</b>: the number is small."))
    b += subject(3, "Hetzelfde getal is bijna geheel", "The same number is almost an integer",
        P("Werk de haakjes uit: <i>x</i><sup><i>n</i></sup>(1 \u2212 <i>x</i>)<sup><i>n</i></sup> is een som van machten <i>x</i><sup><i>n</i></sup> tot en met <i>x</i><sup>2<i>n</i></sup>, met gehele getallen ervoor. De oppervlakte onder <i>x</i><sup><i>k</i></sup> is 1/(<i>k</i> + 1). Dus <i>I</i><sub><i>n</i></sub> is een som van breuken met gehele tellers en met noemers <i>n</i> + 1, <i>n</i> + 2, \u2026, 2<i>n</i> + 1.",
          "Expand the brackets: <i>x</i><sup><i>n</i></sup>(1 \u2212 <i>x</i>)<sup><i>n</i></sup> is a sum of powers <i>x</i><sup><i>n</i></sup> up to <i>x</i><sup>2<i>n</i></sup>, with integers in front. The area under <i>x</i><sup><i>k</i></sup> is 1/(<i>k</i> + 1). So <i>I</i><sub><i>n</i></sub> is a sum of fractions with integer numerators and with denominators <i>n</i> + 1, <i>n</i> + 2, \u2026, 2<i>n</i> + 1.")
        + P("Noem <i>L</i> het <b>kleinste gemeen veelvoud</b> van 1, 2, \u2026, 2<i>n</i> + 1: het kleinste getal dat door al die getallen deelbaar is. Vermenigvuldig met <i>L</i> en alle noemers vallen weg: <b><i>L</i> \u00b7 <i>I</i><sub><i>n</i></sub> is een geheel getal</b>. En het is positief. Een positief geheel getal is minstens 1. Dat is de <b>vloer</b>.",
            "Call <i>L</i> the <b>least common multiple</b> of 1, 2, \u2026, 2<i>n</i> + 1: the smallest number divisible by all of them. Multiply by <i>L</i> and all denominators disappear: <b><i>L</i> \u00b7 <i>I</i><sub><i>n</i></sub> is an integer</b>. And it is positive. A positive integer is at least 1. That is the <b>floor</b>."))
    b += subject(4, "De sandwich", "The sandwich",
        P("Leg plafond en vloer naast elkaar: 1 \u2264 <i>L</i> \u00b7 <i>I</i><sub><i>n</i></sub> \u2264 <i>L</i> \u00b7 4<sup>\u2212<i>n</i></sup>. Dus",
          "Put ceiling and floor side by side: 1 \u2264 <i>L</i> \u00b7 <i>I</i><sub><i>n</i></sub> \u2264 <i>L</i> \u00b7 4<sup>\u2212<i>n</i></sup>. So")
        + '<p style="text-align:center"><b>kgv(1, 2, \u2026, 2<i>n</i> + 1) \u2265 4<sup><i>n</i></sup></b></p>'
        + P("Reken het na. De widget rekent met exacte gehele getallen, zonder afronding.", "Check it. The widget computes with exact integers, without rounding.")
        + """<div class="figure"><div class="controls"><label>n <input id="mn" type="range" min="1" max="20" value="3" oninput="mini()"> <b id="mnv">3</b></label></div>
        <div id="mout"></div></div>""")
    b += subject(5, "Wat dit over priemgetallen zegt", "What this says about primes",
        P("Het kleinste gemeen veelvoud van 1 tot en met <i>M</i> is een product van priemmachten: voor elk priemgetal <i>p</i> \u2264 <i>M</i> de hoogste macht van <i>p</i> die nog \u2264 <i>M</i> is. Elk van die machten is hoogstens <i>M</i>, en er zijn er evenveel als er priemgetallen tot <i>M</i> zijn. Dus <i>L</i> \u2264 <i>M</i><sup>\u03c0(<i>M</i>)</sup>, waarbij \u03c0(<i>M</i>) het aantal priemgetallen tot <i>M</i> is.",
          "The least common multiple of 1 up to <i>M</i> is a product of prime powers: for every prime <i>p</i> \u2264 <i>M</i> the highest power of <i>p</i> that is still \u2264 <i>M</i>. Each of those powers is at most <i>M</i>, and there are as many as there are primes up to <i>M</i>. So <i>L</i> \u2264 <i>M</i><sup>\u03c0(<i>M</i>)</sup>, where \u03c0(<i>M</i>) is the number of primes up to <i>M</i>.")
        + P("Samen met de sandwich, voor <i>M</i> = 2<i>n</i> + 1: <i>M</i><sup>\u03c0(<i>M</i>)</sup> \u2265 4<sup><i>n</i></sup>, en dus <b>\u03c0(<i>M</i>) \u2265 <i>n</i> \u00b7 log 4 / log <i>M</i></b>. Er zijn dus altijd minstens zoveel priemgetallen. Niemand heeft een priemgetal hoeven zoeken: het volgt uit \u2018klein\u2019 tegen \u2018geheel\u2019.",
            "Together with the sandwich, for <i>M</i> = 2<i>n</i> + 1: <i>M</i><sup>\u03c0(<i>M</i>)</sup> \u2265 4<sup><i>n</i></sup>, and so <b>\u03c0(<i>M</i>) \u2265 <i>n</i> \u00b7 log 4 / log <i>M</i></b>. So there are always at least that many primes. Nobody had to look for a prime: it follows from \u2018small\u2019 against \u2018integral\u2019.")
        + P("De logaritme van <i>L</i> is een bekende priemsom: de som van \u039b(<i>\u03bd</i>) over alle <i>\u03bd</i> \u2264 <i>M</i>, met dezelfde gewichten \u039b die in les 1.3 voorkwamen. De sandwich is dus een <b>grens voor een priemsom</b>. De vergelijking met het grote bewijs is mijn eigen lezing, niet die van de bron.",
            "The logarithm of <i>L</i> is a well-known prime sum: the sum of \u039b(<i>\u03bd</i>) over all <i>\u03bd</i> \u2264 <i>M</i>, with the same weights \u039b that occurred in lesson 1.3. So the sandwich is a <b>bound for a prime sum</b>. The comparison with the big proof is my own reading, not the source's.")
        + src("De methode gaat terug op Gelfond en Schnirelman; deze vorm met de integraal is bekend van M. Nair, <i>On Chebyshev-type inequalities for primes</i>, Amer. Math. Monthly 89 (1982), 126\u2013129. Die toeschrijving komt uit een zoekopdracht; het artikel zelf heb ik niet gelezen. De afleiding hierboven heb ik zelf nagerekend voor n = 1 tot en met 30.",
              "The method goes back to Gelfond and Schnirelman; this form with the integral is known from M. Nair, <i>On Chebyshev-type inequalities for primes</i>, Amer. Math. Monthly 89 (1982), 126\u2013129. That attribution comes from a web search; I have not read the paper itself. I recomputed the derivation above myself for n = 1 to 30."))
    b += subject("\u2713", "Controleer jezelf", "Check yourself", quiz([
        ("Waarom is de integraal klein?", "Why is the integral small?", "a",
         [("omdat x(1 \u2212 x) nergens groter is dan \u00bc", "because x(1 \u2212 x) is nowhere larger than \u00bc"), ("omdat n een priemgetal is", "because n is a prime"), ("omdat L groot is", "because L is large")]),
        ("Waarom is L \u00b7 I minstens 1?", "Why is L \u00b7 I at least 1?", "c",
         [("omdat L klein is", "because L is small"), ("omdat 4 een kwadraat is", "because 4 is a square"), ("omdat het een positief geheel getal is", "because it is a positive integer")]),
        ("Wat volgt er uit plafond en vloer samen?", "What follows from ceiling and floor together?", "b",
         [("dat er geen priemgetallen zijn", "that there are no primes"), ("dat het kleinste gemeen veelvoud minstens 4^n is, en dus een ondergrens voor het aantal priemgetallen", "that the least common multiple is at least 4^n, and hence a lower bound for the number of primes"), ("dat de integraal nul is", "that the integral is zero")])]))
    js = """function mini(){var n=parseInt(document.getElementById('mn').value,10);document.getElementById('mnv').textContent=n;
function g(a,b){while(b){var t=a%b;a=b;b=t;}return a;}
var M=2*n+1,L=1n,k;for(k=1;k<=M;k++){var K=BigInt(k);L=L*K/g(L,K);}
var den=1n;for(k=1;k<=n;k++){den=den*BigInt(n+k)/BigInt(k);}den=den*BigInt(M);
var four=4n**BigInt(n),whole=L/den,exact=(L%den===0n);
var pc=0;for(k=2;k<=M;k++){var pr=true;for(var d=2;d*d<=k;d++){if(k%d===0){pr=false;break;}}if(pr)pc++;}
var bound=n*Math.log(4)/Math.log(M);
function f(x){return x.toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g,'\\u2009');}
document.getElementById('mout').innerHTML='<table class="nice">'
+'<tr><td>I<sub>n</sub></td><td>1 / '+f(den)+'</td></tr>'
+'<tr><td>4<sup>n</sup></td><td>'+f(four)+'</td></tr>'
+'<tr><td>L = kgv / lcm (1 \u2026 '+M+')</td><td>'+f(L)+'</td></tr>'
+'<tr><td>L \u00b7 I<sub>n</sub></td><td><b>'+f(whole)+'</b> '+(exact?'\u2713':'?')+'</td></tr>'
+'<tr><td>L \u2265 4<sup>n</sup></td><td>'+(L>=four?'\u2713':'\u2717')+'</td></tr>'
+'<tr><td>\u03c0('+M+')</td><td>'+pc+' \u2265 '+bound.toFixed(2)+' '+(pc>=bound?'\u2713':'\u2717')+'</td></tr></table>';}
document.addEventListener('DOMContentLoaded',mini);"""
    L["l6-1"] = page("6.1", "l5-6.html", "l6-2.html",
        ("Het idee in het klein", "The idea in miniature"),
        ("Een volledig bewijs dat je zelf kunt narekenen: klein en toch geheel, dus een grens voor de priemgetallen.", "A complete proof you can check yourself: small and yet integral, hence a bound for the primes."),
        b, js, end=("Volgende: \u00e9\u00e9n maat groter", "Next: one size up"),
        status=status("Dit is een echt en volledig bewijs, maar van een <b>veel zwakkere</b> uitspraak dan de Riemann-hypothese. Het laat het idee zien, niet het bewijs van Alp\u00f6ge. Door AI geschreven en nagerekend; door geen mens nagelezen.",
                      "This is a genuine and complete proof, but of a <b>much weaker</b> statement than the Riemann hypothesis. It shows the idea, not Alp\u00f6ge's proof. Written and recomputed by AI; read by no human."))

    # ------------------------------------------------------------------ 6.2
    b = ""
    b += subject(1, "Een Riemann-hypothese die al bewezen is", "A Riemann hypothesis that is already proved",
        P("Er bestaat een familie verwante vragen waarvoor de Riemann-hypothese al lang bewezen is: <b>krommen over eindige lichamen</b>. Een eindig lichaam is een getallenwereld met maar eindig veel getallen, bijvoorbeeld de resten bij deling door een priemgetal <i>p</i>. Een kromme is dan een vergelijking zoals <i>y</i>\u00b2 = <i>x</i>\u00b3 + <i>ax</i> + <i>b</i>, en de vraag is: <b>hoeveel oplossingen heeft ze?</b>",
          "There is a family of related questions for which the Riemann hypothesis has long been proved: <b>curves over finite fields</b>. A finite field is a number world with only finitely many numbers, for instance the remainders on division by a prime <i>p</i>. A curve is then an equation such as <i>y</i>\u00b2 = <i>x</i>\u00b3 + <i>ax</i> + <i>b</i>, and the question is: <b>how many solutions does it have?</b>")
        + P("Het antwoord ligt altijd dicht bij <i>p</i> + 1. Voor dit soort kromme bewees Hasse in de jaren dertig dat het verschil hoogstens 2\u221a<i>p</i> is. Die wortel is dezelfde wortel als in de Riemann-hypothese: de grens is gelijkwaardig met de uitspraak dat de nulpunten van de z\u00e8ta-functie van de kromme op \u00e9\u00e9n lijn liggen. Weil bewees het in de jaren veertig voor alle krommen.",
            "The answer is always close to <i>p</i> + 1. For this kind of curve Hasse proved in the 1930s that the difference is at most 2\u221a<i>p</i>. That square root is the same square root as in the Riemann hypothesis: the bound is equivalent to the statement that the zeros of the zeta function of the curve lie on one line. Weil proved it in the 1940s for all curves.")
        + P("Tel het zelf:", "Count it yourself:")
        + """<div class="figure"><div class="controls">
        <label>p <select id="hp" onchange="hasse()"></select></label>
        <label>a <input id="ha" type="number" value="1" style="width:4.5em" oninput="hasse()"></label>
        <label>b <input id="hb" type="number" value="1" style="width:4.5em" oninput="hasse()"></label></div>
        <p id="hout" class="caption"></p></div>""")
    b += subject(2, "Het bewijs met grootte tegen deelbaarheid", "The proof by size against divisibility",
        P("In 1969 vond Stepanov een nieuw, elementair bewijs voor een klasse krommen, en Bombieri maakte er in 1973 een kort bewijs voor alle krommen van. Het is hetzelfde idee als in les 6.1:",
          "In 1969 Stepanov found a new, elementary proof for a class of curves, and in 1973 Bombieri turned it into a short proof for all curves. It is the same idea as in lesson 6.1:")
        + ol(("Bouw een hulpfunctie op de kromme die in <b>elk</b> oplossingspunt nul is, en wel met hoge orde (ze is daar \u2018vaak deelbaar\u2019).", "Build an auxiliary function on the curve that is zero at <b>every</b> solution point, and to high order (it is \u2018highly divisible\u2019 there)."),
             ("Zorg dat die functie toch <b>klein</b> is: ze heeft maar weinig polen (een lage graad).", "Make sure the function is nevertheless <b>small</b>: it has only few poles (a low degree)."),
             ("Een functie die niet nul is, heeft niet meer nulpunten dan polen. Dus: aantal punten \u00d7 orde \u2264 graad.", "A function that is not zero has no more zeros than poles. So: number of points \u00d7 order \u2264 degree."),
             ("Dat geeft een <b>bovengrens</b> voor het aantal punten, met een fout van de orde \u221a<i>q</i>.", "That gives an <b>upper bound</b> for the number of points, with an error of the order \u221a<i>q</i>."))
        + P("\u2018Niet meer nulpunten dan polen\u2019 is voor functies wat de productformule is voor getallen (les 3.4).", "\u2018No more zeros than poles\u2019 is for functions what the product formula is for numbers (lesson 3.4).", "caption"))
    b += subject(3, "E\u00e9n kant is genoeg", "One side is enough",
        P("De methode geeft alleen een bovengrens. De ondergrens komt daarna, door dezelfde bovengrens op andere krommen toe te passen. In het grote bewijs zie je hetzelfde patroon: het lemma van Landau maakt dat \u00e9\u00e9n kant van de fout genoeg is (les 1.3). Die overeenkomst staat, uitdrukkelijk als analogie, ook in de uiteenzetting van W. D. Banks (arXiv 2612.09198, sectie 2.2).",
          "The method gives only an upper bound. The lower bound comes afterwards, by applying the same upper bound to other curves. In the big proof you see the same pattern: Landau's lemma makes one side of the error enough (lesson 1.3). That resemblance is also in the exposition by W. D. Banks (arXiv 2612.09198, section 2.2), expressly as an analogy."))
    b += subject(4, "Waarom dit niet meteen de echte Riemann-hypothese oplevert", "Why this does not immediately give the real Riemann hypothesis",
        P("Bij een kromme over een eindig lichaam is er een meetkundig object waarop je functies kunt bouwen, en een symmetrie (het Frobenius) die de hulpfunctie levert. Voor de gewone gehele getallen is dat anders: er is niet \u00e9\u00e9n Frobenius, maar \u00e9\u00e9n per priemgetal. In het woordenboek van Banks (sectie 2.2, een analogie en geen uitspraak van de Lean-bron) komt de hulpfunctie overeen met het rooster van doelvormen, en het aantal theta-liften in de keten met de orde van verdwijnen. Daarover gaat les 6.4.",
          "For a curve over a finite field there is a geometric object on which you can build functions, and a symmetry (the Frobenius) that supplies the auxiliary function. For the ordinary integers this is different: there is not one Frobenius but one per prime. In Banks's dictionary (section 2.2, an analogy and not a statement of the Lean source) the auxiliary function corresponds to the lattice of target forms, and the number of theta lifts in the chain to the order of vanishing. Lesson 6.4 is about that.")
        + src('De kop van ' + MAIN + ' noemt Bombieri (S\u00e9m. Bourbaki 430, 1973), Weil (1948) en van Frankenhuijsen (2008). <a href="https://numdam.org/item/SB_1972-1973__15__234_0/">Het expos\u00e9 van Bombieri</a> heb ik niet gelezen; de beschrijving van de methode komt uit algemene kennis en uit de samenvatting van een zoekresultaat. De puntentelling in de widget is uitputtend zoeken en is op 216 krommen tegen de grens van Hasse gecontroleerd.',
              'The header of ' + MAIN + ' names Bombieri (S\u00e9m. Bourbaki 430, 1973), Weil (1948) and van Frankenhuijsen (2008). I have not read <a href="https://numdam.org/item/SB_1972-1973__15__234_0/">Bombieri\'s expos\u00e9</a>; the description of the method comes from general knowledge and from the summary of a search result. The point count in the widget is exhaustive search and was checked against the Hasse bound on 216 curves.'))
    b += subject("\u2713", "Controleer jezelf", "Check yourself", quiz([
        ("Hoe ver kan het aantal oplossingen van p + 1 afliggen, voor dit soort kromme?", "How far can the number of solutions be from p + 1, for this kind of curve?", "b",
         [("willekeurig ver", "arbitrarily far"), ("hoogstens 2\u221ap", "at most 2\u221ap"), ("precies p", "exactly p")]),
        ("Welke regel speelt hier de rol van de productformule?", "Which rule plays the role of the product formula here?", "c",
         [("elke kromme is een rechte lijn", "every curve is a straight line"), ("p is een priemgetal", "p is a prime"), ("een functie die niet nul is, heeft niet meer nulpunten dan polen", "a function that is not zero has no more zeros than poles")]),
        ("Geeft de methode van Stepanov en Bombieri meteen beide kanten?", "Does the method of Stepanov and Bombieri give both sides at once?", "a",
         [("nee, eerst alleen een bovengrens", "no, at first only an upper bound"), ("ja", "yes"), ("ze geeft geen enkele grens", "it gives no bound at all")])]))
    js = """var HP=[5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,127,151,199,251,307,401,499];
function hasse(){var p=parseInt(document.getElementById('hp').value,10),a=parseInt(document.getElementById('ha').value,10),b=parseInt(document.getElementById('hb').value,10),o=document.getElementById('hout');
if(isNaN(a)||isNaN(b)){o.textContent='';return;}
function m(x){return ((x%p)+p)%p;}
var disc=m(4*m(a*a%p*a)+27*m(b*b));
if(disc===0){o.innerHTML='<span class="nl">Deze kromme heeft modulo '+p+' een knik of dubbelpunt; de grens geldt dan niet. Kies andere a en b.</span><span class="en">This curve has a cusp or double point modulo '+p+'; the bound does not apply then. Pick other a and b.</span>';return;}
var sq=new Array(p).fill(0),y,x,n=1;for(y=0;y<p;y++)sq[y*y%p]++;
for(x=0;x<p;x++)n+=sq[m(m(x*x%p*x)+m(a*x)+b)];
var d=n-(p+1),lim=2*Math.sqrt(p),ok=Math.abs(d)<=lim;
o.innerHTML='<span class="nl">'+n+' oplossingen (met het punt op oneindig). Verschil met p + 1 = '+(p+1)+': <b>'+d+'</b>. Grens 2\\u221ap = '+lim.toFixed(2)+' '+(ok?'\\u2713':'\\u2717')+'</span><span class="en">'+n+' solutions (with the point at infinity). Difference from p + 1 = '+(p+1)+': <b>'+d+'</b>. Bound 2\\u221ap = '+lim.toFixed(2)+' '+(ok?'\\u2713':'\\u2717')+'</span>';}
document.addEventListener('DOMContentLoaded',function(){var s=document.getElementById('hp');for(var i=0;i<HP.length;i++){var e=document.createElement('option');e.value=HP[i];e.textContent=HP[i];if(HP[i]===101)e.selected=true;s.appendChild(e);}hasse();});"""
    L["l6-2"] = page("6.2", "l6-1.html", "l6-3.html",
        ("E\u00e9n maat groter: krommen over eindige lichamen", "One size up: curves over finite fields"),
        ("Een Riemann-hypothese die al bewezen is, met hetzelfde idee: veel nulpunten tegen weinig polen.", "A Riemann hypothesis that is already proved, by the same idea: many zeros against few poles."),
        b, js, end=("Volgende: \u00e9\u00e9n echt Lean-bewijs", "Next: one real Lean proof"),
        status=status("Geen bewijs van de Riemann-hypothese. Deze les beschrijft bekende wiskunde over krommen; ik heb de oorspronkelijke artikelen niet gelezen en geef de methode in woorden weer. Door AI geschreven; door geen mens nagelezen.",
                      "Not a proof of the Riemann hypothesis. This lesson describes known mathematics about curves; I have not read the original papers and give the method in words. Written by AI; read by no human."))

    # ------------------------------------------------------------------ 6.3
    b = ""
    b += subject(1, "Van idee naar Lean", "From idea to Lean",
        P("In de lessen 6.1 en 6.2 kwam de regel \u2018grootten tellen op\u2019 steeds terug. In het Lean-bewijs is dat een echt lemma: <code>HeightLe.mul</code>, uit les 3.4. Het bewijs is vier regels lang. In deze les volgen we het <b>stap voor stap</b>, eerst als mens en dan zoals Lean het opschrijft.",
          "In lessons 6.1 and 6.2 the rule \u2018sizes add\u2019 kept coming back. In the Lean proof that is an actual lemma: <code>HeightLe.mul</code>, from lesson 3.4. The proof is four lines long. In this lesson we follow it <b>step by step</b>, first as a human and then as Lean writes it."))
    b += subject(2, "De definitie", "The definition",
        '<pre>def HeightLe c (y : _ \u2192 \u2102) := \u2203\u1d49 (H) (\u03b1) (e : \u2115 \u2192 \u211d), H \u2260 0 \u2227 (\u2200 \u03c3 : \u2102 \u2243+* \u2102, \u2016\u03c3 H\u2016 \u2264 \u03b1.exp) \u2227\n  (\u2200 \u03b9 : PrimePadicIso, \u2016\u03b9.2 (H * y \u03b9)\u2016 \u2264 (e \u03b9.1).exp) \u2227 \u2200\u1da0 M in atTop,\n  \u03b1 + \u2211 l \u2208 range M with l.Prime, e l \u2264 c</pre>'
        + P("In woorden: de familie <i>y</i> heeft hoogte hoogstens <i>c</i> als er drie dingen bestaan, de <b>getuigen</b>: een getal <i>H</i>, een getal <i>\u03b1</i> en een rij getallen <i>e</i>, zo dat vier eisen kloppen:",
            "In words: the family <i>y</i> has height at most <i>c</i> if three things exist, the <b>witnesses</b>: a number <i>H</i>, a number <i>\u03b1</i> and a sequence of numbers <i>e</i>, such that four requirements hold:")
        + ol(("<i>H</i> is niet nul;", "<i>H</i> is not zero;"),
             ("de gewone grootte van <i>H</i> (in elke gedaante <i>\u03c3</i>) is hoogstens e<sup><i>\u03b1</i></sup>;", "the ordinary size of <i>H</i> (in every guise <i>\u03c3</i>) is at most e<sup><i>\u03b1</i></sup>;"),
             ("bij elk priemgetal <i>l</i> is de <i>l</i>-adische grootte van <i>H</i> \u00b7 <i>y</i> hoogstens e<sup><i>e</i><sub><i>l</i></sub></sup>;", "at every prime <i>l</i> the <i>l</i>-adic size of <i>H</i> \u00b7 <i>y</i> is at most e<sup><i>e</i><sub><i>l</i></sub></sup>;"),
             ("alles opgeteld, <i>\u03b1</i> plus de <i>e</i><sub><i>l</i></sub> voor priemgetallen <i>l</i> &lt; <i>M</i>, is hoogstens <i>c</i>, voor alle grote <i>M</i>.", "everything added, <i>\u03b1</i> plus the <i>e</i><sub><i>l</i></sub> for primes <i>l</i> &lt; <i>M</i>, is at most <i>c</i>, for all large <i>M</i>."))
        + src('<a href="' + HEI + '#L19-L23">Heights.lean, regels 21\u201323</a> \u00b7 letterlijk aangehaald', '<a href="' + HEI + '#L19-L23">Heights.lean, lines 21\u201323</a> \u00b7 quoted verbatim'))
    b += subject(3, "Het bewijs als mens", "The proof as a human",
        P("Te bewijzen: heeft <i>y</i> hoogte hoogstens <i>c</i> en <i>y\u2032</i> hoogte hoogstens <i>c\u2032</i>, dan heeft het product <i>y</i> \u00b7 <i>y\u2032</i> hoogte hoogstens <i>c</i> + <i>c\u2032</i>. Neem de getuigen (<i>H</i>, <i>\u03b1</i>, <i>e</i>) van de eerste en (<i>K</i>, <i>\u03b2</i>, <i>f</i>) van de tweede. Als getuigen voor het product kiezen we <b><i>H</i> \u00b7 <i>K</i>, <i>\u03b1</i> + <i>\u03b2</i> en <i>e</i> + <i>f</i></b>. Nu de vier eisen:",
          "To prove: if <i>y</i> has height at most <i>c</i> and <i>y\u2032</i> height at most <i>c\u2032</i>, then the product <i>y</i> \u00b7 <i>y\u2032</i> has height at most <i>c</i> + <i>c\u2032</i>. Take the witnesses (<i>H</i>, <i>\u03b1</i>, <i>e</i>) of the first and (<i>K</i>, <i>\u03b2</i>, <i>f</i>) of the second. As witnesses for the product we choose <b><i>H</i> \u00b7 <i>K</i>, <i>\u03b1</i> + <i>\u03b2</i> and <i>e</i> + <i>f</i></b>. Now the four requirements:")
        + ol(("<i>H</i> \u00b7 <i>K</i> is niet nul, want <i>H</i> en <i>K</i> zijn het niet.", "<i>H</i> \u00b7 <i>K</i> is not zero, because <i>H</i> and <i>K</i> are not."),
             ("De grootte van een product is het product van de groottes: hoogstens e<sup><i>\u03b1</i></sup> \u00b7 e<sup><i>\u03b2</i></sup> = e<sup><i>\u03b1</i>+<i>\u03b2</i></sup>.", "The size of a product is the product of the sizes: at most e<sup><i>\u03b1</i></sup> \u00b7 e<sup><i>\u03b2</i></sup> = e<sup><i>\u03b1</i>+<i>\u03b2</i></sup>."),
             ("Herschik: (<i>H</i> \u00b7 <i>K</i>) \u00b7 (<i>y</i> \u00b7 <i>y\u2032</i>) = (<i>H</i> \u00b7 <i>y</i>) \u00b7 (<i>K</i> \u00b7 <i>y\u2032</i>). De grootte is dus hoogstens e<sup><i>e</i><sub><i>l</i></sub></sup> \u00b7 e<sup><i>f</i><sub><i>l</i></sub></sup>.", "Rearrange: (<i>H</i> \u00b7 <i>K</i>) \u00b7 (<i>y</i> \u00b7 <i>y\u2032</i>) = (<i>H</i> \u00b7 <i>y</i>) \u00b7 (<i>K</i> \u00b7 <i>y\u2032</i>). So the size is at most e<sup><i>e</i><sub><i>l</i></sub></sup> \u00b7 e<sup><i>f</i><sub><i>l</i></sub></sup>."),
             ("De som splitst: (<i>\u03b1</i> + \u2211<i>e</i>) + (<i>\u03b2</i> + \u2211<i>f</i>) \u2264 <i>c</i> + <i>c\u2032</i>. Dat geldt zodra <i>M</i> groot genoeg is voor allebei; neem de som van de twee drempels.", "The sum splits: (<i>\u03b1</i> + \u2211<i>e</i>) + (<i>\u03b2</i> + \u2211<i>f</i>) \u2264 <i>c</i> + <i>c\u2032</i>. That holds as soon as <i>M</i> is large enough for both; take the sum of the two thresholds.")))
    b += subject(4, "Het bewijs in Lean", "The proof in Lean",
        '<pre>lemma HeightLe.mul : HeightLe c y \u2192 HeightLe c\' y\' \u2192 HeightLe (c + c\') (y * y\') :=\n  fun \u27e8H, \u03b1, e, a\u27e9 \u27e8K, \u03b2, f, b\u27e9 \u21a6\n  \u27e8H * K, \u03b1 + \u03b2, e + f, by simp_all [exp_add, mul_le_mul, exp_nonneg, mul_mul_mul_comm H K]\n                           use a.2.2.2.choose + b.2.2.2.choose; grind\u27e9</pre>'
        + P("Klik op een stuk van het bewijs.", "Click a piece of the proof.")
        + """<div class="figure"><p style="font-family:monospace;line-height:2.1">
        <span class="lp" onclick="lx(this)" data-nl="Pak de getuigen uit: H, \u03b1 en e van de eerste familie, en a is het bewijs dat ze aan de vier eisen voldoen. Hetzelfde voor K, \u03b2, f en b." data-en="Unpack the witnesses: H, \u03b1 and e of the first family, and a is the proof that they meet the four requirements. The same for K, \u03b2, f and b.">fun \u27e8H, \u03b1, e, a\u27e9 \u27e8K, \u03b2, f, b\u27e9 \u21a6</span><br>
        <span class="lp" onclick="lx(this)" data-nl="De nieuwe getuigen, precies zoals in het mensenbewijs: het product van de twee getallen en de som van de twee grenzen." data-en="The new witnesses, exactly as in the human proof: the product of the two numbers and the sum of the two bounds.">\u27e8H * K, \u03b1 + \u03b2, e + f,</span><br>
        <span class="lp" onclick="lx(this)" data-nl="De eisen 1 tot en met 3. Lean vereenvoudigt ze zelf met vier rekenregels: e tot een som is een product van e-machten (exp_add), producten van ongelijkheden (mul_le_mul), e-machten zijn niet negatief (exp_nonneg), en het herschikken van (H\u00b7K)\u00b7(y\u00b7y') (mul_mul_mul_comm). Dat zijn precies de stappen 2 en 3 van het mensenbewijs." data-en="Requirements 1 to 3. Lean simplifies them itself with four rules: e to a sum is a product of powers of e (exp_add), products of inequalities (mul_le_mul), powers of e are not negative (exp_nonneg), and rearranging (H\u00b7K)\u00b7(y\u00b7y') (mul_mul_mul_comm). Those are exactly steps 2 and 3 of the human proof.">by simp_all [exp_add, mul_le_mul, exp_nonneg, mul_mul_mul_comm H K]</span><br>
        <span class="lp" onclick="lx(this)" data-nl="Eis 4: 'voor alle grote M'. Als drempel de som van de twee drempels; dan doet grind het optelwerk. Dat is stap 4 van het mensenbewijs." data-en="Requirement 4: 'for all large M'. As threshold the sum of the two thresholds; then grind does the adding. That is step 4 of the human proof.">use a.2.2.2.choose + b.2.2.2.choose; grind\u27e9</span></p>
        <p id="lxout" class="caption"></p></div>"""
        + src('<a href="' + HEI + '#L45-L50">Heights.lean, regels 47\u201350</a> \u00b7 letterlijk aangehaald; de uitleg per stuk is mijn lezing', '<a href="' + HEI + '#L45-L50">Heights.lean, lines 47\u201350</a> \u00b7 quoted verbatim; the explanation per piece is my reading'))
    b += subject(5, "Wat je hier ziet", "What you see here",
        P("Het mensenbewijs en het Lean-bewijs zijn <b>hetzelfde bewijs</b>: dezelfde getuigen, dezelfde vier controles. Het verschil is wie het rekenwerk doet. De mens schrijft elke stap uit; in Lean noemt de schrijver alleen de rekenregels, en <code>simp_all</code> en <code>grind</code> vinden zelf hoe ze passen. De kernel controleert daarna het resultaat.",
          "The human proof and the Lean proof are <b>the same proof</b>: the same witnesses, the same four checks. The difference is who does the computing. The human writes out every step; in Lean the author only names the rules, and <code>simp_all</code> and <code>grind</code> find by themselves how they fit. The kernel then checks the result.")
        + P("En zo bouwt het verder. Het lemma voor machten is \u00e9\u00e9n regel, omdat een <i>n</i>-de macht een product van <i>n</i> gelijke factoren is:", "And so it builds on. The lemma for powers is one line, because an <i>n</i>-th power is a product of <i>n</i> equal factors:")
        + '<pre>lemma HeightLe.pow (h : HeightLe c y) (n : \u2115) : HeightLe (n * c) (y ^ n) := by\n  simpa using prod (s := Iio n) fun _ _ \u21a6 h</pre>'
        + P("Dit is een van de kortste en eenvoudigste bewijzen in de hele editie. De meeste van de 7 100 lemma's zijn even kort, maar de lange (les 5.5) gaan over veel zwaardere wiskunde dan optellen en vermenigvuldigen.",
            "This is one of the shortest and simplest proofs in the whole edition. Most of the 7,100 lemmas are just as short, but the long ones (lesson 5.5) are about much heavier mathematics than adding and multiplying.", "caption"))
    b += subject("\u2713", "Controleer jezelf", "Check yourself", quiz([
        ("Welke getuigen kiest het bewijs voor het product?", "Which witnesses does the proof choose for the product?", "c",
         [("H, \u03b1 en e opnieuw", "H, \u03b1 and e again"), ("nul, nul en nul", "zero, zero and zero"), ("H \u00b7 K, \u03b1 + \u03b2 en e + f", "H \u00b7 K, \u03b1 + \u03b2 and e + f")]),
        ("Wat doet simp_all hier?", "What does simp_all do here?", "a",
         [("het controleert de eisen met de genoemde rekenregels", "it checks the requirements with the named rules"), ("het kiest de getuigen", "it chooses the witnesses"), ("het slaat de eisen over", "it skips the requirements")]),
        ("Is het Lean-bewijs een ander bewijs dan het mensenbewijs?", "Is the Lean proof a different proof from the human one?", "b",
         [("ja, een heel ander", "yes, a completely different one"), ("nee, hetzelfde bewijs, korter opgeschreven", "no, the same proof, written more briefly"), ("Lean bewijst niets", "Lean proves nothing")])]))
    js = """function lx(el){var o=document.getElementById('lxout');var n=document.querySelectorAll('.lp');for(var i=0;i<n.length;i++)n[i].style.background='';el.style.background='rgba(120,200,160,.35)';
o.innerHTML='<span class="nl">'+el.getAttribute('data-nl')+'</span><span class="en">'+el.getAttribute('data-en')+'</span>';}"""
    L["l6-3"] = page("6.3", "l6-2.html", "l6-4.html",
        ("E\u00e9n echt Lean-bewijs, stap voor stap", "One real Lean proof, step by step"),
        ("Het lemma dat hoogten optellen: eerst als mens bewezen, dan regel voor regel in Lean.", "The lemma that heights add: first proved as a human, then line by line in Lean."),
        b, js, end=("Volgende: wat het grote bewijs erbij moet doen", "Next: what the big proof has to add"),
        status=status("Dit is het enige bewijs uit de Lean-tekst dat deze cursus volledig volgt. De aangehaalde regels staan letterlijk in de gepinde bron (commit <code>72fead1</code>); de uitleg erbij is mijn eigen lezing en door geen Lean-kenner nagekeken. Niets is gebouwd.",
                      "This is the only proof from the Lean text that this course follows in full. The quoted lines stand verbatim in the pinned source (commit <code>72fead1</code>); the explanation is my own reading and has not been checked by anyone who knows Lean. Nothing was built."))

    # ------------------------------------------------------------------ 6.4
    def row(a, b_, c):
        return "<tr><td>" + N(*a) + "</td><td>" + N(*b_) + "</td><td>" + N(*c) + "</td></tr>"

    b = ""
    b += subject(1, "Dezelfde vorm, een andere schaal", "The same shape, a different scale",
        P("Het kleine bewijs van les 6.1 en het grote bewijs hebben dezelfde vorm: iets is <b>klein</b>, hetzelfde is <b>geheel</b>, en uit die twee volgt een grens voor een <b>priemsom</b>. Hieronder staan ze naast elkaar. De rechterkolom verwijst naar de lessen waar het onderdeel besproken is.",
          "The small proof of lesson 6.1 and the big proof have the same shape: something is <b>small</b>, the same thing is <b>integral</b>, and from those two follows a bound for a <b>prime sum</b>. Below they stand side by side. The right-hand column refers to the lessons where the part is discussed.")
        + '<table class="nice"><tr><th>' + N("Rol", "Role") + '</th><th>' + N("In het klein (les 6.1)", "In miniature (lesson 6.1)") + '</th><th>' + N("In het grote bewijs", "In the big proof") + '</th></tr>'
        + row(("het object", "the object"), ("de integraal van <i>x</i><sup><i>n</i></sup>(1 \u2212 <i>x</i>)<sup><i>n</i></sup>", "the integral of <i>x</i><sup><i>n</i></sup>(1 \u2212 <i>x</i>)<sup><i>n</i></sup>"), ("het volume van een keten van theta-liften (les 3.5)", "the volume of a chain of theta lifts (lesson 3.5)"))
        + row(("klein", "small"), ("<i>x</i>(1 \u2212 <i>x</i>) \u2264 \u00bc: \u00e9\u00e9n regel", "<i>x</i>(1 \u2212 <i>x</i>) \u2264 \u00bc: one line"), ("stelling A, korte vormen (les 3.7)", "theorem A, short forms (lesson 3.7)"))
        + row(("niet nul", "not zero"), ("de functie is positief: vanzelfsprekend", "the function is positive: obvious"), ("de stellingen C en B samen: de liften van gehele vormen zijn lang, en de korte vormen spannen bijna alles op (lessen 3.8 en 3.6)", "theorems C and B together: the lifts of integral forms are long, and the short forms span almost everything (lessons 3.8 and 3.6)"))
        + row(("geheel", "integral"), ("noemers hoogstens 2<i>n</i> + 1: \u00e9\u00e9n regel", "denominators at most 2<i>n</i> + 1: one line"), ("bijna geheel: wat er aan noemers overblijft meet de index in stelling A; de twists en de Galois-representaties onder stelling C maken de slotzet mogelijk (lessen 3.3 en 4.1 tot 4.4)", "almost integral: what remains of denominators is measured by the index in theorem A; the twists and the Galois representations under theorem C make the final move possible (lessons 3.3 and 4.1 to 4.4)"))
        + row(("de slotzet", "the final move"), ("een positief geheel getal is minstens 1", "a positive integer is at least 1"), ("de productformule: de hoogte van 1 is niet negatief (les 3.4)", "the product formula: the height of 1 is not negative (lesson 3.4)"))
        + row(("wat eruit komt", "what comes out"), ("een ondergrens voor \u2211 \u039b(<i>\u03bd</i>)", "a lower bound for \u2211 \u039b(<i>\u03bd</i>)"), ("een bovengrens voor een gewogen priemsom, en via Landau geen nulpunt rechts van \u00bd (les 1.3)", "an upper bound for a weighted prime sum, and via Landau no zero right of \u00bd (lesson 1.3)"))
        + '</table>'
        + P("Deze vergelijking is van mij. De bron zegt alleen dat zulke grenzen \u2018bekend\u2019 zijn en noemt de voorbeelden; ze zegt niet dat het grote bewijs een uitvergroting van dit kleine is. Voor de rijen over niet nul en geheel volg ik het woordenboek van W. D. Banks (arXiv 2612.09198, sectie 2.2); dat gaat over krommen en niet over dit kleine bewijs. Geen wiskundige heeft de tabel beoordeeld.",
            "This comparison is mine. The source only says that such bounds are \u2018known\u2019 and names the examples; it does not say that the big proof is an enlargement of this small one. For the rows on not zero and integral I follow the dictionary of W. D. Banks (arXiv 2612.09198, section 2.2); that one is about curves and not about this small proof. No mathematician has assessed the table.", "caption"))
    b += subject(2, "Wat in het klein gratis is", "What is free in miniature",
        ol(("<b>Niet nul.</b> In het klein zie je meteen dat de integraal positief is. In het groot kost dat twee stellingen: dat de vormen bijna alles vullen (stelling B, in mijn telling 11,6 procent van de code) en dat hun liften lang zijn (stelling C).", "<b>Not zero.</b> In miniature you see at once that the integral is positive. In the big proof that takes two theorems: that the forms fill almost everything (theorem B, 11.6 per cent of the code in my count) and that their lifts are long (theorem C)."),
           ("<b>Geheel.</b> In het klein zijn de noemers gewone getallen. In het groot moet men de noemers van vormen beheersen, bij elk priemgetal apart; daar komen de twists en de Galois-representaties vandaan, in mijn telling samen ongeveer 30 procent.", "<b>Integral.</b> In miniature the denominators are ordinary numbers. In the big proof one has to control the denominators of forms, at each prime separately; that is where the twists and the Galois representations come from, together about 30 per cent in my count."),
           ("<b>De gewichten.</b> In het klein telt elke priemmacht mee. In het grote bewijs tellen alleen de priemgetallen mee die niet splitsen (les 1.3). Volgens Banks (secties 1.3 en 6.2) komt dat uit de constructie zelf: alleen daar bestaat de deelbaarheid. Voor het lemma van Landau is het juist een complicatie.", "<b>The weights.</b> In miniature every prime power counts. In the big proof only the primes that do not split count (lesson 1.3). According to Banks (sections 1.3 and 6.2) that comes from the construction itself: only there does the divisibility exist. For Landau's lemma it is in fact a complication.")))
    b += subject(3, "Het grootste verschil: de nauwkeurigheid", "The biggest difference: the precision",
        P("Het kleine bewijs geeft een grens die een vaste factor naast de waarheid zit: het vindt ongeveer 69 procent van de priemgetallen die er werkelijk zijn. Voor de Riemann-hypothese is dat lang niet genoeg. Daar moet de fout kleiner zijn dan de <b>wortel</b> van de hoofdterm.",
          "The small proof gives a bound that is a fixed factor away from the truth: it finds about 69 per cent of the primes that are really there. For the Riemann hypothesis that is nowhere near enough. There the error has to be smaller than the <b>square root</b> of the main term.")
        + P("Probeer het verschil:", "Try the difference:")
        + """<div class="figure"><div class="controls"><label>x = 10<sup>k</sup>, k = <input id="pk" type="range" min="2" max="12" value="6" oninput="prec()"> <b id="pkv">6</b></label></div>
        <div id="pout"></div><p class="caption">""" + N("De eerste regel is wat het kleine bewijs toelaat (de ontbrekende 31 procent); de tweede is de orde van grootte die de Riemann-hypothese eist. Alleen ter illustratie van de schaal.", "The first row is what the small proof leaves open (the missing 31 per cent); the second is the order of magnitude the Riemann hypothesis demands. An illustration of the scale only.") + "</p></div>"
        + P("Daarom is \u00e9\u00e9n integraal niet genoeg. Het grote bewijs gebruikt een <b>keten van ongeveer \u221a<i>x</i> liften</b>, waarbij de hoofdterm aan beide kanten precies wegvalt (lessen 3.2 en 3.8). Wat overblijft is alleen de fout.",
            "That is why one integral is not enough. The big proof uses a <b>chain of about \u221a<i>x</i> lifts</b>, in which the main term cancels exactly on both sides (lessons 3.2 and 3.8). What remains is only the error."))
    b += subject(4, "Wat je nu weet", "What you know now",
        P("Het idee achter het bewijs is oud en eenvoudig: <b>iets dat geheel is en niet nul, kan niet klein zijn</b>. Alles wat het grote bewijs lang en zwaar maakt, is nodig om dat idee toe te passen op een object waarvoor \u2018klein\u2019, \u2018niet nul\u2019 en \u2018geheel\u2019 geen van drie\u00ebn vanzelf spreken, en om het zo nauwkeurig te doen dat de wortel eruit komt.",
          "The idea behind the proof is old and simple: <b>something that is integral and not zero cannot be small</b>. Everything that makes the big proof long and heavy is needed to apply that idea to an object for which \u2018small\u2019, \u2018not zero\u2019 and \u2018integral\u2019 are none of them obvious, and to do it so precisely that the square root comes out.")
        + P("Of het grote bewijs daarin slaagt, zegt deze cursus niet. Dat zeggen de controles van blok 2, en uiteindelijk de wiskundigen die het lezen en beoordelen.",
            "Whether the big proof succeeds in that, this course does not say. The checks of block 2 say that, and in the end the mathematicians who read and assess it.")
        + '<p><a href="kaart.html">' + N("Terug naar de kaart", "Back to the map") + '</a></p>')
    b += subject("\u2713", "Controleer jezelf", "Check yourself", quiz([
        ("Wat speelt in het grote bewijs de rol van 'de integraal is niet nul'?", "What plays the role of 'the integral is not zero' in the big proof?", "b",
         [("stelling A", "theorem A"), ("de stellingen C en B samen", "theorems C and B together"), ("het lemma van Landau", "Landau's lemma")]),
        ("Waarom is \u00e9\u00e9n integraal niet genoeg voor de Riemann-hypothese?", "Why is one integral not enough for the Riemann hypothesis?", "a",
         [("de grens zit een vaste factor naast de waarheid; nodig is een fout van de orde van de wortel", "the bound is a fixed factor off the truth; what is needed is an error of the order of the square root"), ("integralen bestaan niet", "integrals do not exist"), ("de integraal is te klein", "the integral is too small")]),
        ("Van wie is de vergelijking in de tabel?", "Whose is the comparison in the table?", "c",
         [("van de bron", "of the source"), ("van Riemann", "of Riemann"), ("van de maker van deze cursus; geen wiskundige heeft haar beoordeeld", "of the maker of this course; no mathematician has assessed it")])]))
    js = """function prec(){var k=parseInt(document.getElementById('pk').value,10);document.getElementById('pkv').textContent=k;
function f(v){return v.toFixed(0).replace(/\\B(?=(\\d{3})+(?!\\d))/g,'\\u2009');}
var x=Math.pow(10,k),a=0.31*x,s=Math.sqrt(x);
document.getElementById('pout').innerHTML='<table class="nice"><tr><td><span class="nl">0,31 \\u00b7 x</span><span class="en">0.31 \\u00b7 x</span></td><td>'+f(a)+'</td></tr><tr><td>\\u221ax</td><td>'+f(s)+'</td></tr><tr><td><span class="nl">verhouding</span><span class="en">ratio</span></td><td>'+f(a/s)+' : 1</td></tr></table>';}
document.addEventListener('DOMContentLoaded',prec);"""
    L["l6-4"] = page("6.4", "l6-3.html", "l6-5.html",
        ("Wat het grote bewijs erbij moet doen", "What the big proof has to add"),
        ("Het kleine bewijs en het grote naast elkaar: wat in het klein vanzelf gaat en in het groot de zes delen van de kaart kost.", "The small proof and the big one side by side: what goes without saying in miniature and costs the six parts of the map in the big proof."),
        b, js, end=("Volgende: blok 7, afdalen in de drie stellingen", "Next: block 7, descending into the three theorems"),
        status=status("Geen bewijs, en niet door een mens nagekeken. De vergelijking in deze les is mijn eigen lezing van hoe het kleine en het grote bewijs op elkaar lijken; de bron zegt dat niet zelf. Door AI geschreven.",
                      "Not a proof, and not checked by a human. The comparison in this lesson is my own reading of how the small and the big proof resemble each other; the source does not say so itself. Written by AI."))
    return L
