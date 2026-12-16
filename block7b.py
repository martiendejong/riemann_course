# -*- coding: utf-8 -*-
"""Lesson 7.2: the final move of theorem C, followed line by line.
Source at the pinned commit 72fead1, read by me: New/Endgame/LongForms.lean lines 13-14 (shared assumptions), 16-20
(heightLe_volume_ratio_sq), 36-40 (heightLe_volume_rows), 60-71 (integral_forms_long and its five-line proof),
New/Heights/Heights.lean lines 62-65 (HeightLe.nonneg, the product formula).
The lesson follows the arithmetic of the five lines; I redid that arithmetic by hand and it gives exactly the
statement of theorem C. The two height bounds it combines are taken as given: that is where the twists, the Selmer
groups and the Galois representations sit. Nothing was built."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    status = ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>'
              + P("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Deze les volgt de vijf regels waarmee stelling C in de gepinde Lean-bron (commit <code>72fead1</code>) wordt afgemaakt. De aangehaalde regels staan letterlijk in de bron, en de rekensom heb ik zelf met de hand overgedaan. De twee hoogtegrenzen die de rekensom combineert zijn als gegeven genomen: daar zit het echte werk van stelling C. Door AI geschreven.",
                  "Not a proof of the Riemann hypothesis, and not checked by a human. This lesson follows the five lines with which theorem C is finished in the pinned Lean source (commit <code>72fead1</code>). The quoted lines stand verbatim in the source, and I redid the calculation by hand myself. The two height bounds that the calculation combines are taken as given: that is where the real work of theorem C is. Written by AI.")
              + '</div>')
    LF = GH + "New/Endgame/LongForms.lean"

    b = ""
    b += subject(1, "Wat stelling C zegt", "What theorem C says",
        '<pre>lemma Data.integral_forms_long : D.rowDim * (D.mainHeight - 3 * (D.logB * D.budget)) ≤\n  V + 2 * δ := by</pre>'
        + P("In woorden: neem een bijna volledige familie rijen met kleine noemers (index hoogstens <i>δ</i>), waarvan het volume van de liften hoogstens e<sup><i>V</i></sup> is. Dan kan <i>V</i> niet klein zijn: <i>D</i> · (<i>h</i>_main − 3<i>L</i>) ≤ <i>V</i> + 2<i>δ</i>, met <i>D</i> de dimensie van de rijen en <i>L</i> = log <i>b</i> · ℬ de eenheid van fout. Dit is de <b>vloer</b> van les 3.10. De voorwaarden staan bovenaan het bestand, als gedeelde aannames.",
            "In words: take an almost complete family of rows with small denominators (index at most <i>δ</i>), whose lifts have volume at most e<sup><i>V</i></sup>. Then <i>V</i> cannot be small: <i>D</i> · (<i>h</i>_main − 3<i>L</i>) ≤ <i>V</i> + 2<i>δ</i>, with <i>D</i> the dimension of the rows and <i>L</i> = log <i>b</i> · ℬ the unit of error. This is the <b>floor</b> of lesson 3.10. The hypotheses are at the top of the file, as shared assumptions.")
        + src('<a href="' + LF + '#L60-L71">LongForms.lean, regels 60 tot 71</a> · <a href="' + LF + '#L13-L14">de aannames, regels 13 en 14</a> · letterlijk aangehaald, zelf gelezen', '<a href="' + LF + '#L60-L71">LongForms.lean, lines 60 to 71</a> · <a href="' + LF + '#L13-L14">the assumptions, lines 13 and 14</a> · quoted verbatim, read by me'))
    b += subject(2, "De truc: twee verhoudingen met product 1", "The trick: two ratios with product 1",
        '<pre>  -- one twist `θ ι` for each `ι`, with the congruence bounds; the volumes do not vanish\n  -- `(𝔷 θ / 𝔷 1)² (𝔷 1² / 𝔷 θ²) = 1`, heights add, and the height of `1` is `≥ 0`</pre>'
        + P("Schrijf 𝔷(1) voor het volume van de familie zoals ze is, en 𝔷(<i>θ</i>) voor het volume na een <b>twist</b> <i>θ</i>. Het bewijs kiest bij elk priemgetal een eigen twist (dat zulke twists bestaan is les 4.1). Het kent geen van beide volumes. Het kent alleen grenzen voor twee <b>verhoudingen</b>:",
            "Write 𝔷(1) for the volume of the family as it is, and 𝔷(<i>θ</i>) for the volume after a <b>twist</b> <i>θ</i>. The proof chooses its own twist at each prime (that such twists exist is lesson 4.1). It knows neither volume. It only knows bounds for two <b>ratios</b>:")
        + '<pre>lemma Data.heightLe_volume_rows {θ} (o : D.IsFitFamily θ) :\n    HeightLe (V + 2 * δ + D.rowDim * D.b) fun ι ↦ D.𝔷 (θ ι) / D.𝔷 (1 : D.MFoldTwist) := by</pre>'
        + P("<b>Eerste verhouding</b>, getwist gedeeld door ongetwist: hoogte hoogstens <i>V</i> + 2<i>δ</i> + <i>D</i> · <i>b</i>. Hier komen de aannames van stelling C binnen: het kleine volume <i>V</i> en de kleine index <i>δ</i>.",
            "<b>First ratio</b>, twisted divided by untwisted: height at most <i>V</i> + 2<i>δ</i> + <i>D</i> · <i>b</i>. This is where the hypotheses of theorem C enter: the small volume <i>V</i> and the small index <i>δ</i>.")
        + '<pre>lemma Data.heightLe_volume_ratio_sq {θ} (o : D.IsFitFamily θ) : HeightLe (2 * D.rowDim *\n  (2 * (D.logB * D.budget) - D.mainHeight)) fun ι ↦ D.𝔷 (1 : D.MFoldTwist) ^ 2 / D.𝔷 (θ ι) ^ 2 := by</pre>'
        + P("<b>Tweede verhouding</b>, ongetwist gedeeld door getwist, in het kwadraat: hoogte hoogstens 2<i>D</i> · (2<i>L</i> − <i>h</i>_main). Hier staat de hoofdgrootheid met een <b>min</b>teken. Volgens het commentaar in de bron komt dat van de <i>m</i> liften in de keten, die elk hun deel bijdragen.",
            "<b>Second ratio</b>, untwisted divided by twisted, squared: height at most 2<i>D</i> · (2<i>L</i> − <i>h</i>_main). Here the main amount appears with a <b>minus</b> sign. According to the comment in the source that comes from the <i>m</i> lifts in the chain, each contributing its share.")
        + src('<a href="' + LF + '#L36-L40">regels 36 tot 40</a> · <a href="' + LF + '#L16-L20">regels 16 tot 20</a> · letterlijk aangehaald', '<a href="' + LF + '#L36-L40">lines 36 to 40</a> · <a href="' + LF + '#L16-L20">lines 16 to 20</a> · quoted verbatim'))
    b += subject(3, "De rekensom", "The calculation",
        P("Nu de slotzet. Neem de eerste verhouding in het kwadraat en vermenigvuldig met de tweede:", "Now the final move. Take the first ratio squared and multiply by the second:")
        + '<p style="text-align:center">(𝔷(<i>θ</i>)/𝔷(1))² · (𝔷(1)²/𝔷(<i>θ</i>)²) = 1</p>'
        + P("Hoogten tellen op bij vermenigvuldigen, en verdubbelen bij kwadrateren (les 6.3). Het getal 1 heeft dus hoogte hoogstens",
            "Heights add under multiplication, and double under squaring (lesson 6.3). So the number 1 has height at most")
        + '<p style="text-align:center">2 · (<i>V</i> + 2<i>δ</i> + <i>D</i><i>b</i>) + 2<i>D</i> · (2<i>L</i> − <i>h</i>_main)</p>'
        + '<pre>lemma HeightLe.nonneg (h : HeightLe c 1) : 0 ≤ c := by</pre>'
        + P("Dat is de <b>productformule</b>: het getal 1 kan geen negatieve hoogtegrens hebben. De som hierboven is dus niet negatief. Deel door 2 en breng <i>h</i>_main naar links:",
            "That is the <b>product formula</b>: the number 1 cannot have a negative height bound. So the sum above is not negative. Divide by 2 and move <i>h</i>_main to the left:")
        + '<p style="text-align:center"><i>D</i> · <i>h</i>_main ≤ <i>V</i> + 2<i>δ</i> + <i>D</i><i>b</i> + 2<i>D</i><i>L</i></p>'
        + P("De laatste regel van het bewijs gebruikt dat <i>b</i> ≤ <i>L</i> (boekhouding van de schalen). Dan is <i>D</i><i>b</i> + 2<i>D</i><i>L</i> ≤ 3<i>D</i><i>L</i>, en er staat:",
            "The last line of the proof uses that <i>b</i> ≤ <i>L</i> (bookkeeping of the scales). Then <i>D</i><i>b</i> + 2<i>D</i><i>L</i> ≤ 3<i>D</i><i>L</i>, and it reads:")
        + '<p style="text-align:center"><b><i>D</i> · (<i>h</i>_main − 3<i>L</i>) ≤ <i>V</i> + 2<i>δ</i></b></p>'
        + P("Precies stelling C. Je ziet ook waar de 3 vandaan komt: 2 uit de tweede verhouding en 1 uit de eerste. Reken mee met eigen getallen:",
            "Exactly theorem C. You also see where the 3 comes from: 2 from the second ratio and 1 from the first. Compute along with your own numbers:")
        + """<div class="figure"><div class="controls">
        <label>D <input id="cD" type="number" value="10" style="width:5em" oninput="cc()"></label>
        <label>h_main <input id="ch" type="number" value="1000" style="width:6em" oninput="cc()"></label>
        <label>L <input id="cL" type="number" value="20" style="width:5em" oninput="cc()"></label>
        <label>b <input id="cb" type="number" value="15" style="width:5em" oninput="cc()"></label>
        <label>δ <input id="cd" type="number" value="30" style="width:5em" oninput="cc()"></label>
        <label>V <input id="cV" type="number" value="9500" style="width:6em" oninput="cc()"></label></div>
        <div id="cout"></div><p class="caption">""" + N("Verzonnen getallen, alleen om de rekensom te volgen. Maak V kleiner en kijk wanneer de hoogte van 1 negatief zou worden: dat kan niet, dus zo klein kan V niet zijn.", "Made-up numbers, only to follow the calculation. Make V smaller and watch when the height of 1 would become negative: that is impossible, so V cannot be that small.") + "</p></div>"
        + src('<a href="' + GH + 'New/Heights/Heights.lean#L62-L65">Heights.lean, regels 62 tot 65</a> · letterlijk aangehaald; de rekensom is mijn eigen narekening van de regels 67 tot 71 van LongForms.lean', '<a href="' + GH + 'New/Heights/Heights.lean#L62-L65">Heights.lean, lines 62 to 65</a> · quoted verbatim; the calculation is my own recomputation of lines 67 to 71 of LongForms.lean'))
    b += subject(4, "Wat hier slim aan is", "What is clever about this",
        P("Het bewijs hoeft de volumes zelf nooit uit te rekenen. Het vergelijkt alleen: hoeveel verandert het volume als je twist? Die vraag wordt op twee manieren beantwoord. De ene manier gebruikt dat de familie klein en bijna geheel is; de andere gebruikt alleen de twists en de keten van liften. Omdat de twee antwoorden over hetzelfde getal gaan, moeten ze elkaar verdragen, en dat levert de ongelijkheid.",
          "The proof never has to compute the volumes themselves. It only compares: how much does the volume change when you twist? That question is answered in two ways. One way uses that the family is small and almost integral; the other uses only the twists and the chain of lifts. Because the two answers are about the same number, they have to be compatible, and that yields the inequality.")
        + P("Dit is dezelfde slotzet als in het kleine bewijs van les 6.1 (‘een positief geheel getal is minstens 1’), maar nu voor een verhouding van volumes en bij alle priemgetallen tegelijk.",
            "This is the same final move as in the small proof of lesson 6.1 (‘a positive integer is at least 1’), but now for a ratio of volumes and at all primes at once.", "caption"))
    b += subject(5, "Wat als gegeven is genomen", "What is taken as given",
        '<ol><li>' + N("<b>De eerste hoogtegrens.</b> Haar bewijs vult de familie aan tot een basis met ‘grove rijen’ en gebruikt de index. Niet gevolgd.", "<b>The first height bound.</b> Its proof completes the family to a basis with ‘crude rows’ and uses the index. Not followed.") + '</li><li>'
        + N("<b>De tweede hoogtegrens.</b> Zij steunt op de eis dat de twists ‘fit’ zijn: weinig congruenties, beheerste noemers. Niet gevolgd.", "<b>The second height bound.</b> It rests on the requirement that the twists are ‘fit’: few congruences, denominators under control. Not followed.") + '</li><li>'
        + N("<b>Dat fitte twists bestaan</b> (les 4.1 en 4.3), met daaronder de Galois-representaties (les 4.4). Dit is in mijn telling ruim 30 procent van de code.", "<b>That fit twists exist</b> (lessons 4.1 and 4.3), with the Galois representations underneath (lesson 4.4). In my count this is over 30 per cent of the code.") + '</li><li>'
        + N("<b>De productformule zelf</b>, als lemma over hoogten.", "<b>The product formula itself</b>, as a lemma about heights.") + '</li></ol>'
        + P("De vijf regels van deze les zijn dus het dunne laagje bovenop. Maar ze laten zien <b>hoe</b> de zware onderdelen samenkomen, en waarom de hoofdgrootheid met een minteken verschijnt en later tegen het plafond wegvalt.",
            "So the five lines of this lesson are the thin layer on top. But they show <b>how</b> the heavy parts come together, and why the main amount appears with a minus sign and later cancels against the ceiling."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat is het product van de twee verhoudingen?", "What is the product of the two ratios?", "c",
         [("het volume van de familie", "the volume of the family"), ("de hoofdgrootheid", "the main amount"), ("precies 1", "exactly 1")]),
        ("Welke regel maakt er een ongelijkheid van?", "Which rule turns it into an inequality?", "a",
         [("de productformule: het getal 1 kan geen negatieve hoogtegrens hebben", "the product formula: the number 1 cannot have a negative height bound"), ("het lemma van Landau", "Landau's lemma"), ("de keuze van ε", "the choice of ε")]),
        ("Waar komt de 3 in stelling C vandaan?", "Where does the 3 in theorem C come from?", "b",
         [("uit het aantal stellingen", "from the number of theorems"), ("2 uit de tweede verhouding en 1 uit de eerste", "2 from the second ratio and 1 from the first"), ("uit 18480", "from 18480")])]))
    js = """function cc(){function g(i){return parseFloat(document.getElementById(i).value);}
var D=g('cD'),h=g('ch'),Lv=g('cL'),bb=g('cb'),d=g('cd'),V=g('cV'),o=document.getElementById('cout');
if([D,h,Lv,bb,d,V].some(isNaN)){o.textContent='';return;}
var h1=2*(V+2*d+D*bb)+2*D*(2*Lv-h),lhs=D*(h-3*Lv),rhs=V+2*d;
function ok(c){return c?'\\u2713':'\\u2717';}
o.innerHTML='<table class="nice">'
+'<tr><td><span class="nl">hoogte van 1: 2(V + 2\\u03b4 + Db) + 2D(2L \\u2212 h_main)</span><span class="en">height of 1: 2(V + 2\\u03b4 + Db) + 2D(2L \\u2212 h_main)</span></td><td>'+h1+'</td><td>\\u2265 0 '+ok(h1>=0)+'</td></tr>'
+'<tr><td>b \\u2264 L</td><td>'+bb+' \\u2264 '+Lv+'</td><td>'+ok(bb<=Lv)+'</td></tr>'
+'<tr><td><span class="nl">stelling C: D(h_main \\u2212 3L) \\u2264 V + 2\\u03b4</span><span class="en">theorem C: D(h_main \\u2212 3L) \\u2264 V + 2\\u03b4</span></td><td>'+lhs+' \\u2264 '+rhs+'</td><td>'+ok(lhs<=rhs)+'</td></tr>'
+'<tr><td><span class="nl">kleinste V die nog kan</span><span class="en">smallest V still possible</span></td><td colspan="2">'+(D*(h-2*Lv)-2*d-D*bb)+'</td></tr></table>';}
document.addEventListener('DOMContentLoaded',cc);"""
    L["l7-2"] = page("7.2", "l7-1.html", None,
        ("Stelling C: de slotzet, regel voor regel", "Theorem C: the final move, line by line"),
        ("Vijf regels: twee verhoudingen met product 1, hoogten die optellen, en de productformule.", "Five lines: two ratios with product 1, heights that add, and the product formula."),
        b, js, end=("Einde van wat tot nu toe geschreven is", "End of what has been written so far"), status=status)
    return L
