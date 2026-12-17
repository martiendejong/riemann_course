# -*- coding: utf-8 -*-
"""State of the course, per layer of the proof: what has been followed at which depth (shown on the index).
Four levels: followed line by line; retold step by step from the source; idea retold from the commentary; taken as
given. Kept honest by hand: update this table whenever a lesson is added. Asked for by the first human reader
('what have we covered of the whole story?', 2026-12-16)."""

A, B, C, D = "a", "b", "c", "d"
LEVEL = {
    A: ("regel voor regel gevolgd", "followed line by line", "rgba(90,200,140,.30)"),
    B: ("stap voor stap naverteld uit de bron", "retold step by step from the source", "rgba(90,160,220,.28)"),
    C: ("alleen het idee, uit de toelichting", "the idea only, from the commentary", "rgba(230,180,70,.28)"),
    D: ("als gegeven genomen", "taken as given", "rgba(160,160,160,.22)"),
}

# part nl, part en, level, [(href, label)]
ROWS = [
    ("De eindstelling en de spiegeling naar de lijn", "The final theorem and the mirroring onto the line", A, [("l3-11.html", "3.11")]),
    ("Het criterium: een bovengrens geeft geen nulpunt", "The criterion: an upper bound gives no zero", B, [("l3-12.html", "3.12")]),
    ("Het lemma van Landau", "Landau's lemma", C, [("l3-13.html", "3.13")]),
    ("De telling voor de twists (weinig priemgetallen met een storend nulpunt)", "The count for the twists (few primes with a disturbing zero)", D, [("l2-5.html", "2.5")]),
    ("De hoofdongelijkheid uit plafond en vloer", "The main inequality from ceiling and floor", A, [("l3-10.html", "3.10")]),
    ("Van de restterm naar de priemsom", "From the remainder to the prime sum", B, [("l3-9.html", "3.9")]),
    ("Het plafond: één familie uit A en B", "The ceiling: one family from A and B", B, [("l7-3.html", "7.3")]),
    ("Stelling A: de rekening grootte min deelbaarheid", "Theorem A: the calculation size minus divisibility", A, [("l7-4.html", "7.4")]),
    ("Stelling A: de priemsom uitgesplitst per priemgetal", "Theorem A: the prime sum split per prime", B, [("l7-6.html", "7.6")]),
    ("Stelling A: dat de vormen werkelijk zo deelbaar zijn", "Theorem A: that the forms really are that divisible", C, [("l3-7.html", "3.7"), ("l3-5.html", "3.5")]),
    ("Stelling B: weinig verschuivingen volstaan", "Theorem B: few translates suffice", A, [("l7-1.html", "7.1")]),
    ("Stelling B: dat de beelden gespreid liggen", "Theorem B: that the images are spread", C, [("l3-6.html", "3.6")]),
    ("Stelling C: de slotzet met de productformule", "Theorem C: the final move with the product formula", A, [("l7-2.html", "7.2")]),
    ("Stelling C: de eerste hoogtegrens (klein volume en kleine noemers)", "Theorem C: the first height bound (small volume and small denominators)", B, [("l7-5.html", "7.5")]),
    ("Stelling C: de tweede hoogtegrens (de twists en de keten)", "Theorem C: the second height bound (the twists and the chain)", C, [("l3-8.html", "3.8")]),
    ("Grove rijen, en het lemma over \u00e9\u00e9n determinant", "Crude rows, and the lemma on one determinant", D, [("l7-5.html", "7.5")]),
    ("Hoogten tellen op", "Heights add", A, [("l6-3.html", "6.3")]),
    ("De twists en de Selmer-groepen", "The twists and the Selmer groups", C, [("l4-1.html", "4.1"), ("l4-3.html", "4.3")]),
    ("Wat elke lift kost", "What each lift costs", C, [("l4-2.html", "4.2")]),
    ("Galois-representaties", "Galois representations", C, [("l4-4.html", "4.4")]),
    ("Het criterium, regel voor regel (aangeroepen lemma's als zwarte doos)", "The criterion, line by line (called lemmas as black boxes)", A, [("l8-3.html", "8.3")]),
    ("Het lemma van Landau, regel voor regel (via de lange editie; Mathlib-stellingen niet gevolgd)", "Landau's lemma, line by line (via the long edition; Mathlib theorems not followed)", A, [("l8-4.html", "8.4")]),
    ("Van (⋆) naar de priemfout: het lemma <code>eventually_primeError_le_rpow</code> (met reconstructies)", "From (⋆) to the prime error: the lemma <code>eventually_primeError_le_rpow</code> (with reconstructions)", A, [("l8-2.html", "8.2")]),
    ("De restterm als priemfouten (<code>remainder_eq</code>)", "The remainder as prime errors (<code>remainder_eq</code>)", B, [("l8-2.html", "8.2")]),
    ("Bestaan van de gegevens, het venster-lemma en de polariteit van de priemfout", "Existence of the data, the window lemma and the polarity of the prime error", C, [("l8-2.html", "8.2")]),
    ("De status van de telling voor de twists: uitspraak, aanroep, wat de bron bevat", "The status of the twist count: statement, call, what the source contains", B, [("l8-5.html", "8.5")]),
    ("Het gereedschap voor de top: definities en uitspraken", "The toolbox for the top: definitions and statements", A, [("l8-1.html", "8.1")]),
    ("Waarom <i>d</i> ≡ 7 mod 8 en de constante in de priemfout", "Why <i>d</i> ≡ 7 mod 8 and the constant in the prime error", C, [("l8-1.html", "8.1")]),
]


def fragment(N, P):
    counts = dict((k, sum(1 for r in ROWS if r[2] == k)) for k in LEVEL)
    legend = " · ".join('<span style="background:%s;padding:.1em .5em;border-radius:.3em">%s</span> %d' % (LEVEL[k][2], N(LEVEL[k][0], LEVEL[k][1]), counts[k]) for k in (A, B, C, D))
    rows = "".join('<tr><td>%s</td><td style="background:%s">%s</td><td style="white-space:nowrap">%s</td></tr>' % (
        N(n, e), LEVEL[lv][2], N(LEVEL[lv][0], LEVEL[lv][1]), " · ".join('<a href="%s">%s</a>' % l for l in les)) for n, e, lv, les in ROWS)
    return (P("Wat van het bewijs is gevolgd, en hoe diep. De bovenste lagen zijn uit de Lean-bron gevolgd; het zware binnenwerk van de drie stellingen staat er alleen als navertelling. Gemeten in regels is wat gevolgd is ongeveer een tiende procent van de code (les 5.5).",
              "What of the proof has been followed, and how deeply. The upper layers have been followed from the Lean source; the heavy inner workings of the three theorems are only retold. Measured in lines, what has been followed is about a tenth of a per cent of the code (lesson 5.5).")
            + '<p>' + legend + '</p>'
            + '<div style="overflow-x:auto"><table class="nice"><tr><th>' + N("Onderdeel", "Part") + '</th><th>' + N("Hoe diep", "How deep") + '</th><th>' + N("Les", "Lesson") + '</th></tr>' + rows + '</table></div>'
            + P("Ook wat regel voor regel gevolgd is, is door AI gedaan en door geen wiskundige nagelezen. Fouten die gevonden zijn staan op de <a href=\"correcties.html\">correctiepagina</a>.",
                "What has been followed line by line was also done by AI and has not been read by a mathematician. Mistakes that were found are on the <a href=\"correcties.html\">corrections page</a>.", "caption"))
