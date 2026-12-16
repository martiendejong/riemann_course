# -*- coding: utf-8 -*-
"""Block 4 (the price of divisibility). Source: grh-compact at the pinned commit, header comments of
New/Selmer/*, New/Patching/*, New/Lift/* and GUIDE.md, read as text; nothing built, proofs not worked through."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    GC = GH[:-len("src/")]
    L = {}
    STATUS4 = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. Deze les geeft weer wat de koppen van de Lean-bestanden zeggen (commit <code>72fead1</code>, gelezen als tekst, niets gebouwd). Dit is het moeilijkste deel van het bewijs: ik leg alleen uit welke rol het speelt, niet hoe het werkt. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. This lesson reports what the headers of the Lean files say (commit <code>72fead1</code>, read as text, nothing built). This is the hardest part of the proof: I only explain what role it plays, not how it works. No mathematician has read this.")))

    def src(a, b, *args):
        return '<p class="src">%s</p>' % N(a % args, b % args)

    b = ""
    b += subject(1, "Waar we waren", "Where we were",
        P("Stelling C (les 3.3) zegt dat gehele vormen niet klein kunnen zijn. In het bewijs daarvan (les 3.4) is er voor elke manier om de complexe getallen met de <i>l</i>-adische getallen te vergelijken een <b>twist</b> <code>θ ι</code> nodig, met begrensde congruenties. Dat de twists bestaan, staat in <code>exists_isFitFamily</code>. Deze les gaat over wat dat inhoudt en waarom het zwaar is.",
          "Theorem C (lesson 3.3) says integral forms cannot be small. In its proof (lesson 3.4) there has to be, for every way of comparing the complex numbers with the <i>l</i>-adic numbers, a <b>twist</b> <code>θ ι</code> with bounded congruences. That the twists exist is stated in <code>exists_isFitFamily</code>. This lesson is about what that means and why it is heavy.")
        + src('<a href="%sNew/Main.lean#L1-L115">Main.lean, de kop (Lower bound)</a> · zelf gelezen', '<a href="%sNew/Main.lean#L1-L115">Main.lean, the header (Lower bound)</a> · read by me', GH))
    b += subject(2, "Wat is een twist?", "What is a twist?",
        P("Een twist is een vermenigvuldiging met een <b>karakter</b> <i>ϑ</i>, een soort kleurcode op de getallen. In de tabel van de gids: <i>ϑ</i> is een karakter van U(1) van gewicht 0, ‘tam’, met een voorgeschreven geleider. In de keten van liften komen ook <i>ϑ</i>², …, <i>ϑ</i>ᵐ voor, en die moeten dezelfde eigenschap hebben.",
          "A twist is a multiplication by a <b>character</b> <i>ϑ</i>, a kind of colour code on the numbers. In the guide's table: <i>ϑ</i> is a character of U(1) of weight 0, ‘tame’, with a prescribed conductor. In the chain of lifts <i>ϑ</i>², …, <i>ϑ</i>ᵐ also occur, and they must have the same property.")
        + src('<a href="%sGUIDE.md">GUIDE.md, §3</a> · zelf gelezen', '<a href="%sGUIDE.md">GUIDE.md, §3</a> · read by me', GC))
    b += subject(3, "Congruenties", "Congruences",
        P("Twee getallen zijn <b>congruent modulo</b> <i>m</i> als hun verschil een veelvoud van <i>m</i> is. Vormen kunnen ook congruent zijn, en dat kost: volgens de bron hangen weinig congruenties samen met kleine <b>noemers</b> van projecties op theta-liften. Probeer eerst het gewone getalbegrip:",
          "Two numbers are <b>congruent modulo</b> <i>m</i> if their difference is a multiple of <i>m</i>. Forms can also be congruent, and that costs: according to the source few congruences go with small <b>denominators</b> of projections onto theta lifts. First try the ordinary notion for numbers:")
        + '''<div class="figure"><div class="controls"><label>a <input id="ca" type="number" value="47" style="width:5em" oninput="cg()"></label>
        <label>b <input id="cb" type="number" value="12" style="width:5em" oninput="cg()"></label>
        <label>m <input id="cm" type="number" min="1" value="7" style="width:5em" oninput="cg()"></label></div>
        <p id="cr" class="caption"></p></div>''')
    b += subject(4, "Selmer-groepen: een maat voor de congruenties", "Selmer groups: a measure of the congruences",
        P("De bron zegt dat de noemers van de projecties <b>Selmer-klassen</b> geven (dat is bekend, met verwijzingen naar onder meer Prasanna 2006 en Klosin 2009). Een Selmer-groep is een groep klassen uit de Galois-cohomologie die aan lokale voorwaarden voldoen. Mijn lezing: is de Selmer-groep kort, dan is er weinig ruimte voor grote noemers. Daarom wil het bewijs de Selmer-groepen kort maken.",
          "The source says the denominators of the projections give <b>Selmer classes</b> (that is known, with references to, among others, Prasanna 2006 and Klosin 2009). A Selmer group is a group of Galois cohomology classes that satisfy local conditions. My reading: if the Selmer group is short, there is little room for large denominators. That is why the proof wants to make the Selmer groups short.")
        + P("Dit is mijn samenvatting van twee zinnen uit de kop van <code>FitTwistsExist.lean</code>, geen eigen afleiding.", "This is my summary of two sentences from the header of <code>FitTwistsExist.lean</code>, not a derivation of my own.", "caption")
        + src('<a href="%sNew/Selmer/FitTwistsExist.lean">FitTwistsExist.lean</a> · zelf gelezen', '<a href="%sNew/Selmer/FitTwistsExist.lean">FitTwistsExist.lean</a> · read by me', GH))
    b += subject(5, "Hoe maakt men ze kort?", "How does one make them short?",
        P("De kop van <code>TwistTheorem.lean</code> zegt: ‘boundedly many primes make all these groups short’. Het idee is dat men bij enkele <b>nieuwe priemgetallen</b> een extra voorwaarde oplegt (een ‘binding’ tussen twee waarden), waardoor de Selmer-groepen krimpen. Dat het verlagen van Selmer-groepen op deze manier kan, is volgens de bron bekend (Fakhruddin–Khare–Patrikis, Mazur–Rubin, Darmon–Diamond–Taylor). Nieuw is dat een eindig aantal priemgetallen genoeg is.",
          "The header of <code>TwistTheorem.lean</code> says: ‘boundedly many primes make all these groups short’. The idea is that at a few <b>new primes</b> an extra condition is imposed (a ‘tie’ between two values), which shrinks the Selmer groups. That Selmer groups can be lowered this way is known according to the source (Fakhruddin–Khare–Patrikis, Mazur–Rubin, Darmon–Diamond–Taylor). What is new is that a bounded number of primes is enough.")
        + src('<a href="%sNew/Selmer/TwistTheorem.lean">TwistTheorem.lean</a> · zelf gelezen', '<a href="%sNew/Selmer/TwistTheorem.lean">TwistTheorem.lean</a> · read by me', GH))
    b += subject(6, "De onderdelen op een rij", "The parts in a row",
        '''<table class="nice"><tr><th>%s</th><th>%s</th></tr>
        <tr><td><code>New/Selmer/FitTwistsExist.lean</code></td><td>%s</td></tr>
        <tr><td><code>New/Selmer/TwistTheorem.lean</code></td><td>%s</td></tr>
        <tr><td><code>New/Selmer/RibetFirstOrder.lean</code></td><td>%s</td></tr>
        <tr><td><code>New/Selmer/ThickSpacing.lean</code></td><td>%s</td></tr>
        <tr><td><code>New/Lift/*</code></td><td>%s</td></tr></table>''' % (
            N("Bestand", "File"), N("Wat de kop zegt", "What the header says"),
            N("er is voor elk priemgetal en elke vergelijking een twist met weinig congruenties; de noemers tellen op tot een begrensd getal", "for every prime and every comparison there is a twist with few congruences; the denominators add up to a bounded number"),
            N("een begrensd aantal gebonden priemgetallen maakt alle Selmer-groepen kort", "a bounded number of tied primes makes all Selmer groups short"),
            N("Ribets methode met congruente blokken en gebonden hulppriemgetallen (een Fitting-ideaal wordt begrensd)", "Ribet's method with congruent blocks and tied auxiliary primes (a Fitting ideal is bounded)"),
            N("een tussenstap: geen drie ‘dikke’ plaatsen in een korte boog", "an intermediate step: no three ‘thick’ places in a short arc"),
            N("kristallijne verliezen boven l zijn betaalbaar (Kisin-modules; volgende les)", "crystalline losses above l are affordable (Kisin modules; next lesson)"))
        + src('de koppen zelf gelezen in <a href="%sNew/Selmer/">New/Selmer</a> en <a href="%sNew/Lift/">New/Lift</a>', 'the headers read by me in <a href="%sNew/Selmer/">New/Selmer</a> and <a href="%sNew/Lift/">New/Lift</a>', GH, GH))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Waarvoor is een twist nodig in het bewijs van stelling C?", "What is a twist needed for in the proof of theorem C?", "b",
         [("om priemgetallen te tellen", "to count primes"), ("om voor elke vergelijking begrensde congruenties te krijgen", "to get bounded congruences for every comparison"), ("om Lean sneller te maken", "to make Lean faster")]),
        ("Wat is een Selmer-groep, in dit verhaal?", "What is a Selmer group, in this story?", "a",
         [("een groep Galois-cohomologieklassen met lokale voorwaarden; de noemers geven zulke klassen", "a group of Galois cohomology classes with local conditions; the denominators give such classes"), ("een groep priemgetallen", "a group of primes"), ("een bestand in Lean", "a file in Lean")]),
        ("Hoeveel nieuwe priemgetallen zijn genoeg om de Selmer-groepen kort te maken?", "How many new primes are enough to make the Selmer groups short?", "c",
         [("oneindig veel", "infinitely many"), ("geen enkel", "none"), ("een begrensd aantal", "a bounded number")])]))
    js = """function cg(){var a=parseInt(document.getElementById('ca').value,10),b=parseInt(document.getElementById('cb').value,10),m=parseInt(document.getElementById('cm').value,10);
var out=document.getElementById('cr');if(!(m>=1)||isNaN(a)||isNaN(b)){out.textContent='';return;}
var d=a-b,ok=(d%m===0);
out.innerHTML='<span class="nl">verschil = '+d+'; '+(ok?'dat is een veelvoud van '+m+', dus a ≡ b (mod '+m+').':'dat is geen veelvoud van '+m+', dus a is niet congruent met b (mod '+m+').')+'</span><span class="en">difference = '+d+'; '+(ok?'that is a multiple of '+m+', so a ≡ b (mod '+m+').':'that is not a multiple of '+m+', so a is not congruent to b (mod '+m+').')+'</span>';}
document.addEventListener('DOMContentLoaded',cg);"""
    L["l4-1"] = page("4.1", "l3-13.html", "l4-2.html",
        ("Twists, congruenties en Selmer-groepen", "Twists, congruences and Selmer groups"),
        ("Waarom het bewijs een twist nodig heeft en wat de Selmer-groepen daarmee te maken hebben.", "Why the proof needs a twist and what the Selmer groups have to do with it."),
        b, js, end=("Volgende: kristallijne verliezen en Kisin-modules", "Next: crystalline losses and Kisin modules"), status=STATUS4)
    return L
