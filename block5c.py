# -*- coding: utf-8 -*-
"""Block 5, lesson 5.3: the proof in 17 layers. Figures from riemann-rev's layers report
(https://github.com/nasqret/riemann-rev/blob/main/writeup/browse/layers/report.json, read 2026-12-15, edition 40):
per_layer, fields, deepest_chain. Not verified by me beyond reading them; the mapping to the lessons is my own reading."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    LAY = "https://nasqret.github.io/riemann-rev/writeup/browse/layers/"
    STATUS5 = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. De cijfers in deze les komen uit het eigen rapport van de lagenpagina van riemann-rev (edition 40, gelezen op 15 december 2026); ik heb ze niet zelf nagerekend. De koppeling aan mijn lessen is mijn eigen lezing. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. The figures in this lesson come from the layers page's own report on riemann-rev (edition 40, read on 15 December 2026); I have not recomputed them. The link to my lessons is my own reading. No mathematician has read this.")))

    per_layer = [1, 3, 6, 18, 33, 74, 146, 433, 630, 602, 452, 277, 208, 143, 86, 15, 3]
    bars = "".join('<div style="display:flex;align-items:center;gap:.6em;margin:2px 0"><span style="width:3.2em;font-family:monospace;font-size:.85em">%d</span>'
                   '<span style="display:inline-block;height:.9em;background:#49a;width:%.1f%%"></span><span style="font-size:.85em">%d</span></div>'
                   % (i, 100.0 * c / 630 * 0.7, c) for i, c in enumerate(per_layer))
    fields = [("Automorphic forms and the theta correspondence", "Automorfe vormen en de theta-correspondentie", 995),
              ("Representation theory of reductive groups", "Representatietheorie van reductieve groepen", 648),
              ("Algebraic number theory and complex multiplication", "Algebraïsche getaltheorie en complexe vermenigvuldiging", 510),
              ("Galois representations and p-adic Hodge theory", "Galois-representaties en p-adische Hodge-theorie", 423),
              ("Algebra and combinatorics", "Algebra en combinatoriek", 288),
              ("Geometry of numbers and heights", "Meetkunde van getallen en hoogten", 131),
              ("Analysis", "Analyse", 68), ("Analytic number theory", "Analytische getaltheorie", 67)]
    fbars = "".join('<div style="display:flex;align-items:center;gap:.6em;margin:2px 0"><span style="width:20em;font-size:.85em">%s</span>'
                    '<span style="display:inline-block;height:.9em;background:#a74;width:%.1f%%"></span><span style="font-size:.85em">%d</span></div>'
                    % (N(nl, en), 100.0 * c / 995 * 0.5, c) for en, nl, c in fields)

    b = ""
    b += subject(1, "Het bewijs als een stapel lagen", "The proof as a stack of layers",
        P("Riemann-rev heeft een pagina die het bewijs <b>in lagen</b> laat zien: laag 0 is de Riemann-hypothese zelf, en elke volgende laag bevat de resultaten die de laag erboven gebruikt. Er zijn <b>17 lagen</b> (0 tot en met 16). Je kunt erdoorheen klikken, met definities bij hover en de Lean-tekst ernaast. Dit is het beste hulpmiddel om na deze cursus zelf verder te lezen.",
          "riemann-rev has a page that shows the proof <b>in layers</b>: layer 0 is the Riemann hypothesis itself, and each next layer holds the results that the layer above uses. There are <b>17 layers</b> (0 to 16). You can click through them, with definitions on hover and the Lean text beside them. This is the best tool for reading on after this course.")
        + '<p><a href="%s">%s</a></p>' % (LAY, N("de lagenpagina van riemann-rev (opent een nieuwe site)", "riemann-rev's layers page (opens a different site)")))
    b += subject(2, "Smal bovenaan, breed in het midden", "Narrow at the top, wide in the middle",
        P("Het rapport van de pagina telt hoeveel items in elke laag zitten. Bovenaan zijn het er maar een paar (1, 3, 6), de lagen 8 en 9 zijn het breedst (630 en 602), en onderaan loopt het uit op 15 en 3. In totaal zijn het 3 130 items. Dat past bij wat je in de lessen zag: de bovenkant is kort, de diepte is enorm.",
          "The page's report counts how many items are in each layer. At the top there are only a few (1, 3, 6), layers 8 and 9 are the widest (630 and 602), and at the bottom it tapers off to 15 and 3. In total there are 3,130 items. That fits what you saw in the lessons: the top is short, the depth is enormous.")
        + '<div class="figure">%s<p class="caption">%s</p></div>' % (bars, N("items per laag (laag 0 tot en met 16)", "items per layer (layer 0 to 16)")))
    chain = [("0", "Theorem 1 (final-theorems)", "de eindstelling (les 1.1)", "the final theorem (lesson 1.1)"),
             ("1–3", "main-inequality, Theorem 3, 2, 1", "de spil en de laatste stappen (lessen 1.3 en 3.2)", "the spine and the last steps (lessons 1.3 and 3.2)"),
             ("4", "Theorem C (one-sided-bound)", "stelling C, de vloer (les 3.3)", "theorem C, the floor (lesson 3.3)"),
             ("5–8", "fit-twists: Theorem A, F, C, Lemma 6.3", "de twists met weinig congruenties (les 4.1)", "the twists with few congruences (lesson 4.1)"),
             ("9", "Theorem E (galois-columns-and-rows)", "Galois-representaties bij rijen en kolommen (les 3.5 en 4.1)", "Galois representations for rows and columns (lessons 3.5 and 4.1)"),
             ("10–14", "few-low-weights en cup-product-walk", "lengtegrens en de wandeling langs Frobenius-banen (les 4.2)", "the length bound and the walk along Frobenius orbits (lesson 4.2)"),
             ("15", "Lemma 8.1 (kisin-exponents)", "exponenten van Kisin-modules (les 4.2)", "exponents of Kisin modules (lesson 4.2)"),
             ("16", "Lift.KummerChart.JumpLattice.letterOp_pow_mk (library)", "een lemma uit de bibliotheek, op de bodem van deze keten (les 4.2, <code>New/Lift</code>)", "a library lemma, at the bottom of this chain (lesson 4.2, <code>New/Lift</code>)")]
    rows = "".join('<tr><td>%s</td><td><code>%s</code></td><td>%s</td></tr>' % (a, bb, N(c, d)) for a, bb, c, d in chain)
    b += subject(3, "De diepste keten, en waar je hem in de lessen tegenkwam", "The deepest chain, and where you met it in the lessons",
        P("Het rapport geeft ook de <b>diepste keten</b>: een pad van de eindstelling tot helemaal beneden, 17 stappen. Hieronder staat het, met mijn koppeling aan de lessen. De koppeling is mijn eigen lezing van de namen, niet iets wat het rapport zegt.",
          "The report also gives the <b>deepest chain</b>: a path from the final theorem all the way down, 17 steps. It is below, with my link to the lessons. The link is my own reading of the names, not something the report says.")
        + '<table class="nice"><tr><th>%s</th><th>%s</th><th>%s</th></tr>%s</table>' % (N("Laag", "Layer"), N("Naam in het rapport", "Name in the report"), N("In de lessen", "In the lessons"), rows))
    b += subject(4, "Welke wiskunde zit erin", "Which mathematics is in it",
        P("Het rapport deelt de 3 130 items in acht vakgebieden in. Het grootste is automorfe vormen en de theta-correspondentie (995), dan representatietheorie (648), dan algebraïsche getaltheorie en complexe vermenigvuldiging (510). De analytische getaltheorie, waar Riemann zelf mee begon, is met 67 het kleinste. Zo zie je dat de Riemann-hypothese hier door veel andere vakgebieden heen wordt bewezen.",
          "The report sorts the 3,130 items into eight fields. The largest is automorphic forms and the theta correspondence (995), then representation theory (648), then algebraic number theory and complex multiplication (510). Analytic number theory, where Riemann himself began, is the smallest at 67. So you see that the Riemann hypothesis is proved here through many other fields.")
        + '<div class="figure">%s</div>' % fbars)
    b += subject(5, "Zo gebruik je het", "How to use it",
        P("Op de lagenpagina staan knoppen voor voorbeschouwingen, een pad, ‘Find’, een kaart en eigen aantekeningen. Het handigst: begin bij laag 0, kies een resultaat, klik naar beneden en lees de Lean-tekst ernaast met wat je in deze cursus hebt geleerd (les 5.1). Wat je niet begrijpt, kun je in de woordenlijst opzoeken.",
          "The layers page has buttons for previews, a path, ‘Find’, a map and your own notes. Most useful: start at layer 0, pick a result, click down and read the Lean text beside it with what you have learnt in this course (lesson 5.1). What you do not understand you can look up in the glossary.")
        + P("Verder heeft riemann-rev drie pdf's op wiskundenniveau: een artikel van 38 pagina’s, een vervolg van 28 pagina’s en een rondleiding van 62 pagina’s door de diepe lagen. Zie ook les 2.6.",
            "riemann-rev also has three PDFs at the mathematics level: a 38-page paper, a 28-page sequel and a 62-page tour through the deep layers. See also lesson 2.6."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Hoeveel lagen heeft het bewijs op de lagenpagina?", "How many layers does the proof have on the layers page?", "b",
         [("5", "5"), ("17", "17"), ("3 130", "3,130")]),
        ("Waar is het bewijs het breedst?", "Where is the proof widest?", "a",
         [("in het midden, rond laag 8 en 9", "in the middle, around layers 8 and 9"), ("bovenaan", "at the top"), ("onderaan", "at the bottom")]),
        ("Welk vakgebied is het grootst volgens het rapport?", "Which field is the largest according to the report?", "c",
         [("analytische getaltheorie", "analytic number theory"), ("analyse", "analysis"), ("automorfe vormen en de theta-correspondentie", "automorphic forms and the theta correspondence")])]))
    L["l5-3"] = page("5.3", "l5-2.html", "l5-4.html",
        ("Het bewijs in 17 lagen", "The proof in 17 layers"),
        ("Hoe het bewijs er als een stapel lagen uitziet, de diepste keten, en hoe je zelf verder leest.", "What the proof looks like as a stack of layers, the deepest chain, and how to read on yourself."),
        b, "", end=("Volgende: wat er bestaat en hoe je bijdraagt", "Next: what exists and how to contribute"), status=STATUS5)
    return L
