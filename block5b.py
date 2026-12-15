# -*- coding: utf-8 -*-
"""Block 5, lesson 5.2: Lib and New. Counts by text search in grh-compact at the pinned commit (wc and grep), 2026-12-15;
catalogue figures from riemann-rev's MANIFEST.json (edition 40). Nothing was built."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    GC = GH[:-len("src/")]
    STATUS5 = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. De aantallen in deze les heb ik met een tekstzoekopdracht in de gepinde bron geteld (commit <code>72fead1</code>); dat is niet hetzelfde als Lean's eigen telling en kan afwijken. Niets is gebouwd. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. I counted the numbers in this lesson with a text search in the pinned source (commit <code>72fead1</code>); that is not the same as Lean's own count and may differ. Nothing was built. No mathematician has read this.")))

    def src(a, b, *args):
        return '<p class="src">%s</p>' % N(a % args, b % args)

    libs = [("General", 82), ("Weil", 67), ("Adelic", 56), ("ClassField", 55), ("Shimura", 52), ("DiscreteSeries", 50),
            ("Cohomology", 45), ("PadicHodge", 37), ("GaloisRep", 32), ("PadicComparison", 24), ("LocalGL", 23),
            ("GLn", 16), ("SiegelWeil", 13), ("CM", 11), ("Cyclotomic", 5), ("Analytic", 5)]
    bars = "".join('<div style="display:flex;align-items:center;gap:.6em;margin:2px 0"><span style="width:9.5em;font-family:monospace;font-size:.85em">%s</span>'
                   '<span style="display:inline-block;height:.9em;background:#4a9;width:%.1f%%"></span><span style="font-size:.85em">%d</span></div>'
                   % (n, 100.0 * c / 82 * 0.7, c) for n, c in libs)

    b = ""
    b += subject(1, "Twee mappen", "Two folders",
        P("De broncode van de compacte editie staat in twee mappen. <code>src/Lib</code> bevat <b>achtergrond</b> die Mathlib (de grote bibliotheek van Lean) niet heeft, in de vorm die hier nodig is. <code>src/New</code> bevat het <b>eigenlijke argument</b>. Dat verschil is nuttig voor een lezer: <code>Lib</code> is vooral bekende wiskunde in Lean gezet, <code>New</code> is wat dit bewijs nieuw maakt.",
          "The source code of the compact edition is in two folders. <code>src/Lib</code> holds <b>background</b> that Mathlib (Lean's large library) does not have, in the form needed here. <code>src/New</code> holds the <b>argument itself</b>. That difference is useful to a reader: <code>Lib</code> is mostly known mathematics put into Lean, <code>New</code> is what makes this proof new.")
        + '<table class="nice"><tr><th></th><th>%s</th><th>%s</th></tr><tr><td><code>Lib</code></td><td>573</td><td>77 850</td></tr><tr><td><code>New</code></td><td>219</td><td>34 948</td></tr></table>' % (N("bestanden", "files"), N("regels (met commentaar)", "lines (with comments)"))
        + src('de gids: <a href="%sGUIDE.md">GUIDE.md, §2</a> · aantallen zelf geteld in de gepinde bron', 'the guide: <a href="%sGUIDE.md">GUIDE.md, §2</a> · numbers counted by me in the pinned source', GC))
    b += subject(2, "Wat in Lib zit", "What is in Lib",
        P("De gids zegt dat <code>Lib</code> achtergrond bewijst die in Mathlib ontbreekt, ‘van klassenlichamentheorie tot Galois-representaties van eigenvormen’. Zestien deelmappen; hieronder het aantal bestanden:",
          "The guide says <code>Lib</code> proves background missing from Mathlib, ‘from class field theory to Galois representations of eigenforms’. Sixteen subfolders; below the number of files:")
        + '<div class="figure">%s</div>' % bars)
    b += subject(3, "Wat in New zit, en waar je het in de lessen vindt", "What is in New, and where you find it in the lessons",
        '''<table class="nice"><tr><th>%s</th><th>%s</th></tr>
        <tr><td><code>New/Main.lean</code>, <code>New/Endgame</code></td><td>%s</td></tr>
        <tr><td><code>New/Data</code></td><td>%s</td></tr>
        <tr><td><code>New/Heights</code></td><td>%s</td></tr>
        <tr><td><code>New/Seesaw</code>, <code>New/Columns</code>, <code>New/Rows</code></td><td>%s</td></tr>
        <tr><td><code>New/Selmer</code>, <code>New/Patching</code></td><td>%s</td></tr>
        <tr><td><code>New/Lift</code></td><td>%s</td></tr></table>''' % (
            N("Map", "Folder"), N("Waar", "Where"),
            N("de spil en de laatste stappen (lessen 1.3 tot 1.5, 3.2 en 3.3)", "the spine and the last steps (lessons 1.3 to 1.5, 3.2 and 3.3)"),
            N("de gegevens (les 3.1)", "the data (lesson 3.1)"),
            N("hoogten en de productformule (les 3.4)", "heights and the product formula (lesson 3.4)"),
            N("rijen, kolommen en de keten van liften (les 3.5)", "rows, columns and the chain of lifts (lesson 3.5)"),
            N("twists, congruenties en Selmer-groepen (les 4.1)", "twists, congruences and Selmer groups (lesson 4.1)"),
            N("kristallijne verliezen en Kisin-modules (les 4.2)", "crystalline losses and Kisin modules (lesson 4.2)"))
        + P("De andere mappen van <code>New</code> (Core, Curve, DiscreteSeries, Exchange, Filling, Forms, GaloisRep, RealPlace, SiegelWeil, Trace, TwistedHecke, Weil) komen nog niet in een les voor.",
            "The other folders of <code>New</code> (Core, Curve, DiscreteSeries, Exchange, Filling, Forms, GaloisRep, RealPlace, SiegelWeil, Trace, TwistedHecke, Weil) do not occur in a lesson yet.", "caption"))
    b += subject(4, "‘Known result’", "‘Known result’",
        P("Boven veel stellingen staat ‘Known result: …’ (les 2.5). Dat is een <b>verwijzing naar een gepubliceerde stelling</b>, die in Lean ook een eigen bewijs heeft. Mijn telling: <b>382</b> van die vermeldingen in <code>Lib</code> en <b>14</b> in <code>New</code>. Het meeste is dus bekende wiskunde in Lean; het nieuwe zit vooral in <code>New</code>.",
          "Above many theorems it says ‘Known result: …’ (lesson 2.5). That is a <b>reference to a published theorem</b>, which also has its own proof in Lean. My count: <b>382</b> such mentions in <code>Lib</code> and <b>14</b> in <code>New</code>. So most of it is known mathematics in Lean; what is new sits mostly in <code>New</code>.")
        + P("Ik heb ook de stellingen en lemma's geteld (alleen regels die er mee beginnen): ongeveer <b>4 719</b> in <code>Lib</code> en <b>1 481</b> in <code>New</code>. Dat is mijn eigen telling, niet die van Lean.",
            "I also counted theorems and lemmas (only lines that start with them): about <b>4,719</b> in <code>Lib</code> and <b>1,481</b> in <code>New</code>. That is my own count, not Lean's.", "caption"))
    b += subject(5, "De catalogus van riemann-rev", "The riemann-rev catalogue",
        P("Het leesproject heeft elke achtergrondverklaring uit <code>Lib</code> die het argument bij naam gebruikt, in een <b>catalogus</b> gezet: 2 944 stuks volgens <code>MANIFEST.json</code>. Elk is ingedeeld als definitie, elementair lemma, benoemde stelling of substantieel resultaat. Voor de benoemde stellingen is vergeleken hoe de formele stelling zich verhoudt tot de gepubliceerde. Van 117 is de plaats in de literatuur nog niet bevestigd (zo telde ik eerder in de catalogus).",
          "The reading project has put every background declaration from <code>Lib</code> that the argument uses by name into a <b>catalogue</b>: 2,944 of them according to <code>MANIFEST.json</code>. Each is classified as a definition, an elementary lemma, a named theorem or a substantial result. For the named theorems it was compared how the formal statement relates to the published one. For 117 the place in the literature is not yet confirmed (so I counted earlier in the catalogue).")
        + src('<a href="https://github.com/nasqret/riemann-rev/blob/main/writeup/MANIFEST.json">MANIFEST.json</a> · <a href="https://nasqret.github.io/riemann-rev/writeup/catalogue-full.pdf">catalogue-full.pdf</a>', '<a href="https://github.com/nasqret/riemann-rev/blob/main/writeup/MANIFEST.json">MANIFEST.json</a> · <a href="https://nasqret.github.io/riemann-rev/writeup/catalogue-full.pdf">catalogue-full.pdf</a>'))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat zit er vooral in Lib?", "What is mostly in Lib?", "a",
         [("achtergrond die Mathlib niet heeft", "background that Mathlib does not have"), ("het eigenlijke nieuwe argument", "the actual new argument"), ("alleen commentaar", "only comments")]),
        ("Wat betekent ‘Known result’ boven een stelling?", "What does ‘Known result’ above a theorem mean?", "c",
         [("een axioma", "an axiom"), ("dat het bewijs ontbreekt", "that the proof is missing"), ("een verwijzing naar een gepubliceerde stelling die ook in Lean bewezen is", "a reference to a published theorem that is also proved in Lean")]),
        ("Hoeveel declaraties staan er in de catalogus van riemann-rev?", "How many declarations are in riemann-rev's catalogue?", "b",
         [("117", "117"), ("2 944", "2,944"), ("794", "794")])]))
    L["l5-2"] = page("5.2", "l5-1.html", None,
        ("Lib en New", "Lib and New"),
        ("Wat achtergrond is en wat het eigenlijke argument, met aantallen en een kaart naar de lessen.", "What is background and what is the argument itself, with counts and a map to the lessons."),
        b, "", end=("Einde van wat tot nu toe geschreven is", "End of what has been written so far"), status=STATUS5)
    return L
