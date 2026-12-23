# -*- coding: utf-8 -*-
"""Lesson 8.6: the whole top in one view. No new Lean quotations: this lesson only ties together lessons 8.1 to 8.5
and the earlier top lessons, and states, per link of the chain, how deeply it has been followed and what a human reader
would still have to do. Depth labels are copied from the status table (stand.py) and from the 'not followed' sections of
8.1 to 8.5. Nothing was built."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    status = ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>'
              + P("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Deze les citeert geen nieuwe Lean-regels: ze zet de lessen 8.1 tot 8.5 en de eerdere lessen over de top op een rij en zegt per schakel hoe diep die gevolgd is. Geen wiskundige heeft dit gelezen.",
                  "Not a proof of the Riemann hypothesis, and not checked by a human. This lesson quotes no new Lean lines: it puts lessons 8.1 to 8.5 and the earlier lessons on the top in a row and says for each link how deeply it has been followed. No mathematician has read this.")
              + '</div>')

    rows = [
        ("De eindstelling: <code>riemannHypothesis</code> uit <code>New.grh</code>", "The final theorem: <code>riemannHypothesis</code> from <code>New.grh</code>",
         "regel voor regel", "line by line", '<a href="l3-11.html">3.11</a>'),
        ("Het criterium: een kleine priemfout geeft geen nulpunt rechts van ½", "The criterion: a small prime error gives no zero right of ½",
         "regel voor regel; de aangeroepen lemma's zijn zwarte dozen en de laatste <code>simp</code> is niet nagespoord", "line by line; the lemmas it calls are black boxes and the last <code>simp</code> was not traced",
         '<a href="l8-3.html">8.3</a>, <a href="l3-12.html">3.12</a>'),
        ("Landau: één kant van de nulpunten is genoeg", "Landau: one side of the zeros is enough",
         "regel voor regel via de lange editie; Mathlib-stellingen en tactieken niet gevolgd", "line by line via the long edition; Mathlib theorems and tactics not followed",
         '<a href="l8-4.html">8.4</a>, <a href="l3-13.html">3.13</a>'),
        ("Van (⋆) naar de priemfout", "From (⋆) to the prime error",
         "regel voor regel, met veel reconstructies; het bestaan van de gegevens, het venster-lemma en de polariteit zijn alleen idee", "line by line with many reconstructions; existence of the data, the window lemma and polarity are only the idea",
         '<a href="l8-2.html">8.2</a>, <a href="l3-9.html">3.9</a>'),
        ("(⋆) zelf, uit plafond en vloer", "(⋆) itself, from ceiling and floor", "regel voor regel", "line by line", '<a href="l3-10.html">3.10</a>'),
        ("De telling voor de twists en wat daaruit volgt (één goed priemgetal <i>d</i>)", "The twist count and what follows from it (one good prime <i>d</i>)",
         "uitspraak en gebruik gevolgd; het bewijs van de telling niet", "statement and use followed; the proof of the count not",
         '<a href="l8-5.html">8.5</a>, <a href="l2-5.html">2.5</a>'),
        ("Het gereedschap: karakters, L-functies, de priemfout", "The toolbox: characters, L-functions, the prime error",
         "definities en uitspraken regel voor regel; waarom <i>d</i> ≡ 7 mod 8 en de constante: alleen idee", "definitions and statements line by line; why <i>d</i> ≡ 7 mod 8 and the constant: idea only",
         '<a href="l8-1.html">8.1</a>'),
        ("De stellingen A, B en C zelf (waar (⋆) op leunt)", "Theorems A, B and C themselves (what (⋆) leans on)",
         "niet in dit hoofdstuk: zie blok 3, 4 en 7", "not in this chapter: see blocks 3, 4 and 7", '<a href="kaart.html">kaart</a>'),
    ]
    tbl = '<div style="overflow-x:auto"><table class="nice"><tr><th>%s</th><th>%s</th><th>%s</th></tr>%s</table></div>' % (
        N("Schakel", "Link"), N("Hoe diep gevolgd", "How deeply followed"), N("Les", "Lesson"),
        "".join('<tr><td>%s</td><td>%s</td><td style="white-space:nowrap">%s</td></tr>' % (N(a, b), N(c, d), e) for a, b, c, d, e in rows))

    b = ""
    b += subject(1, "De keten in één blik", "The chain at a glance",
        P("Van boven naar beneden: de eindstelling volgt uit <code>New.grh</code>; die volgt uit het criterium (een kleine priemfout laat geen nulpunt rechts van ½ toe) samen met Landau; het criterium krijgt zijn grens uit (⋆); (⋆) komt uit de stellingen A, B en C; en één goed priemgetal <i>d</i> komt uit de telling voor de twists. Hieronder staat per schakel hoe diep we gekomen zijn.",
          "From top to bottom: the final theorem follows from <code>New.grh</code>; that follows from the criterion (a small prime error allows no zero right of ½) together with Landau; the criterion gets its bound from (⋆); (⋆) comes from theorems A, B and C; and one good prime <i>d</i> comes from the twist count. Below, for each link, how deep we got.")
        + tbl)
    b += subject(2, "Wat dit hoofdstuk wel en niet bereikt", "What this chapter does and does not achieve",
        P("De bovenkant is nu van begin tot eind uitgelegd: elke schakel boven A, B en C heeft een les die de Lean-tekst volgt, en waar een stap niet gevolgd is staat dat er in gewone woorden bij. Dat betekent <b>niet</b> dat de top is nagekeken: het volgen is door AI gedaan, en de zware lemma's onder de top (Jutila, de polariteit van de priemfout, Mathlib-stellingen, de stellingen A, B en C) blijven zwarte dozen.",
          "The top is now explained from end to end: every link above A, B and C has a lesson that follows the Lean text, and where a step was not followed it says so in plain words. That does <b>not</b> mean the top has been checked: the following was done by AI, and the heavy lemmas under the top (Jutila, the polarity of the prime error, Mathlib theorems, theorems A, B and C) remain black boxes.")
        + P("Over de telling voor de twists: in de compacte editie is het een <code>lemma</code> met een eigen Lean-bewijs, geen aanname van <code>New.grh</code>. Als dat bewijs niet standhoudt, wordt de eindstelling afhankelijk van die ene existentiebewering (les 8.5).",
            "About the twist count: in the compact edition it is a <code>lemma</code> with its own Lean proof, not a hypothesis of <code>New.grh</code>. If that proof did not hold up, the final theorem would depend on that single existence claim (lesson 8.5)."))
    b += subject(3, "Wat een menselijke lezer nog moet doen", "What a human reader still has to do",
        '<ol><li>' + N("Een wiskundige met analytische getaltheorie leest 8.2 tot 8.4 naast de Lean-tekst en de lange editie.", "A mathematician with analytic number theory reads 8.2 to 8.4 beside the Lean text and the long edition.") + '</li><li>'
        + N("Iemand beoordeelt of de telling voor de twists echt volgt uit Jutila (1975) en Heath-Brown (1995), of dat het Lean-bewijs op eigen benen staat (8.5).", "Someone judges whether the twist count really follows from Jutila (1975) and Heath-Brown (1995), or whether the Lean proof stands on its own (8.5).") + '</li><li>'
        + N("Iemand controleert of de uitspraak van <code>riemannHypothesis</code> in <code>Statements.lean</code> echt de Riemann-hypothese is (les 2.1 en 8.1).", "Someone checks that the statement of <code>riemannHypothesis</code> in <code>Statements.lean</code> really is the Riemann hypothesis (lessons 2.1 and 8.1).") + '</li><li>'
        + N("Een lezer neemt de zwarte dozen een voor een door, te beginnen met de kleinste: de top is 1,6% van de code.", "A reader takes the black boxes one by one, starting with the smallest: the top is 1.6% of the code.") + '</li></ol>')
    b += quiz([
        ("Heeft dit hoofdstuk de top door mensen laten nakijken?", "Has this chapter had the top checked by humans?", "c",
         [("ja, door de Lean-kernel", "yes, by the Lean kernel"), ("ja, door een referent", "yes, by a referee"), ("nee: het volgen is door AI gedaan en door geen wiskundige gelezen", "no: the following was done by AI and read by no mathematician")]),
        ("Wat is de telling voor de twists in de compacte editie?", "What is the twist count in the compact edition?", "b",
         [("een axioma", "an axiom"), ("een lemma met een eigen Lean-bewijs, dat wij niet gevolgd hebben", "a lemma with its own Lean proof, which we did not follow"), ("een aanname van New.grh", "a hypothesis of New.grh")]),
        ("Welke schakels blijven zwarte dozen?", "Which links remain black boxes?", "a",
         [("de zware lemma's onder de top en de stellingen A, B en C", "the heavy lemmas under the top and theorems A, B and C"), ("alleen de eindstelling", "only the final theorem"), ("geen enkele", "none")])])
    L["l8-6"] = page("8.6", "l8-5.html", "l9-1.html",
        ("De hele top in één blik", "The whole top at a glance"),
        ("Alle schakels van de top op een rij, met per schakel hoe diep die gevolgd is en wat een menselijke lezer nog moet doen.", "All links of the top in a row, with for each how deeply it was followed and what a human reader still has to do."),
        b, "", end=("Einde van blok 8", "End of block 8"), status=status)
    return L
