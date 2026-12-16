# -*- coding: utf-8 -*-
"""Lesson 3.11: the final assembly, New.grh, followed line by line.
Source: New/Main.lean lines 169-204 and Main.lean (the five final theorems), at the pinned commit 72fead1, read by me.
The lesson follows how the pieces are put together (the choice of epsilon, the larger modulus, the criterion, the bound);
the criterion and the bound themselves are taken as given (lessons 1.3, 2.5 and 3.9). The two small checks in the
widgets (the inequalities for epsilon, and that the class squares to 1) were recomputed by me. Nothing was built."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    status = ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>'
              + P("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Deze les volgt hoe de Lean-tekst de stukken aan elkaar zet in de centrale stelling <code>New.grh</code> (gepinde bron, commit <code>72fead1</code>). Het criterium en de grens voor de priemsom worden als gegeven genomen. De aangehaalde regels staan letterlijk in de bron; de uitleg is mijn lezing en door geen Lean-kenner nagekeken. Door AI geschreven.",
                  "Not a proof of the Riemann hypothesis, and not checked by a human. This lesson follows how the Lean text puts the pieces together in the central theorem <code>New.grh</code> (pinned source, commit <code>72fead1</code>). The criterion and the bound for the prime sum are taken as given. The quoted lines stand verbatim in the source; the explanation is my reading and has not been checked by anyone who knows Lean. Written by AI.")
              + '</div>')
    MAIN = GH + "New/Main.lean#L169-L204"

    b = ""
    b += subject(1, "Waar we zijn", "Where we are",
        P("Blok 3 heeft de stukken klaargelegd: de stellingen A, B en C geven de hoofdongelijkheid (les 3.10), en die geeft een bovengrens voor de priemsom (les 3.9). Deze les zet de laatste stap: van die grens naar ‘geen nulpunt rechts van de lijn’. In de bron zijn dat zeventien regels.",
          "Block 3 has laid out the pieces: theorems A, B and C give the main inequality (lesson 3.10), and that gives an upper bound for the prime sum (lesson 3.9). This lesson takes the last step: from that bound to ‘no zero to the right of the line’. In the source that is seventeen lines.")
        + '<pre>lemma New.grh : DirichletLNonvanishingRightOfHalf := fun q _ χ ρ hρ pole zero ↦ by</pre>'
        + P("Lees dit zo: neem een modulus <i>q</i>, een karakter <i>χ</i> en een punt <i>ρ</i> rechts van de lijn (<code>hρ</code>), en <b>stel</b> dat de L-functie daar nul is (<code>zero</code>). Het bewijs leidt daar een tegenspraak uit af. De stelling zelf heeft geen voorwaarden.",
            "Read it like this: take a modulus <i>q</i>, a character <i>χ</i> and a point <i>ρ</i> to the right of the line (<code>hρ</code>), and <b>suppose</b> the L-function is zero there (<code>zero</code>). The proof derives a contradiction from that. The theorem itself has no hypotheses.")
        + src('<a href="' + MAIN + '">New/Main.lean, regels 169 tot 204</a> · letterlijk aangehaald, zelf gelezen', '<a href="' + MAIN + '">New/Main.lean, lines 169 to 204</a> · quoted verbatim, read by me'))
    b += subject(2, "Stap 1: hoe klein moet ε zijn?", "Step 1: how small must ε be?",
        '<pre>  -- `51` gives `ε &lt; 1 / 100` and `8 ε + 1 / 2 &lt; re ρ`\n  set ε := (ρ.re ⊓ 1 - 2⁻¹) / 51</pre>'
        + P("Het veronderstelde nulpunt ligt op afstand Re <i>ρ</i> − ½ van de lijn. Het bewijs kiest <i>ε</i> als die afstand (hoogstens ½) gedeeld door 51. Het commentaar zegt waarom 51: dan is <i>ε</i> kleiner dan 1/100 (dat eist les 3.9), en de lijn <i>β</i> = 8<i>ε</i> + ½ ligt nog <b>links</b> van het nulpunt. Reken het na:",
            "The supposed zero lies at distance Re <i>ρ</i> − ½ from the line. The proof chooses <i>ε</i> as that distance (at most ½) divided by 51. The comment says why 51: then <i>ε</i> is smaller than 1/100 (which lesson 3.9 requires), and the line <i>β</i> = 8<i>ε</i> + ½ still lies to the <b>left</b> of the zero. Check it:")
        + """<div class="figure"><div class="controls"><label>Re ρ = <input id="rr" type="range" min="51" max="150" value="75" oninput="epsg()"> <b id="rrv"></b></label></div>
        <div id="eg"></div></div>"""
        + P("Hoe dichter het veronderstelde nulpunt bij de lijn ligt, hoe kleiner <i>ε</i> gekozen wordt. Zo werkt het voor elk punt rechts van de lijn.", "The closer the supposed zero lies to the line, the smaller <i>ε</i> is chosen. That way it works for every point to the right of the line.", "caption"))
    b += subject(3, "Stap 2: naar een grotere modulus", "Step 2: to a larger modulus",
        '<pre>  -- pass to the modulus `N₀ = 18480 q` and the class `N₀ / 2 - 1`, whose square is `1`</pre>'
        + P("De constructie van blok 3 werkt alleen voor moduli die deelbaar zijn door 18480 (les 3.1). Daarom tilt het bewijs het karakter op naar de modulus <i>N</i>₀ = 18480 · <i>q</i>. De opgetilde functie is op dit punt nog steeds nul; dat is het hulpfeit <code>induced</code>.",
            "The construction of block 3 only works for moduli divisible by 18480 (lesson 3.1). So the proof lifts the character to the modulus <i>N</i>₀ = 18480 · <i>q</i>. The lifted function is still zero at this point; that is the auxiliary fact <code>induced</code>.")
        + P("Het criterium vraagt de grens voor elk priemgetal <i>d</i> in één restklasse. Het bewijs neemt de klasse <i>N</i>₀/2 − 1 = 9240 · <i>q</i> − 1. Die klasse moet een ‘eenheid’ zijn, en dat volgt uit iets dat je kunt narekenen: haar kwadraat is 1 modulo <i>N</i>₀.",
            "The criterion asks for the bound for every prime <i>d</i> in one residue class. The proof takes the class <i>N</i>₀/2 − 1 = 9240 · <i>q</i> − 1. That class has to be a ‘unit’, and that follows from something you can check: its square is 1 modulo <i>N</i>₀.")
        + """<div class="figure"><div class="controls"><label>q = <input id="qq" type="number" min="1" max="1000000" value="7" style="width:7em" oninput="unit()"></label></div>
        <div id="ug"></div></div>"""
        + P("Waarom het klopt: (9240<i>q</i> − 1)² = 9240² <i>q</i>² − 18480<i>q</i> + 1, en zowel 9240² <i>q</i>² als 18480<i>q</i> is een veelvoud van 18480<i>q</i>. Waarom juist 18480 = 16 · 3 · 5 · 7 · 11 staat niet in de bron uitgelegd.",
            "Why it holds: (9240<i>q</i> − 1)² = 9240² <i>q</i>² − 18480<i>q</i> + 1, and both 9240² <i>q</i>² and 18480<i>q</i> are multiples of 18480<i>q</i>. Why exactly 18480 = 16 · 3 · 5 · 7 · 11 is not explained in the source.", "caption"))
    b += subject(4, "Stap 3: het criterium toepassen", "Step 3: applying the criterion",
        '<pre>  refine entireL_ne_zero_of_primeError_le (β := 8 * ε + 2⁻¹) (by grind)</pre>'
        + P("Dit is het criterium uit les 1.3, met <i>β</i> = 8<i>ε</i> + ½. Het zegt: als de priemsom voor elk priemgetal <i>d</i> van de klasse hoogstens <i>x</i><sup><i>β</i>−1</sup> is, dan is er geen nulpunt rechts van <i>β</i>. Ons veronderstelde nulpunt ligt rechts van <i>β</i> (stap 1). Als de grens geleverd wordt, is de tegenspraak dus rond.",
            "This is the criterion from lesson 1.3, with <i>β</i> = 8<i>ε</i> + ½. It says: if the prime sum is at most <i>x</i><sup><i>β</i>−1</sup> for every prime <i>d</i> of the class, then there is no zero to the right of <i>β</i>. Our supposed zero lies to the right of <i>β</i> (step 1). So if the bound is delivered, the contradiction is complete."))
    b += subject(5, "Stap 4: de grens leveren", "Step 4: delivering the bound",
        '<pre>  -- each prime `d` of the class gives parameters, and `eventually_primeError_le_rpow` is the bound\n  -- that is asked for</pre>'
        + P("Elk priemgetal <i>d</i> uit de klasse levert, samen met <i>N</i>₀, een geldig stel parameters voor de constructie. Voor die parameters geeft les 3.9 de grens <i>x</i><sup>8<i>ε</i> + ½ − 1</sup>, en dat is precies <i>x</i><sup><i>β</i>−1</sup>. Daarmee is aan de eis van het criterium voldaan, voor elk priemgetal van de klasse.",
            "Every prime <i>d</i> in the class, together with <i>N</i>₀, gives a valid set of parameters for the construction. For those parameters lesson 3.9 gives the bound <i>x</i><sup>8<i>ε</i> + ½ − 1</sup>, and that is exactly <i>x</i><sup><i>β</i>−1</sup>. With that the requirement of the criterion is met, for every prime of the class.")
        + P("Hier zie je waarom de grens voor <b>elk</b> priemgetal van de klasse nodig is: het criterium kiest zelf welk priemgetal het gebruikt, afhankelijk van het nulpunt.", "Here you see why the bound is needed for <b>every</b> prime of the class: the criterion itself chooses which prime it uses, depending on the zero.", "caption"))
    b += subject(6, "Van het halfvlak naar de lijn", "From the half-plane to the line",
        P("Na <code>New.grh</code> volgen twee korte lemma's. Ze gebruiken de symmetrie van de functies: is er een nulpunt in <i>s</i> links van de lijn, dan ook in 1 − <i>s</i>, rechts ervan, en daar mag niets liggen. In het lemma voor de zèta-functie zie je dat letterlijk: de stelling wordt toegepast op <i>s</i> en op 1 − <i>s</i>, voor de modulus 1.",
          "After <code>New.grh</code> come two short lemmas. They use the symmetry of the functions: if there is a zero at <i>s</i> left of the line, then also at 1 − <i>s</i>, right of it, and nothing may lie there. In the lemma for the zeta function you see that literally: the theorem is applied to <i>s</i> and to 1 − <i>s</i>, for the modulus 1.")
        + P("De eindstelling in <code>Main.lean</code> zet die twee achter elkaar:", "The final theorem in <code>Main.lean</code> puts those two in a row:")
        + '<pre>theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh</pre>'
        + src('<a href="' + GH + 'New/Main.lean#L191-L204">New/Main.lean, regels 191 tot 204</a> · <a href="' + GH + 'Main.lean">Main.lean</a> · zelf gelezen', '<a href="' + GH + 'New/Main.lean#L191-L204">New/Main.lean, lines 191 to 204</a> · <a href="' + GH + 'Main.lean">Main.lean</a> · read by me'))
    b += subject(7, "De hele keten, van onder naar boven", "The whole chain, from bottom to top",
        '<ol><li>' + N('de stellingen A, B en C (lessen 3.6 tot 3.8): als gegeven genomen', 'theorems A, B and C (lessons 3.6 to 3.8): taken as given') + '</li><li>'
        + N('daaruit de hoofdongelijkheid (<a href="l3-10.html">les 3.10</a>, regel voor regel gevolgd)', 'from them the main inequality (<a href="l3-10.html">lesson 3.10</a>, followed line by line)') + '</li><li>'
        + N('daaruit de grens voor de priemsom (<a href="l3-9.html">les 3.9</a>, in vier stappen naverteld)', 'from that the bound for the prime sum (<a href="l3-9.html">lesson 3.9</a>, retold in four steps)') + '</li><li>'
        + N('daaruit, met het criterium, geen nulpunt rechts van de lijn (deze les, regel voor regel gevolgd)', 'from that, with the criterion, no zero to the right of the line (this lesson, followed line by line)') + '</li><li>'
        + N('daaruit, met de symmetrie, alle nulpunten op de lijn', 'from that, with the symmetry, all zeros on the line') + '</li></ol>'
        + P("Dit is de hele top van het bewijs. Wat deze cursus daarvan zelf heeft gevolgd zijn de stappen 2 en 4. Het criterium (les 2.5) en de drie stellingen zijn als gegeven genomen; daar zit bijna al het werk.",
            "This is the whole top of the proof. What this course has itself followed of it are steps 2 and 4. The criterion (lesson 2.5) and the three theorems are taken as given; that is where nearly all the work is."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Waarom deelt het bewijs door 51?", "Why does the proof divide by 51?", "b",
         [("omdat 51 een priemgetal is", "because 51 is a prime"), ("dan is ε kleiner dan 1/100 en ligt de lijn β nog links van het veronderstelde nulpunt", "then ε is smaller than 1/100 and the line β still lies left of the supposed zero"), ("om het bewijs langer te maken", "to make the proof longer")]),
        ("Waarom gaat het bewijs naar de modulus 18480 · q?", "Why does the proof pass to the modulus 18480 · q?", "a",
         [("omdat de constructie alleen werkt voor moduli die door 18480 deelbaar zijn", "because the construction only works for moduli divisible by 18480"), ("omdat q te groot is", "because q is too large"), ("omdat 18480 een kwadraat is", "because 18480 is a square")]),
        ("Voor welke priemgetallen d moet de grens gelden?", "For which primes d must the bound hold?", "c",
         [("voor één priemgetal naar keuze", "for one prime of your choice"), ("voor geen enkel", "for none"), ("voor elk priemgetal van de klasse", "for every prime of the class")])]))
    js = """function epsg(){var v=parseInt(document.getElementById('rr').value,10),r=v/100;document.getElementById('rrv').textContent=r.toFixed(2);
var e=(Math.min(r,1)-0.5)/51,be=8*e+0.5;
function ok(c){return c?'✓':'✗';}
document.getElementById('eg').innerHTML='<table class="nice">'
+'<tr><td>ε</td><td>'+e.toFixed(5)+'</td><td>&lt; 0.01 '+ok(e<0.01)+'</td></tr>'
+'<tr><td>β = 8ε + ½</td><td>'+be.toFixed(5)+'</td><td>&lt; Re ρ = '+r.toFixed(2)+' '+ok(be<r)+'</td></tr></table>';}
function unit(){var q=parseInt(document.getElementById('qq').value,10),o=document.getElementById('ug');
if(isNaN(q)||q<1){o.textContent='';return;}
var Q=BigInt(q),N0=18480n*Q,c=9240n*Q-1n,sq=(c*c)%N0;
o.innerHTML='<table class="nice"><tr><td>N₀ = 18480 · q</td><td>'+N0+'</td></tr><tr><td>c = 9240 · q − 1</td><td>'+c+'</td></tr><tr><td>c² mod N₀</td><td><b>'+sq+'</b> '+(sq===1n?'✓':'✗')+'</td></tr></table>';}
document.addEventListener('DOMContentLoaded',function(){epsg();unit();});"""
    L["l3-11"] = page("3.11", "l3-10.html", "l3-12.html",
        ("De eindstelling, regel voor regel", "The final theorem, line by line"),
        ("Hoe de Lean-tekst de stukken aan elkaar zet: de keuze van ε, een grotere modulus, het criterium en de grens.", "How the Lean text puts the pieces together: the choice of ε, a larger modulus, the criterion and the bound."),
        b, js, end=("Volgende: blok 4, de prijs van deelbaarheid", "Next: block 4, the price of divisibility"), status=status)
    return L
