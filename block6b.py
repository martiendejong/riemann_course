# -*- coding: utf-8 -*-
"""Block 6, two extra lessons from a popular explainer film about the proof (transcript pasted by Martien on 2026-12-23;
the film's author and channel are not identified, so it is not cited as a source).
6.5 Chebyshev's number C(2n,n) split into a primes part and a rest. Every number in this lesson was recomputed by me
    (exact binomials, sieve, Legendre's formula); the widget runs the same computation in the browser.
6.6 a two-dimensional toy of the sandwich: arrows, area, a ceiling and a floor. The link to the big proof is a reading
    from the film and from lessons 1.4 and 3.3, not a statement of the Lean source.
Left out on purpose: the film's 'two costs in balance' account of the square root (lessons 1.4 and 3.5 had it and it was
corrected, see correcties.html), and its timeline, quotes and dates (not verified against primary sources)."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def status(nl, en):
        return '<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>' + P(nl, en) + '</div>'

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    def ol(*items):
        return "<ol>" + "".join("<li>" + N(a, b) + "</li>" for a, b in items) + "</ol>"

    # ------------------------------------------------------------------ 6.5
    b = ""
    b += subject(1, "Het getal van Chebyshev", "Chebyshev's number",
        P("Neem een getal <i>n</i> en kijk naar <b>C(2<i>n</i>, <i>n</i>) = (2<i>n</i>)! / (<i>n</i>!)²</b>. Elk priemgetal <i>p</i> met <i>n</i> &lt; <i>p</i> ≤ 2<i>n</i> deelt dit getal: <i>p</i> komt één keer voor in de teller (2<i>n</i>)! en niet in de noemer, want <i>p</i> is groter dan <i>n</i>. Dat is het idee van Chebyshev (rond 1850): een getal waarvan je de grootte kunt uitrekenen en dat deelbaar is door al die priemgetallen, zonder dat je er één hoeft te zoeken.",
          "Take a number <i>n</i> and look at <b>C(2<i>n</i>, <i>n</i>) = (2<i>n</i>)! / (<i>n</i>!)²</b>. Every prime <i>p</i> with <i>n</i> &lt; <i>p</i> ≤ 2<i>n</i> divides this number: <i>p</i> occurs once in the numerator (2<i>n</i>)! and not in the denominator, because <i>p</i> is larger than <i>n</i>. That is Chebyshev's idea (around 1850): a number whose size you can compute and that is divisible by all those primes, without your having to find a single one.")
        + P("Klein voorbeeld, <i>n</i> = 10: C(20, 10) = 184 756 = 4 · 46 189, en 46 189 = 11 · 13 · 17 · 19. Dat zijn precies de priemgetallen tussen 10 en 20. Het getal heeft dus twee delen: het <b>priemdeel</b> 46 189 en een <b>rest</b>, hier 4 (= 2 · 2, afkomstig van de kleine getallen onder de 10).",
            "Small example, <i>n</i> = 10: C(20, 10) = 184,756 = 4 · 46,189, and 46,189 = 11 · 13 · 17 · 19. Those are exactly the primes between 10 and 20. So the number has two parts: the <b>primes part</b> 46,189 and a <b>rest</b>, here 4 (= 2 · 2, coming from the small numbers below 10)."))
    b += subject(2, "Een bovengrens zonder te zoeken", "An upper bound without searching",
        P("Hoeveel priemgetallen kunnen er tussen 10 en 20 zitten? Stel dat het er vijf waren. Ze zijn allemaal verschillend en minstens 11, dus hun product is minstens 11 · 12 · 13 · 14 · 15 = 360 360. Maar ze delen allemaal 184 756, en dus is hun product hoogstens 184 756. Tegenspraak: er zijn er <b>hoogstens vier</b>. Er zijn er precies vier.",
          "How many primes can lie between 10 and 20? Suppose there were five. They are all different and at least 11, so their product is at least 11 · 12 · 13 · 14 · 15 = 360,360. But they all divide 184,756, so their product is at most 184,756. Contradiction: there are <b>at most four</b>. There are exactly four.")
        + P("Dit is dezelfde gedachte als in les 6.1, maar nu aan de andere kant. Les 6.1 gaf een ondergrens voor het aantal priemgetallen (het kleinste gemeen veelvoud is groot). Hier komt een <b>bovengrens</b>: een getal van bekende grootte kan niet door te veel grote priemgetallen worden gedeeld. Dat is de kant die het grote bewijs nodig heeft (les 1.3 en 3.13).",
            "This is the same thought as in lesson 6.1, but from the other side. Lesson 6.1 gave a lower bound for the number of primes (the least common multiple is large). Here comes an <b>upper bound</b>: a number of known size cannot be divided by too many large primes. That is the side the big proof needs (lessons 1.3 and 3.13)."))
    b += subject(3, "Ver weg: waar de grens te hoog is", "Far out: where the bound is too high",
        P("Neem <i>n</i> = 1 000 000. Het getal C(2<i>n</i>, <i>n</i>) heeft 602 057 cijfers; dat kun je uitrekenen zonder een enkel priemgetal te kennen. Elk priemgetal boven een miljoen is minstens zeven cijfers groot, dus levert elk priemgetal meer dan zes cijfers (een factor boven 10<sup>6</sup>). Het getal kan dus door minder dan 602 057 / 6 ≈ 100 343 priemgetallen worden gedeeld. In werkelijkheid zijn er 70 435 priemgetallen tussen 1 000 000 en 2 000 000. De grens laat dus ongeveer 29 900 priemgetallen te veel toe, en merkt dat niet.",
          "Take <i>n</i> = 1,000,000. The number C(2<i>n</i>, <i>n</i>) has 602,057 digits; you can work that out without knowing a single prime. Every prime above a million is at least seven digits long, so each prime contributes more than six digits (a factor above 10<sup>6</sup>). So the number can be divided by fewer than 602,057 / 6 ≈ 100,343 primes. In reality there are 70,435 primes between 1,000,000 and 2,000,000. So the bound allows about 29,900 primes too many, and does not notice.")
        + P("Ter vergelijking: de Riemann-hypothese zegt dat het aantal priemgetallen tot op een kleine factor √(2 000 000) ≈ 1 414 nauwkeurig is (les P1.1). De grens van Chebyshev zit er twintig keer naast.",
            "For comparison: the Riemann hypothesis says the number of primes is accurate to within a small factor times √(2,000,000) ≈ 1,414 (lesson P1.1). Chebyshev's bound is off by about twenty times that.")
        + P("Probeer andere waarden van <i>n</i>:", "Try other values of <i>n</i>:")
        + """<div class="figure"><div class="controls"><label>n <select id="cn" onchange="cheb()">
        <option value="10">10</option><option value="100">100</option><option value="1000">1 000</option><option value="10000">10 000</option><option value="100000">100 000</option><option value="1000000" selected>1 000 000</option></select></label></div>
        <div id="cout"></div></div>""")
    b += subject(4, "Het getal heeft twee delen", "The number has two parts",
        P("Waarom zit de grens er zo ver naast? Kijk weer naar het kleine voorbeeld: 184 756 = 46 189 · 4. De 4 heeft niets met de priemgetallen tussen 10 en 20 te maken; ze komt van de kleine getallen. De oude methode weet dat niet: ze laat <b>alle</b> cijfers van het getal beschikbaar voor de priemgetallen.",
          "Why is the bound so far off? Look at the small example again: 184,756 = 46,189 · 4. The 4 has nothing to do with the primes between 10 and 20; it comes from the small numbers. The old method does not know that: it leaves <b>all</b> the digits of the number available to the primes.")
        + P("Bij <i>n</i> = 1 000 000 is dat verschil groot. Het getal heeft ongeveer 602 056,7 cijfers (de tiendelige logaritme). Daarvan zitten ongeveer 434 339,5 in het priemdeel en ongeveer 167 717,3 in de rest. Zou iemand kunnen bewijzen dat de rest minstens 167 000 cijfers beslaat, dan blijven er voor de priemgetallen maar 435 000 cijfers over, en dat geeft een grens van ongeveer 72 400 priemgetallen in plaats van 100 000. De widget hierboven laat voor elke <i>n</i> beide grenzen zien.",
            "At <i>n</i> = 1,000,000 that difference is large. The number has about 602,056.7 digits (the base-10 logarithm). About 434,339.5 of them sit in the primes part and about 167,717.3 in the rest. If someone could prove that the rest takes up at least 167,000 digits, only 435,000 digits would be left for the primes, and that gives a bound of about 72,400 primes instead of 100,000. The widget above shows both bounds for every <i>n</i>.")
        + P("Voor het getal van Chebyshev zelf is er geen onafhankelijke manier om de rest van onderen te begrenzen: de rest bestaat uit de kleine priemgetallen, en die wil je juist niet hoeven kennen. Dat is de zin waarin de methode te grof is. In les 6.6 zie je een getal waarvan de rest wel een ondergrens heeft.",
            "For Chebyshev's own number there is no independent way to bound the rest from below: the rest is made of the small primes, and those are exactly what you do not want to have to know. That is the sense in which the method is too coarse. In lesson 6.6 you see a number whose rest does have a lower bound."))
    b += subject(5, "Wat dit met het grote bewijs te maken heeft", "What this has to do with the big proof",
        P("De gedachte van een uitleg­film over het bewijs is: Chebyshev vroeg alleen hoe groot het hele getal is. Het bewijs van Alpöge vraagt er bovendien <b>hoe groot de rest minstens moet zijn</b>. De priemgetallen krijgen dan alleen wat overblijft, en dat is te weinig voor een te grote stapel. In onze woorden is dat de vloer uit les 1.4: stelling C zegt dat gehele vormen lang zijn.",
          "The thought of an explainer film about the proof is: Chebyshev only asked how big the whole number is. Alpöge's proof also asks <b>how big the rest has to be at least</b>. The primes then get only what is left, and that is too little for too big a pile. In our words that is the floor of lesson 1.4: theorem C says that integral forms are long.")
        + P("Let op: die koppeling is de lezing van de film en van mij, niet een uitspraak van de Lean-bron. De les laat alleen zien dat ‘te veel priemgetallen’ en ‘een rest met een ondergrens’ in het klein al zo samenhangen.",
            "Note: that link is the film's reading and mine, not a statement of the Lean source. The lesson only shows that ‘too many primes’ and ‘a rest with a lower bound’ already fit together like this in miniature.")
        + src("De getallen in deze les heb ik zelf nagerekend: de binomiaalcoëfficiënten exact, het aantal priemgetallen met een zeef, de verdeling in priemdeel en rest met de formule van Legendre. De opbouw volgt een populaire uitlegfilm over het bewijs waarvan ik de maker niet heb kunnen vaststellen; daarom citeer ik hem niet als bron. Chebyshev ‘rond 1850’ is algemene kennis, niet uit een bron gehaald.",
              "I recomputed the numbers in this lesson myself: the binomial coefficients exactly, the number of primes with a sieve, the split into primes part and rest with Legendre's formula. The structure follows a popular explainer film about the proof whose maker I could not identify, so I do not cite it as a source. Chebyshev ‘around 1850’ is general knowledge, not taken from a source."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Waarom kunnen er geen vijf priemgetallen tussen 10 en 20 zitten?", "Why can there not be five primes between 10 and 20?", "c",
         [("omdat 5 zelf een priemgetal is", "because 5 is itself a prime"), ("omdat 184 756 even is", "because 184,756 is even"), ("omdat hun product minstens 360 360 zou zijn en dat is meer dan 184 756", "because their product would be at least 360,360, and that is more than 184,756")]),
        ("Waarom is de grens bij een miljoen te hoog?", "Why is the bound too high at a million?", "a",
         [("hij geeft alle cijfers van het getal aan de priemgetallen, ook die van de rest", "it gives all the digits of the number to the primes, including those of the rest"), ("omdat priemgetallen oneindig veel zijn", "because there are infinitely many primes"), ("omdat 602 057 een priemgetal is", "because 602,057 is a prime")]),
        ("Wat zou een ondergrens voor de rest opleveren?", "What would a lower bound for the rest give?", "b",
         [("niets", "nothing"), ("minder cijfers voor de priemgetallen en dus een scherpere grens", "fewer digits for the primes and so a sharper bound"), ("meer priemgetallen", "more primes")])]))
    js = """function cheb(){var n=parseInt(document.getElementById('cn').value,10),M=2*n;
var s=new Uint8Array(M+1),i,j,tot=0,pp=0,cnt=0;
for(i=2;i<=M;i++){if(!s[i]){for(j=i*i;j<=M;j+=i)s[j]=1;
var v=0,q=i;while(q<=M){v+=Math.floor(M/q)-2*Math.floor(n/q);q*=i;}
var l=Math.log10(i);tot+=v*l;if(i>n){pp+=l;cnt++;}}}
var rest=tot-pp,ln=Math.log10(n),naive=Math.floor(tot/ln),known=Math.floor(pp/ln);
function f(x){return x.toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g,'\\u2009');}
function B(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
function d(x){return x.toFixed(1);}
document.getElementById('cout').innerHTML='<table class="nice">'
+'<tr><td>'+B('log\\u2081\\u2080 C(2n, n) (ongeveer het aantal cijfers)','log\\u2081\\u2080 C(2n, n) (about the number of digits)')+'</td><td>'+d(tot)+'</td></tr>'
+'<tr><td>'+B('waarvan priemdeel','of which primes part')+'</td><td>'+d(pp)+'</td></tr>'
+'<tr><td>'+B('waarvan rest','of which rest')+'</td><td>'+d(rest)+'</td></tr>'
+'<tr><td>'+B('echt aantal priemgetallen tussen n en 2n','real number of primes between n and 2n')+'</td><td><b>'+f(cnt)+'</b></td></tr>'
+'<tr><td>'+B('grens als de rest onbekend is','bound if the rest is unknown')+'</td><td>'+f(naive)+' ('+B('te veel: ','too many: ')+f(naive-cnt)+')</td></tr>'
+'<tr><td>'+B('grens als de rest bekend is','bound if the rest is known')+'</td><td>'+f(known)+' ('+B('te veel: ','too many: ')+f(known-cnt)+')</td></tr></table>';}
document.addEventListener('DOMContentLoaded',cheb);"""
    L["l6-5"] = page("6.5", "l6-4.html", "l6-6.html",
        ("Chebyshev, met een rest", "Chebyshev, with a rest"),
        ("Een getal met bekende grootte dat door alle priemgetallen in een stuk deelbaar is, en waarom de oude grens te hoog is: hij vergeet de rest.", "A number of known size that every prime in a stretch divides, and why the old bound is too high: it forgets the rest."),
        b, js, end=("Volgende: pijlen en oppervlakte", "Next: arrows and area"),
        status=status("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. De rekenvoorbeelden zijn door mij nagerekend; de koppeling met het bewijs van Alpöge is de lezing van een uitlegfilm en van mij, niet van de Lean-bron. Door AI geschreven.",
                      "Not a proof of the Riemann hypothesis, and not checked by a human. The worked examples were recomputed by me; the link to Alpöge's proof is the reading of an explainer film and mine, not the Lean source's. Written by AI."))

    # ------------------------------------------------------------------ 6.6
    b = ""
    b += subject(1, "Twee pijlen en een doos", "Two arrows and a box",
        P("Op ruitjespapier is een pijl twee getallen: hoeveel naar rechts en hoeveel omhoog. Twee pijlen vanuit dezelfde hoek zijn twee zijden van een scheve doos, en die doos heeft een oppervlakte. Voor pijlen (<i>a</i>, <i>b</i>) en (<i>c</i>, <i>d</i>) is dat |<i>a</i><i>d</i> − <i>b</i><i>c</i>|. Voorbeeld: (4, 1) en (1, 3) geven 4 · 3 − 1 · 1 = <b>11</b>. Je kunt het ook zien: een kader van 5 breed en 4 hoog heeft 20 vakjes, en de hoekjes die je wegsnijdt zijn er samen 9.",
          "On graph paper an arrow is two numbers: how far across and how far up. Two arrows from the same corner are two sides of a leaning box, and that box has an area. For arrows (<i>a</i>, <i>b</i>) and (<i>c</i>, <i>d</i>) it is |<i>a</i><i>d</i> − <i>b</i><i>c</i>|. Example: (4, 1) and (1, 3) give 4 · 3 − 1 · 1 = <b>11</b>. You can also see it: a frame 5 wide and 4 high has 20 squares, and the corners you cut away come to 9.")
        + P("Dit is het kleinste geval, met twee pijlen van twee getallen. In het bewijs zijn het er veel meer, van veel meer getallen. Het rekent met dezelfde regels (in onze woorden: het volume van een blok van vormen, les 1.4 en 3.3).",
            "This is the smallest case, with two arrows of two numbers each. In the proof there are many more, with many more numbers. It works by the same rules (in our words: the volume of a block of forms, lessons 1.4 and 3.3)."))
    b += subject(2, "Een priemgetal in de pijlen", "A prime in the arrows",
        P("Stel dat 7 alle vier de getallen deelt: de pijlen zijn (28, 7) en (7, 21), dus zeven keer zo lang als de eerste twee. De doos is zeven keer zo lang in beide richtingen, en dus is de oppervlakte 28 · 21 − 7 · 7 = 539 = <b>49 · 11</b>. Er zijn twee delen: het priemdeel 7 · 7 = 49 en de <b>rest</b> 11, de oppervlakte van de kleine doos nadat je de zevens hebt weggedeeld. Dat is het getal van Chebyshev in het klein: een priemgetal dat de pijlen deelt, deelt ook de oppervlakte, maar dan in het kwadraat.",
          "Suppose 7 divides all four numbers: the arrows are (28, 7) and (7, 21), seven times as long as the first two. The box is seven times as long in both directions, so its area is 28 · 21 − 7 · 7 = 539 = <b>49 · 11</b>. There are two parts: the primes part 7 · 7 = 49 and the <b>rest</b> 11, the area of the small box after the sevens are divided out. That is Chebyshev's number in miniature: a prime that divides the arrows also divides the area, but squared."))
    b += subject(3, "Een vloer voor de rest", "A floor for the rest",
        P("Nu de regel die het getal van Chebyshev miste. Laat de pijlen alleen op punten eindigen die 10 vakjes uit elkaar liggen (alle getallen zijn een tienvoud), en eis dat de pijlen na het wegdelen van de priemgetallen nog steeds zo’n punt raken. Dan is de kleine doos een stel blokjes van 10 bij 10, en haar oppervlakte is een veelvoud van 100. Is ze niet nul, dan is ze minstens <b>100</b>. Dat is de <b>vloer</b> voor de rest.",
          "Now the rule that Chebyshev's number lacked. Let the arrows end only on points that are 10 squares apart (all numbers are a multiple of ten), and demand that the arrows after dividing out the primes still land on such a point. Then the small box is made of blocks of 10 by 10, and its area is a multiple of 100. If it is not zero, it is at least <b>100</b>. That is the <b>floor</b> for the rest.")
        + P("En het <b>plafond</b>: als de pijlen hoogstens 70 lang zijn, is de oppervlakte hoogstens 70 · 70 = 4 900 (een rechte doos is het grootst, een scheve is lager).",
            "And the <b>ceiling</b>: if the arrows are at most 70 long, the area is at most 70 · 70 = 4,900 (a straight box is the largest, a leaning one is lower)."))
    b += subject(4, "De sandwich: wat past er?", "The sandwich: what fits?",
        P("Zet het naast elkaar. Als <i>g</i> het grootste getal is dat alle pijlgetallen deelt, dan is de oppervlakte <i>g</i>² maal de rest. Dus <i>g</i>² · 100 ≤ <i>g</i>² · rest ≤ 4 900, en <i>g</i>² ≤ 49, dus <b><i>g</i> ≤ 7</b>. De 7 past precies. Voeg een priemgetal toe: 3 en 7 samen geven <i>g</i> = 21 en <i>g</i>² = 441, ruim boven 49. De 3 wordt dus <b>gevangen</b>.",
          "Put it side by side. If <i>g</i> is the largest number that divides all arrow numbers, the area is <i>g</i>² times the rest. So <i>g</i>² · 100 ≤ <i>g</i>² · rest ≤ 4,900, and <i>g</i>² ≤ 49, so <b><i>g</i> ≤ 7</b>. The 7 just fits. Add a prime: 3 and 7 together give <i>g</i> = 21 and <i>g</i>² = 441, far above 49. So the 3 is <b>caught</b>.")
        + P("Zonder de vloer had je alleen 4 900 gehad en <i>g</i> ≤ 70: dan was 21 niet opgevallen. De vloer maakt de grens 10 keer scherper. Een voorbeeld dat past: de pijlen (70, 0) en (0, 70), met oppervlakte 4 900 = 49 · 100.",
            "Without the floor you would have had only 4,900 and <i>g</i> ≤ 70: then 21 would have gone unnoticed. The floor makes the bound 10 times sharper. An example that fits: the arrows (70, 0) and (0, 70), with area 4,900 = 49 · 100.")
        + P("Speel zelf met de lengte van de pijlen, de afstand tussen de punten en de priemgetallen. De widget controleert alleen of de grens gehaald wordt, niet of er pijlen met die eigenschappen bestaan.",
            "Play with the length of the arrows, the distance between the points and the primes. The widget only checks whether the bound is met, not whether arrows with those properties exist.")
        + """<div class="figure"><div class="controls">
        <label>"""
        + N("lengte hoogstens", "length at most") + """ <input id="bl" type="number" value="70" min="1" style="width:5em" oninput="box()"></label>
        <label>"""
        + N("afstand tussen punten", "distance between points") + """ <input id="bs" type="number" value="10" min="1" style="width:5em" oninput="box()"></label>
        <span>""" + N("priemgetallen in de pijlen:", "primes in the arrows:") + """ <label><input type="checkbox" class="bp" value="2" onchange="box()"> 2</label>
        <label><input type="checkbox" class="bp" value="3" onchange="box()"> 3</label>
        <label><input type="checkbox" class="bp" value="5" onchange="box()"> 5</label>
        <label><input type="checkbox" class="bp" value="7" checked onchange="box()"> 7</label>
        <label><input type="checkbox" class="bp" value="11" onchange="box()"> 11</label></span></div>
        <div id="bout"></div></div>""")
    b += subject(5, "Wat dit wel en niet zegt over het grote bewijs", "What this does and does not say about the big proof",
        P("In onze woorden uit les 1.4 en 3.3 is het plafond ‘korte vormen geven een klein volume’ (stelling A), de vloer ‘gehele vormen zijn lang’ (stelling C), en het aandeel van de priemgetallen de deelbaarheid. In het bewijs is de ruimte enorm groot en is de vloer een getal dat niemand kan uitschrijven. De vloer zelf is de stap die de film ‘de rest heeft minstens zoveel nodig’ noemt. Dat die stap het moeilijkste en nieuwste is en nog door geen mens is doorgrond, zegt de film; ik heb dat niet kunnen controleren.",
          "In our words from lessons 1.4 and 3.3 the ceiling is ‘short forms give a small volume’ (theorem A), the floor is ‘integral forms are long’ (theorem C), and the primes' share is the divisibility. In the proof the space is enormous and the floor is a number nobody can write out. The floor is the step that the film calls ‘the rest needs at least that much’. That this step is the hardest and newest and has been understood by no human yet is what the film says; I could not check it.")
        + P("Dit speelgoed heeft twee afmetingen. Het laat zien waarom een vloer voor de rest een te veel aan priemgetallen vangt. Het bewijst niets over de echte situatie.",
            "This toy has two dimensions. It shows why a floor for the rest catches a surplus of primes. It proves nothing about the real situation.")
        + src("De uitgewerkte getallen (11, 539 = 49 · 11, 4 900, 441) heb ik zelf nagerekend. De opzet volgt dezelfde uitlegfilm als les 6.5; de toeschrijving van ‘pijlen’ aan het bewijs is de lezing van de film en niet van de bron. Banks (arXiv 2612.09198) legt het bewijs met een rooster van vormen uit; de pijlen zijn de vormen, zoals de film zegt, maar ik heb die toewijzing niet vergeleken met zijn tekst.",
              "I recomputed the worked numbers (11, 539 = 49 · 11, 4,900, 441) myself. The set-up follows the same explainer film as lesson 6.5; reading ‘arrows’ as the proof's objects is the film's reading and not the source's. Banks (arXiv 2612.09198) explains the proof with a lattice of forms; the arrows are the forms, as the film says, but I have not compared that assignment with his text."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat is de oppervlakte van de doos van de pijlen (4, 1) en (1, 3)?", "What is the area of the box of arrows (4, 1) and (1, 3)?", "b",
         [("12", "12"), ("11", "11"), ("13", "13")]),
        ("Als 7 alle pijlgetallen deelt, met welke factor wordt de oppervlakte groter?", "If 7 divides all arrow numbers, by what factor does the area grow?", "c",
         [("7", "7"), ("14", "14"), ("49", "49")]),
        ("Waarom valt de 3 af als de 7 al in de pijlen zit?", "Why is the 3 ruled out when the 7 is already in the arrows?", "a",
         [("omdat 21² = 441 meer is dan de 49 die het plafond en de vloer overlaten", "because 21² = 441 is more than the 49 that the ceiling and the floor leave"), ("omdat 3 geen priemgetal is", "because 3 is not a prime"), ("omdat 7 en 3 geen gemeenschappelijke deler hebben", "because 7 and 3 have no common divisor")])]))
    js = """function box(){var L=parseFloat(document.getElementById('bl').value),s=parseFloat(document.getElementById('bs').value),
bp=document.getElementsByClassName('bp'),g=1,i,list=[];
function B(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
if(!(L>0)||!(s>0)){document.getElementById('bout').innerHTML='';return;}
for(i=0;i<bp.length;i++){if(bp[i].checked){g*=parseInt(bp[i].value,10);list.push(bp[i].value);}}
var area=L*L,floor=s*s,withF=Math.floor(L/s),without=Math.floor(L),g2=g*g;
var okF=g<=L/s,okN=g<=L;
function m(ok){return ok?'\\u2713':'\\u2717';}
document.getElementById('bout').innerHTML='<table class="nice">'
+'<tr><td>'+B('plafond: oppervlakte hoogstens','ceiling: area at most')+'</td><td>'+area+'</td></tr>'
+'<tr><td>'+B('vloer: rest minstens','floor: rest at least')+'</td><td>'+floor+'</td></tr>'
+'<tr><td>g = '+(list.length?list.join(' \\u00b7 '):'1')+'</td><td>g = '+g+', g\\u00b2 = '+g2+'</td></tr>'
+'<tr><td>'+B('met vloer: g \\u2264 L / afstand','with floor: g \\u2264 L / distance')+'</td><td>g \\u2264 '+(L/s).toFixed(2)+' '+m(okF)+'</td></tr>'
+'<tr><td>'+B('zonder vloer: g \\u2264 L','without floor: g \\u2264 L')+'</td><td>g \\u2264 '+L+' '+m(okN)+'</td></tr></table>'
+'<p class="caption">'+(okF?B('Past: er blijft genoeg over voor de rest.','Fits: enough is left for the rest.'):(okN?B('Valt af door de vloer, maar zonder vloer was het niet opgevallen.','Ruled out by the floor, but without the floor it would have gone unnoticed.'):B('Valt ook zonder vloer af.','Ruled out even without the floor.')))+'</p>';}
document.addEventListener('DOMContentLoaded',box);"""
    L["l6-6"] = page("6.6", "l6-5.html", "l7-1.html",
        ("Pijlen en oppervlakte", "Arrows and area"),
        ("De sandwich in twee afmetingen: met een vloer voor de rest valt een priemgetal te veel direct op.", "The sandwich in two dimensions: with a floor for the rest, one prime too many is caught at once."),
        b, js, end=("Volgende: blok 7, afdalen in de drie stellingen", "Next: block 7, descending into the three theorems"),
        status=status("Geen bewijs, en niet door een mens nagekeken. Dit is een speelgoedversie van de sandwich uit les 1.4. Dat de pijlen de vormen van het bewijs voorstellen is de lezing van een uitlegfilm, niet van de Lean-bron. Door AI geschreven.",
                      "Not a proof, and not checked by a human. This is a toy version of the sandwich of lesson 1.4. That the arrows stand for the proof's forms is the reading of an explainer film, not the Lean source's. Written by AI."))
    return L
