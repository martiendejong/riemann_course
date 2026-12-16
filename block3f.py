# -*- coding: utf-8 -*-
"""Lesson 3.10: the proof of the main inequality (*) itself, followed line by line.
Source: New/Main.lean lines 121-145 (star_inequality), New/Endgame/LongForms.lean lines 75-81
(Data.exists_family_covolumeSq_le, statement and docstring), New/Endgame/ShortAndEnough.lean lines 72-74 (crude bound),
all at the pinned commit 72fead1 and read by me. The lesson follows the calculation in star_inequality; the inputs
(theorems A, B, C and the crude bound) are taken as given. Nothing was built."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    def ol(*items):
        return "<ol>" + "".join("<li>" + N(a, b) + "</li>" for a, b in items) + "</ol>"

    status = ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>'
              + P("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Deze les volgt één rekening uit de gepinde Lean-bron (commit <code>72fead1</code>): hoe de hoofdongelijkheid (⋆) uit de stellingen A, B en C volgt. Die drie stellingen en een grove grens worden als gegeven genomen. De aangehaalde regels staan letterlijk in de bron; de uitleg is mijn lezing en door geen Lean-kenner nagekeken. Door AI geschreven.",
                  "Not a proof of the Riemann hypothesis, and not checked by a human. This lesson follows one calculation from the pinned Lean source (commit <code>72fead1</code>): how the main inequality (⋆) follows from theorems A, B and C. Those three theorems and a crude bound are taken as given. The quoted lines stand verbatim in the source; the explanation is my reading and has not been checked by anyone who knows Lean. Written by AI.")
              + '</div>')
    MAIN = GH + "New/Main.lean#L121-L145"

    b = ""
    b += subject(1, "Wat we gaan narekenen", "What we are going to check",
        P("In les 3.2 stond (⋆) als uitkomst. Nu de stellingen A, B en C bekend zijn (lessen 3.3 en 3.6 tot 3.8), kunnen we de rekening zelf volgen. Ze is 25 regels lang, en na de drie stellingen is het alleen nog optellen, aftrekken en delen.",
          "In lesson 3.2 (⋆) appeared as an outcome. Now that theorems A, B and C are known (lessons 3.3 and 3.6 to 3.8), we can follow the calculation itself. It is 25 lines long, and after the three theorems it is only adding, subtracting and dividing.")
        + '<pre>lemma star_inequality {P} {D : Data P} : D.m * D.remainder ≤ D.logB ^ 2 * D.budget :=</pre>'
        + src('<a href="' + MAIN + '">New/Main.lean, regels 121 tot 145</a> · letterlijk aangehaald, zelf gelezen', '<a href="' + MAIN + '">New/Main.lean, lines 121 to 145</a> · quoted verbatim, read by me'))
    b += subject(2, "Het vertrekpunt: één familie vormen", "The starting point: one family of forms",
        P("De rekening begint met een familie van <i>n</i> rijen die uit de stellingen A en B samen komt (<code>Data.exists_family_covolumeSq_le</code>). De toelichting zegt wat die familie kan. Schrijf <i>D</i> voor de dimensie van de rijen:",
          "The calculation starts from a family of <i>n</i> rows that comes from theorems A and B together (<code>Data.exists_family_covolumeSq_le</code>). The docstring says what this family can do. Write <i>D</i> for the dimension of the rows:")
        + ol(("ze is onafhankelijk en <b>bijna volledig</b>: <i>n</i> ≥ (1 − 4/<i>b</i>²) · <i>D</i>;", "it is independent and <b>almost complete</b>: <i>n</i> ≥ (1 − 4/<i>b</i>²) · <i>D</i>;"),
             ("haar <b>index</b> (de noemers) is klein: hoogstens 5 · <i>D</i> · log(1 + <i>b</i>²) · ℬ;", "its <b>index</b> (the denominators) is small: at most 5 · <i>D</i> · log(1 + <i>b</i>²) · ℬ;"),
             ("haar liften zijn <b>klein</b>: het kwadraat-covolume is hoogstens exp(<i>n</i> · <i>h</i>), met <i>h</i> = <i>h</i>_main − <i>m</i> · rest + <i>L</i>.", "its lifts are <b>small</b>: the squared covolume is at most exp(<i>n</i> · <i>h</i>), with <i>h</i> = <i>h</i>_main − <i>m</i> · remainder + <i>L</i>."))
        + P("Hier is ℬ het budget en <i>L</i> = log <i>b</i> · ℬ de ‘eenheid van fout’. In Lean:", "Here ℬ is the budget and <i>L</i> = log <i>b</i> · ℬ is the ‘unit of error’. In Lean:")
        + '<pre>  set h := D.mainHeight - D.m * D.remainder + L with def_h</pre>'
        + P("Dit is het <b>plafond</b> van les 1.4. Hoe de familie uit A en B wordt gemaakt (een basis kiezen onder de verschoven vormen) heb ik niet gevolgd.", "This is the <b>ceiling</b> of lesson 1.4. How the family is made from A and B (choosing a basis among the translated forms) I have not followed.", "caption")
        + src('<a href="' + GH + 'New/Endgame/LongForms.lean#L75-L81">LongForms.lean, regels 75 tot 81</a> · zelf gelezen', '<a href="' + GH + 'New/Endgame/LongForms.lean#L75-L81">LongForms.lean, lines 75 to 81</a> · read by me'))
    b += subject(3, "De vloer, en een scheef randje", "The floor, and an awkward edge",
        P("Stelling C geeft de <b>vloer</b>: voor zo'n familie geldt <i>D</i> · (<i>h</i>_main − 3<i>L</i>) ≤ <i>V</i> + 2<i>δ</i>, waarbij e<sup><i>V</i></sup> het covolume begrenst en <i>δ</i> de index. Vul het plafond in: <i>V</i> = <i>n</i> · <i>h</i>.",
          "Theorem C gives the <b>floor</b>: for such a family <i>D</i> · (<i>h</i>_main − 3<i>L</i>) ≤ <i>V</i> + 2<i>δ</i>, where e<sup><i>V</i></sup> bounds the covolume and <i>δ</i> the index. Fill in the ceiling: <i>V</i> = <i>n</i> · <i>h</i>.")
        + P("Nu zit er een scheef randje aan. De vloer telt <i>D</i> dimensies, het plafond maar <i>n</i>. De rekening schrijft daarom <i>n</i> · <i>h</i> = <i>D</i> · <i>h</i> + (<i>D</i> − <i>n</i>) · (−<i>h</i>) en moet het laatste stuk, de <b>ontbrekende dimensies</b>, apart begrenzen. Daarvoor is een grove grens genoeg:",
            "Now there is an awkward edge. The floor counts <i>D</i> dimensions, the ceiling only <i>n</i>. So the calculation writes <i>n</i> · <i>h</i> = <i>D</i> · <i>h</i> + (<i>D</i> − <i>n</i>) · (−<i>h</i>) and has to bound the last piece, the <b>missing dimensions</b>, separately. A crude bound is enough for that:")
        + '<pre>  have crude : -h ≤ D.b ^ 2 * D.x ^ 99 := by</pre>'
        + P("Die grens is reusachtig: <i>b</i>² · <i>x</i>⁹⁹. Maar er ontbreekt maar een deel 4/<i>b</i>² van de dimensies, en 4/<i>b</i>² maal <i>b</i>² · <i>x</i>⁹⁹ is slechts 4<i>x</i>⁹⁹ per dimensie. Probeer het: hoe groter <i>b</i>, hoe grover de grens, maar ook hoe kleiner het deel waarop ze wordt toegepast.",
            "That bound is enormous: <i>b</i>² · <i>x</i>⁹⁹. But only a share 4/<i>b</i>² of the dimensions is missing, and 4/<i>b</i>² times <i>b</i>² · <i>x</i>⁹⁹ is only 4<i>x</i>⁹⁹ per dimension. Try it: the larger <i>b</i>, the cruder the bound, but also the smaller the share it is applied to.")
        + """<div class="figure"><div class="controls"><label>b = 10<sup>k</sup>, k = <input id="bk" type="range" min="1" max="30" value="6" oninput="crude()"> <b id="bkv">6</b></label></div>
        <div id="cout"></div><p class="caption">""" + N("De grove grens is hier uitgedrukt in eenheden van x⁹⁹. Alleen de machten van tien zijn uitgerekend.", "The crude bound is expressed here in units of x⁹⁹. Only the powers of ten are computed.") + "</p></div>"
        + src('<a href="' + GH + 'New/Endgame/ShortAndEnough.lean#L72-L74">ShortAndEnough.lean, regels 72 tot 74 (de grove grens)</a> · <a href="' + MAIN + '">Main.lean, regels 128 tot 140</a> · zelf gelezen', '<a href="' + GH + 'New/Endgame/ShortAndEnough.lean#L72-L74">ShortAndEnough.lean, lines 72 to 74 (the crude bound)</a> · <a href="' + MAIN + '">Main.lean, lines 128 to 140</a> · read by me'))
    b += subject(4, "Alles op één regel", "Everything on one line",
        P("Vul ook de grens voor de index in (2<i>δ</i> ≤ 10 · <i>D</i> · log(1 + <i>b</i>²) · ℬ). Dan staat er, met aan beide kanten een factor <i>D</i>:",
          "Also fill in the bound for the index (2<i>δ</i> ≤ 10 · <i>D</i> · log(1 + <i>b</i>²) · ℬ). Then it reads, with a factor <i>D</i> on both sides:")
        + '<p style="text-align:center"><i>D</i> · (<b><i>h</i>_main</b> − 3<i>L</i>) ≤ <i>D</i> · (<b><i>h</i>_main</b> − <i>m</i> · rest + <i>L</i> + 4<i>x</i>⁹⁹ + 10 · log(1 + <i>b</i>²) · ℬ)</p>'
        + P("Deel door <i>D</i>. De hoofdgrootheid <i>h</i>_main staat links en rechts en <b>valt weg</b>. De bron zegt het in een commentaarregel:",
            "Divide by <i>D</i>. The main amount <i>h</i>_main stands on the left and on the right and <b>cancels</b>. The source says it in a comment line:")
        + '<pre>  -- divide by `d`; `h_main` cancels\n  calc D.m * D.remainder ≤ 4 * L + 4 * D.x ^ 99 + 10 * log (1 + D.b ^ 2) * D.budget := by\n        linarith [le_of_mul_le_mul_left both d0]\n    _ ≤ _ := D.le_of_hasLogBound</pre>'
        + P("Wat overblijft: <i>m</i> · rest ≤ 4<i>L</i> + 4<i>x</i>⁹⁹ + 10 · log(1 + <i>b</i>²) · ℬ. Drie soorten fout: de fouttermen van de stellingen zelf, de ontbrekende dimensies, en de index.",
            "What remains: <i>m</i> · remainder ≤ 4<i>L</i> + 4<i>x</i>⁹⁹ + 10 · log(1 + <i>b</i>²) · ℬ. Three kinds of error: the error terms of the theorems themselves, the missing dimensions, and the index."))
    b += subject(5, "De laatste regel", "The last line",
        P("De laatste regel zegt dat die drie fouten samen hoogstens (log <i>b</i>)² · ℬ zijn. Dat is boekhouding van de schalen (<code>le_of_hasLogBound</code>). Mijn lezing van waarom het past: 4<i>L</i> is 4 · log <i>b</i> · ℬ; de indexterm is ongeveer 20 · log <i>b</i> · ℬ; en 4<i>x</i>⁹⁹ valt weg tegen het budget, omdat het budget een factor <i>a</i> ≈ <i>x</i> · <i>b</i> bevat en <i>b</i> veel groter is dan elke macht van <i>x</i> die hier voorkomt. Samen ruim binnen log <i>b</i> maal log <i>b</i> · ℬ, zodra log <i>b</i> groot is. De bron legt deze stap niet in woorden uit.",
          "The last line says that these three errors together are at most (log <i>b</i>)² · ℬ. That is bookkeeping of the scales (<code>le_of_hasLogBound</code>). My reading of why it fits: 4<i>L</i> is 4 · log <i>b</i> · ℬ; the index term is about 20 · log <i>b</i> · ℬ; and 4<i>x</i>⁹⁹ vanishes against the budget, because the budget contains a factor <i>a</i> ≈ <i>x</i> · <i>b</i> and <i>b</i> is far larger than any power of <i>x</i> occurring here. Together well within log <i>b</i> times log <i>b</i> · ℬ, once log <i>b</i> is large. The source does not explain this step in words.")
        + P("En daarmee staat er (⋆): <i>m</i> · rest ≤ (log <i>b</i>)² · ℬ.", "And with that it reads (⋆): <i>m</i> · remainder ≤ (log <i>b</i>)² · ℬ."))
    b += subject(6, "Wat je hier ziet", "What you see here",
        ol(("<b>Het wegvallen is echt een aftreksom.</b> De hoofdgrootheid staat aan beide kanten en verdwijnt bij het delen. Dat is geen cirkel (les 2.4): beide kanten komen uit aparte stellingen, het plafond uit A en B, de vloer uit C.", "<b>The cancelling really is a subtraction.</b> The main amount stands on both sides and disappears on dividing. That is not a circle (lesson 2.4): the two sides come from separate theorems, the ceiling from A and B, the floor from C."),
           ("<b>Grof is goed genoeg als het over weinig gaat.</b> De reusachtige grens kost bijna niets, omdat ze alleen de ontbrekende dimensies raakt.", "<b>Crude is good enough when it concerns little.</b> The enormous bound costs almost nothing, because it touches only the missing dimensions."),
           ("<b>De rekening zelf is eenvoudig.</b> Al het zware werk zit in de drie stellingen die hier als gegeven zijn genomen, en daaronder (blok 4).", "<b>The calculation itself is simple.</b> All the heavy work is in the three theorems taken as given here, and below them (block 4)."))
        + P("Of de drie stellingen kloppen zegt deze les niet. Ze laat alleen zien dat (⋆) eruit volgt als ze kloppen, zoals de bron het opschrijft.",
            "Whether the three theorems hold, this lesson does not say. It only shows that (⋆) follows from them if they hold, as the source writes it down."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Waarom is de grove grens b² · x⁹⁹ niet erg?", "Why is the crude bound b² · x⁹⁹ not a problem?", "b",
         [("omdat b klein is", "because b is small"), ("omdat ze alleen het deel 4/b² van de dimensies raakt", "because it touches only the share 4/b² of the dimensions"), ("omdat ze nooit gebruikt wordt", "because it is never used")]),
        ("Wat gebeurt er met h_main bij het delen door D?", "What happens to h_main on dividing by D?", "a",
         [("het staat aan beide kanten en valt weg", "it stands on both sides and cancels"), ("het wordt verdubbeld", "it is doubled"), ("het wordt nul gesteld", "it is set to zero")]),
        ("Welke drie soorten fout blijven over?", "Which three kinds of error remain?", "c",
         [("priemgetallen, nulpunten en twists", "primes, zeros and twists"), ("geen enkele", "none"), ("de fouttermen van de stellingen, de ontbrekende dimensies en de index", "the error terms of the theorems, the missing dimensions and the index")])]))
    js = """function crude(){var k=parseInt(document.getElementById('bk').value,10);document.getElementById('bkv').textContent=k;
document.getElementById('cout').innerHTML='<table class="nice">'
+'<tr><td><span class="nl">ontbrekend deel 4/b²</span><span class="en">missing share 4/b²</span></td><td>4 · 10<sup>−'+(2*k)+'</sup></td></tr>'
+'<tr><td><span class="nl">grove grens b² (× x⁹⁹)</span><span class="en">crude bound b² (× x⁹⁹)</span></td><td>10<sup>'+(2*k)+'</sup></td></tr>'
+'<tr><td><span class="nl">product, per dimensie</span><span class="en">product, per dimension</span></td><td><b>4</b> (× x⁹⁹)</td></tr></table>';}
document.addEventListener('DOMContentLoaded',crude);"""
    L["l3-10"] = page("3.10", "l3-9.html", "l3-11.html",
        ("Het bewijs van (⋆), regel voor regel", "The proof of (⋆), line by line"),
        ("Hoe de hoofdongelijkheid uit de stellingen A, B en C volgt: een plafond, een vloer, een grove grens, en delen.", "How the main inequality follows from theorems A, B and C: a ceiling, a floor, a crude bound, and dividing."),
        b, js, end=("Volgende: blok 4, de prijs van deelbaarheid", "Next: block 4, the price of divisibility"), status=status)
    return L
