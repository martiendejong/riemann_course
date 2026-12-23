# -*- coding: utf-8 -*-
"""Block 7: descending into the three theorems. Lesson 7.1: the linear-algebra half of theorem B.
Source at the pinned commit 72fead1, read by me: New/Heights/OneDeterminant.lean lines 88-111 (IsSpread and
exists_few_translates with its fourteen-line proof), New/Endgame/ShortAndEnough.lean lines 170-178 (how enough_forms
uses it). The lesson follows the argument of the proof: a potential function, a maximal set, and one inequality.
The inequality and the constants 5 and 4 were rederived by me by hand (the derivation is in the lesson) and the
widget simulates the worst case. The hard half of theorem B, that the maps are 'spread', is taken as given."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    status = ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>'
              + P("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Deze les volgt één lemma uit de gepinde Lean-bron (commit <code>72fead1</code>): het stuk lineaire algebra onder stelling B. De aangehaalde regels staan letterlijk in de bron. De afleiding van de getallen 5 en 4 heb ik zelf met de hand nagerekend; het is mijn lezing van wat het Lean-bewijs doet, niet door een Lean-kenner nagekeken. De zware helft van stelling B, dat de afbeeldingen ‘gespreid’ zijn, is als gegeven genomen. Door AI geschreven.",
                  "Not a proof of the Riemann hypothesis, and not checked by a human. This lesson follows one lemma from the pinned Lean source (commit <code>72fead1</code>): the piece of linear algebra under theorem B. The quoted lines stand verbatim in the source. I rederived the numbers 5 and 4 by hand myself; it is my reading of what the Lean proof does, not checked by anyone who knows Lean. The heavy half of theorem B, that the maps are ‘spread’, is taken as given. Written by AI.")
              + '</div>')
    OD = GH + "New/Heights/OneDeterminant.lean#L88-L111"

    b = ""
    b += subject(1, "Waar we zijn", "Where we are",
        P("De top van het bewijs is nu gevolgd (blok 3). Wat overblijft zijn de drie stellingen A, B en C. Dit blok daalt daarin af, te beginnen met het deel dat het makkelijkst te volgen is: stelling B zegt dat de korte vormen met <b>weinig verschuivingen bijna alles vullen</b>. Dat volgt uit twee dingen. Het eerste is zwaar (de beelden liggen ‘gespreid’, les 3.6). Het tweede is een lemma over gewone vectorruimten, en dat volgen we hier helemaal.",
          "The top of the proof has now been followed (block 3). What remains are the three theorems A, B and C. This block descends into them, starting with the part that is easiest to follow: theorem B says that the short forms <b>fill almost everything with few translates</b>. That follows from two things. The first is heavy (the images are ‘spread’, lesson 3.6). The second is a lemma about ordinary vector spaces, and we follow that one in full."))
    b += subject(2, "De aanname: gespreid", "The assumption: spread",
        '<pre>def IsSpread {W} [AddCommMonoid W] [Module ℂ W] (B : S → V →ₗ[ℂ] W) η :=\n  ∀ F : Submodule .., let φ : ℝ := finrank ℂ F / finrank ℂ W\n  ∃ s, finrank ℂ (comap (B s) F) ≤ ((1 + φ) / 2 + η) * finrank ℂ V</pre>'
        + P("Er is een kleine ruimte <i>V</i> (de kolommen), een grote ruimte <i>W</i> (de rijen) en voor elke verschuiving <i>s</i> een afbeelding <i>B</i><sub><i>s</i></sub> van <i>V</i> naar <i>W</i>. ‘Gespreid’ betekent: neem een willekeurig deel <i>F</i> van <i>W</i>, dat een fractie <i>φ</i> van <i>W</i> beslaat. Dan is er altijd een verschuiving waarvan het beeld <b>niet te veel binnen <i>F</i> valt</b>: hoogstens een fractie (1 + <i>φ</i>)/2 + <i>η</i> van <i>V</i> komt in <i>F</i> terecht.",
            "There is a small space <i>V</i> (the columns), a large space <i>W</i> (the rows) and for every translate <i>s</i> a map <i>B</i><sub><i>s</i></sub> from <i>V</i> to <i>W</i>. ‘Spread’ means: take any part <i>F</i> of <i>W</i>, covering a fraction <i>φ</i> of <i>W</i>. Then there is always a translate whose image <b>does not fall too much inside <i>F</i></b>: at most a fraction (1 + <i>φ</i>)/2 + <i>η</i> of <i>V</i> lands in <i>F</i>.")
        + P("Zolang <i>F</i> nog niet alles is, steekt er dus altijd een flink stuk van een nieuw beeld buiten <i>F</i> uit: ongeveer de helft van wat er nog ontbreekt, min <i>η</i>.",
            "So as long as <i>F</i> is not yet everything, a good piece of some new image always sticks out of <i>F</i>: about half of what is still missing, minus <i>η</i>.", "caption"))
    b += subject(3, "De bewering: weinig verschuivingen volstaan", "The claim: few translates suffice",
        '<pre>lemma exists_few_translates {B : Θ → V →ₗ[ℂ] W} {η} (hη : 0 &lt; η) (h : IsSpread B η) [Nontrivial V] :\n    ∃ t, #t * finrank ℂ V ≤ 5 * finrank ℂ W * Real.log (1 + η⁻¹) ∧\n    (1 - 4 * η) * finrank ℂ W ≤ finrank ℂ ↥(⨆ s ∈ t, (B s).range) := by</pre>'
        + P("In woorden: er is een eindige verzameling <i>t</i> van verschuivingen zo dat (1) het aantal maal dim <i>V</i> hoogstens 5 · dim <i>W</i> · log(1 + 1/<i>η</i>) is, en (2) de beelden samen minstens het deel (1 − 4<i>η</i>) van <i>W</i> opspannen. In het bewijs van de Riemann-hypothese wordt <i>η</i> = 1/<i>b</i>² genomen; dat geeft de getallen uit stelling B (les 3.3).",
            "In words: there is a finite set <i>t</i> of translates such that (1) their number times dim <i>V</i> is at most 5 · dim <i>W</i> · log(1 + 1/<i>η</i>), and (2) the images together span at least the share (1 − 4<i>η</i>) of <i>W</i>. In the proof of the Riemann hypothesis <i>η</i> = 1/<i>b</i>² is taken; that gives the numbers of theorem B (lesson 3.3).")
        + src('<a href="' + OD + '">OneDeterminant.lean, regels 88 tot 111</a> · letterlijk aangehaald, zelf gelezen', '<a href="' + OD + '">OneDeterminant.lean, lines 88 to 111</a> · quoted verbatim, read by me'))
    b += subject(4, "Het idee: een teller die leegloopt", "The idea: a meter that runs down",
        '<pre>  let ψ (F : Submodule ℂ W) := 5 * finrank ℂ W * Real.log (1 + finrank ℂ (W ⧸ F) / finrank ℂ W / η)</pre>'
        + P("Het bewijs voert een <b>teller</b> <i>ψ</i> in. Schrijf <i>D</i> = dim <i>W</i> en <i>q</i> voor het aantal dimensies dat nog <b>ontbreekt</b>. Dan is <i>ψ</i> = 5<i>D</i> · log(1 + <i>q</i>/(<i>D</i><i>η</i>)). In het begin ontbreekt alles (<i>q</i> = <i>D</i>) en staat de teller op 5<i>D</i> · log(1 + 1/<i>η</i>): precies het getal uit de bewering. Is alles gevuld, dan staat hij op nul.",
            "The proof introduces a <b>meter</b> <i>ψ</i>. Write <i>D</i> = dim <i>W</i> and <i>q</i> for the number of dimensions still <b>missing</b>. Then <i>ψ</i> = 5<i>D</i> · log(1 + <i>q</i>/(<i>D</i><i>η</i>)). At the start everything is missing (<i>q</i> = <i>D</i>) and the meter reads 5<i>D</i> · log(1 + 1/<i>η</i>): exactly the number in the claim. When everything is filled, it reads zero.")
        + P("De kern van het bewijs is één regel:", "The heart of the proof is one line:")
        + '<pre>  have : ψ (T t ⊔ (B s).range) - ψ (T t) ≤ -finrank ℂ V</pre>'
        + P("Elke verschuiving die je toevoegt laat de teller <b>minstens dim <i>V</i> zakken</b>, zolang er nog meer dan het deel 4<i>η</i> ontbreekt. Een verschuiving ‘kost’ dim <i>V</i> (zo telt de bewering), en levert minstens evenveel aan tellerstand op. De som ‘kosten plus teller’ wordt dus nooit groter dan de beginstand. Omdat de teller niet negatief is, zijn de kosten nooit meer dan de beginstand: dat is deel (1) van de bewering.",
            "Every translate you add makes the meter <b>drop by at least dim <i>V</i></b>, as long as more than the share 4<i>η</i> is still missing. A translate ‘costs’ dim <i>V</i> (that is how the claim counts), and yields at least as much in meter reading. So the sum ‘cost plus meter’ never exceeds the starting value. Because the meter is not negative, the cost is never more than the starting value: that is part (1) of the claim.")
        + P("En deel (2): het Lean-bewijs neemt een verzameling die <b>niet meer uit te breiden</b> is zonder die som te laten groeien. Zou er nog meer dan 4<i>η</i> ontbreken, dan kon je er volgens de kernregel nog een verschuiving bij doen. Dus ontbreekt er hoogstens 4<i>η</i>.",
            "And part (2): the Lean proof takes a set that <b>cannot be extended</b> without making that sum grow. If more than 4<i>η</i> were still missing, the key line would let you add another translate. So at most 4<i>η</i> is missing."))
    b += subject(5, "Waar de 5 en de 4 vandaan komen", "Where the 5 and the 4 come from",
        P("Dit kun je narekenen. Stel er ontbreken <i>q</i> dimensies, dus het gevulde deel is <i>φ</i> = 1 − <i>q</i>/<i>D</i>. Volgens ‘gespreid’ is er een verschuiving waarvan hoogstens (1 + <i>φ</i>)/2 + <i>η</i> van <i>V</i> binnen het gevulde deel valt. De rest steekt eruit en vult nieuwe dimensies: minstens",
          "You can check this. Suppose <i>q</i> dimensions are missing, so the filled share is <i>φ</i> = 1 − <i>q</i>/<i>D</i>. By ‘spread’ there is a translate of which at most (1 + <i>φ</i>)/2 + <i>η</i> of <i>V</i> falls inside the filled part. The rest sticks out and fills new dimensions: at least")
        + '<p style="text-align:center">dim <i>V</i> · ( <i>q</i>/(2<i>D</i>) − <i>η</i> )</p>'
        + P("De teller is een logaritme, en een logaritme daalt minstens zo snel als de verhouding min 1 (in Lean: <code>log_le_sub_one_of_pos</code>). Dat geeft een daling van minstens",
            "The meter is a logarithm, and a logarithm drops at least as fast as the ratio minus 1 (in Lean: <code>log_le_sub_one_of_pos</code>). That gives a drop of at least")
        + '<p style="text-align:center">5 · dim <i>V</i> · ( <i>q</i>/2 − <i>D</i><i>η</i> ) / ( <i>q</i> + <i>D</i><i>η</i> )</p>'
        + P("Wanneer is dat minstens dim <i>V</i>? Als 5 · (<i>q</i>/2 − <i>D</i><i>η</i>) ≥ <i>q</i> + <i>D</i><i>η</i>, en dat is hetzelfde als <b><i>q</i> ≥ 4<i>D</i><i>η</i></b>. Daar komt de 4 vandaan, en de 5 is het getal dat dit laat uitkomen. In de Lean-tekst is dit de regel <code>nlinarith</code>: het programma vindt deze rekensom zelf.",
            "When is that at least dim <i>V</i>? When 5 · (<i>q</i>/2 − <i>D</i><i>η</i>) ≥ <i>q</i> + <i>D</i><i>η</i>, which is the same as <b><i>q</i> ≥ 4<i>D</i><i>η</i></b>. That is where the 4 comes from, and the 5 is the number that makes this come out. In the Lean text this is the line <code>nlinarith</code>: the program finds this calculation by itself.")
        + P("Probeer het slechtste geval, waarin elke verschuiving precies het minimum vult:", "Try the worst case, in which every translate fills exactly the minimum:")
        + """<div class="figure"><div class="controls"><label>dim W = <input id="fD" type="number" value="1000" min="50" max="100000" style="width:6em" oninput="pot()"></label>
        <label>dim V = <input id="fn" type="number" value="50" min="1" max="1000" style="width:5em" oninput="pot()"></label>
        <label>1/η = <input id="fe" type="number" value="100" min="5" max="1000000" style="width:7em" oninput="pot()"></label></div>
        <div id="pout"></div></div>"""
        + P("De afleiding hierboven is mijn eigen narekening van wat de regels 108 tot 110 doen. De simulatie rekent met gebroken dimensies en is alleen een illustratie.", "The derivation above is my own recomputation of what lines 108 to 110 do. The simulation computes with fractional dimensions and is an illustration only.", "caption"))
    b += subject(6, "Hoe stelling B dit gebruikt", "How theorem B uses this",
        P("In het bewijs van stelling B staat het lemma letterlijk: <code>exists_few_translates</code> wordt aangeroepen met de ruimte van rijen als <i>W</i> (uit de getallen in stelling B blijkt dat <i>η</i> = 1/<i>b</i>² is) en met als aanname <code>D.ramifiedColumns_fill_rows</code>. Dat laatste is de zware helft: dat de beelden van de Poincaré-reeksen gespreid liggen. Daarvan vertelt les 3.6 het idee; het bewijs ervan is in mijn telling het grootste deel van de 12 procent die stelling B kost, en heb ik niet gevolgd.",
          "In the proof of theorem B the lemma appears literally: <code>exists_few_translates</code> is called with the space of rows as <i>W</i> (the numbers in theorem B show that <i>η</i> = 1/<i>b</i>²) and with <code>D.ramifiedColumns_fill_rows</code> as the assumption. The latter is the heavy half: that the images of the Poincaré series are spread. Lesson 3.6 tells the idea of it; its proof is, in my count, most of the 12 per cent that theorem B costs, and I have not followed it.")
        + src('<a href="' + GH + 'New/Endgame/ShortAndEnough.lean#L170-L178">ShortAndEnough.lean, regels 170 tot 178</a> · <a href="' + GH + 'New/Filling/FillingTheorem.lean#L22">FillingTheorem.lean, regel 22</a> · zelf gelezen', '<a href="' + GH + 'New/Endgame/ShortAndEnough.lean#L170-L178">ShortAndEnough.lean, lines 170 to 178</a> · <a href="' + GH + 'New/Filling/FillingTheorem.lean#L22">FillingTheorem.lean, line 22</a> · read by me'))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat meet de teller ψ?", "What does the meter ψ measure?", "b",
         [("het aantal priemgetallen", "the number of primes"), ("hoeveel dimensies er nog ontbreken, via een logaritme", "how many dimensions are still missing, through a logarithm"), ("de grootte van een vorm", "the size of a form")]),
        ("Hoeveel zakt de teller per toegevoegde verschuiving, zolang er nog veel ontbreekt?", "How much does the meter drop per added translate, as long as much is still missing?", "a",
         [("minstens dim V", "at least dim V"), ("precies 1", "exactly 1"), ("niets", "nothing")]),
        ("Welke helft van stelling B volgt deze les niet?", "Which half of theorem B does this lesson not follow?", "c",
         [("de lineaire algebra", "the linear algebra"), ("de keuze van η", "the choice of η"), ("dat de beelden gespreid liggen", "that the images are spread")])]))
    js = """function pot(){var D=parseFloat(document.getElementById('fD').value),n=parseFloat(document.getElementById('fn').value),inv=parseFloat(document.getElementById('fe').value),o=document.getElementById('pout');
if(!(D>0&&n>0&&inv>4)){o.textContent='';return;}
var eta=1/inv,q=D,k=0,psi=function(x){return 5*D*Math.log(1+x/(D*eta));},start=psi(D),minDrop=Infinity;
while(q>4*D*eta&&k<1000000){var q2=q-n*(q/(2*D)-eta);var d=psi(q)-psi(q2);if(d<minDrop)minDrop=d;q=q2;k++;}
function f(v){return Math.round(v).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g,'\\u2009');}
o.innerHTML='<table class="nice">'
+'<tr><td><span class="nl">aantal verschuivingen</span><span class="en">number of translates</span></td><td>'+f(k)+'</td></tr>'
+'<tr><td><span class="nl">kosten: aantal \\u00d7 dim V</span><span class="en">cost: number \\u00d7 dim V</span></td><td>'+f(k*n)+'</td></tr>'
+'<tr><td><span class="nl">grens: 5 \\u00b7 dim W \\u00b7 log(1 + 1/\\u03b7)</span><span class="en">bound: 5 \\u00b7 dim W \\u00b7 log(1 + 1/\\u03b7)</span></td><td>'+f(start)+' '+(k*n<=start?'\\u2713':'\\u2717')+'</td></tr>'
+'<tr><td><span class="nl">kleinste daling van de teller per stap</span><span class="en">smallest drop of the meter per step</span></td><td>'+(k?minDrop.toFixed(1):'\\u2013')+' \\u2265 dim V = '+n+' '+(k&&minDrop>=n-1e-9?'\\u2713':(k?'\\u2717':''))+'</td></tr>'
+'<tr><td><span class="nl">gevuld deel aan het eind</span><span class="en">filled share at the end</span></td><td>'+(100*(1-q/D)).toFixed(2)+' % \\u2265 '+(100*(1-4*eta)).toFixed(2)+' % '+(q<=4*D*eta+1e-9?'\\u2713':'\\u2717')+'</td></tr></table>';}
document.addEventListener('DOMContentLoaded',pot);"""
    L["l7-1"] = page("7.1", "l6-6.html", "l7-2.html",
        ("Stelling B: weinig verschuivingen volstaan", "Theorem B: few translates suffice"),
        ("Het stuk lineaire algebra onder stelling B, helemaal gevolgd: een teller die bij elke verschuiving zakt.", "The piece of linear algebra under theorem B, followed in full: a meter that drops with every translate."),
        b, js, end=("Volgende: de slotzet van stelling C", "Next: the final move of theorem C"), status=status)
    return L
