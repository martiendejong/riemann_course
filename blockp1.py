# -*- coding: utf-8 -*-
"""Prerequisite course P1: primes, the zeta function and the zeros. Five lessons (P1.1 to P1.5) for a reader who has not met the topic.
Source: standard textbook mathematics (nothing here comes from the Lean source). Numbers in the tables were recomputed
in Python (sieve to 10^6; Li(x) as the integral of 1/ln t from 2 to x by Simpson's rule). Written by AI, read by no human."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def status(nl, en):
        return ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>' + P(nl, en) + '</div>')

    STD = status("Dit is standaardwiskunde uit elk leerboek over getaltheorie, geen onderdeel van het Lean-bewijs. Door AI geschreven; de getallen zijn nagerekend, maar geen mens heeft de les nagelezen.",
                 "This is standard mathematics from any number theory textbook, not part of the Lean proof. Written by AI; the numbers were recomputed, but no human has read the lesson.")

    def D(x):
        return N(x.replace('.', ','), x)

    # ------------------------------------------------------------------ P1.1
    b = ""
    b += subject(1, "Wat is een priemgetal?", "What is a prime?",
        P("Een <b>priemgetal</b> is een geheel getal groter dan 1 dat je alleen door 1 en door zichzelf kunt delen zonder rest: 2, 3, 5, 7, 11, 13, … Het getal 1 telt niet mee. Een getal dat geen priemgetal is, heet <b>samengesteld</b>: 12 = 3 · 4.",
          "A <b>prime</b> is a whole number greater than 1 that you can divide only by 1 and by itself without a remainder: 2, 3, 5, 7, 11, 13, … The number 1 does not count. A number that is not prime is called <b>composite</b>: 12 = 3 · 4.")
        + P("Het belangrijkste feit: <b>elk geheel getal groter dan 1 is, op volgorde na, op precies één manier een product van priemgetallen</b>. Bijvoorbeeld 360 = 2 · 2 · 2 · 3 · 3 · 5 = 2<sup>3</sup> · 3<sup>2</sup> · 5. Priemgetallen zijn dus de bouwstenen van alle getallen, zoals atomen van stoffen.",
            "The key fact: <b>every whole number greater than 1 is, up to order, a product of primes in exactly one way</b>. For example 360 = 2 · 2 · 2 · 3 · 3 · 5 = 2<sup>3</sup> · 3<sup>2</sup> · 5. So primes are the building blocks of all numbers, like atoms of substances."))
    b += subject(2, "Er zijn er oneindig veel", "There are infinitely many",
        P("Euclides bewees dit meer dan tweeduizend jaar geleden. Stel dat er maar eindig veel priemgetallen waren: <i>p</i><sub>1</sub>, …, <i>p</i><sub><i>k</i></sub>. Bekijk het getal <i>M</i> = <i>p</i><sub>1</sub> · … · <i>p</i><sub><i>k</i></sub> + 1.",
          "Euclid proved this more than two thousand years ago. Suppose there were only finitely many primes: <i>p</i><sub>1</sub>, …, <i>p</i><sub><i>k</i></sub>. Look at the number <i>M</i> = <i>p</i><sub>1</sub> · … · <i>p</i><sub><i>k</i></sub> + 1.")
        + P("Geen van de <i>p</i><sub><i>i</i></sub> deelt <i>M</i> (je houdt steeds rest 1). Maar <i>M</i> is een product van priemgetallen, dus een priemgetal deelt <i>M</i>, en dat priemgetal staat niet in de lijst. Dat is een tegenspraak. Dus de lijst is nooit compleet.",
            "None of the <i>p</i><sub><i>i</i></sub> divides <i>M</i> (you always keep remainder 1). But <i>M</i> is a product of primes, so some prime divides <i>M</i>, and that prime is not on the list. That is a contradiction. So the list is never complete.")
        + P("Voorbeeld: 2 · 3 · 5 · 7 · 11 · 13 + 1 = 30031 = 59 · 509. Geen van beide is 2, 3, 5, 7, 11 of 13: twee nieuwe priemgetallen. (Het bewijs zegt dus niet dat <i>M</i> zelf priem is, alleen dat er een nieuw priemgetal is.)",
            "Example: 2 · 3 · 5 · 7 · 11 · 13 + 1 = 30031 = 59 · 509. Neither is 2, 3, 5, 7, 11 or 13: two new primes. (So the proof does not say that <i>M</i> itself is prime, only that there is a new prime.)"))
    b += subject(3, "Hoeveel zijn er tot x?", "How many are there up to x?",
        P("Noem <b>π(<i>x</i>)</b> het aantal priemgetallen ≤ <i>x</i>. (Deze π heeft niets met het getal 3,14… te maken.) Dit zijn de echte waarden:",
          "Call <b>π(<i>x</i>)</b> the number of primes ≤ <i>x</i>. (This π has nothing to do with the number 3.14….) These are the real values:")
        + """<table class="nice"><tr><td><i>x</i></td><td>10</td><td>100</td><td>1 000</td><td>10 000</td><td>100 000</td><td>1 000 000</td></tr>
<tr><td>π(<i>x</i>)</td><td>4</td><td>25</td><td>168</td><td>1 229</td><td>9 592</td><td>78 498</td></tr>
<tr><td><i>x</i> / π(<i>x</i>)</td><td>2,5</td><td>4,0</td><td>5,95</td><td>8,14</td><td>10,43</td><td>12,74</td></tr>
<tr><td>ln <i>x</i></td><td>2,30</td><td>4,61</td><td>6,91</td><td>9,21</td><td>11,51</td><td>13,82</td></tr></table>"""
        + P("Kijk naar de laatste twee rijen. De priemgetallen worden ijler, en hoe ijl wordt netjes beschreven door de <b>natuurlijke logaritme</b> ln <i>x</i>: op ongeveer één op de ln <i>x</i> getallen rond <i>x</i> is een priemgetal. Dat is de <b>priemgetalstelling</b>: π(<i>x</i>) is ongeveer <i>x</i> / ln <i>x</i>. Hadamard en de la Vallée Poussin bewezen haar onafhankelijk van elkaar in 1896.",
            "Look at the last two rows. The primes thin out, and how much they thin out is described neatly by the <b>natural logarithm</b> ln <i>x</i>: about one in ln <i>x</i> numbers near <i>x</i> is prime. That is the <b>prime number theorem</b>: π(<i>x</i>) is roughly <i>x</i> / ln <i>x</i>. Hadamard and de la Vallée Poussin proved it independently in 1896."))
    b += subject(4, "Reken zelf mee", "Count along",
        P("De widget telt de priemgetallen met een zeef (Eratosthenes: streep de veelvouden van elk priemgetal weg). Hij vergelijkt π(<i>x</i>) met <i>x</i> / ln <i>x</i> en met een betere schatting <b>Li(<i>x</i>)</b>, de oppervlakte onder de kromme 1 / ln <i>t</i> tussen 2 en <i>x</i>.",
          "The widget counts the primes with a sieve (Eratosthenes: strike out the multiples of each prime). It compares π(<i>x</i>) with <i>x</i> / ln <i>x</i> and with a better estimate <b>Li(<i>x</i>)</b>, the area under the curve 1 / ln <i>t</i> between 2 and <i>x</i>.")
        + """<div class="figure"><div class="controls"><label>x <select id="px" onchange="pri()"><option>10</option><option>100</option><option selected>1000</option><option>10000</option><option>100000</option><option>1000000</option></select></label></div>
        <div id="pout"></div></div>"""
        + P("Zie wat er gebeurt. <i>x</i> / ln <i>x</i> blijft steeds te laag (de verhouding blijft boven 1). Li(<i>x</i>) zit er veel dichter bij, maar blijft ook net te hoog. Het verschil π(<i>x</i>) − Li(<i>x</i>) is de <b>fout</b>; bij <i>x</i> = 1 000 000 is die ongeveer −128,5, terwijl √<i>x</i> = 1 000.",
            "See what happens. <i>x</i> / ln <i>x</i> stays too low (the ratio stays above 1). Li(<i>x</i>) is much closer, but also stays slightly too high. The difference π(<i>x</i>) − Li(<i>x</i>) is the <b>error</b>; at <i>x</i> = 1,000,000 it is about −128.5, while √<i>x</i> = 1,000."))
    b += subject(5, "Waarom de fout ertoe doet", "Why the error matters",
        P("Dat de fout zo klein blijft (hier ver onder √<i>x</i>) is precies waar de Riemann-hypothese over gaat. Ze zegt: de fout is nooit veel groter dan √<i>x</i> (tot een logaritmische factor). Of dat voor <b>alle</b> <i>x</i> zo is, weet niemand uit de metingen alleen: een patroon dat tot een miljoen klopt, kan daarna nog breken. Daarom is een bewijs nodig.",
          "That the error stays so small (here far below √<i>x</i>) is exactly what the Riemann hypothesis is about. It says: the error is never much larger than √<i>x</i> (up to a logarithmic factor). Whether that holds for <b>all</b> <i>x</i> cannot be known from measurements alone: a pattern that holds up to a million may still break afterwards. That is why a proof is needed.")
        + P("Hoe die fout aan de <b>nulpunten van een functie</b> hangt, zie je in de volgende lessen: eerst complexe getallen (les P1.2), dan de zèta-functie (P1.3). Het blok 'De bovenkant' laat daarna zien hoe het Lean-bewijs hierop aansluit, vanaf <a href=\"l1-1.html\">les 1.1</a>.",
            "How that error depends on the <b>zeros of a function</b> you will see in the next lessons: first complex numbers (lesson P1.2), then the zeta function (P1.3). The block 'The top' then shows how the Lean proof connects, from <a href=\"l1-1.html\">lesson 1.1</a>."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Is 1 een priemgetal?", "Is 1 a prime?", "b",
         [("ja, het is deelbaar door 1 en zichzelf", "yes, it is divisible by 1 and itself"), ("nee, een priemgetal is groter dan 1", "no, a prime is greater than 1"), ("alleen als je het schrijft als 1 · 1", "only if you write it as 1 · 1")]),
        ("Wat laat het bewijs van Euclides zien?", "What does Euclid's proof show?", "c",
         [("dat 2 · 3 · 5 + 1 altijd priem is", "that 2 · 3 · 5 + 1 is always prime"), ("dat priemgetallen gelijkmatig verdeeld zijn", "that primes are evenly spread"), ("dat elke eindige lijst priemgetallen er een mist", "that every finite list of primes misses one")]),
        ("Wat zegt de priemgetalstelling ongeveer?", "Roughly what does the prime number theorem say?", "a",
         [("π(x) is ongeveer x / ln x", "π(x) is about x / ln x"), ("π(x) is precies x / 2", "π(x) is exactly x / 2"), ("π(x) is altijd een priemgetal", "π(x) is always a prime")])]))
    js = """function pri(){var x=parseInt(document.getElementById('px').value,10);
var s=new Uint8Array(x+1),c=0,i,j;for(i=2;i<=x;i++){if(!s[i]){c++;for(j=i*i;j<=x;j+=i)s[j]=1;}}
var n=200000,a=Math.log(2),h=(Math.log(x)-a)/n,f=function(u){return Math.exp(u)/u},t=f(a)+f(Math.log(x));for(i=1;i<n;i++)t+=(i%2?4:2)*f(a+i*h);var li=t*h/3;
function g(v){return v.toFixed(1)}
document.getElementById('pout').innerHTML='<table class="nice">'
+'<tr><td>\\u03c0('+x+')</td><td><b>'+c+'</b></td></tr>'
+'<tr><td>x / ln x</td><td>'+g(x/Math.log(x))+' (\\u03c0 / (x / ln x) = '+(c/(x/Math.log(x))).toFixed(3)+')</td></tr>'
+'<tr><td>Li(x)</td><td>'+g(li)+'</td></tr>'
+'<tr><td>\\u03c0 \\u2212 Li(x)</td><td><b>'+g(c-li)+'</b></td></tr>'
+'<tr><td>\\u221ax</td><td>'+g(Math.sqrt(x))+'</td></tr></table>';}
document.addEventListener('DOMContentLoaded',pri);"""
    L["p1-1"] = page("P1.1", "index.html", "p1-2.html",
        ("Priemgetallen en hoeveel er zijn", "Primes and how many there are"),
        ("Wat een priemgetal is, waarom er oneindig veel zijn, en hoe goed je ze kunt tellen.", "What a prime is, why there are infinitely many, and how well you can count them."),
        b, js, end=("Volgende: complexe getallen", "Next: complex numbers"), status=STD)
    # ------------------------------------------------------------------ P1.2
    b = ""
    b += subject(1, "Waarom complexe getallen?", "Why complex numbers?",
        P("De zèta-functie uit les P1.3 krijgt niet alleen gewone getallen als invoer, maar <b>complexe getallen</b>. En de nulpunten waar de Riemann-hypothese over gaat, liggen niet op de gewone getallenlijn. Je hebt deze getallen dus nodig. Ze zijn eenvoudiger dan hun reputatie.",
          "The zeta function of lesson P1.3 takes not only ordinary numbers as input but <b>complex numbers</b>. And the zeros the Riemann hypothesis is about do not lie on the ordinary number line. So you need these numbers. They are simpler than their reputation.")
        + P("Het idee: er is geen gewoon getal waarvan het kwadraat −1 is. Daarom <i>spreken we af</i> dat er een nieuw getal <i>i</i> is met <b><i>i</i><sup>2</sup> = −1</b>. Een <b>complex getal</b> is dan een getal van de vorm <i>a</i> + <i>b</i> · <i>i</i>, met <i>a</i> en <i>b</i> gewone getallen. Hierbij heet <i>a</i> het <b>reële deel</b> en <i>b</i> het <b>imaginaire deel</b>. Voorbeelden: 3 + 4<i>i</i>, 2 (dat is 2 + 0<i>i</i>) en <i>i</i> zelf (0 + 1<i>i</i>).",
            "The idea: there is no ordinary number whose square is −1. So we <i>agree</i> that there is a new number <i>i</i> with <b><i>i</i><sup>2</sup> = −1</b>. A <b>complex number</b> is then a number of the form <i>a</i> + <i>b</i> · <i>i</i>, with <i>a</i> and <i>b</i> ordinary numbers. Here <i>a</i> is called the <b>real part</b> and <i>b</i> the <b>imaginary part</b>. Examples: 3 + 4<i>i</i>, 2 (that is 2 + 0<i>i</i>) and <i>i</i> itself (0 + 1<i>i</i>)."))
    b += subject(2, "Het vlak en de absolute waarde", "The plane and the absolute value",
        P("Een complex getal <i>a</i> + <i>b</i><i>i</i> zijn twee getallen, dus je tekent het als een <b>punt (<i>a</i>, <i>b</i>) in een vlak</b>: het reële deel gaat naar rechts, het imaginaire deel omhoog. De gewone getallenlijn is de horizontale as.",
          "A complex number <i>a</i> + <i>b</i><i>i</i> is two numbers, so you draw it as a <b>point (<i>a</i>, <i>b</i>) in a plane</b>: the real part goes to the right, the imaginary part goes up. The ordinary number line is the horizontal axis.")
        + P("De <b>absolute waarde</b> (of <b>modulus</b>) is de afstand tot de oorsprong. Met de stelling van Pythagoras: |<i>a</i> + <i>b</i><i>i</i>| = √(<i>a</i><sup>2</sup> + <i>b</i><sup>2</sup>). Voorbeeld: |3 + 4<i>i</i>| = √(9 + 16) = √25 = 5. Voor een gewoon getal (<i>b</i> = 0) is dit de bekende absolute waarde.",
            "The <b>absolute value</b> (or <b>modulus</b>) is the distance to the origin. By Pythagoras: |<i>a</i> + <i>b</i><i>i</i>| = √(<i>a</i><sup>2</sup> + <i>b</i><sup>2</sup>). Example: |3 + 4<i>i</i>| = √(9 + 16) = √25 = 5. For an ordinary number (<i>b</i> = 0) this is the familiar absolute value.")
        + P("Optellen gaat per deel: (1 + 2<i>i</i>) + (3 − <i>i</i>) = 4 + <i>i</i>. In de zèta-functie schrijf je het getal waarin je invoert als <b><i>s</i> = σ + <i>i</i><i>t</i></b>: σ (sigma) is het reële deel, <i>t</i> het imaginaire deel. Deze letters zul je in de hele cursus terugzien.",
            "Adding goes part by part: (1 + 2<i>i</i>) + (3 − <i>i</i>) = 4 + <i>i</i>. In the zeta function you write the input number as <b><i>s</i> = σ + <i>i</i><i>t</i></b>: σ (sigma) is the real part, <i>t</i> the imaginary part. You will see these letters throughout the course."))
    b += subject(3, "Vermenigvuldigen is draaien en uitrekken", "Multiplying is rotating and scaling",
        P("Vermenigvuldigen doe je uit, met de regel <i>i</i><sup>2</sup> = −1. Voorbeeld: (1 + 2<i>i</i>) · (3 − <i>i</i>) = 3 − <i>i</i> + 6<i>i</i> − 2<i>i</i><sup>2</sup> = 3 + 5<i>i</i> + 2 = <b>5 + 5<i>i</i></b>.",
          "You multiply by expanding, using the rule <i>i</i><sup>2</sup> = −1. Example: (1 + 2<i>i</i>) · (3 − <i>i</i>) = 3 − <i>i</i> + 6<i>i</i> − 2<i>i</i><sup>2</sup> = 3 + 5<i>i</i> + 2 = <b>5 + 5<i>i</i></b>.")
        + P("Kijk wat er met de afstanden gebeurt: |1 + 2<i>i</i>| = √5 ≈ 2,236 en |3 − <i>i</i>| = √10 ≈ 3,162. Het product van die twee is √50 ≈ 7,071, en dat is precies |5 + 5<i>i</i>| = √50. En de hoeken (gemeten vanaf de positieve horizontale as): 1 + 2<i>i</i> staat onder 63,43°, 3 − <i>i</i> onder −18,43°, en 5 + 5<i>i</i> onder 45,00° = 63,43° + (−18,43°).",
            "Look at what happens to the distances: |1 + 2<i>i</i>| = √5 ≈ 2.236 and |3 − <i>i</i>| = √10 ≈ 3.162. Their product is √50 ≈ 7.071, which is exactly |5 + 5<i>i</i>| = √50. And the angles (measured from the positive horizontal axis): 1 + 2<i>i</i> sits at 63.43°, 3 − <i>i</i> at −18.43°, and 5 + 5<i>i</i> at 45.00° = 63.43° + (−18.43°).")
        + P("Dat is de regel: <b>bij vermenigvuldigen worden de absolute waarden vermenigvuldigd en de hoeken opgeteld</b>. Het getal waarmee je vermenigvuldigt, rekt dus uit (of krimpt) en draait. Vermenigvuldigen met <i>i</i> (afstand 1, hoek 90°) is een kwartslag draaien: <i>i</i> · (3 + 4<i>i</i>) = 3<i>i</i> + 4<i>i</i><sup>2</sup> = −4 + 3<i>i</i>.",
            "That is the rule: <b>when multiplying, the absolute values are multiplied and the angles are added</b>. So the number you multiply by stretches (or shrinks) and rotates. Multiplying by <i>i</i> (distance 1, angle 90°) is a quarter turn: <i>i</i> · (3 + 4<i>i</i>) = 3<i>i</i> + 4<i>i</i><sup>2</sup> = −4 + 3<i>i</i>."))
    b += subject(4, "e<sup>it</sup> en machten met een complexe exponent", "e<sup>it</sup> and powers with a complex exponent",
        P("Voor een gewoon getal <i>t</i> is <b>e<sup><i>it</i></sup> = cos <i>t</i> + <i>i</i> sin <i>t</i></b> (de formule van Euler; <i>t</i> in radialen). Dat is het punt op de cirkel met straal 1, onder hoek <i>t</i>. Voorbeelden: e<sup><i>i</i>π</sup> = −1 (een halve draai) en e<sup><i>i</i>π/3</sup> = 0,5 + 0,866<i>i</i>. De absolute waarde is altijd 1, voor elke <i>t</i>. Dit past bij de draairegel: e<sup><i>ia</i></sup> · e<sup><i>ib</i></sup> = e<sup><i>i</i>(<i>a</i>+<i>b</i>)</sup>, hoeken tellen op.",
          "For an ordinary number <i>t</i>, <b>e<sup><i>it</i></sup> = cos <i>t</i> + <i>i</i> sin <i>t</i></b> (Euler's formula; <i>t</i> in radians). That is the point on the circle of radius 1 at angle <i>t</i>. Examples: e<sup><i>i</i>π</sup> = −1 (a half turn) and e<sup><i>i</i>π/3</sup> = 0.5 + 0.866<i>i</i>. The absolute value is always 1, for every <i>t</i>. This fits the rotation rule: e<sup><i>ia</i></sup> · e<sup><i>ib</i></sup> = e<sup><i>i</i>(<i>a</i>+<i>b</i>)</sup>, angles add up.")
        + P("Hiermee kun je <i>n</i><sup>−<i>s</i></sup> begrijpen voor een complexe <i>s</i> = σ + <i>it</i>. Voor een gewone exponent is <i>n</i><sup>−<i>s</i></sup> = e<sup>−<i>s</i> ln <i>n</i></sup>, en die schrijfwijze gebruik je ook voor complexe <i>s</i>. Dan is <i>n</i><sup>−<i>s</i></sup> = <i>n</i><sup>−σ</sup> · e<sup>−<i>it</i> ln <i>n</i></sup>. De eerste factor is een gewoon getal en bepaalt de <b>grootte</b>; de tweede heeft absolute waarde 1 en <b>draait</b> alleen.",
            "With this you can understand <i>n</i><sup>−<i>s</i></sup> for a complex <i>s</i> = σ + <i>it</i>. For an ordinary exponent, <i>n</i><sup>−<i>s</i></sup> = e<sup>−<i>s</i> ln <i>n</i></sup>, and you use that same way of writing for complex <i>s</i>. Then <i>n</i><sup>−<i>s</i></sup> = <i>n</i><sup>−σ</sup> · e<sup>−<i>it</i> ln <i>n</i></sup>. The first factor is an ordinary number and sets the <b>size</b>; the second has absolute value 1 and only <b>rotates</b>.")
        + P("Voorbeeld met <i>n</i> = 2 en <i>s</i> = 2 + 3<i>i</i>: 2<sup>−<i>s</i></sup> = ¼ · (cos(3 ln 2) − <i>i</i> sin(3 ln 2)) = ¼ · (−0,4870 − 0,8734<i>i</i>) = −0,1217 − 0,2184<i>i</i>, met absolute waarde ¼ = 2<sup>−2</sup>. Alleen het reële deel σ bepaalt hoe groot de term is. Dat is de reden dat in P1.3 de voorwaarde 'reëel deel groter dan 1' opduikt.",
            "Example with <i>n</i> = 2 and <i>s</i> = 2 + 3<i>i</i>: 2<sup>−<i>s</i></sup> = ¼ · (cos(3 ln 2) − <i>i</i> sin(3 ln 2)) = ¼ · (−0.4870 − 0.8734<i>i</i>) = −0.1217 − 0.2184<i>i</i>, with absolute value ¼ = 2<sup>−2</sup>. Only the real part σ decides how large the term is. That is why the condition 'real part greater than 1' shows up in P1.3."))
    b += subject(5, "Probeer zelf", "Try it yourself",
        P("Kies twee complexe getallen. De widget toont het product, de absolute waarden en de hoeken (in graden), en tekent de drie pijlen: <b>a</b> (blauw), <b>b</b> (groen) en <b>a · b</b> (rood). Controleer dat |a · b| = |a| · |b| en dat de hoeken optellen (tot een veelvoud van 360°).",
          "Pick two complex numbers. The widget shows the product, the absolute values and the angles (in degrees), and draws the three arrows: <b>a</b> (blue), <b>b</b> (green) and <b>a · b</b> (red). Check that |a · b| = |a| · |b| and that the angles add up (up to a multiple of 360°).")
        + """<div class="figure"><div class="controls">
<label>a = <input type="number" id="ar" value="1" step="0.5" style="width:70px" oninput="cx()"> + <input type="number" id="ai" value="2" step="0.5" style="width:70px" oninput="cx()"> i</label>
<label>b = <input type="number" id="br" value="3" step="0.5" style="width:70px" oninput="cx()"> + <input type="number" id="bi" value="-1" step="0.5" style="width:70px" oninput="cx()"> i</label></div>
<svg id="csvg" viewBox="0 0 360 360" width="360" role="img" aria-label="complex plane"></svg>
<div id="cout"></div></div>"""
        + P("Probeer a = 0 + 1<i>i</i>: het product met b is b, een kwartslag gedraaid. Probeer a = b = 0,6 + 0,8<i>i</i> (absolute waarde 1): a · b blijft op de cirkel met straal 1. Dat is precies hoe de factoren e<sup>−<i>it</i> ln <i>n</i></sup> zich gedragen.",
            "Try a = 0 + 1<i>i</i>: the product with b is b, turned a quarter. Try a = b = 0.6 + 0.8<i>i</i> (absolute value 1): a · b stays on the circle of radius 1. That is exactly how the factors e<sup>−<i>it</i> ln <i>n</i></sup> behave.")
        + P("Hierna komt de zèta-functie zelf: <a href='p1-3.html'>les P1.3</a>.", "Next comes the zeta function itself: <a href='p1-3.html'>lesson P1.3</a>."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat is |3 + 4i|?", "What is |3 + 4i|?", "b",
         [("7", "7"), ("5", "5"), ("25", "25")]),
        ("Wat is i · i?", "What is i · i?", "a",
         [("−1", "−1"), ("1", "1"), ("i", "i")]),
        ("Wat is de absolute waarde van e^(it) voor een gewoon getal t?", "What is the absolute value of e^(it) for an ordinary number t?", "c",
         [("t", "t"), ("0", "0"), ("1", "1")])]))
    js = r"""function T(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
function F(x,d){var s=x.toFixed(d);if(s.indexOf('-')==0&&parseFloat(s)==0)s=s.substring(1);return T(s.replace('.',','),s);}
function cx(){
var ar=parseFloat(document.getElementById('ar').value)||0,ai=parseFloat(document.getElementById('ai').value)||0;
var br=parseFloat(document.getElementById('br').value)||0,bi=parseFloat(document.getElementById('bi').value)||0;
var pr=ar*br-ai*bi,pi=ar*bi+ai*br;
var ma=Math.hypot(ar,ai),mb=Math.hypot(br,bi),mp=Math.hypot(pr,pi);
var d=180/Math.PI,ga=Math.atan2(ai,ar)*d,gb=Math.atan2(bi,br)*d,gp=Math.atan2(pi,pr)*d;
var ext=Math.max(1,ma,mb,mp)*1.15,k=160/ext,o=180;
function X(v){return o+v*k}function Y(v){return o-v*k}
var s='<line x1="10" y1="180" x2="350" y2="180" stroke="currentColor" stroke-opacity=".4"/><line x1="180" y1="10" x2="180" y2="350" stroke="currentColor" stroke-opacity=".4"/>';
s+='<circle cx="180" cy="180" r="'+k+'" fill="none" stroke="currentColor" stroke-opacity=".25" stroke-dasharray="4 4"/>';
function arrow(re,im,c){return '<line x1="180" y1="180" x2="'+X(re)+'" y2="'+Y(im)+'" stroke="'+c+'" stroke-width="3"/><circle cx="'+X(re)+'" cy="'+Y(im)+'" r="5" fill="'+c+'"/>';}
s+=arrow(ar,ai,'#36c')+arrow(br,bi,'#2a8')+arrow(pr,pi,'#d33');
s+='<text x="344" y="196" font-size="11" fill="currentColor">Re</text><text x="186" y="20" font-size="11" fill="currentColor">Im</text>';
document.getElementById('csvg').innerHTML=s;
function z(re,im){return F(re,3)+(im<0?' &minus; ':' + ')+F(Math.abs(im),3)+' i';}
document.getElementById('cout').innerHTML='<table class="nice"><tr><td></td><td>'+T('getal','number')+'</td><td>'+T('absolute waarde','absolute value')+'</td><td>'+T('hoek (graden)','angle (degrees)')+'</td></tr>'
+'<tr><td>a</td><td>'+z(ar,ai)+'</td><td>'+F(ma,4)+'</td><td>'+F(ga,2)+'</td></tr>'
+'<tr><td>b</td><td>'+z(br,bi)+'</td><td>'+F(mb,4)+'</td><td>'+F(gb,2)+'</td></tr>'
+'<tr><td><b>a &middot; b</b></td><td><b>'+z(pr,pi)+'</b></td><td>'+F(mp,4)+'</td><td>'+F(gp,2)+'</td></tr>'
+'<tr><td>|a| &middot; |b|</td><td></td><td>'+F(ma*mb,4)+'</td><td>'+T('hoek a + hoek b = ','angle a + angle b = ')+F(ga+gb,2)+'</td></tr></table>';}
document.addEventListener('DOMContentLoaded',cx);"""
    L["p1-2"] = page("P1.2", "p1-1.html", "p1-3.html",
        ("Complexe getallen in tien minuten", "Complex numbers in ten minutes"),
        ("Het vlak, het getal i, en waarom vermenigvuldigen draaien en uitrekken is.", "The plane, the number i, and why multiplying means rotating and scaling."),
        b, js, end=("Volgende: de zèta-functie", "Next: the zeta function"), status=STD)

    # ------------------------------------------------------------------ P1.3
    b = ""
    b += subject(1, "De som", "The sum",
        P("De <b>zèta-functie</b> is, voor <i>s</i> groter dan 1, de som ζ(<i>s</i>) = 1 + 1/2<sup><i>s</i></sup> + 1/3<sup><i>s</i></sup> + 1/4<sup><i>s</i></sup> + … = Σ 1/<i>n</i><sup><i>s</i></sup>, over alle gehele getallen <i>n</i> = 1, 2, 3, … (ζ is de Griekse letter zèta.) Voor een complexe <i>s</i> = σ + <i>it</i> (les <a href='p1-2.html'>P1.2</a>) is de som hetzelfde, en hij werkt als het reële deel σ groter is dan 1.",
          "The <b>zeta function</b> is, for <i>s</i> greater than 1, the sum ζ(<i>s</i>) = 1 + 1/2<sup><i>s</i></sup> + 1/3<sup><i>s</i></sup> + 1/4<sup><i>s</i></sup> + … = Σ 1/<i>n</i><sup><i>s</i></sup>, over all whole numbers <i>n</i> = 1, 2, 3, … (ζ is the Greek letter zeta.) For a complex <i>s</i> = σ + <i>it</i> (lesson <a href='p1-2.html'>P1.2</a>) the sum is the same, and it works when the real part σ is greater than 1.")
        + P("Voorbeeld <i>s</i> = 2: 1 + 1/4 + 1/9 + 1/16 + … De stukjes worden snel klein. Dit zijn de gedeeltelijke sommen (de eerste <i>N</i> termen), nagerekend:",
            "Example <i>s</i> = 2: 1 + 1/4 + 1/9 + 1/16 + … The pieces get small quickly. These are the partial sums (the first <i>N</i> terms), recomputed:")
        + """<table class="nice"><tr><td><i>N</i></td><td>10</td><td>100</td><td>1 000</td><td>10 000</td></tr>
<tr><td>Σ<sub><i>n</i>≤<i>N</i></sub> 1/<i>n</i><sup>2</sup></td><td>""" + D("1.549768") + "</td><td>" + D("1.634984") + "</td><td>" + D("1.643935") + "</td><td>" + D("1.644834") + """</td></tr>
<tr><td>""" + N("ζ(2) − som", "ζ(2) − sum") + "</td><td>" + D("0.095166") + "</td><td>" + D("0.009950") + "</td><td>" + D("0.000999") + "</td><td>" + D("0.000100") + "</td></tr></table>"
        + P("Het getal waar het naartoe gaat is <b>ζ(2) = π<sup>2</sup>/6 ≈ 1,644934</b> (Euler vond dit rond 1735). Hier is π het getal 3,14159…, anders dan de π(<i>x</i>) uit les P1.1. Ook ζ(4) = π<sup>4</sup>/90 ≈ 1,082323 en ζ(3) ≈ 1,202057. Zie de tabel: elke keer 10 keer zoveel termen geeft ongeveer één decimaal extra.",
            "The number it heads for is <b>ζ(2) = π<sup>2</sup>/6 ≈ 1.644934</b> (Euler found this around 1735). Here π is the number 3.14159…, unlike the π(<i>x</i>) of lesson P1.1. Also ζ(4) = π<sup>4</sup>/90 ≈ 1.082323 and ζ(3) ≈ 1.202057. See the table: each time 10 times as many terms gives about one more decimal."))
    b += subject(2, "Waarom de som een eindig getal geeft", "Why the sum gives a finite number",
        P("Vergelijk met een oppervlakte. De functie 1/<i>x</i><sup><i>s</i></sup> daalt. Het stukje 1/<i>n</i><sup><i>s</i></sup> is dus kleiner dan de oppervlakte onder de kromme tussen <i>n</i> − 1 en <i>n</i> (een rechthoek van breedte 1 en hoogte 1/<i>n</i><sup><i>s</i></sup> past eronder). Alle stukjes vanaf <i>n</i> = 2 samen zijn dus kleiner dan de hele oppervlakte onder de kromme vanaf 1: de oppervlakte van <i>x</i> = 1 tot oneindig is 1/(<i>s</i> − 1).",
          "Compare with an area. The function 1/<i>x</i><sup><i>s</i></sup> decreases. So the piece 1/<i>n</i><sup><i>s</i></sup> is smaller than the area under the curve between <i>n</i> − 1 and <i>n</i> (a rectangle of width 1 and height 1/<i>n</i><sup><i>s</i></sup> fits under it). All pieces from <i>n</i> = 2 on together are therefore smaller than the whole area under the curve from 1: the area from <i>x</i> = 1 to infinity is 1/(<i>s</i> − 1).")
        + P("Dus ζ(<i>s</i>) ≤ 1 + 1/(<i>s</i> − 1) = <i>s</i>/(<i>s</i> − 1). Een som die steeds toeneemt maar onder een vaste grens blijft, heeft een eindig getal als limiet. Aan de andere kant (rechthoeken <i>boven</i> de kromme) geldt ζ(<i>s</i>) ≥ 1/(<i>s</i> − 1). Voor <i>s</i> = 2: ζ(2) ligt tussen 1 en 2, en het echte getal is 1,645.",
            "So ζ(<i>s</i>) ≤ 1 + 1/(<i>s</i> − 1) = <i>s</i>/(<i>s</i> − 1). A sum that keeps growing but stays below a fixed bound has a finite number as its limit. On the other side (rectangles <i>above</i> the curve) ζ(<i>s</i>) ≥ 1/(<i>s</i> − 1). For <i>s</i> = 2: ζ(2) lies between 1 and 2, and the true number is 1.645.")
        + P("Dezelfde vergelijking geeft ook de rest: wat na <i>N</i> termen nog ontbreekt is hooguit <i>N</i><sup>1−<i>s</i></sup>/(<i>s</i> − 1), voor <i>s</i> = 2 dus hooguit 1/<i>N</i>. In de tabel zie je dat: 0,095 ≤ 0,1; 0,00995 ≤ 0,01. Voor complexe <i>s</i> is de absolute waarde van elke term <i>n</i><sup>−σ</sup> (zie P1.2), dus de som convergeert ook daar als σ &gt; 1.",
            "The same comparison also bounds the remainder: what is still missing after <i>N</i> terms is at most <i>N</i><sup>1−<i>s</i></sup>/(<i>s</i> − 1), for <i>s</i> = 2 at most 1/<i>N</i>. You see that in the table: 0.095 ≤ 0.1; 0.00995 ≤ 0.01. For complex <i>s</i> the absolute value of each term is <i>n</i><sup>−σ</sup> (see P1.2), so the sum converges there too when σ &gt; 1."))
    b += subject(3, "Bij s = 1 gaat het mis: de pool", "At s = 1 it goes wrong: the pole",
        P("Neem <i>s</i> = 1: 1 + 1/2 + 1/3 + 1/4 + … Dit is de <b>harmonische reeks</b>, en die convergeert <b>niet</b>. De oppervlakte onder 1/<i>x</i> is ln <i>N</i>, en die wordt onbegrensd groot, zij het zeer langzaam: de som van de eerste <i>N</i> termen is ongeveer ln <i>N</i> + 0,5772 (0,5772… is de constante van Euler).",
          "Take <i>s</i> = 1: 1 + 1/2 + 1/3 + 1/4 + … This is the <b>harmonic series</b>, and it does <b>not</b> converge. The area under 1/<i>x</i> is ln <i>N</i>, which grows without bound, though very slowly: the sum of the first <i>N</i> terms is about ln <i>N</i> + 0.5772 (0.5772… is Euler's constant).")
        + """<table class="nice"><tr><td><i>N</i></td><td>10</td><td>1 000</td><td>1 000 000</td></tr>
<tr><td>1 + 1/2 + … + 1/<i>N</i></td><td>""" + D("2.9290") + "</td><td>" + D("7.4855") + "</td><td>" + D("14.3927") + """</td></tr>
<tr><td>ln <i>N</i> + """ + D("0.5772") + "</td><td>" + D("2.8798") + "</td><td>" + D("7.4850") + "</td><td>" + D("14.3927") + "</td></tr></table>"
        + P("Als <i>s</i> van rechts naar 1 loopt, gaat ζ(<i>s</i>) dus naar oneindig, en wel ongeveer als 1/(<i>s</i> − 1). Gecontroleerd: ζ(1,1) = 10,584, ζ(1,01) = 100,578, ζ(1,001) = 1000,577. Het verschil met 1/(<i>s</i> − 1) is steeds ongeveer 0,577. Zo'n punt waar een functie als 1/(<i>s</i> − 1) oploopt, heet een <b>pool</b>. De zèta-functie heeft één pool, bij <i>s</i> = 1.",
            "So as <i>s</i> approaches 1 from the right, ζ(<i>s</i>) goes to infinity, roughly like 1/(<i>s</i> − 1). Checked: ζ(1.1) = 10.584, ζ(1.01) = 100.578, ζ(1.001) = 1000.577. The difference from 1/(<i>s</i> − 1) is each time about 0.577. Such a point where a function blows up like 1/(<i>s</i> − 1) is called a <b>pole</b>. The zeta function has one pole, at <i>s</i> = 1."))
    b += subject(4, "Het Euler-product: de som over priemgetallen", "The Euler product: the sum over primes",
        P("Nu het mooiste feit van de les: <b>ζ(<i>s</i>) = Π<sub><i>p</i> priem</sub> 1/(1 − <i>p</i><sup>−<i>s</i></sup>)</b>, een product over alle priemgetallen <i>p</i> = 2, 3, 5, 7, … Waarom? Gebruik de meetkundige reeks 1/(1 − <i>x</i>) = 1 + <i>x</i> + <i>x</i><sup>2</sup> + … (voor |<i>x</i>| &lt; 1) met <i>x</i> = <i>p</i><sup>−<i>s</i></sup>:",
          "Now the most beautiful fact of the lesson: <b>ζ(<i>s</i>) = Π<sub><i>p</i> prime</sub> 1/(1 − <i>p</i><sup>−<i>s</i></sup>)</b>, a product over all primes <i>p</i> = 2, 3, 5, 7, … Why? Use the geometric series 1/(1 − <i>x</i>) = 1 + <i>x</i> + <i>x</i><sup>2</sup> + … (for |<i>x</i>| &lt; 1) with <i>x</i> = <i>p</i><sup>−<i>s</i></sup>:")
        + P("1/(1 − 2<sup>−<i>s</i></sup>) = 1 + 1/2<sup><i>s</i></sup> + 1/4<sup><i>s</i></sup> + 1/8<sup><i>s</i></sup> + …  en  1/(1 − 3<sup>−<i>s</i></sup>) = 1 + 1/3<sup><i>s</i></sup> + 1/9<sup><i>s</i></sup> + 1/27<sup><i>s</i></sup> + …",
            "1/(1 − 2<sup>−<i>s</i></sup>) = 1 + 1/2<sup><i>s</i></sup> + 1/4<sup><i>s</i></sup> + 1/8<sup><i>s</i></sup> + …  and  1/(1 − 3<sup>−<i>s</i></sup>) = 1 + 1/3<sup><i>s</i></sup> + 1/9<sup><i>s</i></sup> + 1/27<sup><i>s</i></sup> + …")
        + P("Vermenigvuldig die twee reeksen uit. Je krijgt alle termen 1/(2<sup><i>a</i></sup> · 3<sup><i>b</i></sup>)<sup><i>s</i></sup>, dus 1 + 1/2<sup><i>s</i></sup> + 1/3<sup><i>s</i></sup> + 1/4<sup><i>s</i></sup> + 1/6<sup><i>s</i></sup> + 1/8<sup><i>s</i></sup> + 1/9<sup><i>s</i></sup> + 1/12<sup><i>s</i></sup> + …: precies de termen van de getallen die alleen de priemfactoren 2 en 3 hebben, en elk <b>precies één keer</b>. Doe je dit met alle priemgetallen, dan komt elk geheel getal <i>n</i> precies één keer voor, omdat <i>n</i> op precies één manier een product van priemgetallen is (les <a href='p1-1.html'>P1.1</a>). Dat levert de som Σ 1/<i>n</i><sup><i>s</i></sup>. Zonder de unieke ontbinding zou het product ergens een term dubbel tellen of overslaan.",
            "Multiply those two series out. You get all terms 1/(2<sup><i>a</i></sup> · 3<sup><i>b</i></sup>)<sup><i>s</i></sup>, so 1 + 1/2<sup><i>s</i></sup> + 1/3<sup><i>s</i></sup> + 1/4<sup><i>s</i></sup> + 1/6<sup><i>s</i></sup> + 1/8<sup><i>s</i></sup> + 1/9<sup><i>s</i></sup> + 1/12<sup><i>s</i></sup> + …: exactly the terms of the numbers that have only the prime factors 2 and 3, and each <b>exactly once</b>. Do this with all primes, and every whole number <i>n</i> appears exactly once, because <i>n</i> is a product of primes in exactly one way (lesson <a href='p1-1.html'>P1.1</a>). That gives the sum Σ 1/<i>n</i><sup><i>s</i></sup>. Without unique factorization, the product would count some term twice or skip it.")
        + P("Voorbeeld met <i>s</i> = 2. Factor voor 2: 1/(1 − ¼) = 4/3 ≈ 1,3333. Factor voor 3: 1/(1 − 1/9) = 9/8. Product tot nu toe: 4/3 · 9/8 = 3/2 = 1,5. Voor 5: · 25/24 geeft 1,5625; voor 7: · 49/48 geeft 1,5951. Over alle priemgetallen tot 100 komt het product op 1,6419, tot 1000 op 1,6447, en de limiet is ζ(2) = 1,6449. Zo vertelt de som over de <i>getallen</i> hetzelfde als het product over de <i>priemgetallen</i>. Dat is waarom de zèta-functie iets weet over priemgetallen.",
            "Example with <i>s</i> = 2. Factor for 2: 1/(1 − ¼) = 4/3 ≈ 1.3333. Factor for 3: 1/(1 − 1/9) = 9/8. Product so far: 4/3 · 9/8 = 3/2 = 1.5. For 5: · 25/24 gives 1.5625; for 7: · 49/48 gives 1.5951. Over all primes up to 100 the product reaches 1.6419, up to 1000 it reaches 1.6447, and the limit is ζ(2) = 1.6449. So the sum over the <i>numbers</i> says the same as the product over the <i>primes</i>. That is why the zeta function knows something about primes.")
        + P("Een bijzaak (Eulers idee, geen volledig bewijs): bij <i>s</i> = 1 is de som de divergente harmonische reeks. Waren er maar eindig veel priemgetallen, dan was het product een eindig product van gewone getallen 1/(1 − 1/<i>p</i>), en dus eindig. Dat strookt niet met de pool, dus er zijn oneindig veel priemgetallen.",
            "A side remark (Euler's idea, not a complete proof): at <i>s</i> = 1 the sum is the divergent harmonic series. If there were only finitely many primes, the product would be a finite product of ordinary numbers 1/(1 − 1/<i>p</i>), hence finite. That does not match the pole, so there are infinitely many primes."))
    b += subject(5, "Zelf vergelijken: som tegen product", "Compare for yourself: sum versus product",
        P("Kies een reële <i>s</i> en een grens <i>N</i>. De widget rekent de som over alle <i>n</i> ≤ <i>N</i> uit, het product over alle priemgetallen ≤ <i>N</i>, en vergelijkt ze met de echte waarde van ζ(<i>s</i>). (De echte waarde is berekend met een staartcorrectie op een nauwkeurige reeks; dat hoef je niet te volgen.) Let op <i>s</i> = 1,1: dan convergeert alles heel langzaam, omdat je dicht bij de pool zit.",
          "Pick a real <i>s</i> and a bound <i>N</i>. The widget computes the sum over all <i>n</i> ≤ <i>N</i>, the product over all primes ≤ <i>N</i>, and compares them with the true value of ζ(<i>s</i>). (The true value is computed with a tail correction on an accurate series; you need not follow that.) Watch <i>s</i> = 1.1: everything converges very slowly there, because you are close to the pole.")
        + """<div class="figure"><div class="controls">
<label>s <select id="zs" onchange="zt()"><option value="1.1">1.1</option><option value="1.5">1.5</option><option value="2" selected>2</option><option value="3">3</option><option value="4">4</option></select></label>
<label>N <select id="zn" onchange="zt()"><option>10</option><option selected>100</option><option>1000</option><option>10000</option></select></label></div>
<div id="zout"></div></div>"""
        + P("Zie dat som en product steeds <i>onder</i> ζ(<i>s</i>) blijven, allebei naar dezelfde waarde gaan, en dat het product bij dezelfde <i>N</i> dichterbij komt. Voor <i>s</i> = 4 zijn beide bij <i>N</i> = 100 al op zes decimalen gelijk aan ζ(4) = 1,082323. Op naar het gebied waar de som niet meer werkt: <a href='p1-4.html'>les P1.4</a>.",
            "See that sum and product both stay <i>below</i> ζ(<i>s</i>), both head for the same value, and that the product gets closer at the same <i>N</i>. For <i>s</i> = 4 both agree with ζ(4) = 1.082323 to six decimals already at <i>N</i> = 100. On to the region where the sum no longer works: <a href='p1-4.html'>lesson P1.4</a>."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Voor welke s werkt de som Σ 1/n^s als het getal ζ(s)?", "For which s does the sum Σ 1/n^s work as the number ζ(s)?", "c",
         [("voor elke s", "for every s"), ("alleen voor s = 1", "only for s = 1"), ("als het reële deel van s groter is dan 1", "when the real part of s is greater than 1")]),
        ("Waarom komt elk getal n precies één keer voor als je het Euler-product uitvermenigvuldigt?", "Why does every number n appear exactly once when you multiply out the Euler product?", "a",
         [("omdat n op precies één manier een product van priemgetallen is", "because n is a product of primes in exactly one way"), ("omdat alle priemgetallen oneven zijn", "because all primes are odd"), ("omdat de som begint bij 1", "because the sum starts at 1")]),
        ("Wat gebeurt er met ζ(s) als s van rechts naar 1 gaat?", "What happens to ζ(s) as s approaches 1 from the right?", "b",
         [("het gaat naar 0", "it goes to 0"), ("het wordt onbegrensd groot, ongeveer 1/(s − 1)", "it grows without bound, roughly 1/(s − 1)"), ("het blijft ongeveer 1,645", "it stays about 1.645")])]))
    js = r"""function T(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
function F(x,d){var s=x.toFixed(d);return T(s.replace('.',','),s);}
function zref(s){var M=1000,t=0,n;for(n=1;n<M;n++)t+=Math.pow(n,-s);
t+=Math.pow(M,1-s)/(s-1)+0.5*Math.pow(M,-s)+s*Math.pow(M,-s-1)/12-s*(s+1)*(s+2)*Math.pow(M,-s-3)/720;return t;}
function zt(){var s=parseFloat(document.getElementById('zs').value),N=parseInt(document.getElementById('zn').value,10);
var sum=0,n,pr=1,sv=new Uint8Array(N+1),j;
for(n=N;n>=1;n--)sum+=Math.pow(n,-s);
for(n=2;n<=N;n++){if(!sv[n]){pr*=1/(1-Math.pow(n,-s));for(j=n*n;j<=N;j+=n)sv[j]=1;}}
var z=zref(s);
document.getElementById('zout').innerHTML='<table class="nice">'
+'<tr><td>'+T('som over n &le; N','sum over n &le; N')+'</td><td><b>'+F(sum,6)+'</b></td><td>'+T('verschil met &zeta;(s): ','difference from &zeta;(s): ')+F(sum-z,6)+'</td></tr>'
+'<tr><td>'+T('product over priemgetallen p &le; N','product over primes p &le; N')+'</td><td><b>'+F(pr,6)+'</b></td><td>'+T('verschil met &zeta;(s): ','difference from &zeta;(s): ')+F(pr-z,6)+'</td></tr>'
+'<tr><td>&zeta;(s)</td><td><b>'+F(z,6)+'</b></td><td>1/(s&minus;1) = '+F(1/(s-1),4)+'</td></tr></table>';}
document.addEventListener('DOMContentLoaded',zt);"""
    L["p1-3"] = page("P1.3", "p1-2.html", "p1-4.html",
        ("De zèta-functie", "The zeta function"),
        ("Een som over alle getallen die ook een product over alle priemgetallen is.", "A sum over all numbers that is also a product over all primes."),
        b, js, end=("Volgende: voortzetting en nulpunten", "Next: continuation and zeros"), status=STD)

    # ------------------------------------------------------------------ P1.4
    b = ""
    b += subject(1, "Een functie voortzetten: het voorbeeld 1/(1 − x)", "Continuing a function: the example 1/(1 − x)",
        P("In les P1.3 werkt de som Σ 1/<i>n</i><sup><i>s</i></sup> alleen als het reële deel van <i>s</i> groter is dan 1. Maar de nulpunten waar het om gaat, liggen daarbuiten. Hoe kan een functie daar toch een waarde hebben? Eerst een kleiner voorbeeld.",
          "In lesson P1.3 the sum Σ 1/<i>n</i><sup><i>s</i></sup> only works when the real part of <i>s</i> is greater than 1. But the zeros we care about lie outside that region. How can a function still have a value there? First a smaller example.")
        + P("De meetkundige reeks 1 + <i>x</i> + <i>x</i><sup>2</sup> + <i>x</i><sup>3</sup> + … is gelijk aan 1/(1 − <i>x</i>), maar alleen voor |<i>x</i>| &lt; 1. Voor <i>x</i> = ½: 1 + 0,5 + 0,25 + … = 2 = 1/(1 − 0,5). Voor <i>x</i> = 2 explodeert de som (1 + 2 + 4 + 8 + …), maar de <b>formule</b> 1/(1 − <i>x</i>) heeft een prima waarde: 1/(1 − 2) = −1. De formule is dezelfde functie, ook buiten het gebied waar de reeks werkt. Alleen bij <i>x</i> = 1 gaat de formule echt mis: een pool.",
            "The geometric series 1 + <i>x</i> + <i>x</i><sup>2</sup> + <i>x</i><sup>3</sup> + … equals 1/(1 − <i>x</i>), but only for |<i>x</i>| &lt; 1. For <i>x</i> = ½: 1 + 0.5 + 0.25 + … = 2 = 1/(1 − 0.5). For <i>x</i> = 2 the sum explodes (1 + 2 + 4 + 8 + …), but the <b>formula</b> 1/(1 − <i>x</i>) has a perfectly good value: 1/(1 − 2) = −1. The formula is the same function, also outside the region where the series works. Only at <i>x</i> = 1 does the formula really fail: a pole.")
        + P("Dit heet <b>analytische voortzetting</b>: je zet een functie die in een gebied met een som is gedefinieerd, voort naar een groter gebied. Een eerlijke waarschuwing: 1 + 2 + 4 + 8 + … = −1 is <b>niet</b> een som die je kunt uitrekenen. De waarde −1 hoort bij de voortgezette functie, niet bij het optellen. Een stelling uit de complexe analyse zegt dat zo'n voortzetting, als ze bestaat, <b>uniek</b> is (voor functies die in de complexe zin differentieerbaar zijn). Er is dus geen keuze.",
            "This is called <b>analytic continuation</b>: you extend a function defined by a sum in one region to a larger region. An honest warning: 1 + 2 + 4 + 8 + … = −1 is <b>not</b> a sum you can compute. The value −1 belongs to the continued function, not to the adding. A theorem of complex analysis says such a continuation, if it exists, is <b>unique</b> (for functions that are differentiable in the complex sense). So there is no choice."))
    b += subject(2, "De zèta-functie voortzetten", "Continuing the zeta function",
        P("Er zijn veel manieren om ζ voort te zetten. Een korte: de <b>alternerende</b> som η(<i>s</i>) = 1 − 1/2<sup><i>s</i></sup> + 1/3<sup><i>s</i></sup> − 1/4<sup><i>s</i></sup> + … (η is de Griekse letter eta). Door het plusminus-teken heen blijft die convergeren voor reëel deel van <i>s</i> groter dan 0, zij het langzaam. Hoe hangt η met ζ samen? Trek van ζ(<i>s</i>) tweemaal alle even termen af:",
          "There are many ways to continue ζ. A short one: the <b>alternating</b> sum η(<i>s</i>) = 1 − 1/2<sup><i>s</i></sup> + 1/3<sup><i>s</i></sup> − 1/4<sup><i>s</i></sup> + … (η is the Greek letter eta). Thanks to the plus-minus signs it keeps converging for real part of <i>s</i> greater than 0, though slowly. How is η related to ζ? Subtract from ζ(<i>s</i>) twice all the even terms:")
        + P("ζ(<i>s</i>) − 2 · (1/2<sup><i>s</i></sup> + 1/4<sup><i>s</i></sup> + 1/6<sup><i>s</i></sup> + …) = 1 − 1/2<sup><i>s</i></sup> + 1/3<sup><i>s</i></sup> − … = η(<i>s</i>). De som tussen haakjes is 2<sup>−<i>s</i></sup> · ζ(<i>s</i>). Dus η(<i>s</i>) = (1 − 2<sup>1−<i>s</i></sup>) · ζ(<i>s</i>), en daarmee <b>ζ(<i>s</i>) = η(<i>s</i>) / (1 − 2<sup>1−<i>s</i></sup>)</b>. Die rechterkant heeft ook een waarde voor 0 &lt; reëel deel &le; 1. (In enkele losse punten 1 + 2π<i>ik</i>/ln 2 met <i>k</i> ≠ 0 is de noemer 0; daar is ζ gewoon goed gedefinieerd, via een andere weg.)",
            "ζ(<i>s</i>) − 2 · (1/2<sup><i>s</i></sup> + 1/4<sup><i>s</i></sup> + 1/6<sup><i>s</i></sup> + …) = 1 − 1/2<sup><i>s</i></sup> + 1/3<sup><i>s</i></sup> − … = η(<i>s</i>). The sum in brackets is 2<sup>−<i>s</i></sup> · ζ(<i>s</i>). So η(<i>s</i>) = (1 − 2<sup>1−<i>s</i></sup>) · ζ(<i>s</i>), and therefore <b>ζ(<i>s</i>) = η(<i>s</i>) / (1 − 2<sup>1−<i>s</i></sup>)</b>. That right-hand side also has a value for 0 &lt; real part &le; 1. (At a few isolated points 1 + 2π<i>ik</i>/ln 2 with <i>k</i> ≠ 0 the denominator is 0; there ζ is perfectly well defined, by another route.)")
        + P("Voorbeeld <i>s</i> = ½: η(½) = 1 − 1/√2 + 1/√3 − … ≈ 0,6049 (nagerekend), en 1 − 2<sup>1/2</sup> ≈ −0,4142. Dus ζ(½) = 0,6049 / (−0,4142) ≈ <b>−1,4604</b>. Een negatief getal, terwijl de 'som' 1 + 1/√2 + 1/√3 + … alleen positieve termen heeft: de som is daar niet meer de functie. Bij <i>s</i> = 1 is η(1) = ln 2 en 1 − 2<sup>1−<i>s</i></sup> ≈ (<i>s</i> − 1) · ln 2, dus ζ(<i>s</i>) ≈ 1/(<i>s</i> − 1): de pool uit P1.3 komt er vanzelf uit. Verder is er geen pool.",
            "Example <i>s</i> = ½: η(½) = 1 − 1/√2 + 1/√3 − … ≈ 0.6049 (recomputed), and 1 − 2<sup>1/2</sup> ≈ −0.4142. So ζ(½) = 0.6049 / (−0.4142) ≈ <b>−1.4604</b>. A negative number, while the 'sum' 1 + 1/√2 + 1/√3 + … has only positive terms: there the sum is no longer the function. At <i>s</i> = 1, η(1) = ln 2 and 1 − 2<sup>1−<i>s</i></sup> ≈ (<i>s</i> − 1) · ln 2, so ζ(<i>s</i>) ≈ 1/(<i>s</i> − 1): the pole from P1.3 falls out by itself. There is no other pole."))
    b += subject(3, "Wat de voortzetting oplevert", "What the continuation gives",
        P("De zèta-functie is zo gedefinieerd voor <b>alle</b> complexe <i>s</i> behalve <i>s</i> = 1. Enkele waarden (nagerekend): ζ(0) = −½, ζ(−1) = −1/12, ζ(−2) = 0, ζ(−3) = 1/120, ζ(−4) = 0. Let op: ζ(−1) = −1/12 betekent <b>niet</b> dat 1 + 2 + 3 + … = −1/12. Die som divergeert gewoon; de waarde −1/12 hoort bij de voortgezette functie, net als −1 bij 1/(1 − <i>x</i>) in <i>x</i> = 2.",
          "The zeta function is thus defined for <b>all</b> complex <i>s</i> except <i>s</i> = 1. Some values (recomputed): ζ(0) = −½, ζ(−1) = −1/12, ζ(−2) = 0, ζ(−3) = 1/120, ζ(−4) = 0. Note: ζ(−1) = −1/12 does <b>not</b> mean 1 + 2 + 3 + … = −1/12. That sum simply diverges; the value −1/12 belongs to the continued function, just like −1 belongs to 1/(1 − <i>x</i>) at <i>x</i> = 2.")
        + P("De nullen bij −2, −4, −6, … heten de <b>triviale nulpunten</b>. Ze komen uit een sinusfactor in de functionaalvergelijking (zie hierna) en zijn al lang goed begrepen. Het gaat in de Riemann-hypothese om de <b>niet-triviale nulpunten</b>: alle andere.",
            "The zeros at −2, −4, −6, … are called the <b>trivial zeros</b>. They come from a sine factor in the functional equation (see below) and have long been well understood. The Riemann hypothesis is about the <b>nontrivial zeros</b>: all the others."))
    b += subject(4, "De kritieke strook en de functionaalvergelijking", "The critical strip and the functional equation",
        P("Waar kunnen die andere nulpunten zitten? Voor reëel deel groter dan 1 zijn er geen: het Euler-product (P1.3) is een product van factoren die niet 0 zijn en dat convergeert naar iets dat niet 0 is. Ook op de lijn reëel deel = 1 zijn er geen; dat is precies de moeilijke stap achter de priemgetalstelling van P1.1. Links van 0 zijn er alleen de triviale nulpunten. De niet-triviale nulpunten liggen dus in de <b>kritieke strook</b> 0 &lt; reëel deel &lt; 1.",
          "Where can those other zeros be? For real part greater than 1 there are none: the Euler product (P1.3) is a product of factors that are not 0 and it converges to something that is not 0. There are also none on the line real part = 1; that is exactly the hard step behind the prime number theorem of P1.1. Left of 0 there are only the trivial zeros. So the nontrivial zeros lie in the <b>critical strip</b> 0 &lt; real part &lt; 1.")
        + P("Het verband tussen links en rechts is de <b>functionaalvergelijking</b> (hier alleen genoemd, niet bewezen): <b>ζ(<i>s</i>) = 2<sup><i>s</i></sup> π<sup><i>s</i>−1</sup> sin(π<i>s</i>/2) Γ(1 − <i>s</i>) ζ(1 − <i>s</i>)</b>. Hierin is Γ de gammafunctie, de uitbreiding van de faculteit (Γ(<i>n</i>) = (<i>n</i> − 1)!). Ik heb dit voor <i>s</i> = 0,3 + 2<i>i</i> numeriek nagerekend: links en rechts zijn allebei 0,385310 − 0,282528<i>i</i>.",
            "The link between left and right is the <b>functional equation</b> (only stated here, not proved): <b>ζ(<i>s</i>) = 2<sup><i>s</i></sup> π<sup><i>s</i>−1</sup> sin(π<i>s</i>/2) Γ(1 − <i>s</i>) ζ(1 − <i>s</i>)</b>. Here Γ is the gamma function, the extension of the factorial (Γ(<i>n</i>) = (<i>n</i> − 1)!). I checked this numerically for <i>s</i> = 0.3 + 2<i>i</i>: left and right are both 0.385310 − 0.282528<i>i</i>.")
        + P("Gevolg: ligt <i>s</i> in de strook en is ζ(<i>s</i>) = 0, dan ook ζ(1 − <i>s</i>) = 0: de nulpunten liggen <b>spiegelbeeldig rond de lijn reëel deel = ½</b>. Ook geldt dat het complex geconjugeerde punt (spiegeling in de horizontale as) een nulpunt is. Een nulpunt buiten de lijn komt dus altijd in viertallen voor; op de lijn zijn het paren ½ ± <i>it</i>. Dit is dezelfde spiegel als in <a href='l1-2.html'>les 1.2</a>.",
            "Consequence: if <i>s</i> is in the strip and ζ(<i>s</i>) = 0, then also ζ(1 − <i>s</i>) = 0: the zeros lie <b>mirrored around the line real part = ½</b>. Also the complex conjugate point (mirrored in the horizontal axis) is a zero. So a zero off the line always comes in fours; on the line they are pairs ½ ± <i>it</i>. This is the same mirror as in <a href='l1-2.html'>lesson 1.2</a>."))
    b += subject(5, "De eerste niet-triviale nulpunten", "The first nontrivial zeros",
        P("De nulpunten met het kleinste positieve imaginaire deel zijn, met 30 cijfers uitgerekend met de Python-bibliotheek mpmath (hier afgerond op 6 decimalen). Bij elk ervan is |ζ| kleiner dan 10<sup>−29</sup>, dus nul binnen de rekenfout:",
          "The zeros with smallest positive imaginary part, computed to 30 digits with the Python library mpmath (rounded here to 6 decimals). At each of them |ζ| is below 10<sup>−29</sup>, so zero within rounding error:")
        + """<table class="nice"><tr><td>#</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td></tr>
<tr><td><i>t</i></td><td>""" + "</td><td>".join(D(v) for v in ["14.134725", "21.022040", "25.010858", "30.424876", "32.935062", "37.586178", "40.918719"]) + """</td></tr></table>"""
        + P("Het eerste nulpunt is dus ½ + 14,134725<i>i</i>, het tweede ½ + 21,022040<i>i</i>, het derde ½ + 25,010858<i>i</i>. Alle zeven liggen precies op de lijn reëel deel = ½. De spiegelbeelden ½ − 14,134725<i>i</i>, … zijn ook nulpunten.",
            "So the first zero is ½ + 14.134725<i>i</i>, the second ½ + 21.022040<i>i</i>, the third ½ + 25.010858<i>i</i>. All seven lie exactly on the line real part = ½. The mirror images ½ − 14.134725<i>i</i>, … are zeros too.")
        + P("In de widget zie je |ζ(½ + <i>it</i>)| voor <i>t</i> van 0 tot 42, berekend in je browser. De kromme duikt tot (bijna) 0 bij elk van de rode streepjes: dat zijn de zeven nulpunten. Schuif <i>t</i> en lees de waarde af. De kromme raakt 0 niet overal: tussen de nulpunten is |ζ| gewoon groter dan 0.",
            "In the widget you see |ζ(½ + <i>it</i>)| for <i>t</i> from 0 to 42, computed in your browser. The curve dives to (almost) 0 at each of the red marks: those are the seven zeros. Move <i>t</i> and read off the value. The curve does not touch 0 everywhere: between the zeros |ζ| is simply greater than 0.")
        + """<div class="figure"><svg id="zsvg" viewBox="0 0 640 270" width="640" role="img" aria-label="|zeta(1/2+it)|"></svg>
<div class="controls"><label>t <input type="range" id="zt" min="0" max="42" step="0.01" value="14.13" oninput="zr()"> <b id="ztv"></b></label></div>
<div id="zv"></div></div>"""
        + P("Dat de nulpunten op één rechte lijn lijken te liggen is het vermoeden van Riemann; waarom dat ertoe doet, is de volgende les: <a href='p1-5.html'>P1.5</a>.",
            "That the zeros seem to lie on one straight line is Riemann's conjecture; why that matters is the next lesson: <a href='p1-5.html'>P1.5</a>."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat is analytische voortzetting, bij het voorbeeld 1/(1 − x)?", "What is analytic continuation, in the example 1/(1 − x)?", "b",
         [("de reeks 1 + x + x² + … optellen voor x = 2", "adding the series 1 + x + x² + … for x = 2"), ("de formule 1/(1 − x) ook buiten het gebied gebruiken waar de reeks werkt", "using the formula 1/(1 − x) also outside the region where the series works"), ("het getal x iets groter maken", "making the number x a bit larger")]),
        ("Waar liggen de niet-triviale nulpunten van ζ?", "Where do the nontrivial zeros of ζ lie?", "c",
         [("op −2, −4, −6, …", "at −2, −4, −6, …"), ("rechts van de lijn reëel deel = 1", "right of the line real part = 1"), ("in de strook 0 < reëel deel < 1", "in the strip 0 < real part < 1")]),
        ("Wat zegt de functionaalvergelijking over de nulpunten?", "What does the functional equation say about the zeros?", "a",
         [("ze liggen gespiegeld rond de lijn reëel deel = ½", "they lie mirrored around the line real part = ½"), ("ze zijn allemaal reëel", "they are all real"), ("er zijn er maar eindig veel", "there are only finitely many")])]))
    js = r"""function T(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
function F(x,d){var s=x.toFixed(d);return T(s.replace('.',','),s);}
var BK=[1/6,-1/30,1/42,-1/30,5/66,-691/2730],FA=[2,24,720,40320,3628800,479001600];
function zeta(sr,si){
var N=40,k,n,re=0,im=0,L,mg,ph;
for(n=1;n<N;n++){L=Math.log(n);mg=Math.exp(-sr*L);ph=-si*L;re+=mg*Math.cos(ph);im+=mg*Math.sin(ph);}
L=Math.log(N);
// N^(1-s)/(s-1)
mg=Math.exp((1-sr)*L);ph=-si*L;var ar=mg*Math.cos(ph),ai=mg*Math.sin(ph),dr=sr-1,di=si,q=dr*dr+di*di;
re+=(ar*dr+ai*di)/q;im+=(ai*dr-ar*di)/q;
// N^(-s)
var nr=Math.exp(-sr*L)*Math.cos(-si*L),ni=Math.exp(-sr*L)*Math.sin(-si*L);
re+=0.5*nr;im+=0.5*ni;
// sum B2k/(2k)! * s(s+1)...(s+2k-2) * N^(-s-2k+1)
var pr=sr,pi=si,t,c,x;
for(k=1;k<=6;k++){
  if(k>1){for(var m=2*k-3;m<=2*k-2;m++){x=pr*(sr+m)-pi*si;pi=pr*si+pi*(sr+m);pr=x;}}
  c=BK[k-1]/FA[k-1]*Math.pow(N,-(2*k-1));
  re+=c*(pr*nr-pi*ni);im+=c*(pr*ni+pi*nr);
}
return [re,im];}
var ZS=[14.134725,21.022040,25.010858,30.424876,32.935062,37.586178,40.918719],TT=42,PTS=null,YM=1;
function prep(){PTS=[];var t;for(t=0;t<=TT+1e-9;t+=0.1){var z=zeta(0.5,t);PTS.push([t,Math.hypot(z[0],z[1])]);}
YM=0;for(var i=0;i<PTS.length;i++)if(PTS[i][1]>YM)YM=PTS[i][1];YM=Math.ceil(YM*2)/2;}
function X(t){return 50+t*(570/TT)}function Y(v){return 235-v*(210/YM)}
function zr(){if(!PTS)prep();
var t=parseFloat(document.getElementById('zt').value),z=zeta(0.5,t),m=Math.hypot(z[0],z[1]),i,s='';
s+='<line x1="50" y1="235" x2="620" y2="235" stroke="currentColor" stroke-opacity=".5"/><line x1="50" y1="25" x2="50" y2="235" stroke="currentColor" stroke-opacity=".5"/>';
for(i=0;i<=40;i+=10)s+='<text x="'+X(i)+'" y="252" font-size="11" text-anchor="middle" fill="currentColor">'+i+'</text>';
for(i=0;i<=YM;i+=0.5)s+='<text x="44" y="'+(Y(i)+4)+'" font-size="11" text-anchor="end" fill="currentColor">'+i+'</text>';
for(i=0;i<ZS.length;i++)s+='<line x1="'+X(ZS[i])+'" y1="25" x2="'+X(ZS[i])+'" y2="235" stroke="#d33" stroke-opacity=".5" stroke-dasharray="3 3"/>';
var pts=[];for(i=0;i<PTS.length;i++)pts.push(X(PTS[i][0]).toFixed(1)+','+Y(PTS[i][1]).toFixed(1));
s+='<polyline points="'+pts.join(' ')+'" fill="none" stroke="#36c" stroke-width="2"/>';
s+='<circle cx="'+X(t)+'" cy="'+Y(m)+'" r="5" fill="#2a8"/>';
s+='<text x="330" y="268" font-size="11" text-anchor="middle" fill="currentColor">t</text><text x="8" y="18" font-size="11" fill="currentColor">|\u03b6(1/2 + it)|</text>';
document.getElementById('zsvg').innerHTML=s;
document.getElementById('ztv').innerHTML=F(t,2);
document.getElementById('zv').innerHTML='<table class="nice"><tr><td>&zeta;(1/2 + '+F(t,2)+' i)</td><td>'+F(z[0],5)+(z[1]<0?' &minus; ':' + ')+F(Math.abs(z[1]),5)+' i</td><td>'+T('absolute waarde','absolute value')+' '+F(m,5)+'</td></tr></table>';}
document.addEventListener('DOMContentLoaded',zr);"""
    L["p1-4"] = page("P1.4", "p1-3.html", "p1-5.html",
        ("Voortzetting en de nulpunten", "Continuation and the zeros"),
        ("Hoe de zèta-functie buiten het gebied van de som bestaat, en waar haar nulpunten zitten.", "How the zeta function exists outside the region of the sum, and where its zeros are."),
        b, js, end=("Volgende: wat de hypothese zegt", "Next: what the hypothesis says"), status=STD)

    # ------------------------------------------------------------------ P1.5
    b = ""
    b += subject(1, "De uitspraak", "The statement",
        P("De <b>Riemann-hypothese</b> (RH) zegt: <b>elk niet-triviaal nulpunt van de zèta-functie heeft reëel deel precies ½</b>. Met andere woorden: alle nulpunten in de kritieke strook 0 &lt; reëel deel &lt; 1 liggen op de ene lijn ½ + <i>it</i> (les <a href='p1-4.html'>P1.4</a>). De eerste zeven, ½ + 14,134725<i>i</i> en zo verder, doen dat al. De vraag is of het voor <b>alle</b> geldt, oneindig veel.",
          "The <b>Riemann hypothesis</b> (RH) says: <b>every nontrivial zero of the zeta function has real part exactly ½</b>. In other words: all zeros in the critical strip 0 &lt; real part &lt; 1 lie on the one line ½ + <i>it</i> (lesson <a href='p1-4.html'>P1.4</a>). The first seven, ½ + 14.134725<i>i</i> and so on, already do. The question is whether it holds for <b>all</b> of them, infinitely many.")
        + P("Door de spiegel uit P1.4 is dit gelijk aan: <i>er is geen nulpunt met reëel deel groter dan ½</i>. Dat is de vorm waarin het in de Lean-cursus terugkomt (les <a href='l1-2.html'>1.2</a>).",
            "Because of the mirror from P1.4 this equals: <i>there is no zero with real part greater than ½</i>. That is the form in which it returns in the Lean course (lesson <a href='l1-2.html'>1.2</a>)."))
    b += subject(2, "Hoe de nulpunten de priemgetallen sturen", "How the zeros steer the primes",
        P("Tel de priemgetallen met een gewicht: elke priemmacht <i>p</i><sup><i>k</i></sup> ≤ <i>x</i> telt mee met ln <i>p</i>. Dit totaal heet <b>ψ(<i>x</i>)</b> (de functie van Chebyshev). Het volgt π(<i>x</i>) nauw: ψ(<i>x</i>) is ongeveer <i>x</i>, de priemgetalstelling in een andere vorm. Riemann ontdekte, en von Mangoldt bewees, een exacte formule (voor <i>x</i> die geen priemmacht is):",
          "Count the primes with a weight: every prime power <i>p</i><sup><i>k</i></sup> ≤ <i>x</i> counts with ln <i>p</i>. This total is called <b>ψ(<i>x</i>)</b> (Chebyshev's function). It follows π(<i>x</i>) closely: ψ(<i>x</i>) is about <i>x</i>, the prime number theorem in another form. Riemann discovered, and von Mangoldt proved, an exact formula (for <i>x</i> that is not a prime power):")
        + P("<b>ψ(<i>x</i>) = <i>x</i> − Σ<sub>ρ</sub> <i>x</i><sup>ρ</sup>/ρ − ln(2π) − ½ ln(1 − <i>x</i><sup>−2</sup>)</b>, waarbij ρ alle niet-triviale nulpunten doorloopt (een nulpunt en zijn geconjugeerde als paar, op volgorde van grootte).",
            "<b>ψ(<i>x</i>) = <i>x</i> − Σ<sub>ρ</sub> <i>x</i><sup>ρ</sup>/ρ − ln(2π) − ½ ln(1 − <i>x</i><sup>−2</sup>)</b>, where ρ runs over all nontrivial zeros (a zero and its conjugate as a pair, in order of size).")
        + P("In woorden: het hoofdgedeelte is <i>x</i>. Daarbovenop komt van <b>elk nulpunt een golfje</b>. Schrijf ρ = ½ + <i>i</i>γ. Dan is <i>x</i><sup>ρ</sup> = √<i>x</i> · e<sup><i>i</i>γ ln <i>x</i></sup>: een draaiende factor met absolute waarde √<i>x</i> (P1.2). Het paar ρ en geconjugeerde geeft 2√<i>x</i> · cos(γ ln <i>x</i> − hoek van ρ) / |ρ|, een golf in ln <i>x</i> met 'toonhoogte' γ. De priemgetallen klinken dus als een akkoord, waarvan de tonen de nulpunten zijn (denk aan de vergelijking in <a href='l1-3.html'>les 1.3</a>). De twee laatste termen zijn kleine correcties.",
            "In words: the main part is <i>x</i>. On top of that comes <b>a small wave from every zero</b>. Write ρ = ½ + <i>i</i>γ. Then <i>x</i><sup>ρ</sup> = √<i>x</i> · e<sup><i>i</i>γ ln <i>x</i></sup>: a rotating factor with absolute value √<i>x</i> (P1.2). The pair ρ and its conjugate gives 2√<i>x</i> · cos(γ ln <i>x</i> − angle of ρ) / |ρ|, a wave in ln <i>x</i> with 'pitch' γ. So the primes sound like a chord whose tones are the zeros (think of the comparison in <a href='l1-3.html'>lesson 1.3</a>). The last two terms are small corrections.")
        + P("Uitgerekend voor <i>x</i> = 93: de echte ψ(93) = 89,4706. De formule met de eerste <i>k</i> nulpunten (en hun geconjugeerden):",
            "Worked out for <i>x</i> = 93: the true ψ(93) = 89.4706. The formula with the first <i>k</i> zeros (and their conjugates):")
        + """<table class="nice"><tr><td><i>k</i></td><td>0</td><td>1</td><td>5</td><td>10</td><td>30</td><td>100</td></tr>
<tr><td>""" + N("formule", "formula") + "</td><td>" + "</td><td>".join(D(v) for v in ["91.1622", "89.8595", "89.6184", "89.3992", "89.0818", "89.5149"]) + """</td></tr></table>"""
        + P("Met <i>k</i> = 0 zit je er 1,69 naast; met meer nulpunten komt de formule dichterbij, maar niet netjes stap voor stap (bij <i>k</i> = 30 is de fout 0,39, bij <i>k</i> = 10 slechts 0,07). Dat is normaal: ψ is een trapfunctie met sprongen, en golven benaderen sprongen langzaam. Probeer het zelf met de eerste 30 nulpunten:",
            "With <i>k</i> = 0 you are off by 1.69; with more zeros the formula comes closer, but not neatly step by step (at <i>k</i> = 30 the error is 0.39, at <i>k</i> = 10 only 0.07). That is normal: ψ is a step function with jumps, and waves approximate jumps slowly. Try it yourself with the first 30 zeros:")
        + """<div class="figure"><div class="controls">
<label>x <input type="range" id="fx" min="20" max="120" step="0.5" value="93" oninput="ex()"> <b id="fxv"></b></label>
<label>k <input type="range" id="fk" min="0" max="30" step="1" value="5" oninput="ex()"> <b id="fkv"></b></label></div>
<div id="fout"></div></div>"""
        + P("Zet <i>x</i> op een priemgetal of priemmacht (bijvoorbeeld 97): daar springt ψ, en de formule geeft het midden van de sprong. De widget houdt daar rekening mee.",
            "Set <i>x</i> to a prime or prime power (for example 97): ψ jumps there, and the formula gives the middle of the jump. The widget accounts for that."))
    b += subject(3, "Waarom reëel deel ½ een fout van ongeveer √x betekent", "Why real part ½ means an error of about √x",
        P("Ieder golfje heeft grootte <i>x</i><sup>β</sup>/|ρ|, waarbij β het reële deel van het nulpunt is, want |<i>x</i><sup>ρ</sup>| = <i>x</i><sup>β</sup> (P1.2). Staan alle nulpunten op β = ½, dan is elk golfje hoogstens √<i>x</i> / |ρ|. Opgeteld over alle nulpunten geeft dat een fout van ongeveer √<i>x</i> (met logaritmische factoren). Precies: onder RH geldt ψ(<i>x</i>) − <i>x</i> = O(√<i>x</i> · (ln <i>x</i>)<sup>2</sup>), een bekende stelling die aan von Koch wordt toegeschreven. Gelijkwaardig: RH is waar precies dan als voor elke ε &gt; 0 de fout π(<i>x</i>) − Li(<i>x</i>) hoogstens ongeveer <i>x</i><sup>½+ε</sup> is.",
          "Each wave has size <i>x</i><sup>β</sup>/|ρ|, where β is the real part of the zero, since |<i>x</i><sup>ρ</sup>| = <i>x</i><sup>β</sup> (P1.2). If all zeros have β = ½, each wave is at most √<i>x</i> / |ρ|. Added over all zeros this gives an error of about √<i>x</i> (with logarithmic factors). Precisely: under RH, ψ(<i>x</i>) − <i>x</i> = O(√<i>x</i> · (ln <i>x</i>)<sup>2</sup>), a well-known theorem attributed to von Koch. Equivalently: RH is true exactly when for every ε &gt; 0 the error π(<i>x</i>) − Li(<i>x</i>) is at most about <i>x</i><sup>½+ε</sup>.")
        + P("Vergelijk met de cijfers uit P1.1: bij <i>x</i> = 1 000 000 is π(<i>x</i>) − Li(<i>x</i>) ≈ −128,5, en √<i>x</i> = 1 000. Voor ψ is de fout bij <i>x</i> = 1 000 000 ongeveer −413 (nagerekend), dus ongeveer 0,41 · √<i>x</i>. De grens √<i>x</i> · ln <i>x</i> ≈ 13 816 is ruim.",
            "Compare with the numbers from P1.1: at <i>x</i> = 1,000,000, π(<i>x</i>) − Li(<i>x</i>) ≈ −128.5, and √<i>x</i> = 1,000. For ψ the error at <i>x</i> = 1,000,000 is about −413 (recomputed), so about 0.41 · √<i>x</i>. The bound √<i>x</i> · ln <i>x</i> ≈ 13,816 is generous.")
        + P("Wat als er een nulpunt met β = 0,6 was? Dan zou dat golfje van grootte <i>x</i><sup>0,6</sup> zijn (bij <i>x</i> = 10<sup>6</sup>: 3 981, tegen √<i>x</i> = 1 000). Het is een klassieke stelling dat de fout dan voor willekeurig grote <i>x</i> minstens ongeveer <i>x</i><sup>0,6−ε</sup> wordt, voor elke ε &gt; 0. Eén nulpunt naast de lijn zou de priemgetallen dus aantoonbaar onregelmatiger maken dan RH toestaat. Dat is waarom de lijn ½ zo belangrijk is.",
            "What if there were a zero with β = 0.6? Then that wave would have size <i>x</i><sup>0.6</sup> (at <i>x</i> = 10<sup>6</sup>: 3,981, versus √<i>x</i> = 1,000). It is a classical theorem that the error would then, for arbitrarily large <i>x</i>, become at least about <i>x</i><sup>0.6−ε</sup>, for every ε &gt; 0. So a single zero off the line would provably make the primes more irregular than RH allows. That is why the line ½ is so important."))
    b += subject(4, "Wat is bekend", "What is known",
        P("Eerst wat bewezen is. Er zijn geen nulpunten op of rechts van de lijn reëel deel = 1. Hardy bewees dat oneindig veel nulpunten op de lijn ½ liggen; later is bewezen dat een positief deel van alle nulpunten op de lijn ligt, en volgens Conrey ruim twee vijfde. Maar niet bewezen is dat ze <b>allemaal</b> op de lijn liggen.",
          "First what is proved. There are no zeros on or right of the line real part = 1. Hardy proved that infinitely many zeros lie on the line ½; later it was proved that a positive fraction of all zeros lies on the line, and Conrey showed more than two fifths. But it is not proved that they <b>all</b> lie on the line.")
        + P("Dan wat gemeld is over rekenwerk. Volgens Platt en Trudgian (Bulletin of the London Mathematical Society, 2021, met intervalrekenen) liggen alle niet-triviale nulpunten met imaginair deel tot ongeveer 3 · 10<sup>12</sup> op de lijn, ruim 10<sup>13</sup> nulpunten, een controle die een eerdere grote berekening van Gourdon bevestigt. Ik heb dit niet zelf kunnen narekenen; het is een gemeld resultaat uit hun artikel.",
            "Then what is reported about computation. According to Platt and Trudgian (Bulletin of the London Mathematical Society, 2021, using interval arithmetic) all nontrivial zeros with imaginary part up to about 3 · 10<sup>12</sup> lie on the line, more than 10<sup>13</sup> zeros, a check that confirms an earlier large computation by Gourdon. I could not recompute this myself; it is a reported result from their paper.")
        + P("Dat is sterk bewijs dat RH waar is, maar geen bewijs: een eindige controle sluit niet uit dat een nulpunt buiten de lijn op nog grotere hoogte zit. Bij het getal 10<sup>6</sup> in P1.1 gold hetzelfde: een patroon dat zo lang klopt, kan daarna nog breken.",
            "That is strong evidence that RH is true, but not a proof: a finite check does not rule out a zero off the line at an even greater height. The same held for the number 10<sup>6</sup> in P1.1: a pattern that holds that long may still break afterwards."))
    b += subject(5, "Verder: andere L-functies en het Lean-bewijs", "Further: other L-functions and the Lean proof",
        P("Het Euler-product werkt ook voor varianten. Vervang elke term 1/<i>n</i><sup><i>s</i></sup> door χ(<i>n</i>)/<i>n</i><sup><i>s</i></sup>, waarbij χ een 'teken' is: een regel die elk getal een gewicht geeft op grond van zijn rest bij deling door een vast getal <i>m</i>. Je krijgt een <b>Dirichlet-L-functie</b> <i>L</i>(<i>s</i>, χ). Daarmee tel je priemgetallen in een restklasse, bijvoorbeeld de priemgetallen die op 3 eindigen. De <b>gegeneraliseerde Riemann-hypothese</b> (GRH) zegt hetzelfde over de nulpunten van al die functies. Restklassen en tekens leg ik uit in het volgende blok: <a href='p2-1.html'>les P2.1</a>.",
          "The Euler product also works for variants. Replace each term 1/<i>n</i><sup><i>s</i></sup> by χ(<i>n</i>)/<i>n</i><sup><i>s</i></sup>, where χ is a 'character': a rule that gives every number a weight based on its remainder on division by a fixed number <i>m</i>. You get a <b>Dirichlet L-function</b> <i>L</i>(<i>s</i>, χ). With these you count primes in a residue class, for example the primes ending in 3. The <b>generalised Riemann hypothesis</b> (GRH) says the same about the zeros of all those functions. Remainders and characters are explained in the next block: <a href='p2-1.html'>lesson P2.1</a>.")
        + P("Hier eindigt de voorbereiding. De cursus zelf gaat over een recent gemeld Lean-bewijs van RH en van GRH: <a href='l1-1.html'>het Lean-bewijs begint hier, in les 1.1</a>. Zoals die les eerlijk zegt, is dat bewijs nog niet door vakgenoten beoordeeld. Hoe het idee 'een kleine fout in het priemtelwerk laat geen nulpunt toe' wordt omgezet in een argument, zie je in <a href='l1-3.html'>les 1.3</a>: dat is de omgekeerde richting van wat je hier zag.",
            "This is where the preparation ends. The course itself is about a recently reported Lean proof of RH and of GRH: <a href='l1-1.html'>the Lean proof begins here, in lesson 1.1</a>. As that lesson honestly says, the proof has not yet been refereed. How the idea 'a small error in the prime count leaves no room for a zero' is turned into an argument you see in <a href='l1-3.html'>lesson 1.3</a>: that is the reverse direction of what you saw here."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat zegt de Riemann-hypothese?", "What does the Riemann hypothesis say?", "c",
         [("de zèta-functie heeft geen nulpunten", "the zeta function has no zeros"), ("alle nulpunten zijn reëel", "all zeros are real"), ("elk niet-triviaal nulpunt heeft reëel deel ½", "every nontrivial zero has real part ½")]),
        ("Wat levert één nulpunt ρ = β + iγ op in de formule voor ψ(x)?", "What does one zero ρ = β + iγ contribute to the formula for ψ(x)?", "a",
         [("een golfje van grootte ongeveer x^β", "a wave of size about x^β"), ("een vaste constante", "a fixed constant"), ("niets, alleen priemgetallen tellen mee", "nothing, only primes count")]),
        ("Zijn de nulpunten die tot nu toe gecontroleerd zijn een bewijs van RH?", "Are the zeros checked so far a proof of RH?", "b",
         [("ja, na zoveel nulpunten staat het vast", "yes, after so many zeros it is settled"), ("nee, een eindige controle sluit een nulpunt op grotere hoogte niet uit", "no, a finite check does not rule out a zero at greater height"), ("ja, maar alleen met Lean", "yes, but only with Lean")])]))
    ZJ = "14.134725142,21.022039639,25.01085758,30.424876126,32.935061588,37.586178159,40.918719012,43.327073281,48.005150881,49.773832478,52.970321478,56.446247697,59.347044003,60.831778525,65.112544048,67.079810529,69.546401711,72.067157674,75.704690699,77.144840069,79.33737502,82.910380854,84.735492981,87.425274613,88.809111208,92.491899271,94.651344041,95.870634228,98.831194218,101.317851006"
    js = r"""function T(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
function F(x,d){var s=x.toFixed(d);return T(s.replace('.',','),s);}
var ZR=[""" + ZJ + r"""];
function psi(x){var s=0,p,q,i,n,pr;
for(n=2;n<=x;n++){pr=true;for(i=2;i*i<=n;i++)if(n%i==0){pr=false;break;}
if(!pr)continue;q=n;while(q<=x){s+=Math.log(n)*(q==x?0.5:1);q*=n;}}
return s;}
function approx(x,k){var s=x-Math.log(2*Math.PI)-0.5*Math.log(1-1/(x*x)),j,g,lx=Math.log(x),m=Math.sqrt(x);
for(j=0;j<k;j++){g=ZR[j];
// x^rho/rho with rho=1/2+i g : sqrt(x)*(cos(g lx)+i sin(g lx))/(1/2+i g)
var c=Math.cos(g*lx),sn=Math.sin(g*lx),q=0.25+g*g,re=m*(c*0.5+sn*g)/q;
s-=2*re;}
return s;}
function ex(){var x=parseFloat(document.getElementById('fx').value),k=parseInt(document.getElementById('fk').value,10);
var ps=psi(x),ap=approx(x,k);
document.getElementById('fxv').innerHTML=F(x,1);document.getElementById('fkv').innerHTML=k;
document.getElementById('fout').innerHTML='<table class="nice">'
+'<tr><td>&psi;(x)</td><td><b>'+F(ps,4)+'</b></td></tr>'
+'<tr><td>'+T('formule met k nulpunten','formula with k zeros')+'</td><td><b>'+F(ap,4)+'</b></td></tr>'
+'<tr><td>'+T('verschil','difference')+'</td><td>'+F(ap-ps,4)+'</td></tr>'
+'<tr><td>x</td><td>'+F(x,1)+'</td></tr></table>';}
document.addEventListener('DOMContentLoaded',ex);"""
    L["p1-5"] = page("P1.5", "p1-4.html", "p2-1.html",
        ("Wat de hypothese zegt en waarom ze de priemgetallen stuurt", "What the hypothesis says and why it steers the primes"),
        ("De uitspraak, de golfjes van de nulpunten, en waarom reëel deel ½ een fout van ongeveer √x geeft.", "The statement, the waves of the zeros, and why real part ½ gives an error of about √x."),
        b, js, end=("Volgende: restklassen en tekens", "Next: remainders and characters"), status=STD)

    return L
