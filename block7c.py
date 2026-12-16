# -*- coding: utf-8 -*-
"""Lesson 7.3: the ceiling. How theorems A and B together give one family with a small volume.
Source at the pinned commit 72fead1, read by me: New/Endgame/LongForms.lean lines 75-92
(Data.exists_family_covolumeSq_le and its eleven-line proof), Lib/Adelic/CuspForms/LevelForms.lean lines 204-206
(covolumeSq) and 227-233 (covolumeSq_le, which the source itself calls Hadamard's inequality).
The lesson follows the five moves of the proof. Hadamard's inequality is shown in two dimensions, where the reader can
check it; the general case and theorems A and B are taken as given. Nothing was built."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    status = ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>'
              + P("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Deze les volgt hoe de gepinde Lean-bron (commit <code>72fead1</code>) uit de stellingen A en B één familie met een klein volume maakt: het plafond. De aangehaalde regels staan letterlijk in de bron; de uitleg is mijn lezing. De stellingen A en B zelf zijn als gegeven genomen, en de ongelijkheid van Hadamard laat ik alleen in het platte vlak zien. Door AI geschreven.",
                  "Not a proof of the Riemann hypothesis, and not checked by a human. This lesson follows how the pinned Lean source (commit <code>72fead1</code>) makes one family with a small volume out of theorems A and B: the ceiling. The quoted lines stand verbatim in the source; the explanation is my reading. Theorems A and B themselves are taken as given, and I show Hadamard's inequality in the plane only. Written by AI.")
              + '</div>')
    LF = GH + "New/Endgame/LongForms.lean#L75-L92"
    LV = GH + "Lib/Adelic/CuspForms/LevelForms.lean"

    b = ""
    b += subject(1, "Wat er moet komen", "What has to come out",
        '<pre>/-- There are n ≥ (1 − 4/b²)D independent rows, D = dim(rows), of index at most 5D log(1 + b²)\nfa log³ b, whose untwisted lifts have squared covolume at most exp(n(h_main − m·rem + fa\nlog⁴ b)) at all σ ∈ Aut ℂ. -/</pre>'
        + P("Dit is het <b>plafond</b> waar les 3.10 mee begon: één familie rijen die bijna volledig is, kleine noemers heeft en een klein volume. Stelling A levert korte vormen, stelling B zegt dat het er genoeg zijn. Het bewijs dat die twee samen dit opleveren is elf regels.",
            "This is the <b>ceiling</b> that lesson 3.10 started from: one family of rows that is almost complete, has small denominators and a small volume. Theorem A supplies short forms, theorem B says there are enough of them. The proof that these two together yield this is eleven lines.")
        + src('<a href="' + LF + '">LongForms.lean, regels 75 tot 92</a> · letterlijk aangehaald, zelf gelezen', '<a href="' + LF + '">LongForms.lean, lines 75 to 92</a> · quoted verbatim, read by me'))
    b += subject(2, "De familie: een basis uit de verschoven vormen", "The family: a basis from the translated forms",
        '<pre>  -- the family: a basis among the translates\n  let Y := Set.image2 (B ·) t S</pre>'
        + P("Stelling A geeft een verzameling <i>S</i> van korte vormen. Stelling B geeft een kleine verzameling <i>t</i> van verschuivingen. Neem alle beelden: elke vorm uit <i>S</i>, onder elke verschuiving uit <i>t</i>. Dat is <i>Y</i>. Kies daaruit een <b>basis</b> van wat <i>Y</i> opspant: zoveel vormen als nodig, en niet meer. Dat is de familie.",
            "Theorem A gives a set <i>S</i> of short forms. Theorem B gives a small set <i>t</i> of translates. Take all images: every form from <i>S</i>, under every translate from <i>t</i>. That is <i>Y</i>. Choose from it a <b>basis</b> of what <i>Y</i> spans: as many forms as needed, and no more. That is the family.")
        + P("Drie eigenschappen moeten nu volgen.", "Three properties now have to follow."))
    b += subject(3, "Bijna volledig, en kleine noemers", "Almost complete, and small denominators",
        '<pre>  -- index and length</pre>'
        + '<ol><li>' + N("<b>Bijna volledig.</b> Omdat <i>S</i> alle vertakte kolommen opspant (stelling A), spant <i>Y</i> hetzelfde op als alle beelden samen. Stelling B zegt dat dat minstens het deel (1 − 4/<i>b</i>²) van de rijen is.", "<b>Almost complete.</b> Because <i>S</i> spans all ramified columns (theorem A), <i>Y</i> spans the same as all the images together. Theorem B says that this is at least the share (1 − 4/<i>b</i>²) of the rows.") + '</li><li>'
        + N("<b>Kleine noemers.</b> Het tweede deel van stelling A zegt: elke familie uit zulke beelden heeft index hoogstens (aantal verschuivingen) · dim(kolommen) · ℬ. Stelling B begrenst dat aantal maal die dimensie door 5 · <i>D</i> · log(1 + <i>b</i>²). Samen: index hoogstens 5 · <i>D</i> · log(1 + <i>b</i>²) · ℬ.", "<b>Small denominators.</b> The second part of theorem A says: every family from such images has index at most (number of translates) · dim(columns) · ℬ. Theorem B bounds that number times that dimension by 5 · <i>D</i> · log(1 + <i>b</i>²). Together: index at most 5 · <i>D</i> · log(1 + <i>b</i>²) · ℬ.") + '</li></ol>'
        + P("Hier zie je waarom stelling B niet alleen ‘genoeg’ maar ook ‘weinig verschuivingen’ zegt (les 7.1): het aantal verschuivingen komt terug in de noemers.",
            "Here you see why theorem B says not only ‘enough’ but also ‘few translates’ (lesson 7.1): the number of translates comes back in the denominators.", "caption"))
    b += subject(4, "Klein volume: de ongelijkheid van Hadamard", "Small volume: Hadamard's inequality",
        '<pre>/-- Hadamard\'s inequality: k forms of squared norm at most e^β at σ have squared covolume at\nmost e^(kβ) at σ. -/\nlemma covolumeSq_le : covolumeSq z σ ≤ exp (k * β) := by</pre>'
        + P("Stelling A zegt iets over elke vorm <b>apart</b>: zijn lift is kort. Het plafond gaat over het <b>volume</b> van de hele familie. De brug is een oude ongelijkheid van Hadamard: een volume is hoogstens het product van de lengtes van de zijden. Zijn alle <i>n</i> zijden hoogstens e<sup><i>h</i>/2</sup> lang, dan is het volume in het kwadraat hoogstens e<sup><i>n</i> · <i>h</i></sup>.",
            "Theorem A says something about each form <b>separately</b>: its lift is short. The ceiling is about the <b>volume</b> of the whole family. The bridge is an old inequality of Hadamard: a volume is at most the product of the lengths of the sides. If all <i>n</i> sides are at most e<sup><i>h</i>/2</sup> long, then the squared volume is at most e<sup><i>n</i> · <i>h</i></sup>.")
        + P("In het platte vlak kun je het zien. Twee zijden spannen een parallellogram op. De oppervlakte is het grootst als ze loodrecht staan, en dan is ze precies het product van de lengtes.",
            "In the plane you can see it. Two sides span a parallelogram. The area is largest when they are perpendicular, and then it is exactly the product of the lengths.")
        + """<div class="figure"><div class="controls"><label>""" + N("hoek", "angle") + """ <input id="ha" type="range" min="5" max="175" value="60" oninput="had()"> <b id="hav"></b>°</label>
        <label>a <input id="hx" type="range" min="2" max="10" value="8" oninput="had()"></label>
        <label>b <input id="hy" type="range" min="2" max="10" value="5" oninput="had()"></label></div>
        <svg id="hsvg" viewBox="0 0 320 170" style="width:100%;max-width:420px"></svg><p id="hout" class="caption"></p></div>"""
        + P("In het bewijs is het ‘volume in het kwadraat’ de determinant van een tabel met alle onderlinge producten van de vormen (<code>covolumeSq</code>). In twee dimensies is die determinant <i>a</i>²<i>b</i>² − (<i>a</i> · <i>b</i>)², en dat is hoogstens <i>a</i>²<i>b</i>². De algemene ongelijkheid haalt de bron uit de bibliotheek. Dezelfde ongelijkheid is ook het voorbeeld waarmee de catalogus Gleaner (arXiv 2612.18066) laat zien hoe je een losse stelling uit de eerste, grote versie van het bewijs haalt.",
            "In the proof the ‘squared volume’ is the determinant of a table with all mutual products of the forms (<code>covolumeSq</code>). In two dimensions that determinant is <i>a</i>²<i>b</i>² − (<i>a</i> · <i>b</i>)², and that is at most <i>a</i>²<i>b</i>². The general inequality the source takes from the library. The same inequality is also the example with which the Gleaner catalogue (arXiv 2612.18066) shows how to take a single theorem out of the first, large version of the proof.")
        + src('<a href="' + LV + '#L227-L233">LevelForms.lean, regels 227 tot 233</a> · <a href="' + LV + '#L204-L206">covolumeSq, regels 204 tot 206</a> · letterlijk aangehaald', '<a href="' + LV + '#L227-L233">LevelForms.lean, lines 227 to 233</a> · <a href="' + LV + '#L204-L206">covolumeSq, lines 204 to 206</a> · quoted verbatim'))
    b += subject(5, "Wat er nu ligt", "What is on the table now",
        P("De familie telt <i>n</i> vormen, elk met een lift van kwadraatnorm hoogstens e<sup><i>h</i></sup> met <i>h</i> = <i>h</i>_main − <i>m</i> · rest + <i>L</i>. Met Hadamard is het volume in het kwadraat hoogstens e<sup><i>n</i> · <i>h</i></sup>. Let op de <i>n</i> in de exponent: het plafond telt de dimensies die de familie echt heeft, niet alle <i>D</i>. Dat is het scheve randje dat les 3.10 met een grove grens oplost.",
          "The family has <i>n</i> forms, each with a lift of squared norm at most e<sup><i>h</i></sup> with <i>h</i> = <i>h</i>_main − <i>m</i> · remainder + <i>L</i>. With Hadamard the squared volume is at most e<sup><i>n</i> · <i>h</i></sup>. Note the <i>n</i> in the exponent: the ceiling counts the dimensions the family really has, not all <i>D</i>. That is the awkward edge that lesson 3.10 resolves with a crude bound.")
        + P("Daarmee zijn de drie schakels rond de hoofdongelijkheid gevolgd: het plafond (deze les), de vloer (les 7.2) en de rekening die ze naast elkaar legt (les 3.10). Wat als gegeven blijft: dat de vormen kort zijn (A), dat ze gespreid liggen (de zware helft van B), en de twee hoogtegrenzen onder C.",
            "With that the three links around the main inequality have been followed: the ceiling (this lesson), the floor (lesson 7.2) and the calculation that puts them side by side (lesson 3.10). What remains taken as given: that the forms are short (A), that they are spread (the heavy half of B), and the two height bounds under C."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Waaruit wordt de familie gekozen?", "What is the family chosen from?", "b",
         [("uit alle priemgetallen", "from all primes"), ("uit de korte vormen van A, verschoven met de verschuivingen van B", "from the short forms of A, translated by the translates of B"), ("uit de twists", "from the twists")]),
        ("Wat zegt de ongelijkheid van Hadamard?", "What does Hadamard's inequality say?", "a",
         [("een volume is hoogstens het product van de lengtes van de zijden", "a volume is at most the product of the lengths of the sides"), ("een volume is altijd 1", "a volume is always 1"), ("korte vormen bestaan niet", "short forms do not exist")]),
        ("Waarom doet het aantal verschuivingen ertoe?", "Why does the number of translates matter?", "c",
         [("het bepaalt het aantal priemgetallen", "it determines the number of primes"), ("het doet er niet toe", "it does not matter"), ("het komt terug in de grens voor de noemers (de index)", "it comes back in the bound for the denominators (the index)")])]))
    js = """function had(){var t=parseInt(document.getElementById('ha').value,10),a=parseInt(document.getElementById('hx').value,10),b=parseInt(document.getElementById('hy').value,10);
document.getElementById('hav').textContent=t;var r=t*Math.PI/180,s=14,ox=40,oy=150;
var ax=a*s,ay=0,bx=b*s*Math.cos(r),by=-b*s*Math.sin(r);
var P=[[ox,oy],[ox+ax,oy],[ox+ax+bx,oy+by],[ox+bx,oy+by]].map(function(p){return p[0].toFixed(1)+','+p[1].toFixed(1);}).join(' ');
document.getElementById('hsvg').innerHTML='<polygon points="'+P+'" fill="rgba(120,200,160,.3)" stroke="currentColor" stroke-width="1.5"/>'
+'<line x1="'+ox+'" y1="'+oy+'" x2="'+(ox+ax)+'" y2="'+oy+'" stroke="currentColor" stroke-width="3"/>'
+'<line x1="'+ox+'" y1="'+oy+'" x2="'+(ox+bx).toFixed(1)+'" y2="'+(oy+by).toFixed(1)+'" stroke="currentColor" stroke-width="3"/>';
var area=a*b*Math.sin(r),dot=a*b*Math.cos(r),gram=a*a*b*b-dot*dot;
document.getElementById('hout').innerHTML='<span class="nl">oppervlakte</span><span class="en">area</span> = '+area.toFixed(2)+' \\u2264 a \\u00b7 b = '+(a*b)+' \\u00b7 <span class="nl">in het kwadraat</span><span class="en">squared</span>: a\\u00b2b\\u00b2 \\u2212 (a\\u00b7b)\\u00b2 = '+gram.toFixed(1)+' \\u2264 '+(a*a*b*b);}
document.addEventListener('DOMContentLoaded',had);"""
    L["l7-3"] = page("7.3", "l7-2.html", "l7-4.html",
        ("Het plafond: van korte vormen naar een klein volume", "The ceiling: from short forms to a small volume"),
        ("Hoe de stellingen A en B samen één familie geven: een basis kiezen, de noemers tellen, en de ongelijkheid van Hadamard.", "How theorems A and B together give one family: choosing a basis, counting the denominators, and Hadamard's inequality."),
        b, js, end=("Volgende: stelling A van binnen", "Next: inside theorem A"), status=status)
    return L
