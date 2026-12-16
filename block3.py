# -*- coding: utf-8 -*-
"""Block 3 (the estimate), first three lessons. Source: grh-compact at the pinned commit, read by text (nothing built):
New/Data/Different.lean (Parameters), GUIDE.md (table of letters), New/Main.lean (the spine and star_inequality),
New/Endgame/ShortAndEnough.lean (Theorems A and B), New/Endgame/LongForms.lean (Theorem C).
These lessons describe what the statements say; the proofs were not worked through."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    GC = GH[:-len("src/")]
    L = {}
    STATUS3 = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. Deze les beschrijft wat de Lean-tekst zegt (commit <code>72fead1</code>, gelezen als tekst, niets gebouwd). De bewijzen zelf heb ik niet doorgewerkt, dus ik leg uit wat er staat en waarvoor het dient, niet waarom het waar is. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. This lesson describes what the Lean text says (commit <code>72fead1</code>, read as text, nothing built). I have not worked through the proofs, so I explain what is stated and what it is for, not why it is true. No mathematician has read this.")))

    def src(a, b, *args):
        return '<p class="src">%s</p>' % N(a % args, b % args)

    # ------------------------------------------------------------ 3.1
    b = ""
    b += subject(1, "Het toneel wordt klaargezet", "Setting the stage",
        P("Voor het bewijs echt begint, kiest men een aantal dingen vast: een getal <i>N</i>₀, een priemgetal <i>d</i>, een getalstelsel dat daaruit volgt, en een reeks schalen. Samen heten ze de <b>gegevens</b>. Alles wat daarna komt, gaat over deze gegevens als <i>x</i> steeds groter wordt.",
          "Before the proof really starts, a number of things are fixed: a number <i>N</i>₀, a prime <i>d</i>, a number system that follows from them, and a series of scales. Together they are called the <b>data</b>. Everything that follows is about these data as <i>x</i> keeps growing."))
    b += subject(2, "Twee getallen: N₀ en d", "Two numbers: N₀ and d",
        P("In Lean staat het zo: <code>N₀</code> is deelbaar door 18480, <code>d</code> is een priemgetal, en <i>d</i> is congruent met <i>N</i>₀/2 − 1 modulo <i>N</i>₀. Dat laatste betekent dat <i>N</i>₀ deelt 2(<i>d</i> + 1), maar niet <i>d</i> + 1. Uit die eisen volgt dat <i>d</i> bij deling door 8 rest 7 geeft; Lean heeft dat als aparte stap.",
          "In Lean it reads: <code>N₀</code> is divisible by 18480, <code>d</code> is a prime, and <i>d</i> is congruent to <i>N</i>₀/2 − 1 modulo <i>N</i>₀. That last condition means that <i>N</i>₀ divides 2(<i>d</i> + 1) but not <i>d</i> + 1. From these conditions it follows that <i>d</i> leaves remainder 7 when divided by 8; Lean has that as a separate step.")
        + '<pre>structure Parameters where\n  (N₀ d : ℕ)\n  dvd_N₀ : 18480 ∣ N₀\n  d_prime : d.Prime\n  d_congr : N₀ ∣ 2 * (d + 1) ∧ ¬N₀ ∣ d + 1</pre>'
        + P("Ingekort: in de bron staat er een attribuut voor (<code>@[local grind]</code>) en een commentaarregel boven de laatste regel.", "Abridged: in the source there is an attribute in front (<code>@[local grind]</code>) and a comment line above the last line.", "caption")
        + P("Waarom precies 18480? Dat is 2⁴ · 3 · 5 · 7 · 11. Waarom dit nodig is, staat niet in de bron die ik heb gelezen, en ik ga het niet raden.",
            "Why exactly 18480? That is 2⁴ · 3 · 5 · 7 · 11. Why this is needed is not in the source I read, and I will not guess.")
        + src('<a href="%sNew/Data/Different.lean#L23-L28">Different.lean, 23–28</a> · zelf gelezen', '<a href="%sNew/Data/Different.lean#L23-L28">Different.lean, 23–28</a> · read by me', GH))
    b += subject(3, "Het getalstelsel", "The number system",
        P("Uit <i>d</i> bouwt men het getalstelsel <i>K</i> = ℚ(√−<i>d</i>) (getallen van de vorm <i>a</i> + <i>b</i>√−<i>d</i>) en daarbovenop een groter stelsel <i>E</i> = <i>K</i>(ζ), waarbij ζ een eenheidswortel is van orde <i>N</i>₁. De orde <i>N</i>₁ is een veelvoud van <i>N</i>₀ en hangt van de schaal af.",
          "From <i>d</i> one builds the number system <i>K</i> = ℚ(√−<i>d</i>) (numbers of the form <i>a</i> + <i>b</i>√−<i>d</i>) and on top of it a larger system <i>E</i> = <i>K</i>(ζ), where ζ is a root of unity of order <i>N</i>₁. The order <i>N</i>₁ is a multiple of <i>N</i>₀ and depends on the scale.")
        + P("In les 1.3 kwam <i>d</i> al voor: dat is hetzelfde priemgetal. De priemgetallen die in <i>K</i> ‘splitsen’ krijgen daar gewicht 0.",
            "In lesson 1.3 <i>d</i> already appeared: it is the same prime. The primes that ‘split’ in <i>K</i> get weight 0 there.")
        + src('de tabel met letters: <a href="%sGUIDE.md">GUIDE.md, §3</a> · zelf gelezen', 'the table of letters: <a href="%sGUIDE.md">GUIDE.md, §3</a> · read by me', GC))
    b += subject(4, "Drie schalen die ver uit elkaar liggen", "Three scales far apart",
        P("De gegevens hebben drie groottes: <i>x</i>, <i>x</i>₁ en <i>b</i>. De bron eist dat ze ver uit elkaar liggen: (log <i>b</i>)¹⁰⁰ ≤ <i>x</i>, <i>x</i>^(10⁶) ≤ <i>x</i>₁ en <i>x</i>₁^(10⁶) ≤ <i>b</i>. Probeer wat dat in cijfers betekent:",
          "The data have three magnitudes: <i>x</i>, <i>x</i>₁ and <i>b</i>. The source requires them to lie far apart: (log <i>b</i>)¹⁰⁰ ≤ <i>x</i>, <i>x</i>^(10⁶) ≤ <i>x</i>₁ and <i>x</i>₁^(10⁶) ≤ <i>b</i>. Try what that means in digits:")
        + '''<div class="figure"><div class="controls"><label>%s <input id="k" type="range" min="1" max="30" step="1" value="3" oninput="scales()"> <b id="kv">3</b></label></div>
        <div class="stat-row"><div class="stat">x: <b id="dx">–</b></div><div class="stat">x₁ ≥ <b id="d1">–</b></div><div class="stat">b ≥ <b id="d2">–</b></div></div>
        <p class="caption">%s</p></div>''' % (N("Aantal cijfers van x:", "Number of digits of x:"),
            N("Aantal cijfers, ongeveer. De getallen zijn zo groot dat zelfs hun aantal cijfers niet meer te tekenen valt.", "Number of digits, roughly. The numbers are so large that even their digit counts can no longer be drawn.")))
    b += subject(5, "Wat er verder in de gegevens zit", "What else is in the data",
        P("De gids noemt nog een paar grootheden: het aantal <b>theta-liften</b> <i>m</i>, tussen √<i>x</i> en 2√<i>x</i> (les 1.4); de <b>rang</b> <i>r</i> = <i>k</i> + <i>m</i> − 1 van de groep waarop de rijen leven, ongeveer <i>x</i>⁵ (het aantal rijen zelf is de dimensie <code>rowDim</code>); en het <b>budget</b> ℬ = <i>f</i> · <i>a</i> · (log <i>b</i>)³, de ruimte voor fouten. Rijen en kolommen zijn vormen op twee soorten wiskundige objecten, ‘onbepaald’ en ‘bepaald’. Wat dat precies is, komt in een latere les.",
          "The guide names a few more quantities: the number of <b>theta lifts</b> <i>m</i>, between √<i>x</i> and 2√<i>x</i> (lesson 1.4); the <b>rank</b> <i>r</i> = <i>k</i> + <i>m</i> − 1 of the group the rows live on, about <i>x</i>⁵ (the number of rows itself is the dimension <code>rowDim</code>); and the <b>budget</b> ℬ = <i>f</i> · <i>a</i> · (log <i>b</i>)³, the room for errors. Rows and columns are forms on two kinds of mathematical objects, ‘indefinite’ and ‘definite’. What that exactly means comes in a later lesson."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Hoe heet de verzameling gekozen dingen waarmee het bewijs werkt?", "What is the set of chosen things the proof works with called?", "c",
         [("het eindresultaat", "the end result"), ("de restfout", "the remainder"), ("de gegevens", "the data")]),
        ("Wat zegt de bron over de schalen x, x₁ en b?", "What does the source say about the scales x, x₁ and b?", "a",
         [("ze liggen ver uit elkaar", "they lie far apart"), ("ze zijn ongeveer gelijk", "they are about equal"), ("ze zijn kleiner dan 100", "they are smaller than 100")]),
        ("Weet je waarom N₀ deelbaar moet zijn door 18480?", "Do you know why N₀ must be divisible by 18480?", "b",
         [("ja, dat staat in les 3.1", "yes, that is in lesson 3.1"), ("nee, de gelezen bron zegt dat niet", "no, the source I read does not say"), ("ja, het is een toeval", "yes, it is a coincidence")])]))
    js = """function scales(){var k=parseInt(document.getElementById('k').value,10);document.getElementById('kv').textContent=k;
function g(n){return n.toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g,' ');}
document.getElementById('dx').textContent=g(k);document.getElementById('d1').textContent=g(k*1000000);document.getElementById('d2').textContent=g(k*1000000000000);}
document.addEventListener('DOMContentLoaded',scales);"""
    L["l3-1"] = page("3.1", "l2-7.html", "l3-2.html",
        ("De gegevens: het toneel", "The data: setting the stage"),
        ("Welke getallen en schalen het bewijs vastlegt voor het echt begint.", "Which numbers and scales the proof fixes before it really starts."),
        b, js, end=("Volgende: de spil van het bewijs", "Next: the spine of the proof"), status=STATUS3)

    # ------------------------------------------------------------ 3.2
    b = ""
    b += subject(1, "Eén volume, van twee kanten", "One volume, from two sides",
        P("De Lean-tekst noemt <code>New/Main.lean</code> ‘de spil van het bewijs’. Het idee is dat men <b>één getal van twee kanten begrenst</b>: een covolume (een soort inhoud) van een familie formen. Van boven gaat het met stellingen A en B, van onder met stelling C. Dat is de sandwich uit les 1.4, nu met de namen uit de bron.",
          "The Lean text calls <code>New/Main.lean</code> ‘the spine of the proof’. The idea is that <b>one number is bounded from two sides</b>: a covolume (a kind of volume) of a family of forms. From above this is done with theorems A and B, from below with theorem C. That is the sandwich from lesson 1.4, now with the names from the source."))
    b += subject(2, "De vier grootheden", "The four quantities",
        '''<table class="nice"><tr><th>%s</th><th>%s</th></tr>
        <tr><td><code>mainHeight</code> (<i>h</i>_main)</td><td>%s</td></tr>
        <tr><td><code>remainder</code></td><td>%s</td></tr>
        <tr><td><code>budget</code> (ℬ)</td><td>%s</td></tr>
        <tr><td><code>rowDim</code> (<i>D</i>)</td><td>%s</td></tr></table>''' % (
            N("Naam in Lean", "Name in Lean"), N("Wat het is", "What it is"),
            N("de hoofdgrootte: het product <i>m</i> · <i>k</i> · 𝗨, waarbij 𝗨 (<code>dirCost</code>) de kosten van één richting is", "the main amount: the product <i>m</i> · <i>k</i> · 𝗨, where 𝗨 (<code>dirCost</code>) is the cost of one direction"),
            N("een priemsom min haar verwachte waarde. Dat is verwant aan de fout uit les 1.3, maar niet hetzelfde: volgens het artikel van riemann-rev (stelling 6.2) is het een mengsel van drie zulke fouten, en de stap <code>eventually_primeError_le_rpow</code> haalt de gewenste eruit", "a prime sum minus its expected value. It is related to the error from lesson 1.3 but not the same: according to the riemann-rev paper (Theorem 6.2) it is a mixture of three such errors, and the step <code>eventually_primeError_le_rpow</code> extracts the one that is wanted"),
            N("de ruimte voor fouten: <i>f</i> · <i>a</i> · (log <i>b</i>)³", "the room for errors: <i>f</i> · <i>a</i> · (log <i>b</i>)³"),
            N("de dimensie van de ruimte van doelformen (de ‘rijen’)", "the dimension of the space of target forms (the ‘rows’)"))
        + src('<a href="%sNew/Main.lean#L1-L115">Main.lean, de kop</a> · <a href="%sNew/Endgame/ShortAndEnough.lean#L32">ShortAndEnough.lean, regel 32</a> · zelf gelezen', '<a href="%sNew/Main.lean#L1-L115">Main.lean, the header</a> · <a href="%sNew/Endgame/ShortAndEnough.lean#L32">ShortAndEnough.lean, line 32</a> · read by me', GH, GH))
    b += subject(3, "De keten van ongelijkheden", "The chain of inequalities",
        P("Volgens het commentaar in de bron geldt, tot op kleine fouten na, voor een familie van doelformen met kwadraat-covolume <i>e</i>^<i>V</i> en index <i>δ</i>:",
          "According to the comment in the source, up to small errors, for a family of target forms with squared covolume <i>e</i>^<i>V</i> and index <i>δ</i>:")
        + '<pre>h_main  ≤  (V + 2 δ) / rowDim  ≤  h_main - m remainder</pre>'
        + P("Links staat het onderste (stelling C), rechts het bovenste (A en B samen). De hoofdgrootte <i>h</i>_main staat aan beide kanten en valt weg. Wat overblijft is een bovengrens voor <i>m</i> · remainder: dat is (⋆).",
            "On the left is the lower one (theorem C), on the right the upper one (A and B together). The main amount <i>h</i>_main is on both sides and cancels. What remains is an upper bound for <i>m</i> · remainder: that is (⋆).")
        + '<pre>lemma star_inequality {P} {D : Data P} : D.m * D.remainder ≤ D.logB ^ 2 * D.budget</pre>'
        + src('<a href="%sNew/Main.lean#L117-L121">star_inequality, regel 121</a> · zelf gelezen', '<a href="%sNew/Main.lean#L117-L121">star_inequality, line 121</a> · read by me', GH))
    b += subject(4, "Wat valt waar weg", "What cancels where",
        P("De bron somt op wat er tegen elkaar wegvalt. In gewone taal:", "The source lists what cancels against what. In plain words:")
        + '<ul><li>%s</li><li>%s</li><li>%s</li><li>%s</li></ul>' % (
            N("de kosten 𝗨 komen in de hoofdgrootte voor, bij de bovengrens en bij de ondergrens, en vallen weg;", "the cost 𝗨 occurs in the main amount, in the upper bound and in the lower bound, and cancels;"),
            N("een constante van Chowla–Selberg in een periode valt weg tegen een term van de priemsom;", "a Chowla–Selberg constant in a period cancels against a term of the prime sum;"),
            N("de hoofdterm van het niveau valt weg tegen de <i>m</i> overschotten;", "the main term of the level cancels against the <i>m</i> excesses;"),
            N("log <i>x</i> en log <i>x</i>₁ vallen weg tegen de priemsommen.", "log <i>x</i> and log <i>x</i>₁ cancel against the prime sums."))
        + P("Ik kan dit niet toelichten: wat de Chowla–Selberg-constante of het niveau precies zijn, heb ik niet uitgezocht.", "I cannot explain this further: what the Chowla–Selberg constant or the level exactly are, I have not looked up.", "caption"))
    b += subject(5, "Van (⋆) naar de Riemann-hypothese", "From (⋆) to the Riemann hypothesis",
        P("Het slot van dit bestand doet drie dingen achter elkaar: <code>star_inequality</code>, daarna <code>eventually_primeError_le_rpow</code> (de fout is op den duur kleiner dan een macht van <i>x</i>), en dan <code>grh</code> (les 1.3: een kleine fout laat geen nulpunt toe). Dat zijn de drie stappen die in les 1.5 achter elkaar staan.",
          "The end of this file does three things in a row: <code>star_inequality</code>, then <code>eventually_primeError_le_rpow</code> (the error is eventually smaller than a power of <i>x</i>), and then <code>grh</code> (lesson 1.3: a small error leaves no room for a zero). Those are the three steps that stand in a row in lesson 1.5."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat valt weg als je de boven- en ondergrens naast elkaar legt?", "What cancels when you put the upper and lower bounds side by side?", "b",
         [("de restfout", "the remainder"), ("de hoofdgrootte h_main", "the main amount h_main"), ("het budget", "the budget")]),
        ("Wat zegt (⋆) in de bron?", "What does (⋆) say in the source?", "a",
         [("m · remainder ≤ (log b)² · budget", "m · remainder ≤ (log b)² · budget"), ("remainder = 0", "remainder = 0"), ("m = 1", "m = 1")]),
        ("Welke stellingen geven de bovengrens?", "Which theorems give the upper bound?", "c",
         [("alleen C", "only C"), ("geen enkele", "none"), ("A en B samen", "A and B together")])]))
    L["l3-2"] = page("3.2", "l3-1.html", "l3-3.html",
        ("De spil van het bewijs", "The spine of the proof"),
        ("Hoe stellingen A, B en C in Lean tot één ongelijkheid worden samengevoegd.", "How theorems A, B and C are put together into one inequality in Lean."),
        b, "", end=("Volgende: A, B en C zoals ze er staan", "Next: A, B and C as stated"), status=STATUS3)

    # ------------------------------------------------------------ 3.3
    b = ""
    b += subject(1, "Wat er letterlijk staat", "What is literally stated",
        P("Dit zijn de drie zware stellingen zoals de Lean-tekst ze formuleert. Ik zet ze hier in gewone taal; de bewijzen zijn lang en staan in de hoofdstukken V, VI en VII van riemann-rev.",
          "These are the three heavy theorems as the Lean text formulates them. I put them here in plain words; the proofs are long and are in chapters V, VI and VII of riemann-rev."))
    b += subject(2, "Stelling A: korte vormen", "Theorem A: short forms",
        P("Men kan een rationaal getal <i>q</i> > 0 kiezen en daarmee een familie operatoren (geprojecteerde Poincaré-reeksen) maken, zo dat: (a) er een verzameling gehele vertakte kolommen is die alle vertakte kolommen opspant en waarvan elke lift kort is, bij elke verschuiving en elke conjugatie (kwadraatnorm van de afzonderlijke lift hoogstens exp(<i>h</i>_main − <i>m</i> · remainder + ℬ log <i>b</i>)); en (b) elke eindige familie uit hun beelden een kleine <b>index</b> heeft, hoogstens |<i>t</i>| · dim(kolommen) · ℬ.",
          "One can choose a rational number <i>q</i> > 0 and with it make a family of operators (projected Poincaré series), such that: (a) there is a set of integral ramified columns that spans all ramified columns and whose every lift is short, at every translate and every conjugate (squared norm of the single lift at most exp(<i>h</i>_main − <i>m</i> · remainder + ℬ log <i>b</i>)); and (b) every finite family from their images has a small <b>index</b>, at most |<i>t</i>| · dim(columns) · ℬ.")
        + src('<a href="%sNew/Endgame/ShortAndEnough.lean#L134-L141">Data.short_forms, regel 138</a> · zelf gelezen', '<a href="%sNew/Endgame/ShortAndEnough.lean#L134-L141">Data.short_forms, line 138</a> · read by me', GH))
    b += subject(3, "Stelling B: genoeg vormen", "Theorem B: enough forms",
        P("Er is een verzameling <i>t</i> met #<i>t</i> · dim(kolommen) ≤ 5 · <i>D</i> · log(1 + <i>b</i>²), zo dat de beelden van de operatoren voor <i>s</i> in <i>t</i> samen een ruimte opspannen van dimensie minstens (1 − 4/<i>b</i>²) · <i>D</i>. Dus: <b>bijna alle</b> rijen worden bereikt, met niet te veel operatoren.",
          "There is a set <i>t</i> with #<i>t</i> · dim(columns) ≤ 5 · <i>D</i> · log(1 + <i>b</i>²), such that the images of the operators for <i>s</i> in <i>t</i> together span a space of dimension at least (1 − 4/<i>b</i>²) · <i>D</i>. So: <b>almost all</b> rows are reached, with not too many operators.")
        + src('<a href="%sNew/Endgame/ShortAndEnough.lean#L170-L178">Data.enough_forms, regel 173</a> · zelf gelezen', '<a href="%sNew/Endgame/ShortAndEnough.lean#L170-L178">Data.enough_forms, line 173</a> · read by me', GH))
    b += subject(4, "Stelling C: gehele vormen zijn lang", "Theorem C: integral forms are long",
        P("Stel dat je minstens (1 − 4/<i>b</i>²) · <i>D</i> onafhankelijke rijen hebt met index hoogstens <i>δ</i>, en dat hun lifts kwadraat-covolume hoogstens <i>e</i>^<i>V</i> hebben. Dan geldt <i>D</i> · (<i>h</i>_main − 3 · <i>f</i> · <i>a</i> · (log <i>b</i>)⁴) ≤ <i>V</i> + 2<i>δ</i>. Dus: <b>zulke vormen kunnen niet klein zijn</b>. Het bewijs gebruikt de productformule (de hoogte van 1 is niet negatief) en hoogten van verhoudingen van volumes.",
          "Suppose you have at least (1 − 4/<i>b</i>²) · <i>D</i> independent rows with index at most <i>δ</i>, and their lifts have squared covolume at most <i>e</i>^<i>V</i>. Then <i>D</i> · (<i>h</i>_main − 3 · <i>f</i> · <i>a</i> · (log <i>b</i>)⁴) ≤ <i>V</i> + 2<i>δ</i>. So: <b>such forms cannot be small</b>. The proof uses the product formula (the height of 1 is non-negative) and heights of ratios of volumes.")
        + src('<a href="%sNew/Endgame/LongForms.lean#L63">Data.integral_forms_long, regel 63</a> · zelf gelezen', '<a href="%sNew/Endgame/LongForms.lean#L63">Data.integral_forms_long, line 63</a> · read by me', GH))
    b += subject(5, "Hoe ze samen werken", "How they work together",
        P("A levert een familie met een kleine lift en kleine index. B zegt dat die familie bijna alle rijen dekt. Dan is C van toepassing: voor zo'n familie kan het volume niet kleiner zijn dan een ondergrens. Boven- en ondergrens samen geven (⋆). De drie stellingen hebben dus een vaste rol: <b>A en B maken de familie, C bewaakt de ondergrens</b>.",
          "A delivers a family with a small lift and a small index. B says that family covers almost all rows. Then C applies: for such a family the volume cannot be smaller than a lower limit. Upper and lower limits together give (⋆). So the three theorems have a fixed role: <b>A and B make the family, C guards the lower limit</b>.")
        + P("Dit is mijn lezing van hoe de stellingen in de bron samenhangen (de kop van <code>Main.lean</code> noemt dezelfde rollen). De wiskundige reden dat elke stelling waar is, heb ik niet onderzocht.",
            "This is my reading of how the theorems fit together in the source (the header of <code>Main.lean</code> names the same roles). The mathematical reason why each theorem is true I have not investigated.", "caption"))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Welke stelling zegt dat bijna alle rijen worden bereikt?", "Which theorem says that almost all rows are reached?", "b",
         [("A", "A"), ("B", "B"), ("C", "C")]),
        ("Wat zegt stelling C over zulke vormen?", "What does theorem C say about such forms?", "c",
         [("dat ze niet bestaan", "that they do not exist"), ("dat ze altijd klein zijn", "that they are always small"), ("dat ze niet klein kunnen zijn", "that they cannot be small")]),
        ("Welke rol heeft stelling A?", "What role does theorem A have?", "a",
         [("het maakt een familie met kleine lifts en kleine index", "it makes a family with small lifts and small index"), ("het bewijst de Riemann-hypothese", "it proves the Riemann hypothesis"), ("het is de voorwaarde van Landau", "it is Landau's condition")])]))
    L["l3-3"] = page("3.3", "l3-2.html", "l3-4.html",
        ("A, B en C zoals ze er staan", "A, B and C as stated"),
        ("De drie zware stellingen in gewone taal, met de Lean-regels erbij.", "The three heavy theorems in plain words, with the Lean lines."),
        b, "", end=("Volgende: hoogten en de productformule", "Next: heights and the product formula"), status=STATUS3)

    # ------------------------------------------------------------ 3.4
    b = ""
    b += subject(1, "Twee manieren om de grootte van een getal te meten", "Two ways to measure the size of a number",
        P("Het gewone antwoord op \u2018hoe groot is dit getal?\u2019 is de absolute waarde. Wiskundigen kennen er nog een, per priemgetal <i>p</i>: de <b>p-adische grootte</b>. Die kijkt alleen hoe vaak <i>p</i> in het getal zit. Hoe vaker, hoe kleiner het getal voor <i>p</i>.",
          "The ordinary answer to \u2018how big is this number?\u2019 is the absolute value. Mathematicians know another one for every prime <i>p</i>: the <b>p-adic size</b>. It only looks at how often <i>p</i> occurs in the number. The more often, the smaller the number is for <i>p</i>.")
        + P("Voorbeeld: 12 = 2\u00b2 \u00b7 3. Voor <i>p</i> = 2 is de grootte 1/4 (want 2 zit er twee keer in), voor <i>p</i> = 3 is ze 1/3, voor elk ander priemgetal is ze 1. Voor een breuk telt een priemgetal in de noemer de andere kant op.",
            "Example: 12 = 2\u00b2 \u00b7 3. For <i>p</i> = 2 the size is 1/4 (because 2 occurs twice), for <i>p</i> = 3 it is 1/3, for every other prime it is 1. For a fraction, a prime in the denominator counts the other way."))
    b += subject(2, "De productformule", "The product formula",
        P("Neem een breuk <i>q</i> \u2260 0. Tel de logaritme van haar gewone grootte op bij de logaritmen van haar p-adische groottes voor alle priemgetallen. De som is <b>precies 0</b>. Dat is de productformule (in logaritmen). Probeer het zelf:",
          "Take a fraction <i>q</i> \u2260 0. Add the logarithm of its ordinary size to the logarithms of its p-adic sizes for all primes. The sum is <b>exactly 0</b>. That is the product formula (in logarithms). Try it yourself:")
        + '''<div class="figure"><div class="controls"><label>%s <input id="pn" type="number" min="1" max="999" value="12" oninput="pf()" style="width:5em"></label>
        <label>%s <input id="pd" type="number" min="1" max="999" value="35" oninput="pf()" style="width:5em"></label></div>
        <div id="pfout" class="caption"></div></div>''' % (N("teller:", "numerator:"), N("noemer:", "denominator:"))
        + P("In Lean staat dit als <code>log_product_formula</code>: voor een rationaal getal <i>q</i> \u2260 0 waarvan teller en noemer kleiner zijn dan <i>M</i> is log|<i>q</i>| plus de som van log|<i>q</i>|\u209a over de priemgetallen <i>p</i> < <i>M</i> gelijk aan 0.",
            "In Lean this is <code>log_product_formula</code>: for a rational number <i>q</i> \u2260 0 whose numerator and denominator are smaller than <i>M</i>, log|<i>q</i>| plus the sum of log|<i>q</i>|\u209a over the primes <i>p</i> < <i>M</i> equals 0.")
        + src('<a href="%sNew/Heights/Heights.lean#L26-L33">Heights.lean, regel 28</a> \u00b7 zelf gelezen', '<a href="%sNew/Heights/Heights.lean#L26-L33">Heights.lean, line 28</a> \u00b7 read by me', GH))
    b += subject(3, "Hoogte van een familie", "Height of a family",
        P("In het bewijs gaat het niet om één getal maar om een <b>familie</b> complexe getallen, één voor elk priemgetal <i>l</i> en elke manier om de complexe getallen met de <i>l</i>-adische getallen te vergelijken. De bron zegt dat zo'n familie <b>hoogte hoogstens <i>c</i></b> heeft als er één getal <i>H</i> \u2260 0 is waarmee alle groottes samen, bij elkaar opgeteld in logaritmen, hoogstens <i>c</i> worden. Het is dus een gezamenlijke maat voor \u2018hoe groot\u2019 de familie is, over alle plaatsen tegelijk.",
          "In the proof it is not about one number but about a <b>family</b> of complex numbers, one for every prime <i>l</i> and every way of comparing the complex numbers with the <i>l</i>-adic numbers. The source says such a family has <b>height at most <i>c</i></b> if there is one number <i>H</i> \u2260 0 with which all the sizes together, added in logarithms, are at most <i>c</i>. So it is a joint measure of \u2018how large\u2019 the family is, over all places at once.")
        + '''<table class="nice"><tr><th>%s</th><th>%s</th></tr>
        <tr><td><code>HeightLe.mul</code></td><td>%s</td></tr>
        <tr><td><code>HeightLe.pow</code></td><td>%s</td></tr>
        <tr><td><code>HeightLe.prod</code></td><td>%s</td></tr>
        <tr><td><code>HeightLe.mono</code></td><td>%s</td></tr></table>''' % (
            N("Regel in Lean", "Rule in Lean"), N("Wat ze zegt", "What it says"),
            N("hoogte hoogstens <i>c</i> en <i>c\u2032</i> voor twee families: het product heeft hoogte hoogstens <i>c</i> + <i>c\u2032</i>", "height at most <i>c</i> and <i>c\u2032</i> for two families: the product has height at most <i>c</i> + <i>c\u2032</i>"),
            N("een <i>n</i>-de macht heeft hoogte hoogstens <i>n</i> \u00b7 <i>c</i>", "an <i>n</i>-th power has height at most <i>n</i> \u00b7 <i>c</i>"),
            N("hetzelfde voor een eindig product: de bovengrenzen worden opgeteld", "the same for a finite product: the upper bounds are added"),
            N("een familie die op elke plaats niet groter is, heeft een niet grotere hoogtegrens", "a family that is nowhere larger has no larger height bound"))
        + src('<a href="%sNew/Heights/Heights.lean#L21-L63">Heights.lean, 21\u201363</a> \u00b7 zelf gelezen', '<a href="%sNew/Heights/Heights.lean#L21-L63">Heights.lean, 21\u201363</a> \u00b7 read by me', GH))
    b += subject(4, "De 1 kan geen negatieve hoogte hebben", "The number 1 cannot have a negative height",
        P("De belangrijkste regel is de laatste in het bestand: als de constante familie 1 hoogte hoogstens <i>c</i> heeft, dan is <i>c</i> \u2265 0. De bron noemt dit zelf de productformule. Je kunt de grootte van de 1 niet \u2018goedkoop\u2019 maken: de gewone grootte en de p-adische groottes kunnen elkaar niet allemaal ver onder nul drukken.",
          "The most important rule is the last one in the file: if the constant family 1 has height at most <i>c</i>, then <i>c</i> \u2265 0. The source itself calls this the product formula. You cannot make the size of 1 \u2018cheap\u2019: the ordinary size and the p-adic sizes cannot all push each other far below zero.")
        + '<pre>lemma HeightLe.nonneg (h : HeightLe c 1) : 0 \u2264 c</pre>'
        + src('<a href="%sNew/Heights/Heights.lean#L63-L65">HeightLe.nonneg, regel 65</a> \u00b7 zelf gelezen', '<a href="%sNew/Heights/Heights.lean#L63-L65">HeightLe.nonneg, line 65</a> \u00b7 read by me', GH))
    b += subject(5, "Waarvoor het dient: de ondergrens van stelling C", "What it is for: the lower limit of theorem C",
        P("Het bewijs van stelling C (les 3.3) gebruikt een kunstgreep. Twee grootheden, <code>(\U0001d537\u03b8/\U0001d5371)\u00b2</code> en <code>(\U0001d5371\u00b2/\U0001d537\u03b8\u00b2)</code>, hebben als product precies 1. Hun hoogten tellen op (regel <code>mul</code>). De hoogte van 1 mag niet negatief zijn (<code>nonneg</code>). Dus de som van de twee hoogtegrenzen is niet negatief, en dat geeft de ondergrens <i>D</i>(<i>h</i>_main \u2212 3<i>L</i>) \u2264 <i>V</i> + 2<i>\u03b4</i>.",
          "The proof of theorem C (lesson 3.3) uses a trick. Two quantities, <code>(\U0001d537\u03b8/\U0001d5371)\u00b2</code> and <code>(\U0001d5371\u00b2/\U0001d537\u03b8\u00b2)</code>, have product exactly 1. Their heights add (rule <code>mul</code>). The height of 1 may not be negative (<code>nonneg</code>). So the sum of the two height bounds is not negative, and that gives the lower limit <i>D</i>(<i>h</i>_main \u2212 3<i>L</i>) \u2264 <i>V</i> + 2<i>\u03b4</i>.")
        + P("Dat is het commentaar in de bron zelf: \u2018heights add, and the height of 1 is \u2265 0\u2019. Wat \U0001d537 en \u03b8 precies zijn, valt buiten deze les.",
            "That is the comment in the source itself: \u2018heights add, and the height of 1 is \u2265 0\u2019. What \U0001d537 and \u03b8 exactly are falls outside this lesson.", "caption")
        + src('<a href="%sNew/Endgame/LongForms.lean#L63-L73">integral_forms_long, 63\u201373</a> \u00b7 zelf gelezen', '<a href="%sNew/Endgame/LongForms.lean#L63-L73">integral_forms_long, 63\u201373</a> \u00b7 read by me', GH))
    b += subject("\u2713", "Controleer jezelf", "Check yourself", quiz([
        ("Wat is de p-adische grootte van 12 voor p = 2?", "What is the p-adic size of 12 for p = 2?", "b",
         [("12", "12"), ("1/4", "1/4"), ("2", "2")]),
        ("Wat zegt de productformule?", "What does the product formula say?", "a",
         [("de logaritmen van alle groottes van een breuk tellen op tot 0", "the logarithms of all sizes of a fraction add up to 0"), ("elke breuk is een priemgetal", "every fraction is a prime"), ("de hoogte van 1 is negatief", "the height of 1 is negative")]),
        ("Hoe leidt men de ondergrens in stelling C af?", "How is the lower limit in theorem C derived?", "c",
         [("door te raden", "by guessing"), ("door Lean te herstarten", "by restarting Lean"), ("twee grootheden met product 1: hoogten tellen op en de hoogte van 1 is niet negatief", "two quantities with product 1: heights add and the height of 1 is not negative")])]))
    js = """function pf(){var n=Math.max(1,Math.min(999,parseInt(document.getElementById('pn').value,10)||1)),d=Math.max(1,Math.min(999,parseInt(document.getElementById('pd').value,10)||1));
function fac(m){var f={},p=2;while(m>1&&p<=m){while(m%p===0){f[p]=(f[p]||0)+1;m=m/p;}p++;}return f;}
var fn=fac(n),fd=fac(d),ps={},k;for(k in fn)ps[k]=1;for(k in fd)ps[k]=1;
var lq=Math.log(n/d),sum=lq,rows='<tr><td>\u221e</td><td>'+lq.toFixed(4)+'</td></tr>';
Object.keys(ps).map(Number).sort(function(a,b){return a-b;}).forEach(function(p){var v=(fn[p]||0)-(fd[p]||0);var t=-v*Math.log(p);sum+=t;rows+='<tr><td>p = '+p+'</td><td>'+t.toFixed(4)+'</td></tr>';});
document.getElementById('pfout').innerHTML='<table class="nice"><tr><th>plaats / place</th><th>log |q|</th></tr>'+rows+'<tr><td><b>som / sum</b></td><td><b>'+(Math.abs(sum)<1e-9?'0':sum.toFixed(6))+'</b></td></tr></table>';}
document.addEventListener('DOMContentLoaded',pf);"""
    L["l3-4"] = page("3.4", "l3-3.html", "l3-5.html",
        ("Hoogten en de productformule", "Heights and the product formula"),
        ("Een maat voor de grootte van een familie getallen, en waarom de 1 niet negatief kan zijn.", "A measure of the size of a family of numbers, and why 1 cannot be negative."),
        b, js, end=("Volgende: rijen, kolommen en de keten van liften", "Next: rows, columns and the chain of lifts"), status=STATUS3)

    # ------------------------------------------------------------ 3.5
    b = ""
    b += subject(1, "Twee kanten: kolommen en rijen", "Two sides: columns and rows",
        P("De gids van de compacte editie beschrijft twee soorten objecten. <b>Kolommen</b> zijn algebra\u00efsche vormen op een zogenoemde <i>definiete</i> groep U(<i>k</i>). <b>Rijen</b> zijn goede vormen (cuspvormen) op een <i>onbepaalde</i> groep U(<i>r</i>); die rijen zijn het doel. Je hoeft niet te weten wat \u2018definiet\u2019 en \u2018onbepaald\u2019 precies betekenen. Onthoud: er is een <b>kleine kant</b> met kolommen en een <b>grote doelkant</b> met rijen, De (geprojecteerde) Poincaré-reeks brengt kolommen naar rijen, en de keten van theta-liften wordt daarna op de rijen toegepast.",
          "The guide of the compact edition describes two kinds of objects. <b>Columns</b> are algebraic forms on a so-called <i>definite</i> group U(<i>k</i>). <b>Rows</b> are good forms (cusp forms) on an <i>indefinite</i> group U(<i>r</i>); these rows are the target. You do not need to know exactly what \u2018definite\u2019 and \u2018indefinite\u2019 mean. Remember: there is a <b>small side</b> with columns and a <b>big target side</b> with rows, The (projected) Poincar\u00e9 series carries columns to rows, and the chain of theta lifts is then applied to the rows.")
        + src('<a href="%sGUIDE.md">GUIDE.md, \u00a73 (de tabel met letters)</a> \u00b7 zelf gelezen', '<a href="%sGUIDE.md">GUIDE.md, \u00a73 (the table of letters)</a> \u00b7 read by me', GC))
    b += subject(2, "Een keten van liften", "A chain of lifts",
        P("Een <b>theta-lift</b> maakt uit een vorm op het ene object een vorm op een ander. Het bewijs doet dat niet één keer maar <i>m</i> keer achter elkaar, met <i>m</i> tussen \u221a<i>x</i> en 2\u221a<i>x</i>: een <b>keten</b>. Elke lift in de keten levert een vaste winst op. De bron zegt: elke lift wint <code>rowDim \u00b7 k \u00b7 U</code> op de triviale twist.",
          "A <b>theta lift</b> makes a form on another object from a form on one object. The proof does this not once but <i>m</i> times in a row, with <i>m</i> between \u221a<i>x</i> and 2\u221a<i>x</i>: a <b>chain</b>. Every lift in the chain yields a fixed gain. The source says: each lift gains <code>rowDim \u00b7 k \u00b7 U</code> on the trivial twist.")
        + P("Dat verklaart de naam van de hoofdgrootte uit les 3.2: <code>mainHeight</code> = <i>m</i> \u00b7 <i>k</i> \u00b7 <i>U</i>. Het is het aantal liften maal de winst per lift (per dimensie van de rijen).",
            "That explains the name of the main amount from lesson 3.2: <code>mainHeight</code> = <i>m</i> \u00b7 <i>k</i> \u00b7 <i>U</i>. It is the number of lifts times the gain per lift (per dimension of the rows).")
        + src('<a href="%sNew/Main.lean#L1-L115">Main.lean, de kop</a> \u00b7 <a href="%sNew/Endgame/ShortAndEnough.lean#L32">mainHeight, regel 32</a> \u00b7 zelf gelezen', '<a href="%sNew/Main.lean#L1-L115">Main.lean, the header</a> \u00b7 <a href="%sNew/Endgame/ShortAndEnough.lean#L32">mainHeight, line 32</a> \u00b7 read by me', GH, GH))
    b += subject(3, "Waarom zoveel liften?", "Why so many lifts?",
        P("De ongelijkheid (\u22c6) begrenst <i>m</i> keer de restfout, niet de restfout zelf. Na delen door <i>m</i> is de grens dus sterker naarmate er meer liften zijn. De bron legt het aantal vast: <i>m</i> ligt tussen \u221a<i>x</i> en 2\u221a<i>x</i>, en zegt erbij: \u2018the saving x^(-1/2) is 1/m\u2019. De bovengrens is in de bron een eis; volgens de uiteenzetting van W. D. Banks (arXiv 2612.09198, sectie 9.1) is ze vooral nodig in stelling C, waar elke lift iets kost dat met <i>m</i> meegroeit (les 4.2). Een eerdere versie van deze les toonde hier twee kosten in evenwicht; dat beeld is niet door de bron gedekt.",
          "Inequality (\u22c6) bounds <i>m</i> times the remainder, not the remainder itself. After dividing by <i>m</i> the bound is therefore stronger the more lifts there are. The source fixes the number: <i>m</i> lies between \u221a<i>x</i> and 2\u221a<i>x</i>, and adds: \u2018the saving x^(-1/2) is 1/m\u2019. In the source the upper bound is a requirement; according to the exposition by W. D. Banks (arXiv 2612.09198, section 9.1) it is needed chiefly in theorem C, where every lift costs something that grows with <i>m</i> (lesson 4.2). An earlier version of this lesson showed two costs in balance here; that picture is not covered by the source.")
        + """<div class="figure"><div class="controls"><label>x = 10<sup>k</sup>, k = <input id="mm" type="range" min="2" max="12" value="4" oninput="chain()"> <b id="mv">4</b></label></div>
        <div class="stat-row"><div class="stat">\u221ax: <b id="c1">\u2013</b></div><div class="stat">2\u221ax: <b id="c2">\u2013</b></div><div class="stat">1/m: <b id="c3">\u2013</b></div></div>
        <p id="ct" class="caption"></p></div>""")
    b += subject(4, "De zaagschommel", "The seesaw",
        P("De sleutel is de <b>seesaw-identiteit</b> (zaagschommel). In de bron staat, in mijn eigen woorden: de keten van liften van een kolom <i>φ</i> aan de kleine kant is een <b>vaste constante</b> (niet nul, onafhankelijk van <i>φ</i> en van de twist) maal de keten van liften van de <b>Poincar\u00e9-reeks</b> van <i>φ</i> aan de grote kant. Het is hetzelfde resultaat, op twee manieren berekend, zoals twee kinderen op een schommel dezelfde balk delen.",
          "The key is the <b>seesaw identity</b>. The source says, in my own words: the chain of lifts of a column <i>φ</i> on the small side is a <b>fixed constant</b> (non-zero, independent of <i>φ</i> and of the twist) times the chain of lifts of the <b>Poincar\u00e9 series</b> of <i>φ</i> on the big side. It is the same result, computed in two ways, like two children sharing one plank on a seesaw.")
        + P("Elke kant geeft iets anders. Aan de kolommenkant geven de \u2018jets\u2019 (een soort afgeleiden) <b>grootte en deelbaarheid</b>: dat is stelling A. Aan de rijenkant vult de Poincar\u00e9-reeks <b>de rijen</b>: dat is stelling B. De bron zegt het zo: \u2018with jets giving size and divisibility and the series giving the filling of the rows\u2019.",
            "Each side gives something different. On the column side the \u2018jets\u2019 (a kind of derivatives) give <b>size and divisibility</b>: that is theorem A. On the row side the Poincar\u00e9 series fills <b>the rows</b>: that is theorem B. The source puts it like this: \u2018with jets giving size and divisibility and the series giving the filling of the rows\u2019.", "caption")
        + src('<a href="%sNew/Seesaw/SeesawTheorem.lean#L1-L27">SeesawTheorem.lean, de kop</a> \u00b7 zelf gelezen', '<a href="%sNew/Seesaw/SeesawTheorem.lean#L1-L27">SeesawTheorem.lean, the header</a> \u00b7 read by me', GH))
    b += subject(5, "Wat bekend is en wat nieuw", "What is known and what is new",
        P("In de kop noemt de bron wat al bekend is: dat een Bessel- of Fourier\u2013Jacobi-periode een theta-lift overleeft, lokaal en globaal, en dat perioden op definiete groepen eindige sommen over nevenklassen zijn. De bron noemt hierbij verwant werk van onder meer B. Wang (2025), Gomez\u2013Zhu (2014) en Gan\u2013Ichino (2016). Wat nieuw is, is het samenvoegen tot één keten met beheersbare noemers.",
          "In the header the source names what is already known: that a Bessel or Fourier\u2013Jacobi period survives a theta lift, locally and globally, and that periods on definite groups are finite sums over cosets. The source names related work here by, among others, B. Wang (2025), Gomez\u2013Zhu (2014) and Gan\u2013Ichino (2016). What is new is putting these together into one chain with controllable denominators.")
        + P("Of dat \u2018nieuw\u2019 klopt, kan ik niet beoordelen: ik geef alleen weer wat de bron over zichzelf zegt.", "Whether \u2018new\u2019 is right I cannot judge: I only report what the source says about itself.", "caption"))
    b += subject("\u2713", "Controleer jezelf", "Check yourself", quiz([
        ("Wat is een kolom in de bron?", "What is a column in the source?", "a",
         [("een algebra\u00efsche vorm op een definiete groep (de kleine kant)", "an algebraic form on a definite group (the small side)"), ("een kolom van een tabel", "a column of a table"), ("een priemgetal", "a prime")]),
        ("Waaruit bestaat de hoofdgrootte h_main?", "What does the main amount h_main consist of?", "c",
         [("de restfout", "the remainder"), ("het budget", "the budget"), ("het aantal liften m maal de winst per lift k \u00b7 U", "the number of lifts m times the gain per lift k \u00b7 U")]),
        ("Wat zegt de seesaw-identiteit?", "What does the seesaw identity say?", "b",
         [("alle liften zijn nul", "all lifts are zero"), ("dezelfde keten kun je langs twee kanten berekenen, tot op een vaste constante", "the same chain can be computed from two sides, up to a fixed constant"), ("er is maar één lift", "there is only one lift")])]))
    js = """function chain(){var k=parseInt(document.getElementById('mm').value,10),x=Math.pow(10,k),s=Math.sqrt(x);document.getElementById('mv').textContent=k;
function f(v){return Math.round(v).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g,'\u2009');}
document.getElementById('c1').textContent=f(s);document.getElementById('c2').textContent=f(2*s);document.getElementById('c3').textContent='1/'+f(2*s)+' \u2026 1/'+f(s);
document.getElementById('ct').innerHTML='<span class="nl">Het aantal liften m ligt tussen '+f(s)+' en '+f(2*s)+'. Delen door m geeft de factor 1/\u221ax.</span><span class="en">The number of lifts m lies between '+f(s)+' and '+f(2*s)+'. Dividing by m gives the factor 1/\u221ax.</span>';}
document.addEventListener('DOMContentLoaded',chain);"""
    L["l3-5"] = page("3.5", "l3-4.html", "l3-6.html",
        ("Rijen, kolommen en de keten van liften", "Rows, columns and the chain of lifts"),
        ("De twee kanten van het bewijs, een keten van theta-liften en de zaagschommel die ze verbindt.", "The two sides of the proof, a chain of theta lifts and the seesaw that connects them."),
        b, js, end=("Volgende: het idee achter stelling B", "Next: the idea behind theorem B"), status=STATUS3)
    return L
