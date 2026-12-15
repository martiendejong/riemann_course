# -*- coding: utf-8 -*-
"""Block 5 (reading it yourself), lesson 5.1: how to read a Lean line. Examples are quoted from the pinned compact edition:
src/Main.lean, src/Statements.lean, src/New/Data/Different.lean, src/New/Main.lean (read as text)."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    STATUS5 = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. Deze les leert je Lean-regels lezen aan de hand van echte regels uit de gepinde bron (commit <code>72fead1</code>). Ik ben geen Lean-expert; ik leg alleen uit wat in deze regels zichtbaar is. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. This lesson teaches you to read Lean lines using real lines from the pinned source (commit <code>72fead1</code>). I am no Lean expert; I only explain what is visible in these lines. No mathematician has read this.")))

    def src(a, b, *args):
        return '<p class="src">%s</p>' % N(a % args, b % args)

    b = ""
    b += subject(1, "Eén echte regel, in stukken", "One real line, in pieces",
        P("Dit is de eerste van de vijf eindstellingen uit <code>Main.lean</code>. Klik op een stuk om te zien wat het betekent.",
          "This is the first of the five final theorems from <code>Main.lean</code>. Click a piece to see what it means.")
        + '''<div class="figure"><p style="font-family:monospace;font-size:1.05em;line-height:2">
        <span class="lp" onclick="lx(this)" data-nl="sleutelwoord: wat nu volgt is een stelling die bewezen wordt" data-en="keyword: what follows is a theorem that gets proved">theorem</span>
        <span class="lp" onclick="lx(this)" data-nl="de naam van deze stelling in het bestand" data-en="the name of this theorem in the file">riemannHypothesis</span>
        <span class="lp" onclick="lx(this)" data-nl="betekent: heeft het type. De uitspraak staat rechts ervan." data-en="means: has the type. The statement stands to the right of it.">:</span>
        <span class="lp" onclick="lx(this)" data-nl="de uitspraak zelf: Mathlibs eigen definitie van de Riemann-hypothese (les 2.1)" data-en="the statement itself: Mathlib's own definition of the Riemann hypothesis (lesson 2.1)">RiemannHypothesis</span>
        <span class="lp" onclick="lx(this)" data-nl="betekent: wordt bewezen door" data-en="means: is proved by">:=</span>
        <span class="lp" onclick="lx(this)" data-nl="het bewijs: pas de stelling New.zeta_zeros_on_line toe op New.grh. Dat is de spiegelredenering uit les 1.2, toegepast op stelling 3." data-en="the proof: apply the theorem New.zeta_zeros_on_line to New.grh. That is the mirror argument from lesson 1.2, applied to theorem 3.">New.zeta_zeros_on_line New.grh</span></p>
        <p id="lxout" class="caption"></p></div>'''
        + src('<a href="%sMain.lean">Main.lean, regel 4</a> · zelf gelezen', '<a href="%sMain.lean">Main.lean, line 4</a> · read by me', GH))
    b += subject(2, "Het hele bewijs staat in één regel", "The whole proof is in one line",
        P("Let op wat hier gebeurt: het bewijs van de Riemann-hypothese is <b>één regel</b>, omdat het alle zware werk uitbesteedt aan twee stellingen die elders staan (<code>New.zeta_zeros_on_line</code> en <code>New.grh</code>). Dat is zoals het hoort in Lean: een groot bewijs is een boom van kleine stellingen die naar elkaar verwijzen. Je leest het door de namen te volgen.",
          "Note what happens here: the proof of the Riemann hypothesis is <b>one line</b>, because it delegates all the heavy work to two theorems that stand elsewhere (<code>New.zeta_zeros_on_line</code> and <code>New.grh</code>). That is how it should be in Lean: a large proof is a tree of small theorems that refer to each other. You read it by following the names."))
    b += subject(3, "Aannames in de kop", "Assumptions in the header",
        P("Vergelijk twee regels uit <code>New/Main.lean</code>:",
          "Compare two lines from <code>New/Main.lean</code>:")
        + '<pre>lemma New.grh : DirichletLNonvanishingRightOfHalf := …\n\nlemma New.zeros_on_line (h : DirichletLNonvanishingRightOfHalf) :\n    DirichletLZerosOnLine := …</pre>'
        + P("De tweede heeft een <b>aanname</b> <code>(h : …)</code> tussen haakjes: ‘stel dat <i>h</i> waar is, dan …’. De eerste heeft er geen. Zo zie je of een stelling iets <i>aanneemt</i> (tweede) of het zelf <i>bewijst</i> (eerste). Daarom keek les 2.4 naar de kop van <code>New.grh</code>.",
            "The second has an <b>assumption</b> <code>(h : …)</code> in brackets: ‘suppose <i>h</i> is true, then …’. The first has none. That is how you see whether a theorem <i>assumes</i> something (second) or <i>proves</i> it itself (first). That is why lesson 2.4 looked at the header of <code>New.grh</code>.")
        + src('<a href="%sNew/Main.lean#L174-L204">Main.lean, 174–204</a> · zelf gelezen', '<a href="%sNew/Main.lean#L174-L204">Main.lean, 174–204</a> · read by me', GH))
    b += subject(4, "De tekens", "The symbols",
        '''<table class="nice"><tr><th>%s</th><th>%s</th></tr>
        <tr><td>∀</td><td>%s</td></tr><tr><td>∃</td><td>%s</td></tr><tr><td>¬</td><td>%s</td></tr>
        <tr><td>∧</td><td>%s</td></tr><tr><td>→</td><td>%s</td></tr><tr><td>≠</td><td>%s</td></tr>
        <tr><td>∣</td><td>%s</td></tr><tr><td>ℂ ℕ</td><td>%s</td></tr><tr><td>↦</td><td>%s</td></tr></table>''' % (
            N("Teken", "Symbol"), N("Betekenis", "Meaning"),
            N("voor alle", "for all"), N("er bestaat", "there exists"), N("niet", "not"),
            N("en", "and"), N("dan (impliceert)", "then (implies)"), N("is niet gelijk aan", "is not equal to"),
            N("deelt (<i>a</i> ∣ <i>b</i>: <i>a</i> deelt <i>b</i>)", "divides (<i>a</i> ∣ <i>b</i>: <i>a</i> divides <i>b</i>)"), N("de complexe en de natuurlijke getallen", "the complex and the natural numbers"),
            N("‘wordt afgebeeld op’, in een functie <code>fun x ↦ …</code>", "‘is sent to’, in a function <code>fun x ↦ …</code>"))
        + P("Voorbeeld uit <code>Statements.lean</code>: <code>∀ s : ℂ, riemannZeta s = 0 → … → s.re = 1 / 2</code> leest als ‘voor elk complex getal <i>s</i>: als ζ(<i>s</i>) = 0, dan …, dan is het reële deel van <i>s</i> gelijk aan ½’. Uit <code>Different.lean</code>: <code>N₀ ∣ 2 * (d + 1) ∧ ¬ N₀ ∣ d + 1</code> leest als ‘<i>N</i>₀ deelt 2(<i>d</i> + 1), en <i>N</i>₀ deelt <i>d</i> + 1 niet’.",
            "Example from <code>Statements.lean</code>: <code>∀ s : ℂ, riemannZeta s = 0 → … → s.re = 1 / 2</code> reads as ‘for every complex number <i>s</i>: if ζ(<i>s</i>) = 0, then …, then the real part of <i>s</i> equals ½’. From <code>Different.lean</code>: <code>N₀ ∣ 2 * (d + 1) ∧ ¬ N₀ ∣ d + 1</code> reads as ‘<i>N</i>₀ divides 2(<i>d</i> + 1), and <i>N</i>₀ does not divide <i>d</i> + 1’.")
        + src('<a href="%sStatements.lean">Statements.lean</a> · <a href="%sNew/Data/Different.lean#L23-L28">Different.lean, 23–28</a> · zelf gelezen', '<a href="%sStatements.lean">Statements.lean</a> · <a href="%sNew/Data/Different.lean#L23-L28">Different.lean, 23–28</a> · read by me', GH, GH))
    b += subject(5, "Commentaar en tactieken", "Comments and tactics",
        P("Tekst tussen <code>/-- … -/</code> boven een stelling is een <b>docstring</b>: uitleg voor mensen. Een regel met <code>--</code> is commentaar. Lean controleert die tekst niet (les 2.1): ze kan fout zijn zonder dat Lean het merkt. Daarom lees je altijd de stelling zelf.",
          "Text between <code>/-- … -/</code> above a theorem is a <b>docstring</b>: explanation for humans. A line with <code>--</code> is a comment. Lean does not check that text (lesson 2.1): it can be wrong without Lean noticing. That is why you always read the statement itself.")
        + P("Na <code>by</code> staat een rij <b>tactieken</b>, zoals <code>refine</code>, <code>exact</code> en <code>grind</code>. Dat zijn kant-en-klare werkwijzen waarmee Lean zelf een bewijs bouwt. Wat ze bouwen wordt door de kernel nagekeken; je hoeft de tactieken dus niet te vertrouwen.",
            "After <code>by</code> comes a series of <b>tactics</b>, such as <code>refine</code>, <code>exact</code> and <code>grind</code>. Those are ready-made methods with which Lean builds a proof itself. What they build is checked by the kernel; so you do not have to trust the tactics."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat staat links van := in een stelling?", "What stands to the left of := in a theorem?", "c",
         [("het bewijs", "the proof"), ("niets", "nothing"), ("de naam en de uitspraak", "the name and the statement")]),
        ("Hoe zie je dat een stelling iets aanneemt?", "How do you see that a theorem assumes something?", "a",
         [("er staat een aanname tussen haakjes in de kop", "there is an assumption in brackets in the header"), ("er staat een docstring boven", "there is a docstring above it"), ("de naam begint met New", "the name starts with New")]),
        ("Hoeft Lean de tekst in een docstring te controleren?", "Does Lean have to check the text in a docstring?", "b",
         [("ja, altijd", "yes, always"), ("nee, ze kan fout zijn zonder dat Lean het merkt", "no, it can be wrong without Lean noticing"), ("alleen op maandag", "only on Mondays")])]))
    js = """function lx(el){var o=document.getElementById('lxout');var n=document.querySelectorAll('.lp');for(var i=0;i<n.length;i++)n[i].style.background='';el.style.background='rgba(120,200,160,.35)';
o.innerHTML='<span class="nl">'+el.getAttribute('data-nl')+'</span><span class="en">'+el.getAttribute('data-en')+'</span>';}"""
    L["l5-1"] = page("5.1", "l4-2.html", None,
        ("Een Lean-regel lezen", "Reading a Lean line"),
        ("Hoe je een echte regel uit het bewijs in stukken leest, en hoe je ziet of er iets wordt aangenomen.", "How to read a real line from the proof in pieces, and how to see whether something is assumed."),
        b, js, end=("Einde van wat tot nu toe geschreven is", "End of what has been written so far"), status=STATUS5)
    return L
