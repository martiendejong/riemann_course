# -*- coding: utf-8 -*-
"""Prerequisite course P5: Reading Lean. Four lessons for a reader who has read P1 to P4 and has never seen a proof assistant.
Source: the pinned compact edition (commit 72fead1), read as text. Every Lean quotation below is CUT from the pinned files by
line range at build time (function cut/pre), asserted against an expected snippet so a line shift breaks the build, and then
compared with the source again by tools/check_quotes.py. The own examples (two_add_two, Nat.add_comm, ...) are not from the
source and were NOT compiled: Lean is not installed on the machine where this course is made. The numbers d = 9239 and the
finite searches in the widgets were recomputed in Python. Nothing was built with lake. Written by AI, read by no human."""
import html
import io
import os
import re

ROOT = os.environ.get("GRH_COMPACT", "F:/projects/gleaner-ext/src/grh-lean/grh-compact")


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    GC = GH[:-len("src/")]          # base url of grh-compact/
    esc = lambda s: html.escape(s, quote=False)

    # ------------------------------------------------------------------ source access
    def cut(rel, a, b=None, expect=None):
        b = b or a
        with io.open(os.path.join(ROOT, rel), encoding="utf-8") as f:
            lines = f.read().split("\n")
        t = "\n".join(x.rstrip("\r").rstrip() for x in lines[a - 1:b])
        assert "\u2014" not in t, ("em dash in quoted lines", rel, a, b)
        if expect:
            assert expect in t, ("line drift", rel, a, b, expect)
        return t

    def shown(rel):
        return rel[4:] if rel.startswith("src/") else rel

    def lnk(rel, a=None, b=None):
        u = GC + rel + ("#L%d-L%d" % (a, b) if b and b != a else ("#L%d" % a if a else ""))
        name = shown(rel)
        if not a:
            return '<a href="%s">%s</a>' % (u, name)
        if b and b != a:
            return '<a href="%s">%s</a>' % (u, N("%s, regels %d tot %d" % (name, a, b), "%s, lines %d to %d" % (name, a, b)))
        return '<a href="%s">%s</a>' % (u, N("%s, regel %d" % (name, a), "%s, line %d" % (name, a)))

    def srcline(rel, a, b=None, nl="", en=""):
        return '<p class="src">%s · %s%s</p>' % (
            lnk(rel, a, b), N("letterlijk aangehaald, met een script uit het bestand geknipt", "quoted verbatim, cut from the file by a script"),
            N((" · " + nl) if nl else "", (" · " + en) if en else ""))

    def pre(rel, a, b=None, expect=None, nl="", en=""):
        return "<pre>" + esc(cut(rel, a, b, expect)) + "</pre>" + srcline(rel, a, b, nl, en)

    def ex(code, nl="eigen voorbeeld, niet uit de bron, niet gecompileerd", en="my own example, not from the source, not compiled"):
        return '<pre class="own">' + esc(code) + '</pre><p class="src">' + N(nl, en) + '</p>'

    def cite(rel, line, snippet):
        """a sentence quoted from a markdown file; the snippet must occur in that line"""
        t = cut(rel, line)
        assert snippet in t, ("cite", rel, line, snippet)
        return re.sub(r"`([^`]*)`", lambda m: "<code>" + m.group(1) + "</code>", esc(snippet))

    def ptable(text, rows, h1=("stuk", "piece"), h2=("leest als", "reads as")):
        out = '<table class="nice"><tr><th>%s</th><th>%s</th></tr>' % (N(*h1), N(*h2))
        pos = 0
        for piece, nl, en in rows:
            i = text.find(piece, pos)
            assert i >= 0, ("piece not found in order", piece)
            pos = i + len(piece)
            out += "<tr><td><code>%s</code></td><td>%s</td></tr>" % (esc(piece), N(nl, en))
        return out + "</table>"

    def clicky(text, specs, outid):
        out, pos = "", 0
        for piece, nl, en in specs:
            i = text.find(piece, pos)
            assert i >= 0, ("clicky piece not found in order", piece)
            out += esc(text[pos:i])
            out += ('<span class="lp" style="cursor:pointer;border-bottom:1px dotted;padding:0 1px" onclick="px(this)" data-nl="%s" data-en="%s">%s</span>'
                    % (html.escape(nl, quote=True), html.escape(en, quote=True), esc(piece)))
            pos = i + len(piece)
        return '<pre class="px">' + out + esc(text[pos:]) + "</pre>"

    def lk(x):
        return '<a href="l%s.html">%s</a>' % (x, x.replace("-", "."))

    def pk(x):
        return '<a href="p%s.html">P%s</a>' % (x, x.replace("-", "."))

    def D(s):
        return N(s.replace(".", ","), s)

    status = ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>'
              + P("Dit is geen bewijs van de Riemann-hypothese en de les is door AI geschreven; geen mens heeft haar nagelezen. Elke Lean-regel die als aanhaling staat, is met een script uit de gepinde bron (commit <code>72fead1</code>) geknipt en daarna met die bron vergeleken. Korte voorbeelden die niet uit de bron komen, zijn als <i>eigen voorbeeld</i> gemarkeerd: ik heb ze niet gecompileerd, want Lean staat niet op de machine waar deze cursus is gemaakt, en ik heb niets gebouwd. De status blijft: volgens anderen door machines gecontroleerd, door mensen niet beoordeeld.",
                "This is not a proof of the Riemann hypothesis and the lesson was written by AI; no human has proofread it. Every Lean line shown as a quotation was cut by a script from the pinned source (commit <code>72fead1</code>) and then compared with that source. Short examples that do not come from the source are marked <i>my own example</i>: I did not compile them, because Lean is not installed on the machine where this course is made, and I built nothing. The status stays: reported by others as machine-checked, not refereed by humans.")
              + '</div>')

    JS_COMMON = r"""function T(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
function num(id,def,lo,hi){var v=Math.round(+document.getElementById(id).value);if(isNaN(v))v=def;if(v<lo)v=lo;if(v>hi)v=hi;return v;}
"""
    JS_PX = r"""function px(el){var o=document.getElementById('pxout');var n=document.querySelectorAll('.lp');for(var i=0;i<n.length;i++)n[i].style.background='';el.style.background='rgba(120,200,160,.35)';
o.innerHTML='<span class="nl">'+el.getAttribute('data-nl')+'</span><span class="en">'+el.getAttribute('data-en')+'</span>';}
"""

    # ================================================================== P5.1
    b = ""
    b += subject(1, "Een scheidsrechter die elke stap natelt", "A referee who counts every step",
        P("Op papier controleert een lezer een bewijs door mee te denken. Hij kan een stap overslaan omdat die ‘wel zal kloppen’, en zo glipt er soms een fout doorheen. Een <b>bewijsassistent</b> (<i>proof assistant</i>) is een programma dat dat meedenken vervangt door natellen: het controleert dat elke stap volgt uit eerdere stappen volgens vaste regels, en slaat niets over.",
          "On paper, a reader checks a proof by thinking along. He may skip a step because it ‘will surely be fine’, and so an error sometimes slips through. A <b>proof assistant</b> is a program that replaces thinking along by counting: it checks that every step follows from earlier steps by fixed rules, and skips nothing.")
        + P("Lean is zo’n programma; er bestaan andere. In Lean is een bewijs een stuk tekst in een strenge taal. Het programma leest die tekst van boven naar beneden. Past een stap op de regels, dan gaat het door. Past hij niet, dan meldt het een fout bij precies die plek.",
            "Lean is such a program; others exist. In Lean a proof is a piece of text in a strict language. The program reads that text from top to bottom. If a step fits the rules it carries on. If not, it reports an error at exactly that spot.")
        + P("Een voorbeeld op papier. Gegeven: (1) als het regent, is de straat nat; (2) het regent. Conclusie: de straat is nat. De regel die je gebruikt heet <i>modus ponens</i>: uit ‘A’ en ‘als A dan B’ volgt ‘B’. Een bewijsassistent kent zulke regels in het klein; wat jij een ‘slimme stap’ noemt, wordt voor hem een rij van zulke kleine regels.",
            "An example on paper. Given: (1) if it rains, the street is wet; (2) it rains. Conclusion: the street is wet. The rule you use is called <i>modus ponens</i>: from ‘A’ and ‘if A then B’ follows ‘B’. A proof assistant knows such rules in miniature; what you call a ‘clever step’ becomes, for it, a sequence of such small rules."))
    b += subject(2, "Types en termen, in gewone woorden", "Types and terms, in plain words",
        P("In Lean heeft elk ding een <b>type</b>, zoals elk getal op school een soort heeft (geheel getal, breuk, complex getal). Je schrijft <code>x : T</code>, en leest: ‘<i>x</i> heeft type <i>T</i>’. Het ding zelf heet een <b>term</b>. Een paar voorbeelden (van mij, om te lezen):",
          "In Lean every thing has a <b>type</b>, just as every number at school has a kind (whole number, fraction, complex number). You write <code>x : T</code> and read: ‘<i>x</i> has type <i>T</i>’. The thing itself is called a <b>term</b>. A few examples (my own, to read):")
        + '<table class="nice"><tr><th>Lean</th><th>' + N("in woorden", "in words") + '</th></tr>'
        + '<tr><td><code>7 : ℕ</code></td><td>' + N("7 is een natuurlijk getal", "7 is a natural number") + '</td></tr>'
        + '<tr><td><code>2 + 2 = 4 : Prop</code></td><td>' + N("‘2 + 2 = 4’ is zelf iets met een type: <code>Prop</code>, het type van uitspraken", "‘2 + 2 = 4’ is itself something with a type: <code>Prop</code>, the type of statements") + '</td></tr>'
        + '<tr><td><code>h : 2 + 2 = 4</code></td><td>' + N("<code>h</code> is een bewijs van die uitspraak", "<code>h</code> is a proof of that statement") + '</td></tr></table>'
        + P("Het slimme idee: een uitspraak is zelf een type, en een <i>bewijs</i> van die uitspraak is een term van dat type. Een implicatie <code>A → B</code> is dan het type van de functies die een bewijs van <i>A</i> omzetten in een bewijs van <i>B</i>. Daarom hoor je wel: ‘een bewijs is een programma, een uitspraak is een type’.",
            "The clever idea: a statement is itself a type, and a <i>proof</i> of that statement is a term of that type. An implication <code>A → B</code> is then the type of the functions that turn a proof of <i>A</i> into a proof of <i>B</i>. That is why you sometimes hear: ‘a proof is a program, a statement is a type’.")
        + P("Neem dit als <b>één manier van denken</b>, geen volledige uitleg: de logica eronder is dieper dan dit. Voor deze cursus is alleen nodig dat je <code>x : T</code> kunt lezen en weet dat de uitspraak links van <code>:=</code> staat en het bewijs rechts ervan.",
            "Take this as <b>one way of thinking</b>, not a full explanation: the logic underneath is deeper than this. For this course you only need to be able to read <code>x : T</code> and to know that the statement stands to the left of <code>:=</code> and the proof to the right."))
    b += subject(3, "Uitgewerkt: drie kleine bewijzen", "Worked example: three small proofs",
        P("Drie voorbeelden van mezelf. Ze staan er om te lezen; ik heb ze <b>niet gecompileerd</b>. Voor zover ik weet zijn het geldige Lean 4 met Mathlib (de eerste gebruikt <code>norm_num</code>, een hulpje uit Mathlib, vandaar <code>import Mathlib</code>).",
          "Three examples of my own. They are there to be read; I did <b>not compile</b> them. As far as I know they are valid Lean 4 with Mathlib (the first uses <code>norm_num</code>, a helper from Mathlib, hence <code>import Mathlib</code>).")
        + ex("import Mathlib\n\ntheorem two_add_two : 2 + 2 = 4 := by norm_num\n\nexample (a b : Nat) : a + b = b + a := Nat.add_comm a b\n\nexample (p q : Prop) (hp : p) (hpq : p → q) : q := hpq hp")
        + P("<b>Regel 3.</b> <code>theorem</code>: wat volgt is een stelling. <code>two_add_two</code>: de naam, vrij gekozen. <code>: 2 + 2 = 4</code>: de uitspraak. <code>:=</code>: ‘en het bewijs is’. <code>by norm_num</code>: ‘laat het hulpje <code>norm_num</code> een bewijs bouwen’; het rekent getallen uit.",
            "<b>Line 3.</b> <code>theorem</code>: what follows is a theorem. <code>two_add_two</code>: the name, freely chosen. <code>: 2 + 2 = 4</code>: the statement. <code>:=</code>: ‘and the proof is’. <code>by norm_num</code>: ‘let the helper <code>norm_num</code> build a proof’; it works out numbers.")
        + P("<b>Regel 5.</b> <code>example</code> is een stelling zonder naam. <code>(a b : Nat)</code>: ‘voor alle natuurlijke getallen <i>a</i> en <i>b</i>’ (<code>Nat</code> is hetzelfde als ℕ). Het bewijs <code>Nat.add_comm a b</code> is een stelling uit Lean’s bibliotheek, die zegt dat optellen van volgorde onafhankelijk is, toegepast op <i>a</i> en <i>b</i>. Een stelling met ‘voor alle’ gedraagt zich als een functie: je geeft <i>a</i> en <i>b</i>, en je krijgt het bewijs voor die twee.",
            "<b>Line 5.</b> <code>example</code> is a theorem without a name. <code>(a b : Nat)</code>: ‘for all natural numbers <i>a</i> and <i>b</i>’ (<code>Nat</code> is the same as ℕ). The proof <code>Nat.add_comm a b</code> is a theorem from Lean’s library, saying that addition does not depend on the order, applied to <i>a</i> and <i>b</i>. A theorem with ‘for all’ behaves like a function: you give <i>a</i> and <i>b</i>, and you get the proof for those two.")
        + P("<b>Regel 7.</b> Twee aannames: <code>hp : p</code> (een bewijs van <i>p</i>) en <code>hpq : p → q</code> (een bewijs dat <i>p</i> tot <i>q</i> leidt). Het bewijs <code>hpq hp</code> is gewoon functie-toepassing: <code>hpq</code> toegepast op <code>hp</code> geeft een bewijs van <i>q</i>. Het is precies de modus ponens van sectie 1, de straat die nat is.",
            "<b>Line 7.</b> Two assumptions: <code>hp : p</code> (a proof of <i>p</i>) and <code>hpq : p → q</code> (a proof that <i>p</i> leads to <i>q</i>). The proof <code>hpq hp</code> is plain function application: <code>hpq</code> applied to <code>hp</code> gives a proof of <i>q</i>. It is exactly the modus ponens of section 1, the wet street.")
        + P("Zelfde vorm in het echte bewijs. Dit is de eerste van de vijf eindstellingen, <code>theorem</code>, naam, <code>:</code>, uitspraak, <code>:=</code>, en als bewijs twee namen achter elkaar (de ene toegepast op de andere). Hoe je die regel in stukken leest, staat in les " + lk("5-1") + ".",
            "Same shape in the real proof. This is the first of the five final theorems: <code>theorem</code>, name, <code>:</code>, statement, <code>:=</code>, and as proof two names one after the other (the one applied to the other). How to read that line in pieces is in lesson " + lk("5-1") + ".")
        + pre("src/Main.lean", 4, expect="theorem riemannHypothesis")
        + P("Een handig hulpmiddel bij het lezen: het commando <code>#check</code> vraagt Lean naar het type van een term, bijvoorbeeld <code>#check Nat.add_comm</code>. Ik heb het niet uitgevoerd, dus ik laat de uitvoer weg.",
            "A handy reading aid: the command <code>#check</code> asks Lean for the type of a term, for example <code>#check Nat.add_comm</code>. I did not run it, so I leave out the output."))
    b += subject(4, "Wat ‘gecontroleerd’ betekent", "What ‘checked’ means",
        P("Lean heeft een klein deel dat de regels toepast: de <b>kernel</b>. Hulpjes zoals <code>norm_num</code> (<b>tactieken</b>) zoeken een bewijs, maar wat ze opleveren is weer een term die de kernel nakijkt. Bouwt een hulpje onzin, dan keurt de kernel die af. Je hoeft de hulpjes dus niet te vertrouwen, alleen de kernel. Meer daarover, en over de grenzen, staat in les " + lk("2-1") + ".",
          "Lean has a small part that applies the rules: the <b>kernel</b>. Helpers such as <code>norm_num</code> (<b>tactics</b>) search for a proof, but what they deliver is again a term that the kernel checks. If a helper builds nonsense, the kernel rejects it. So you do not have to trust the helpers, only the kernel. More about that, and about the limits, is in lesson " + lk("2-1") + ".")
        + P("Wat Lean <b>niet</b> controleert: of de opgeschreven uitspraak betekent wat jij bedoelt, en of de uitleg in commentaar klopt. Een stelling met als uitspraak <code>True</code> wordt zonder moeite aanvaard (<code>theorem t : True := trivial</code>) en zegt niets. Daarom lees je bij elk bewijs <i>eerst de uitspraak</i>. Je kunt een bewijs dus alleen vertrouwen voor zover je de uitspraak vertrouwt; dat komt in " + pk("5-3") + " aan bod.",
            "What Lean <b>does not</b> check: whether the written statement means what you intend, and whether the explanation in comments is right. A theorem whose statement is <code>True</code> is accepted without effort (<code>theorem t : True := trivial</code>) and says nothing. That is why with every proof you read <i>the statement first</i>. So you can trust a proof only to the extent that you trust its statement; that comes up in " + pk("5-3") + ".")
        + '<div class="callout"><div class="title">' + N("Drie verschillende dingen", "Three different things") + '</div>'
        + P("‘Door Lean gecontroleerd’ is niet hetzelfde als ‘door een mens begrepen’, en ook niet als ‘door vakgenoten beoordeeld’. Dit bewijs is volgens anderen machinaal gecontroleerd; de andere twee zijn (nog) niet gebeurd. Dat gat is de reden van deze cursus.",
            "‘Checked by Lean’ is not the same as ‘understood by a person’, nor as ‘refereed by colleagues’. This proof is reported by others as machine-checked; the other two have not (yet) happened. That gap is the reason for this course.") + '</div>')
    b += subject(5, "Wat je in dit blok leert", "What you learn in this block",
        P("De rest van dit blok gaat over lezen, niet over schrijven. Alles is gewone tekst, ook de Lean-bestanden: je kunt ze in een browser op GitHub openen, zonder iets te installeren.",
          "The rest of this block is about reading, not writing. Everything is plain text, including the Lean files: you can open them in a browser on GitHub, without installing anything.")
        + '<table class="nice"><tr><th>' + N("les", "lesson") + '</th><th>' + N("je leert", "you learn") + '</th></tr>'
        + '<tr><td>' + pk("5-2") + '</td><td>' + N("<code>def</code>, <code>theorem</code>, <code>structure</code>, haakjes om argumenten, ∀ en ∃, en wat <code>sorry</code> en een axioma zijn", "<code>def</code>, <code>theorem</code>, <code>structure</code>, brackets around arguments, ∀ and ∃, and what <code>sorry</code> and an axiom are") + '</td></tr>'
        + '<tr><td>' + pk("5-3") + '</td><td>' + N("de vijf eindstellingen en de vier definities in <code>Statements.lean</code>, regel voor regel", "the five final theorems and the four definitions in <code>Statements.lean</code>, line by line") + '</td></tr>'
        + '<tr><td>' + pk("5-4") + '</td><td>' + N("wat je vertrouwt, wat niet gecontroleerd wordt, en hoe je het zelf nacontroleert", "what you trust, what is not checked, and how to re-check it yourself") + '</td></tr></table>'
        + P("Wil je daarna de echte Lean-regels uit het bewijs lezen, dan zijn les " + lk("5-1") + " en les " + lk("8-1") + " de volgende stap; die gaan ervan uit dat je dit blok kent.",
            "If you then want to read the real Lean lines from the proof, lesson " + lk("5-1") + " and lesson " + lk("8-1") + " are the next step; they assume you know this block."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat doet een bewijsassistent als Lean?", "What does a proof assistant such as Lean do?", "b",
         [("hij bedenkt zelf elk bewijs", "it thinks up every proof itself"), ("hij controleert dat elke stap volgt uit eerdere stappen volgens vaste regels", "it checks that every step follows from earlier steps by fixed rules"), ("hij beoordeelt of een stelling interessant is", "it judges whether a theorem is interesting")]),
        ("Wat is het type van <code>2 + 2 = 4</code>?", "What is the type of <code>2 + 2 = 4</code>?", "c",
         [("<code>ℕ</code>", "<code>ℕ</code>"), ("<code>True</code>", "<code>True</code>"), ("<code>Prop</code>, het type van uitspraken", "<code>Prop</code>, the type of statements")]),
        ("Controleert Lean of de opgeschreven stelling betekent wat jij bedoelt?", "Does Lean check that the written theorem means what you intend?", "a",
         [("nee, dat moet een mens lezen", "no, a human has to read that"), ("ja, altijd", "yes, always"), ("alleen als er <code>by</code> staat", "only when there is a <code>by</code>")])]))
    L["p5-1"] = page("P5.1", "p4-6.html", "p5-2.html",
        ("Wat een bewijsassistent is", "What a proof assistant is"),
        ("Een programma dat elke stap van een bewijs natelt; types en termen in gewone woorden; en je eerste kleine Lean-bewijzen om te lezen.",
         "A program that counts every step of a proof; types and terms in plain words; and your first small Lean proofs to read."),
        b, "", end=("Volgende: P5.2", "Next: P5.2"), status=status)

    # ================================================================== P5.2
    stz = cut("src/Statements.lean", 3, 4, "RiemannZetaZerosOnLine")
    b = ""
    b += subject(1, "def en theorem: een uitspraak, en een uitspraak met bewijs", "def and theorem: a statement, and a statement with proof",
        P("Twee woorden komen in vrijwel elke Lean-regel van het bewijs voor. <code>def</code> geeft een <b>naam aan iets</b>: een getal, een functie of een uitspraak. <code>theorem</code> zegt: <b>‘deze uitspraak is waar, en hier is het bewijs’</b>. Dat verschil is het belangrijkste wat je in dit blok leert.",
          "Two words occur in almost every Lean line of the proof. <code>def</code> gives <b>a name to something</b>: a number, a function or a statement. <code>theorem</code> says: <b>‘this statement is true, and here is the proof’</b>. That difference is the most important thing you learn in this block.")
        + pre("src/Statements.lean", 3, 4, "RiemannZetaZerosOnLine")
        + P("Hier staat <code>def … : Prop :=</code>. <code>Prop</code> is het type van uitspraken (les " + pk("5-1") + "). Dus dit geeft de naam <code>RiemannZetaZerosOnLine</code> aan een <i>uitspraak</i>. Er wordt niets beweerd: je mag in Lean een onware uitspraak een naam geven. Pas een <code>theorem</code> met die uitspraak als type beweert dat ze waar is en vraagt een bewijs:",
            "Here we have <code>def … : Prop :=</code>. <code>Prop</code> is the type of statements (lesson " + pk("5-1") + "). So this gives the name <code>RiemannZetaZerosOnLine</code> to a <i>statement</i>. Nothing is asserted: in Lean you may give a name to a false statement. Only a <code>theorem</code> with that statement as its type asserts it is true and asks for a proof:")
        + pre("src/Main.lean", 6, expect="riemannZeta_eq_zero_re")
        + P("Een paar verwante woorden die je tegenkomt: <code>lemma</code> werkt als <code>theorem</code> (Mathlib voegt het woord toe; de bron gebruikt beide), <code>example</code> is een stelling zonder naam (zie " + pk("5-1") + "), en <code>abbrev</code> is een <code>def</code> met een korte naam die Lean zonder omhaal als hetzelfde ziet als wat hij betekent. Een echt voorbeeld:",
            "A few related words you will meet: <code>lemma</code> works like <code>theorem</code> (Mathlib adds the word; the source uses both), <code>example</code> is a theorem without a name (see " + pk("5-1") + "), and <code>abbrev</code> is a <code>def</code> with a short name that Lean simply treats as the same as what it stands for. A real example:")
        + pre("src/New/Data/Different.lean", 63, 64, "abbrev K", nl="de docstring boven de regel is commentaar voor mensen", en="the docstring above the line is a comment for humans"))
    b += subject(2, "Een structure bundelt gegevens met hun eigenschappen", "A structure bundles data with their properties",
        P("Een <b>structure</b> is een bundel: een rij velden, elk met een naam en een type. Het bewijs gebruikt er een om zijn twee basisgetallen vast te leggen, met alles wat daarvan waar moet zijn. In de gids van de editie heet dit <code>Parameters</code> (de letters <i>N</i>₀ en <i>d</i>).",
          "A <b>structure</b> is a bundle: a list of fields, each with a name and a type. The proof uses one to fix its two basic numbers together with everything that has to be true of them. In the guide of the edition it is called <code>Parameters</code> (the letters <i>N</i>₀ and <i>d</i>).")
        + pre("src/New/Data/Different.lean", 21, 28, "structure Parameters")
        + P("Lees het zo. De eerste regels zijn een docstring (commentaar tussen <code>/--</code> en <code>-/</code>). <code>@[local grind]</code> is een label voor het zoekhulpje <code>grind</code>; voor het lezen van de uitspraak hoef je het niet te kennen. Dan <code>structure Parameters where</code> en vijf velden:",
            "Read it like this. The first lines are a docstring (comment between <code>/--</code> and <code>-/</code>). <code>@[local grind]</code> is a label for the search helper <code>grind</code>; you do not need it to read the statement. Then <code>structure Parameters where</code> and its fields:")
        + '<table class="nice"><tr><th>' + N("veld", "field") + '</th><th>' + N("soort", "kind") + '</th><th>' + N("betekenis", "meaning") + '</th></tr>'
        + '<tr><td><code>N₀ d : ℕ</code></td><td>' + N("gegevens", "data") + '</td><td>' + N("twee natuurlijke getallen", "two natural numbers") + '</td></tr>'
        + '<tr><td><code>dvd_N₀</code></td><td>' + N("bewijs", "proof") + '</td><td>' + N("<code>18480 ∣ N₀</code>: 18480 deelt <i>N</i>₀", "<code>18480 ∣ N₀</code>: 18480 divides <i>N</i>₀") + '</td></tr>'
        + '<tr><td><code>d_prime</code></td><td>' + N("bewijs", "proof") + '</td><td>' + N("<code>d.Prime</code>: <i>d</i> is een priemgetal", "<code>d.Prime</code>: <i>d</i> is a prime") + '</td></tr>'
        + '<tr><td><code>d_congr</code></td><td>' + N("bewijs", "proof") + '</td><td>' + N("<i>N</i>₀ deelt 2(<i>d</i> + 1) maar niet <i>d</i> + 1", "<i>N</i>₀ divides 2(<i>d</i> + 1) but not <i>d</i> + 1") + '</td></tr></table>'
        + P("Het bijzondere: velden mogen <b>bewijzen</b> zijn. Een <code>P : Parameters</code> bestaat dus alleen als iemand de drie eigenschappen heeft aangetoond. Het commentaar op regels 21, 22 en 27 zegt dat dit betekent: <i>d</i> ≡ <i>N</i>₀/2 − 1 modulo <i>N</i>₀. Dat commentaar controleert Lean niet; de eigenschap <code>d_congr</code> wel.",
            "The special thing: fields may be <b>proofs</b>. So a <code>P : Parameters</code> exists only if someone has shown the three properties. The comments on lines 21, 22 and 27 say this means <i>d</i> ≡ <i>N</i>₀/2 − 1 modulo <i>N</i>₀. Lean does not check those comments; it does check the property <code>d_congr</code>.")
        + P("<b>Uitgewerkt, met getallen.</b> Neem <i>N</i>₀ = 18480 (het kleinste positieve getal dat <code>dvd_N₀</code> toestaat) en <i>d</i> = 9239. Ik heb met Python nagerekend: 9239 is een priemgetal, 2(9239 + 1) = 18480 is deelbaar door 18480, en 9239 + 1 = 9240 niet. Ook geldt 9239 ≡ 7 modulo 8, zoals les " + lk("8-1") + " zegt dat de top altijd nodig heeft. Dus zulke waarden bestaan, tenminste voor dit paar; dat is mijn berekening, geen Lean-uitvoer.",
            "<b>Worked with numbers.</b> Take <i>N</i>₀ = 18480 (the smallest positive number <code>dvd_N₀</code> allows) and <i>d</i> = 9239. I checked with Python: 9239 is prime, 2(9239 + 1) = 18480 is divisible by 18480, and 9239 + 1 = 9240 is not. Also 9239 ≡ 7 modulo 8, as lesson " + lk("8-1") + " says the top always needs. So such values exist, at least for this pair; that is my computation, not Lean output.")
        + P("Een tweede structure hangt van de eerste af. De kop ervan:",
            "A second structure depends on the first. Its header:")
        + pre("src/New/Data/AdmissibleData.lean", 19, 22, "structure Data (P : Parameters)", nl="alleen de kop en de docstring; de velden volgen daarna", en="only the header and docstring; the fields follow after it")
        + P("<code>Data (P : Parameters)</code> betekent: ‘<code>Data</code> hoort bij een gegeven <code>P</code>’. Wat de velden betekenen, komt in " + lk("3-1") + " en verder.",
            "<code>Data (P : Parameters)</code> means: ‘<code>Data</code> belongs to a given <code>P</code>’. What the fields mean comes in " + lk("3-1") + " and onwards."))
    b += subject(3, "Namen, punten en drie soorten haakjes", "Names, dots and three kinds of brackets",
        P("Een <b>namespace</b> geeft namen een voorvoegsel. Alles wat binnen <code>namespace Parameters</code> staat, heet daarbuiten <code>Parameters.…</code>. Met <code>variable</code> spreek je af welke letters in het vervolg steeds meedoen. Hier is zo’n afspraak, direct onder de structure van sectie 2:",
          "A <b>namespace</b> gives names a prefix. Everything inside <code>namespace Parameters</code> is called <code>Parameters.…</code> outside it. With <code>variable</code> you agree which letters take part in what follows. Here is such an agreement, right below the structure of section 2:")
        + pre("src/New/Data/Different.lean", 30, 32, "variable (P : Parameters)")
        + P("<b>Haakjes bepalen hoe een argument werkt.</b> Dat is de lastigste leesregel in Lean:",
            "<b>Brackets decide how an argument works.</b> That is the trickiest reading rule in Lean:")
        + '<table class="nice"><tr><th>' + N("haakjes", "brackets") + '</th><th>' + N("naam", "name") + '</th><th>' + N("wie vult het in", "who fills it in") + '</th><th>' + N("voorbeeld uit de bron", "example from the source") + '</th></tr>'
        + '<tr><td><code>( )</code></td><td>' + N("expliciet", "explicit") + '</td><td>' + N("jij schrijft het op", "you write it down") + '</td><td><code>(P : Parameters)</code></td></tr>'
        + '<tr><td><code>{ }</code></td><td>' + N("impliciet", "implicit") + '</td><td>' + N("Lean leidt het zelf af uit de rest", "Lean works it out from the rest") + '</td><td><code>{p : ℕ}</code></td></tr>'
        + '<tr><td><code>[ ]</code></td><td>' + N("instantie-impliciet", "instance-implicit") + '</td><td>' + N("Lean zoekt het in een register van gevestigde feiten", "Lean looks it up in a registry of established facts") + '</td><td><code>[NeZero N]</code></td></tr></table>'
        + P("Dankzij de afspraak van hierboven is <code>P</code> een expliciet argument (en <code>p</code> impliciet). Een lemma dat <code>P</code> noemt, krijgt <code>P</code> dus als eerste argument; zo wordt het lemma van regel 52 hieronder <code>Parameters.lt_d P</code>, en met de punt-notatie <code>P.lt_d</code>. (Dat Lean alleen de variabelen meeneemt die de uitspraak noemt, is mijn lezing van Lean’s regels.) De punt werkt ook op velden: <code>P.d</code> is het veld <code>d</code> van <code>P</code>.",
            "Thanks to the agreement above, <code>P</code> is an explicit argument (and <code>p</code> implicit). A lemma that mentions <code>P</code> therefore gets <code>P</code> as its first argument; so the lemma on line 52 below becomes <code>Parameters.lt_d P</code>, and with dot notation <code>P.lt_d</code>. (That Lean takes along only the variables that the statement mentions is my reading of Lean’s rules.) The dot also works on fields: <code>P.d</code> is the field <code>d</code> of <code>P</code>.")
        + pre("src/New/Data/Different.lean", 52, expect="lemma lt_d")
        + P("<b>Uitgewerkt: een bewijs met onzichtbare argumenten.</b> Dit is het bewijs van de vijfde eindstelling. Zijn uitspraak (in <code>Statements.lean</code>) begint met <code>∀ (N : ℕ) [NeZero N] (χ : …), χ.IsPrimitive → ∀ s, …</code>. Dat zijn vier argumenten voordat <code>s</code> komt: <i>N</i>, een instantie-argument, <i>χ</i> en het bewijs dat <i>χ</i> primitief is.",
            "<b>Worked: a proof with invisible arguments.</b> This is the proof of the fifth final theorem. Its statement (in <code>Statements.lean</code>) starts with <code>∀ (N : ℕ) [NeZero N] (χ : …), χ.IsPrimitive → ∀ s, …</code>. That is four arguments before <code>s</code> comes: <i>N</i>, an instance argument, <i>χ</i> and the proof that <i>χ</i> is primitive.")
        + pre("src/Main.lean", 12, 13, "LFunction_eq_zero_re_of_isPrimitive")
        + P("Nu zie je in <code>fun N _ χ _ ↦ …</code> precies vier namen: <code>N</code>, <code>_</code>, <code>χ</code>, <code>_</code>. De streepjes zijn argumenten die er wel zijn maar geen naam krijgen; het tweede (de primitiviteit) wordt niet gebruikt. Wat overblijft is <code>LFunction_eq_zero_re N χ</code>, dezelfde uitspraak voor alle <i>s</i> zonder die extra aanname. Zo is de ‘primitieve’ stelling een gevolg van de algemene.",
            "Now you see in <code>fun N _ χ _ ↦ …</code> exactly four names: <code>N</code>, <code>_</code>, <code>χ</code>, <code>_</code>. The underscores are arguments that are there but get no name; the second (primitivity) is not used. What remains is <code>LFunction_eq_zero_re N χ</code>, the same statement for all <i>s</i> without that extra assumption. That is how the ‘primitive’ theorem is a consequence of the general one."))
    b += subject(4, "∀, ∃ en pijlen lezen", "Reading ∀, ∃ and arrows",
        P("Vier leesregels dekken bijna alles in <code>Statements.lean</code>:",
          "Four reading rules cover almost everything in <code>Statements.lean</code>:")
        + '<ol><li>' + N("<code>∀ x : T, …</code> leest ‘voor elke <i>x</i> van type <i>T</i> geldt …’. De komma scheidt de variabele van de uitspraak.", "<code>∀ x : T, …</code> reads ‘for every <i>x</i> of type <i>T</i> it holds that …’. The comma separates the variable from the statement.") + '</li>'
        + '<li>' + N("<code>A → B → C</code> leest ‘als <i>A</i>, dan (als <i>B</i>, dan <i>C</i>)’, dus ‘als <i>A</i> én <i>B</i>, dan <i>C</i>’. Veel pijlen achter elkaar zijn veel voorwaarden.", "<code>A → B → C</code> reads ‘if <i>A</i>, then (if <i>B</i>, then <i>C</i>)’, so ‘if <i>A</i> and <i>B</i>, then <i>C</i>’. Many arrows in a row are many conditions.") + '</li>'
        + '<li>' + N("<code>∃ n : T, …</code> leest ‘er is een <i>n</i> van type <i>T</i> met …’, en <code>¬∃ n, …</code> ‘er is <i>geen</i> zo’n <i>n</i>’.", "<code>∃ n : T, …</code> reads ‘there is an <i>n</i> of type <i>T</i> with …’, and <code>¬∃ n, …</code> ‘there is <i>no</i> such <i>n</i>’.") + '</li>'
        + '<li>' + N("<code>∨</code> is ‘of’ (minstens één van de twee), <code>∧</code> is ‘en’, <code>≠</code> is ‘is niet gelijk aan’.", "<code>∨</code> is ‘or’ (at least one of the two), <code>∧</code> is ‘and’, <code>≠</code> is ‘is not equal to’.") + '</li></ol>'
        + P("Pas dat toe op regels 3 en 4 van <code>Statements.lean</code> (hierboven geciteerd):",
            "Apply that to lines 3 and 4 of <code>Statements.lean</code> (quoted above):")
        + ptable(stz.split(":=", 1)[1], [
            ("∀ s : ℂ,", "voor elk complex getal <i>s</i> geldt:", "for every complex number <i>s</i>:"),
            ("riemannZeta s = 0", "als ζ(<i>s</i>) = 0,", "if ζ(<i>s</i>) = 0,"),
            ("(¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1))", "en <i>s</i> niet van de vorm −2(<i>n</i> + 1) is (dus niet −2, −4, −6, …; <code>(n : ℂ)</code> ziet <i>n</i> als complex getal),", "and <i>s</i> is not of the form −2(<i>n</i> + 1) (so not −2, −4, −6, …; <code>(n : ℂ)</code> views <i>n</i> as a complex number),"),
            ("s ≠ 1", "en <i>s</i> niet 1 is,", "and <i>s</i> is not 1,"),
            ("s.re = 1 / 2", "dan is het reële deel van <i>s</i> gelijk aan ½.", "then the real part of <i>s</i> equals ½.")])
        + P("<b>Hoe bewijs je zulke uitspraken?</b> Een ∀ bewijs je met een willekeurige <i>x</i>; een ∃ bewijs je met één <b>getuige</b>; een <code>A → B</code> bewijs je door <i>A</i> aan te nemen en <i>B</i> te laten zien. Een ∃-uitspraak <i>gebruiken</i> kan met de getuige; een ∀-uitspraak gebruik je door een waarde in te vullen. Probeer hieronder hoe verschillend ∀ en ∃ zich gedragen als je alleen een eindig stuk kunt zoeken:",
            "<b>How do you prove such statements?</b> You prove a ∀ with an arbitrary <i>x</i>; you prove an ∃ with one <b>witness</b>; you prove <code>A → B</code> by assuming <i>A</i> and showing <i>B</i>. You <i>use</i> an ∃ statement through its witness; you use a ∀ statement by plugging in a value. Try below how differently ∀ and ∃ behave when you can search only a finite stretch:")
        + '''<div class="figure"><div class="controls"><label>''' + N("uitspraak", "statement") + ''' <select id="qs" onchange="qf()"><option value="0">∃ n : ℕ, n * n = 49</option><option value="1">∃ n : ℕ, n * n = 50</option><option value="2">∀ n : ℕ, Nat.Prime (n * n + n + 41)</option></select></label>
<label>''' + N("zoek tot en met n =", "search up to and including n =") + ''' <input type="number" id="qn" value="30" min="0" max="200" style="width:80px"></label>
<button onclick="qf()">''' + N("Zoek", "Search") + '''</button></div>
<div id="qout"></div></div>'''
        + P("(De uitspraken staan in Lean-achtige notatie; ze komen niet uit de bron. De derde is een bekend voorbeeld van Euler: hij klopt een tijdje en dan niet meer.)",
            "(The statements are in Lean-like notation; they do not come from the source. The third is a well-known example of Euler: it holds for a while and then no longer does.)", "caption"))
    b += subject(5, "sorry en axioma’s: wat er stiekem in kan zitten", "sorry and axioms: what could be hiding",
        P("Twee woorden zijn voor een lezer het belangrijkst, omdat ze Lean laten ‘slagen’ zonder dat het bewijs af is. <code>sorry</code> betekent: ‘dit bewijs komt later’. Lean accepteert het bestand dan wel, maar waarschuwt. Een <code>axiom</code> is een uitspraak die je zonder bewijs aanneemt. In de opdrachtfile <code>Challenge.lean</code> staat <code>sorry</code> met opzet op de plaats van elk bewijs:",
          "Two words matter most to a reader, because they let Lean ‘succeed’ without the proof being finished. <code>sorry</code> means: ‘this proof comes later’. Lean then does accept the file, but warns. An <code>axiom</code> is a statement you assume without proof. In the assignment file <code>Challenge.lean</code>, <code>sorry</code> stands on purpose in place of each proof:")
        + pre("Challenge.lean", 7, 8, "sorry")
        + P("Over die opdrachtfile meer in " + pk("5-4") + ". In de bron zelf (map <code>src</code>, 794 Lean-bestanden) heb ik het woord <code>sorry</code>, regels die met <code>axiom</code> beginnen en <code>native_decide</code> met een tekstzoekopdracht gezocht: nul treffers (het resultaat van les " + lk("2-1") + " herhaald). Een zoekopdracht is geen controle door Lean; ze sluit alleen deze drie sluipwegen uit.",
            "More about that assignment file in " + pk("5-4") + ". In the source itself (folder <code>src</code>, 794 Lean files) I searched by text for the word <code>sorry</code>, for lines that start with <code>axiom</code>, and for <code>native_decide</code>: zero hits (the result of lesson " + lk("2-1") + " repeated). A search is not a check by Lean; it only rules out these three back doors.")
        + P("Lean zelf heeft een paar axioma’s ingebouwd, en Mathlib gebruikt er drie voortdurend. In gewone woorden (standaard stof, niet uit de bron): <code>propext</code>, twee uitspraken die elkaar wederzijds impliceren zijn gelijk; <code>Classical.choice</code>, uit een niet-lege verzameling mag je een element kiezen, ook als je geen regel hebt om het te vinden; <code>Quot.sound</code>, elementen die als gelijk zijn aangegeven, zijn gelijk in het quotiënt. Het zijn de drie die de bron mag gebruiken (<code>comparator.json</code>, zie " + pk("5-4") + "). Wat het commando <code>#print axioms</code> hiermee doet, staat daar ook.",
            "Lean itself has a few axioms built in, and Mathlib uses three of them constantly. In plain words (standard material, not from the source): <code>propext</code>, two statements that imply each other are equal; <code>Classical.choice</code>, from a non-empty collection you may choose an element, even if you have no rule to find it; <code>Quot.sound</code>, elements declared equal are equal in the quotient. They are the three that the source may use (<code>comparator.json</code>, see " + pk("5-4") + "). What the command <code>#print axioms</code> does with them is also explained there."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat is het verschil tussen <code>def X : Prop := …</code> en <code>theorem X : …</code>?", "What is the difference between <code>def X : Prop := …</code> and <code>theorem X : …</code>?", "a",
         [("het eerste geeft een uitspraak alleen een naam; het tweede beweert dat ze waar is en vraagt een bewijs", "the first only names a statement; the second asserts it is true and asks for a proof"), ("er is geen verschil", "there is no difference"), ("het eerste is altijd waar", "the first is always true")]),
        ("Wat betekenen de accolades in <code>{p : ℕ}</code>?", "What do the curly brackets in <code>{p : ℕ}</code> mean?", "c",
         [("jij moet het argument altijd zelf opschrijven", "you must always write the argument yourself"), ("het argument is een bewijs", "the argument is a proof"), ("Lean leidt het argument zelf af", "Lean works out the argument itself")]),
        ("Hoe bewijs je een uitspraak van de vorm <code>∃ n, …</code>?", "How do you prove a statement of the form <code>∃ n, …</code>?", "b",
         [("door te zoeken tot je er genoeg gevonden hebt", "by searching until you have found enough"), ("door één getuige te geven", "by giving one witness"), ("door te laten zien dat ∀ niet geldt", "by showing that ∀ does not hold")])]))
    js = JS_COMMON + r"""function isP(m){if(m<2)return false;for(var d=2;d*d<=m;d++){if(m%d===0)return false;}return true;}
function qf(){var k=parseInt(document.getElementById('qs').value,10),n=num('qn',30,0,200),o=document.getElementById('qout'),i,h='';
if(k===0||k===1){var t=(k===0?49:50),w=-1;for(i=0;i<=n;i++){if(i*i===t){w=i;break;}}
if(w>=0)h=T('Getuige gevonden: n = ','Witness found: n = ')+'<b>'+w+'</b> ('+w+' · '+w+' = '+t+'). '+T('Eén getuige is genoeg: de ∃-uitspraak is hiermee bewezen, ook al zoek je niet verder.','One witness is enough: the ∃ statement is proved by it, even if you search no further.');
else h=T('Geen getuige tot en met n = ','No witness up to and including n = ')+n+'. '+T('Dat bewijst niet dat er geen bestaat: ∃ gaat over alle natuurlijke getallen en jij zocht tot '+n+'. Voor een bewijs dat er geen is, heb je een redenering nodig (hier: tussen 7 · 7 = 49 en 8 · 8 = 64 ligt geen kwadraat, dus 50 is er geen).','That does not prove none exists: ∃ is about all natural numbers and you searched up to '+n+'. To prove there is none you need an argument (here: no square lies between 7 · 7 = 49 and 8 · 8 = 64, so 50 is not one).');}
else{var c=-1,v=0,f=0;for(i=0;i<=n;i++){v=i*i+i+41;if(!isP(v)){c=i;break;}}
if(c>=0){for(f=2;f*f<=v;f++){if(v%f===0)break;}
h=T('Tegenvoorbeeld gevonden: n = ','Counterexample found: n = ')+'<b>'+c+'</b>: '+c+' · '+c+' + '+c+' + 41 = '+v+' = '+f+' · '+(v/f)+'. '+(c>0?T('Voor n = 0 tot en met '+(c-1)+' was het steeds een priemgetal, maar ','For n = 0 up to and including '+(c-1)+' it was always a prime, but '):'')+T('één tegenvoorbeeld weerlegt een ∀-uitspraak, hoe vaak ze ook klopte.','one counterexample refutes a ∀ statement, however often it held.');}
else h=T('Geen tegenvoorbeeld tot en met n = ','No counterexample up to and including n = ')+n+'. '+T('Dat bewijst de ∀-uitspraak niet: daarvoor heb je een bewijs voor alle n nodig. Zoek verder (tot 40 of meer) en kijk wat er gebeurt.','That does not prove the ∀ statement: for that you need a proof for all n. Search further (to 40 or more) and see what happens.');}
o.innerHTML='<p>'+h+'</p>';}
document.addEventListener('DOMContentLoaded',qf);"""
    L["p5-2"] = page("P5.2", "p5-1.html", "p5-3.html",
        ("Definities, stellingen en structuren", "Definitions, theorems and structures"),
        ("def tegenover theorem, een structure die gegevens met bewijzen bundelt, de drie soorten haakjes, ∀ en ∃ lezen, en wat sorry en een axioma zijn.",
         "def versus theorem, a structure that bundles data with proofs, the three kinds of brackets, reading ∀ and ∃, and what sorry and an axiom are."),
        b, js, end=("Volgende: P5.3", "Next: P5.3"), status=status)

    # ================================================================== P5.3
    s68 = cut("src/Statements.lean", 6, 8, "DirichletCharacter.LFunction χ s ≠ 0")
    mn = cut("src/Main.lean", 4, 13, "theorem riemannHypothesis")
    five = re.findall(r"theorem (\S+) : (\S+) :=\s*(.*?)(?=\n\s*\n|\Z)", mn, re.S)
    assert len(five) == 5, five
    ch = cut("Challenge.lean", 7, 20, "theorem riemannHypothesis")
    five_ch = [(n, t) for n, t in re.findall(r"theorem (\S+) : (\S+) := by", ch)]
    assert [(n, t) for n, t, _ in five] == five_ch, "Challenge.lean and Main.lean state different theorems"
    mline = {}
    for i, ln in enumerate(mn.split("\n")):
        m = re.match(r"theorem (\S+)", ln)
        if m:
            mline[m.group(1)] = 4 + i
    b = ""
    b += subject(1, "Twee korte bestanden, en de eerste definitie", "Two short files, and the first definition",
        P("Om de uitspraak te vertrouwen hoef je niet 794 bestanden te lezen. De gids van de editie zegt: lees <code>Statements.lean</code> (die alleen Mathlib importeert), de vijf stellingen van <code>Main.lean</code> en na een bouw het resultaat van <code>#print axioms</code> (<a href=\"" + GC + "GUIDE.md\">GUIDE.md, §1</a>). In deze les lees je de eerste twee. <code>Statements.lean</code> telt 16 regels, <code>Main.lean</code> 13.",
          "To trust the statement you do not need to read 794 files. The guide of the edition says: read <code>Statements.lean</code> (which imports only Mathlib), the five theorems of <code>Main.lean</code>, and after a build the result of <code>#print axioms</code> (<a href=\"" + GC + "GUIDE.md\">GUIDE.md, §1</a>). In this lesson you read the first two. <code>Statements.lean</code> has 16 lines, <code>Main.lean</code> 13.")
        + pre("src/Statements.lean", 1, 4, "import Mathlib")
        + P("Regel 1, <code>import Mathlib</code>, haalt de grote gemeenschapsbibliotheek binnen; daar komen <code>riemannZeta</code>, <code>DirichletCharacter</code> en <code>RiemannHypothesis</code> vandaan (uit mijn kennis van Mathlib; ik heb Mathlib zelf niet nagelezen). Regels 3 en 4 zijn de definitie uit " + pk("5-2") + ": de Riemann-hypothese voor ζ. Samengevat: <i>elk nulpunt <i>s</i> van ζ dat niet −2, −4, −6, … en niet 1 is, heeft reëel deel ½</i>. De uitzonderingen zijn de ‘saaie’ nulpunten (les " + lk("1-1") + ") en het punt 1, waar ζ een pool heeft (<a href=\"" + GC + "README.md#L17\">README.md, regel 17</a>). Dit is dus precies de klassieke uitspraak van les " + lk("1-1") + ", mits Mathlib’s ζ de echte ζ is.",
            "Line 1, <code>import Mathlib</code>, brings in the large community library; <code>riemannZeta</code>, <code>DirichletCharacter</code> and <code>RiemannHypothesis</code> come from there (from my knowledge of Mathlib; I did not read Mathlib itself). Lines 3 and 4 are the definition from " + pk("5-2") + ": the Riemann hypothesis for ζ. In short: <i>every zero <i>s</i> of ζ that is not −2, −4, −6, … and not 1 has real part ½</i>. The exceptions are the ‘dull’ zeros (lesson " + lk("1-1") + ") and the point 1, where ζ has a pole (<a href=\"" + GC + "README.md#L17\">README.md, line 17</a>). So this is exactly the classical statement of lesson " + lk("1-1") + ", provided Mathlib’s ζ is the real ζ."))
    b += subject(2, "De L-functies, in stukken", "The L-functions, in pieces",
        P("De tweede definitie in het bestand is de uitspraak van eindstelling 3, die het hart van het bewijs wil bewijzen (les " + lk("1-2") + "). Klik op een stuk om te zien wat het betekent.",
          "The second definition in the file is the statement of final theorem 3, which the heart of the proof wants to prove (lesson " + lk("1-2") + "). Click a piece to see what it means.")
        + '<div class="figure">'
        + clicky(s68, [
            ("∀", "voor alle: wat volgt geldt voor elke keuze van de variabelen hierna", "for all: what follows holds for every choice of the variables after it"),
            ("(N : ℕ)", "de modulus <i>N</i>, een natuurlijk getal (les " + "P2.1" + ")", "the modulus <i>N</i>, a natural number (lesson P2.1)"),
            ("[NeZero N]", "instantie-argument: Lean moet weten dat <i>N</i> niet 0 is (een modulus 0 zou onzin zijn)", "instance argument: Lean must know that <i>N</i> is not 0 (a modulus 0 would be nonsense)"),
            ("(χ : DirichletCharacter ℂ N)", "<i>χ</i> is een Dirichlet-karakter modulo <i>N</i> met complexe waarden (les P2.2)", "<i>χ</i> is a Dirichlet character modulo <i>N</i> with complex values (lesson P2.2)"),
            ("(s : ℂ)", "<i>s</i> is een complex getal: een punt op de kaart", "<i>s</i> is a complex number: a point on the map"),
            ("1 / 2 < s.re", "eerste voorwaarde: het reële deel van <i>s</i> is groter dan ½, dus <i>s</i> ligt rechts van de lijn", "first condition: the real part of <i>s</i> is greater than ½, so <i>s</i> lies right of the line"),
            ("→", "‘dan’ (tweede keer: ‘en dan’): na elke pijl komt een voorwaarde of de conclusie", "‘then’ (the second time: ‘and then’): after each arrow comes a condition or the conclusion"),
            ("(χ ≠ 1 ∨ s ≠ 1)", "tweede voorwaarde: <i>χ</i> is niet het triviale karakter, <b>of</b> <i>s</i> is niet 1. Alleen het paar ‘triviaal én <i>s</i> = 1’ valt af.", "second condition: <i>χ</i> is not the trivial character, <b>or</b> <i>s</i> is not 1. Only the pair ‘trivial and <i>s</i> = 1’ drops out."),
            ("DirichletCharacter.LFunction χ s ≠ 0", "de conclusie: de L-functie van <i>χ</i> in <i>s</i> is niet nul", "the conclusion: the L-function of <i>χ</i> at <i>s</i> is not zero")], "pxout")
        + '<p id="pxout" class="caption"></p></div>'
        + srcline("src/Statements.lean", 6, 8)
        + P("Drie leesopmerkingen. (1) <code>1</code> als karakter is het <b>triviale</b> (principale) karakter, zoals " + lk("8-1") + " uitlegt. (2) In <code>1 / 2 &lt; s.re</code> is <code>s.re</code> een reëel getal; Lean leest <code>1 / 2</code> daarom als het reële getal " + "0,5" + ". Met alleen natuurlijke getallen zou 1 / 2 gelijk zijn aan 0 (deling met afronding). Dat is mijn lezing van Lean’s regels; ik heb het niet gecompileerd. (3) <code>DirichletCharacter.LFunction</code> is Mathlib’s L-functie, voortgezet naar de hele kaart; de definitie heb ik niet nagelezen.",
            "Three reading remarks. (1) <code>1</code> as a character is the <b>trivial</b> (principal) character, as " + lk("8-1") + " explains. (2) In <code>1 / 2 &lt; s.re</code> the <code>s.re</code> is a real number; Lean therefore reads <code>1 / 2</code> as the real number 0.5. With natural numbers only, 1 / 2 would be 0 (division with rounding down). That is my reading of Lean’s rules; I did not compile it. (3) <code>DirichletCharacter.LFunction</code> is Mathlib’s L-function, continued to the whole map; I did not read the definition."))
    b += subject(3, "De uitzondering en de andere twee definities", "The exception and the other two definitions",
        P("Waarom de voorwaarde <code>(χ ≠ 1 ∨ s ≠ 1)</code>? Voor het triviale karakter heeft de L-functie een pool in <i>s</i> = 1 (zoals ζ); de README zegt: ‘L(s, χ) ≠ 0 for re s &gt; 1/2, except at s = 1 for the principal character of each modulus (the pole)’ (<a href=\"" + GC + "README.md#L18\">README.md, regel 18</a>). Probeer het uit: kies waar <i>s</i> ligt en of <i>χ</i> triviaal is, en kijk of de stelling dan iets belooft.",
          "Why the condition <code>(χ ≠ 1 ∨ s ≠ 1)</code>? For the trivial character the L-function has a pole at <i>s</i> = 1 (like ζ); the README says: ‘L(s, χ) ≠ 0 for re s &gt; 1/2, except at s = 1 for the principal character of each modulus (the pole)’ (<a href=\"" + GC + "README.md#L18\">README.md, line 18</a>). Try it: choose where <i>s</i> lies and whether <i>χ</i> is trivial, and see whether the statement then promises anything.")
        + '''<div class="figure"><div class="controls"><label>Re <i>s</i> = <input type="number" id="cr" value="0.75" step="0.05" style="width:90px"></label>
<label><i>s</i> = 1? <select id="cs"><option value="0">''' + N("nee", "no") + '''</option><option value="1">''' + N("ja", "yes") + '''</option></select></label>
<label><i>χ</i> = 1? <select id="cc"><option value="0">''' + N("nee", "no") + '''</option><option value="1">''' + N("ja (triviaal)", "yes (trivial)") + '''</option></select></label>
<button onclick="cf()">''' + N("Toets", "Test") + '''</button></div>
<div id="cout"></div></div>'''
        + P("Nu de andere twee definities uit hetzelfde bestand. Ze zeggen hetzelfde als de eerste, maar dan in de vorm ‘nulpunten liggen op de lijn’:",
            "Now the other two definitions from the same file. They say the same as the first, but in the form ‘zeros lie on the line’:")
        + pre("src/Statements.lean", 10, 16, "PrimitiveDirichletLZerosOnLine")
        + P("Lees de eerste: voor elke <i>N</i> (niet 0), elk karakter <i>χ</i> en elk <i>s</i>: als 0 &lt; Re <i>s</i> &lt; 1 (<i>s</i> ligt in de kritieke strook) en <i>L</i>(<i>s</i>, <i>χ</i>) = 0, dan is Re <i>s</i> = ½. De tweede is hetzelfde met één extra aanname, <code>χ.IsPrimitive</code> (<i>χ</i> is primitief, les P2.2). Dat de ene vorm (geen nulpunt rechts van ½) de andere (alle nulpunten op de lijn) oplevert, is de spiegelredenering van les " + lk("1-2") + ".",
            "Read the first: for every <i>N</i> (not 0), every character <i>χ</i> and every <i>s</i>: if 0 &lt; Re <i>s</i> &lt; 1 (<i>s</i> lies in the critical strip) and <i>L</i>(<i>s</i>, <i>χ</i>) = 0, then Re <i>s</i> = ½. The second is the same with one extra assumption, <code>χ.IsPrimitive</code> (<i>χ</i> is primitive, lesson P2.2). That one form (no zero right of ½) yields the other (all zeros on the line) is the mirror argument of lesson " + lk("1-2") + "."))
    rows = ""
    for n, t, pf in five:
        pf1 = re.sub(r"\s+", " ", pf)
        rows += "<tr><td><code>%s</code></td><td>%s</td><td><code>%s</code></td><td><code>%s</code></td></tr>" % (esc(n), mline[n], esc(t), esc(pf1))
    b += subject(4, "Main.lean: vijf stellingen, één zware", "Main.lean: five theorems, one heavy",
        P("<code>Main.lean</code> importeert het hele bewijs (<code>import New.Main</code>) en bewijst de vijf stellingen. Hier zijn ze, zoals ze in de bron staan:",
          "<code>Main.lean</code> imports the whole proof (<code>import New.Main</code>) and proves the five theorems. Here they are, as they stand in the source:")
        + pre("src/Main.lean", 4, 13, "LFunction_eq_zero_re_of_isPrimitive")
        + P("Dezelfde vijf als tabel, voor het overzicht (de tabel is door het script uit de regels hierboven gehaald):",
            "The same five as a table, for an overview (the table was extracted by the script from the lines above):")
        + '<table class="nice"><tr><th>' + N("stelling", "theorem") + '</th><th>' + N("regel", "line") + '</th><th>' + N("uitspraak (type)", "statement (type)") + '</th><th>' + N("bewijs", "proof") + '</th></tr>' + rows + '</table>'
        + P("Wat opvalt: de zware stelling is <code>New.grh</code>. Hij heeft precies het type van <code>DirichletLNonvanishingRightOfHalf</code>, dus <code>New.grh</code> <i>is</i> een bewijs van stelling 3 (regel 8). De andere vier zijn korte gevolgen. <code>New.zeta_zeros_on_line</code> en <code>New.zeros_on_line</code> nemen een bewijs van die ene uitspraak als aanname <code>(h : …)</code>, zie les " + lk("5-1") + ", en leveren de lijn-vorm. Dit is de kop van <code>New.grh</code>, met zijn docstring (het bewijs zelf loopt daarna door):",
            "What stands out: the heavy theorem is <code>New.grh</code>. It has exactly the type of <code>DirichletLNonvanishingRightOfHalf</code>, so <code>New.grh</code> <i>is</i> a proof of theorem 3 (line 8). The other four are short consequences. <code>New.zeta_zeros_on_line</code> and <code>New.zeros_on_line</code> take a proof of that one statement as assumption <code>(h : …)</code>, see lesson " + lk("5-1") + ", and deliver the line form. This is the header of <code>New.grh</code>, with its docstring (the proof itself continues after it):")
        + pre("src/New/Main.lean", 169, 174, "lemma New.grh", nl="alleen de docstring en de eerste regel van het bewijs", en="only the docstring and the first line of the proof")
        + P("Ook regel 4 laat iets zien. De stelling <code>riemannHypothesis</code> heeft Mathlib’s eigen type <code>RiemannHypothesis</code>, maar het bewijs <code>New.zeta_zeros_on_line New.grh</code> levert <code>RiemannZetaZerosOnLine</code> uit <code>Statements.lean</code>. Dat Lean dit accepteert, betekent dat Lean beide als dezelfde uitspraak ziet (na het uitpakken van definities). Ik heb Mathlib’s definitie niet gelezen om dat zelf te vergelijken; het hoort bij trede 1 van les " + lk("2-7") + ".",
            "Line 4 also shows something. The theorem <code>riemannHypothesis</code> has Mathlib’s own type <code>RiemannHypothesis</code>, but the proof <code>New.zeta_zeros_on_line New.grh</code> delivers <code>RiemannZetaZerosOnLine</code> from <code>Statements.lean</code>. That Lean accepts this means Lean sees both as the same statement (after unfolding definitions). I did not read Mathlib’s definition to compare it myself; that belongs to rung 1 of lesson " + lk("2-7") + "."))
    b += subject(5, "Wat de stellingen wel en niet zeggen", "What the theorems do and do not say",
        P("<b>Wel</b> (zoals de README ze samenvat, <a href=\"" + GC + "README.md#L15\">regels 15 tot 22</a>):",
          "<b>They do say</b> (as the README summarises them, <a href=\"" + GC + "README.md#L15\">lines 15 to 22</a>):")
        + '<ul><li>' + N("de Riemann-hypothese in Mathlib’s formulering (stelling 1), en dezelfde uitspraak met de uitzonderingen uitgeschreven (stelling 2)", "the Riemann hypothesis in Mathlib’s formulation (theorem 1), and the same statement with the exceptions written out (theorem 2)") + '</li><li>'
        + N("voor alle Dirichlet-L-functies, bij elke modulus <i>N</i> ≥ 1 en elk karakter, primitief of niet: geen nulpunt rechts van ½, behalve de pool (stelling 3)", "for all Dirichlet L-functions, for every modulus <i>N</i> ≥ 1 and every character, primitive or not: no zero right of ½, except the pole (theorem 3)") + '</li><li>'
        + N("en elk nulpunt in de strook 0 &lt; Re <i>s</i> &lt; 1 ligt op Re <i>s</i> = ½ (stelling 4; stelling 5 is hetzelfde alleen voor primitieve karakters)", "and every zero in the strip 0 &lt; Re <i>s</i> &lt; 1 lies on Re <i>s</i> = ½ (theorem 4; theorem 5 is the same for primitive characters only)") + '</li></ul>'
        + P("<b>Niet:</b>",
            "<b>They do not say:</b>")
        + '<ul><li>' + N("iets over nulpunten met Re <i>s</i> ≤ 0 in de laatste drie stellingen; de README zegt dat zelf (<a href=\"" + GC + "README.md#L22\">regel 22</a>)", "anything about zeros with Re <i>s</i> ≤ 0 in the last three theorems; the README says so itself (<a href=\"" + GC + "README.md#L22\">line 22</a>)") + '</li><li>'
        + N("iets over andere L-functies dan die van Dirichlet-karakters (en ζ); andere families vallen buiten deze vijf uitspraken", "anything about L-functions other than those of Dirichlet characters (and ζ); other families fall outside these five statements") + '</li><li>'
        + N("waarom het waar is: de uitspraken zijn de vraag, het bewijs staat in <code>New</code> en <code>Lib</code>", "why it is true: the statements are the question, the proof sits in <code>New</code> and <code>Lib</code>") + '</li><li>'
        + N("dat Mathlib’s definities van ζ en de L-functies de bedoelde zijn, of dat deze formulering de klassieke is; dat blijft een leesvraag (les " + lk("2-1") + ")", "that Mathlib’s definitions of ζ and the L-functions are the intended ones, or that this formulation is the classical one; that remains a reading question (lesson " + lk("2-1") + ")") + '</li></ul>'
        + '<div class="callout warn"><div class="title">' + N("Status, eerlijk", "Status, honestly") + '</div>'
        + P("Volgens anderen is dit Lean-bestand met meerdere controleurs machinaal gecontroleerd (les " + lk("2-2") + "; ik heb dat niet zelf herhaald). Door vakgenoten is het argument niet beoordeeld: geen referent, geen tijdschrift. Deze cursus beweert dus niet dat de Riemann-hypothese bewezen is; ze leert je lezen wat er beweerd wordt.",
            "According to others, this Lean file has been machine-checked by several checkers (lesson " + lk("2-2") + "; I did not repeat that myself). The argument has not been refereed by colleagues: no referee, no journal. So this course does not claim the Riemann hypothesis is proved; it teaches you to read what is being claimed.") + '</div>')
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat laat de voorwaarde <code>(χ ≠ 1 ∨ s ≠ 1)</code> in stelling 3 precies buiten beschouwing?", "What exactly does the condition <code>(χ ≠ 1 ∨ s ≠ 1)</code> in theorem 3 leave out?", "b",
         [("alle <i>s</i> met reëel deel ½", "all <i>s</i> with real part ½"), ("het ene geval waarin <i>χ</i> triviaal is én <i>s</i> = 1 (de pool)", "the one case where <i>χ</i> is trivial and <i>s</i> = 1 (the pole)"), ("alle niet-primitieve karakters", "all non-primitive characters")]),
        ("Welk bewijs staat achter <code>LFunction_ne_zero_of_half_lt_re</code> in <code>Main.lean</code>?", "Which proof stands behind <code>LFunction_ne_zero_of_half_lt_re</code> in <code>Main.lean</code>?", "c",
         [("<code>riemannHypothesis</code>", "<code>riemannHypothesis</code>"), ("<code>sorry</code>", "<code>sorry</code>"), ("<code>New.grh</code>", "<code>New.grh</code>")]),
        ("Zegt de README dat de laatste drie stellingen iets zeggen over nulpunten met Re <i>s</i> ≤ 0?", "Does the README say that the last three theorems say something about zeros with Re <i>s</i> ≤ 0?", "a",
         [("nee, ze zeggen er niets over", "no, they say nothing about them"), ("ja, ze sluiten ze uit", "yes, they exclude them"), ("ja, ze liggen op de lijn", "yes, they lie on the line")])]))
    js = JS_COMMON + JS_PX + r"""function cf(){var re=parseFloat(document.getElementById('cr').value);if(isNaN(re))re=0.75;
var s1=document.getElementById('cs').value==='1',c1=document.getElementById('cc').value==='1';if(s1)re=1;
var h1=0.5<re,a=!c1,b=!s1,h2=a||b;
function yn(x){return x?T('waar','true'):T('onwaar','false');}
var rs=String(re);
var h='<table class="nice"><tr><th>'+T('voorwaarde','condition')+'</th><th>'+T('waarde','value')+'</th></tr>'
+'<tr><td>Re s = '+T(rs.replace('.',','),rs)+(s1?T(' (want s = 1)',' (because s = 1)'):'')+'; 1 / 2 &lt; Re s</td><td>'+yn(h1)+'</td></tr>'
+'<tr><td>χ ≠ 1</td><td>'+yn(a)+'</td></tr><tr><td>s ≠ 1</td><td>'+yn(b)+'</td></tr>'
+'<tr><td>(χ ≠ 1 ∨ s ≠ 1)</td><td>'+yn(h2)+'</td></tr></table>';
if(h1&&h2)h+='<p><b>'+T('Beide voorwaarden gelden: de stelling zegt L(s, χ) ≠ 0.','Both conditions hold: the theorem says L(s, χ) ≠ 0.')+'</b></p>';
else if(!h1)h+='<p>'+T('1/2 &lt; Re s geldt niet: de stelling zegt hier niets. (Dit stuk van de kaart ligt op of links van de lijn. In de strook 0 &lt; Re s &lt; 1 zeggen stellingen 4 en 5 dat nulpunten op de lijn zelf zitten.)','1/2 &lt; Re s does not hold: the theorem says nothing here. (This part of the map lies on or left of the line. In the strip 0 &lt; Re s &lt; 1, theorems 4 and 5 say that zeros sit on the line itself.)')+'</p>';
else h+='<p>'+T('Dit is het pool-geval (χ triviaal en s = 1): de uitzondering sluit het uit, en de stelling zegt hier niets.','This is the pole case (χ trivial and s = 1): the exception rules it out, and the theorem says nothing here.')+'</p>';
document.getElementById('cout').innerHTML=h;}
document.addEventListener('DOMContentLoaded',cf);"""
    L["p5-3"] = page("P5.3", "p5-2.html", "p5-4.html",
        ("De hoofdstelling lezen", "Reading the main theorem"),
        ("Statements.lean en de vijf stellingen van Main.lean, regel voor regel, met wat ze wel en niet zeggen.",
         "Statements.lean and the five theorems of Main.lean, line by line, with what they do and do not say."),
        b, js, end=("Volgende: P5.4", "Next: P5.4"), status=status)

    # ================================================================== P5.4
    ch_doc = cut("Challenge.lean", 3, 5, "Comparator")
    b = ""
    b += subject(1, "Wat je vertrouwt, en wat niet wordt gecontroleerd", "What you trust, and what is not checked",
        P("De gids van de editie somt op waarop je steunt (letterlijk, in het Engels): <i>" + cite("GUIDE.md", 6, "One trusts Lean's kernel and Mathlib's definitions of ζ and L.") + "</i> Dat zijn drie dingen, samen met de vijf uitspraken uit " + pk("5-3") + ": (1) Lean’s kernel werkt zoals bedoeld; (2) Mathlib’s definities van ζ en van de L-functies zijn goed; (3) de vijf uitspraken in <code>Statements.lean</code> en <code>Main.lean</code> zijn wat je bedoelt.",
          "The guide of the edition lists what you rely on: <i>" + cite("GUIDE.md", 6, "One trusts Lean's kernel and Mathlib's definitions of ζ and L.") + "</i> That is three things, together with the five statements from " + pk("5-3") + ": (1) Lean’s kernel works as intended; (2) Mathlib’s definitions of ζ and of the L-functions are right; (3) the five statements in <code>Statements.lean</code> and <code>Main.lean</code> are what you mean.")
        + P("Wat Lean <b>niet</b> controleert, zegt dezelfde gids (ook Engels): <i>" + cite("GUIDE.md", 6, "Lean checks neither comments nor this guide.") + "</i> Dus ook niet: docstrings zoals die van <code>Parameters</code> in " + pk("5-2") + ", de README (bijvoorbeeld het aantal regels dat ze noemt), en deze cursus. Een commentaar kan fout zijn zonder dat Lean het merkt; daarom lees je de uitspraak zelf.",
            "What Lean <b>does not</b> check, the same guide says: <i>" + cite("GUIDE.md", 6, "Lean checks neither comments nor this guide.") + "</i> So also not: docstrings such as that of <code>Parameters</code> in " + pk("5-2") + ", the README (for example the number of lines it mentions), and this course. A comment can be wrong without Lean noticing; that is why you read the statement itself.")
        + P("Mathlib’s definities kun je zelf nalezen: Mathlib is open en staat op GitHub, en in een editor met de Lean-extensie kun je, zoals ik het begrijp, van een naam als <code>riemannZeta</code> naar zijn definitie springen. Dat is werk voor iemand die de definitie van ζ kan beoordelen; ik heb het voor deze cursus niet gedaan (les " + lk("2-7") + ", trede 1).",
            "You can read Mathlib’s definitions yourself: Mathlib is open and on GitHub, and in an editor with the Lean extension you can, as I understand it, jump from a name such as <code>riemannZeta</code> to its definition. That is work for someone who can judge the definition of ζ; I did not do it for this course (lesson " + lk("2-7") + ", rung 1)."))
    pa = cut("scripts/PrintAxioms.lean", 1, 7, "#print axioms riemannHypothesis")
    b += subject(2, "#print axioms: waarvan hangt een stelling af?", "#print axioms: what does a theorem depend on?",
        P("Elke stelling in Lean hangt af van een lijstje axioma’s: de aannames die ergens in de keten van bewijzen zijn gebruikt. Het commando <code>#print axioms naam</code> drukt dat lijstje af. Dit is het hele script van de editie:",
          "Every theorem in Lean depends on a list of axioms: the assumptions used somewhere in the chain of proofs. The command <code>#print axioms name</code> prints that list. This is the whole script of the edition:")
        + pre("scripts/PrintAxioms.lean", 1, 7, "#print axioms riemannHypothesis")
        + P("De README zegt wat je ziet na een bouw (Engels): <i>" + cite("README.md", 25, "The first of its five results is `'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]`.") + "</i> Dat is de verwachte uitvoer; ik heb hem niet zelf gezien, want ik heb niets gebouwd.",
            "The README says what you see after a build: <i>" + cite("README.md", 25, "The first of its five results is `'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]`.") + "</i> That is the expected output; I have not seen it myself, because I built nothing.")
        + P("<b>Wat het lijstje wel zegt:</b> er is geen extra axioma bij en geen <code>sorry</code> (een stelling die op <code>sorry</code> leunt, krijgt voor zover ik weet de naam <code>sorryAx</code> in zijn lijstje). Alleen de drie standaardaxioma’s uit " + pk("5-2") + " staan er. <b>Wat het niet zegt:</b> dat de kernel foutloos is, dat de uitspraak betekent wat je bedoelt, of dat Mathlib’s definities kloppen.",
            "<b>What the list does say:</b> no extra axiom and no <code>sorry</code> (a theorem that leans on <code>sorry</code> gets, as far as I know, the name <code>sorryAx</code> in its list). Only the three standard axioms from " + pk("5-2") + " are there. <b>What it does not say:</b> that the kernel is flawless, that the statement means what you intend, or that Mathlib’s definitions are right."))
    cj = cut("comparator.json", 1, 18, "challenge_module")
    for cmd in ("lake exe cache get", "lake build", "lake env lean scripts/PrintAxioms.lean"):
        assert cmd in cut("README.md", 25), cmd
    b += subject(3, "Challenge.lean en comparator.json", "Challenge.lean and comparator.json",
        P("Twee bestanden in de hoofdmap van de editie vormen samen een controle van buitenaf. Het eerste is <code>Challenge.lean</code>: de vijf stellingen met <code>sorry</code> op de plaats van het bewijs. Het begint zo:",
          "Two files in the main folder of the edition together form a check from the outside. The first is <code>Challenge.lean</code>: the five theorems with <code>sorry</code> in place of the proof. It begins like this:")
        + pre("Challenge.lean", 1, 8, "import Statements")
        + P("Het bestand importeert alleen <code>Statements</code>, dus alleen Mathlib. Ik heb met een script vergeleken: de vijf namen en de vijf uitspraken in <code>Challenge.lean</code> zijn gelijk aan die in <code>Main.lean</code> (alleen het bewijs verschilt). Zo is het een opdrachtblad: ‘bewijs precies deze vijf’. De README zegt: nergens wordt het door iets geïmporteerd en <code>lake build</code> bouwt het niet (<a href=\"" + GC + "README.md#L30\">README.md, regel 30</a>).",
            "The file imports only <code>Statements</code>, so only Mathlib. I compared by script: the five names and the five statements in <code>Challenge.lean</code> equal those in <code>Main.lean</code> (only the proof differs). So it is an assignment sheet: ‘prove exactly these five’. The README says: nothing imports it and <code>lake build</code> does not build it (<a href=\"" + GC + "README.md#L30\">README.md, line 30</a>).")
        + P("Het tweede is <code>comparator.json</code>, de instellingen voor het hulpprogramma Comparator (<a href=\"https://github.com/leanprover/comparator\">leanprover/comparator</a>). Het is kort genoeg om helemaal te lezen:",
            "The second is <code>comparator.json</code>, the settings for the tool Comparator (<a href=\"https://github.com/leanprover/comparator\">leanprover/comparator</a>). It is short enough to read in full:")
        + pre("comparator.json", 1, 18, "challenge_module")
        + P("Wat er staat (alleen wat ik las): <code>challenge_module</code> is <code>Challenge</code> en <code>solution_module</code> is <code>Main</code>: de opdracht en het antwoord. <code>theorem_names</code> noemt de vijf stellingen. <code>permitted_axioms</code> staat toe: <code>propext</code>, <code>Quot.sound</code> en <code>Classical.choice</code>, niet meer. <code>enable_nanoda</code> staat op <code>true</code>; zoals les " + lk("2-2") + " het leest, laat dat een tweede, onafhankelijke kernel (nanoda) meekijken; ik heb Comparator’s code niet gelezen. De README meldt dat Comparator op deze map is gedraaid en de bewijzen heeft geaccepteerd (op Linux, met een vervanger voor zijn zandbak; 64 GB geheugen en een paar uur; <a href=\"" + GC + "README.md#L30\">regel 30</a>). Ik heb dat niet herhaald.",
            "What it says (only what I read): <code>challenge_module</code> is <code>Challenge</code> and <code>solution_module</code> is <code>Main</code>: the assignment and the answer. <code>theorem_names</code> lists the five theorems. <code>permitted_axioms</code> allows <code>propext</code>, <code>Quot.sound</code> and <code>Classical.choice</code>, no more. <code>enable_nanoda</code> is <code>true</code>; as lesson " + lk("2-2") + " reads it, that has a second, independent kernel (nanoda) look along; I did not read Comparator’s code. The README reports that Comparator was run on this folder and accepted the proofs (on Linux, with a stand-in for its sandbox; 64 GB of memory and a few hours; <a href=\"" + GC + "README.md#L30\">line 30</a>). I did not repeat that."))
    b += subject(4, "Zelf bouwen: de commando’s", "Building it yourself: the commands",
        P("Dit zijn de stappen uit de README (<a href=\"" + GC + "README.md#L25\">README.md, regel 25</a>). <b>Ik heb ze niet uitgevoerd</b>: Lean staat niet op de machine waar deze cursus is gemaakt. Je voert ze uit in de map <code>grh-compact</code> van de editie, nadat je Lean hebt geïnstalleerd (hoe, staat in de installatiegids van de Lean-gemeenschap; de README beschrijft dat niet).",
          "These are the steps from the README (<a href=\"" + GC + "README.md#L25\">README.md, line 25</a>). <b>I did not run them</b>: Lean is not installed on the machine where this course is made. You run them in the <code>grh-compact</code> folder of the edition, after you have installed Lean (how is in the Lean community’s installation guide; the README does not describe it).")
        + '<pre>lake exe cache get\nlake build\nlake env lean scripts/PrintAxioms.lean</pre>'
        + '<p class="src">' + N("de drie commando’s uit de README, regel 25 (<code>lake</code> is het bouwprogramma van Lean)", "the three commands from the README, line 25 (<code>lake</code> is Lean’s build tool)") + '</p>'
        + '<table class="nice"><tr><th>' + N("commando", "command") + '</th><th>' + N("wat het doet, volgens de README", "what it does, according to the README") + '</th></tr>'
        + '<tr><td><code>lake exe cache get</code></td><td>' + N("haalt de kant-en-klare Mathlib binnen; ontbreekt die, dan bouwt Lake Mathlib zelf, ongeveer 85 minuten op 12 kernen", "fetches the ready-made Mathlib; if it is missing, Lake builds Mathlib itself, about 85 minutes on 12 cores") + '</td></tr>'
        + '<tr><td><code>lake build</code></td><td>' + N("bouwt de editie: één tot twee uur op 12 kernen, 24 GB geheugen; er verschijnen waarschuwingen van linters en over verouderde namen", "builds the edition: one to two hours on 12 cores, 24 GB of memory; some linter and deprecation warnings appear") + '</td></tr>'
        + '<tr><td><code>lake env lean scripts/PrintAxioms.lean</code></td><td>' + N("draait het script uit sectie 2 en drukt per stelling de axioma’s af", "runs the script from section 2 and prints the axioms of each theorem") + '</td></tr></table>'
        + P("De versies liggen vast: Lean v4.35.0 staat in <code>lean-toolchain</code> en Mathlib op commit <code>56a0058…</code> staat in <code>lake-manifest.json</code> (zo zegt de README). De getallen (tijd en geheugen) zijn die van de README, geen metingen van mij.",
            "The versions are pinned: Lean v4.35.0 is in <code>lean-toolchain</code> and Mathlib at commit <code>56a0058…</code> is in <code>lake-manifest.json</code> (so says the README). The figures (time and memory) are the README’s, not measurements of mine.")
        + P("<b>Uitgewerkt: wat zeg je als het slaagt?</b> Slaagt <code>lake build</code> zonder fouten, en geeft het derde commando de drie standaardaxioma’s voor alle vijf, dan heb je zelf vastgesteld dat Lean op jouw machine dit project accepteert, voor deze vijf uitspraken. Je hebt dan nog niet vastgesteld dat Mathlib’s definities goed zijn, dat de kernel foutloos is (daarvoor dient een tweede controleur), of dat een mens het argument begrijpt.",
            "<b>Worked: what do you say when it succeeds?</b> If <code>lake build</code> succeeds without errors, and the third command gives the three standard axioms for all five, you have established yourself that Lean on your machine accepts this project, for these five statements. You have then not established that Mathlib’s definitions are good, that the kernel is flawless (that is what a second checker is for), or that a human understands the argument."))
    b += subject(5, "Waar je verder leest", "Where to read on",
        P("Hier hoort de leerweg van lezen naar nacontroleren bij:",
          "Here is the path from reading to re-checking:")
        + '<table class="nice"><tr><th>' + N("wil je", "if you want") + '</th><th>' + N("ga naar", "go to") + '</th></tr>'
        + '<tr><td>' + N("vijf vragen om elke bewering te toetsen", "five questions to test any claim") + '</td><td>' + lk("2-6") + '</td></tr>'
        + '<tr><td>' + N("de treden van één minuut tot uren, wat elke wel en niet vaststelt", "the rungs from one minute to hours, what each does and does not establish") + '</td><td>' + lk("2-7") + '</td></tr>'
        + '<tr><td>' + N("de controles door anderen, en waarom een goede controle moet kunnen falen", "the checks by others, and why a good check must be able to fail") + '</td><td>' + lk("2-2") + '</td></tr>'
        + '<tr><td>' + N("echte Lean-regels uit het bewijs lezen", "read real Lean lines from the proof") + '</td><td>' + lk("5-1") + '</td></tr></table>'
        + P("Daarmee is het blok Lezen klaar. Wat je nu kunt lezen: een <code>theorem</code>, een <code>def</code>, een <code>structure</code>, de haakjes om argumenten, een ∀ met pijlen, en de vijf uitspraken zelf. Wat je niet kunt, is nog het bewijs volgen: daar zijn de volgende lessen voor.",
            "That completes the block on reading. What you can now read: a <code>theorem</code>, a <code>def</code>, a <code>structure</code>, the brackets around arguments, a ∀ with arrows, and the five statements themselves. What you cannot yet do is follow the proof: that is what the next lessons are for.")
        + P("<b>Volgende: <a href=\"l1-1.html\">les 1.1, waar het over gaat</a>.</b>",
            "<b>Next: <a href=\"l1-1.html\">lesson 1.1, what it is about</a>.</b>"))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Welke axioma’s verwacht je volgens de README bij <code>riemannHypothesis</code>?", "Which axioms does the README expect for <code>riemannHypothesis</code>?", "c",
         [("alleen <code>sorryAx</code>", "only <code>sorryAx</code>"), ("geen enkel axioma", "no axiom at all"), ("<code>propext</code>, <code>Classical.choice</code> en <code>Quot.sound</code>", "<code>propext</code>, <code>Classical.choice</code> and <code>Quot.sound</code>")]),
        ("Controleert Lean de commentaartekst in de bron?", "Does Lean check the comment text in the source?", "b",
         [("ja, altijd", "yes, always"), ("nee, de gids zegt dat Lean noch commentaar noch de gids controleert", "no, the guide says Lean checks neither comments nor the guide"), ("alleen docstrings", "only docstrings")]),
        ("Waarom staat <code>lake exe cache get</code> vóór <code>lake build</code>?", "Why does <code>lake exe cache get</code> come before <code>lake build</code>?", "a",
         [("het haalt de kant-en-klare Mathlib binnen, anders bouwt Lake Mathlib zelf (ongeveer 85 minuten op 12 kernen)", "it fetches the ready-made Mathlib, otherwise Lake builds Mathlib itself (about 85 minutes on 12 cores)"), ("het controleert de axioma’s", "it checks the axioms"), ("het installeert Lean", "it installs Lean")])]))
    L["p5-4"] = page("P5.4", "p5-3.html", "l1-1.html",
        ("Vertrouwen, en zelf nacontroleren", "Trusting it, and checking it yourself"),
        ("De kernel, Mathlib’s definities, #print axioms, wat niet wordt gecontroleerd, Challenge.lean en comparator.json, en de commando’s om zelf te bouwen.",
         "The kernel, Mathlib’s definitions, #print axioms, what is not checked, Challenge.lean and comparator.json, and the commands to build it yourself."),
        b, "", end=("Volgende: les 1.1, waar het over gaat", "Next: lesson 1.1, what it is about"), status=status)

    for k, v in L.items():
        assert "\u2014" not in v, ("em dash in", k)
    return L
