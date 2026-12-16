# -*- coding: utf-8 -*-
"""Lesson 5.6: the first, large version of the proof as a catalogue shows it (Gleaner, arXiv 2612.18066).
Sources, read by me on 2026-12-16 from the public repository github.com/gleaner-project/gleaner: README.md,
results/ATLAS.md, results/riemann-hypothesis-first-release/main_line.md (the first levels) and
results/riemann-hypothesis-first-release/published/statements.md (all 460 rows; the counts in the lesson are my own
tally of that table). The paper itself was read by an AI reading task.
Everything here concerns the FIRST release and its consolidated version, not the compact edition of this course.
The titles and descriptions in those tables were written by a model and, by the catalogue's own statement, not checked
by a person. I did not open the Lean source of the first release."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    GL = "https://github.com/gleaner-project/gleaner"

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    def table(head, rows):
        return ('<div style="overflow-x:auto"><table class="nice"><tr>' + "".join("<th>" + N(*h) + "</th>" for h in head) + "</tr>"
                + "".join("<tr>" + "".join("<td>" + (N(*c) if isinstance(c, tuple) else c) + "</td>" for c in r) + "</tr>" for r in rows) + "</table></div>")

    status = ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>'
              + P("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Deze les gaat over de <b>eerste, grote versie</b> van het bewijs, niet over de compacte editie die de rest van de cursus volgt. Ze steunt op de catalogus Gleaner, gemaakt door anderen. De titels en beschrijvingen daarin zijn door een model geschreven en volgens de catalogus zelf niet door een mens gecontroleerd. De Lean-tekst van de eerste versie heb ik niet geopend. Door AI geschreven.",
                  "Not a proof of the Riemann hypothesis, and not checked by a human. This lesson is about the <b>first, large version</b> of the proof, not about the compact edition the rest of the course follows. It rests on the Gleaner catalogue, made by others. The titles and descriptions in it were written by a model and, by the catalogue's own statement, not checked by a person. I have not opened the Lean text of the first version. Written by AI.")
              + '</div>')

    b = ""
    b += subject(1, "Wat een catalogus doet", "What a catalogue does",
        P("De eerste versie van het bewijs is zeventien miljoen regels zonder één regel toelichting. Niemand leest dat. Gleaner (K. Shen, J. Shi en Y. Gan, december 2026) doet iets anders dan lezen: het <b>inventariseert</b>. Wat staat erin, wat hangt waarvan af, en wat is los te gebruiken? Het beoordeelt het bewijs niet, en zegt dat er zelf bij.",
          "The first version of the proof is seventeen million lines without a single line of commentary. Nobody reads that. Gleaner (K. Shen, J. Shi and Y. Gan, December 2026) does something other than reading: it <b>takes inventory</b>. What is in it, what depends on what, and what can be used on its own? It does not assess the proof, and says so itself.")
        + table([("Vraag", "Question"), ("Antwoord volgens de catalogus", "Answer according to the catalogue")], [
            (("Wat zit erin?", "What is in it?"), ("1 062 453 declaraties: 825 378 stellingen en 237 075 definities, met ruim 15 miljoen afhankelijkheden", "1,062,453 declarations: 825,378 theorems and 237,075 definitions, with over 15 million dependencies")),
            (("Hoeveel is gewone bibliotheekwiskunde?", "How much is ordinary library mathematics?"), ("13,5 procent van de stellingen is met Mathlib alleen te formuleren", "13.5 per cent of the theorems can be stated with Mathlib alone")),
            (("Waar hangt de hoofdstelling van af?", "What does the main theorem depend on?"), ("van 634 620 stellingen, in ruim vijftig niveaus", "on 634,620 theorems, in over fifty levels")),
            (("Hoe goed zijn de beschrijvingen?", "How good are the descriptions?"), ("een tweede model vond 89,3 procent getrouw aan de uitspraak; ongeveer een op de tien dus niet", "a second model found 89.3 per cent faithful to the statement; so about one in ten is not")),
        ])
        + src('<a href="' + GL + '">README van Gleaner</a> en <a href="' + GL + '/blob/main/results/ATLAS.md">het bewijs in vogelvlucht</a> · zelf gelezen', '<a href="' + GL + '">Gleaner README</a> and <a href="' + GL + '/blob/main/results/ATLAS.md">the proof at a glance</a> · read by me'))
    b += subject(2, "De top van de eerste versie", "The top of the first version",
        P("De catalogus toont de hoofdlijn niveau voor niveau. De bovenste niveaus zijn smal en staan er bij naam:",
          "The catalogue shows the main line level by level. The top levels are narrow and are listed by name:")
        + table([("Niveau", "Level"), ("Stelling", "Theorem"), ("In het kort, volgens de catalogus", "In short, according to the catalogue")], [
            ("0", "<code>riemannHypothesis</code>", ("de Riemann-hypothese voor de zèta-functie", "the Riemann hypothesis for the zeta function")),
            ("1", "<code>rhOfAll</code>", ("de Riemann-hypothese, afgeleid uit een ondersteunend resultaat", "the Riemann hypothesis, derived from a supporting result")),
            ("2", "<code>rh_of_every</code>", ("geen nulpunten voor elk karakter geeft de Riemann-hypothese", "no zeros for every character gives the Riemann hypothesis")),
            ("2", "<code>allChi</code>", ("Dirichlet-L-functies hebben geen nulpunten met reëel deel boven ½", "Dirichlet L-functions have no zeros with real part above ½")),
            ("3", "<code>rh_of_right</code>", ("geen nulpunten rechts van de lijn geeft de Riemann-hypothese", "no zeros to the right of the line gives the Riemann hypothesis")),
        ])
        + P("Dat is dezelfde vorm als in de compacte editie (les 3.11): één stelling zegt dat er rechts van de lijn niets ligt, en een korte stap leidt daaruit de hypothese af. Volgens de tabel citeert <code>rhOfAll</code> precies die twee: <code>rh_of_every</code> en <code>allChi</code>.",
            "That is the same shape as in the compact edition (lesson 3.11): one theorem says nothing lies to the right of the line, and a short step derives the hypothesis from it. According to the table <code>rhOfAll</code> cites exactly those two: <code>rh_of_every</code> and <code>allChi</code>.")
        + P("De naam <code>rhOfAll</code> komt ook voor in de openbare cirkelbeschuldiging (les 2.4), in een zelfgeschreven voorbeeldbestand waarin een stelling met die naam de hypothese als aanname krijgt. De tabel van de catalogus beschrijft de echte <code>rhOfAll</code> als een stelling die twee andere stellingen citeert. Meer dan dat kan ik uit de tabel niet afleiden; de Lean-tekst zelf heb ik niet gelezen.",
            "The name <code>rhOfAll</code> also occurs in the public circularity claim (lesson 2.4), in a self-written example file in which a theorem of that name receives the hypothesis as an assumption. The catalogue's table describes the real <code>rhOfAll</code> as a theorem that cites two other theorems. More than that I cannot derive from the table; I have not read the Lean text itself.", "caption")
        + src('<a href="' + GL + '/blob/main/results/riemann-hypothesis-first-release/main_line.md">de hoofdlijn</a> · zelf gelezen; de korte beschrijvingen zijn door een model geschreven', '<a href="' + GL + '/blob/main/results/riemann-hypothesis-first-release/main_line.md">the main line</a> · read by me; the short descriptions were written by a model'))
    b += subject(3, "Welke bekende wiskunde het bewijs bij naam noemt", "Which known mathematics the proof names",
        P("De eerste versie schrijft 460 resultaten uit de literatuur op als benoemde uitspraken. De catalogus heeft ze in een tabel gezet. Ik heb die tabel geteld naar vakgebied:",
          "The first version writes down 460 results from the literature as named statements. The catalogue has put them in a table. I tallied that table by field:")
        + table([("Vakgebied", "Field"), ("Aantal", "Number")], [
            (("automorfe vormen en representatietheorie", "automorphic forms and representation theory"), "185"),
            (("Lie-groepen en harmonische analyse", "Lie groups and harmonic analysis"), "54"),
            (("abelse variëteiten en rekenkundige meetkunde", "abelian varieties and arithmetic geometry"), "49"),
            (("Galois-representaties en p-adische Hodge-theorie", "Galois representations and p-adic Hodge theory"), "49"),
            (("Arakelov-meetkunde en hoogten", "Arakelov geometry and heights"), "42"),
            (("algebraïsche getaltheorie", "algebraic number theory"), "26"),
            (("complexe en differentiaalmeetkunde", "complex and differential geometry"), "18"),
            (("algebraïsche meetkunde", "algebraic geometry"), "17"),
            (("<b>analytische getaltheorie</b>", "<b>analytic number theory</b>"), "<b>15</b>"),
            (("overig", "other"), "5"),
        ])
        + P("De Riemann-hypothese is een vraag uit de analytische getaltheorie, maar dat vak levert hier maar 15 van de 460 benoemde resultaten. Het zwaartepunt ligt bij automorfe vormen. Dat past bij wat les 5.3 voor de compacte editie liet zien.",
            "The Riemann hypothesis is a question from analytic number theory, but that field supplies only 15 of the 460 named results here. The centre of gravity lies with automorphic forms. That fits what lesson 5.3 showed for the compact edition.")
        + P("Voorbeelden uit de tabel, met de namen zoals de catalogus ze geeft: de stelling van Chebotarev, basisverandering van Arthur en Clozel, de lokale Langlands-correspondentie, de dualiteit van Howe, de functionaalvergelijking van Hecke, en een vergelijkingsstelling van Bhatt en Scholze.",
            "Examples from the table, with the names as the catalogue gives them: Chebotarev's theorem, base change of Arthur and Clozel, the local Langlands correspondence, Howe duality, Hecke's functional equation, and a comparison theorem of Bhatt and Scholze.", "caption")
        + P("De 15 uit de analytische getaltheorie, met de titels die de catalogus ze geeft:", "The 15 from analytic number theory, with the titles the catalogue gives them:")
        + table([("Titel volgens de catalogus", "Title according to the catalogue"), ("Vorm", "Form"), ("Gebruikt door de hoofdlijn", "Used by the main line")], [
            ("Deligne–Ribet translation congruence for ray values modulo l", ('precies', 'exact'), ('ja', 'yes')),
            ("Entire continuation of Hecke L-functions for unitary CM characters", ('precies', 'exact'), ('ja', 'yes')),
            ("Entireness and nonvanishing at one of Hecke L-functions for unitary characters", ('precies', 'exact'), ('ja', 'yes')),
            ("Holomorphic continuation of Hecke L-functions and zeta function off finite set", ('precies', 'exact'), ('ja', 'yes')),
            ("Ideal-lattice invariants form one Galois orbit for quadratic fields", ('precies', 'exact'), ('ja', 'yes')),
            ("Linnik's theorem on the least prime in an arithmetic progression", ('precies', 'exact'), ('ja', 'yes')),
            ("Functional equation for partial zeta functions of totally real number fields", ('precies', 'exact'), ('ja', 'yes')),
            ("Existence of abelian ray class field with Frobenius density and ideal criterion", ('precies', 'exact'), ('ja', 'yes')),
            ("Siegel-Klingen and Deligne-Ribet results for totally real fields", ('als conclusie', 'as conclusion'), ('ja', 'yes')),
            ("Arithmetic volume bounds self-intersection for nef Hermitian line bundles", ('als conclusie', 'as conclusion'), ('ja', 'yes')),
            ("Volume of a nef arithmetic line bundle equals its self-intersection", ('als conclusie', 'as conclusion'), ('ja', 'yes')),
            ("Absolute Siegel lemma for Hermitian lattices over number fields", ('als conclusie', 'as conclusion'), ('nee', 'no')),
            ("Matrix lemma bounding reciprocal squared minima by height and genus", ('als conclusie', 'as conclusion'), ('nee', 'no')),
            ("Singular moduli generate Hilbert class field of imaginary quadratic field", ('als conclusie', 'as conclusion'), ('nee', 'no')),
            ("Uniqueness of torsion forms up to exactness under flat fibration", ('als conclusie', 'as conclusion'), ('nee', 'no')),
        ])
        + P("Drie dingen vallen op. De indeling in vakgebieden is door een model gemaakt en klopt niet overal: een paar van deze titels horen eerder bij meetkunde dan bij analytische getaltheorie. Er staat een zware stelling tussen, die van Linnik, in de vorm \u2018precies\u2019. En de twee analytische bouwstenen waar de compacte editie op leunt, het lemma van Landau en de telling voor de twists (les 3.12), komen in de hele tabel van 460 niet bij naam voor. Dat laatste heb ik met een zoekopdracht op die namen nagegaan; het zegt alleen iets over de namen in de tabel, niet over wat de eerste versie gebruikt.", "Three things stand out. The classification into fields was made by a model and is not right everywhere: a few of these titles belong to geometry rather than to analytic number theory. There is a heavy theorem among them, Linnik's, in the form \u2018exact\u2019. And the two analytic ingredients the compact edition leans on, Landau's lemma and the count for the twists (lesson 3.12), do not occur by name anywhere in the table of 460. I checked the latter with a search for those names; it only says something about the names in the table, not about what the first version uses.", "caption"))
    b += subject(4, "Genoemd is niet hetzelfde als bewezen", "Named is not the same as proved",
        P("De tabel zegt bij elk resultaat <b>in welke vorm</b> het in het bewijs voorkomt. Mijn telling:", "For each result the table says <b>in which form</b> it occurs in the proof. My tally:")
        + table([("Vorm", "Form"), ("Aantal", "Number"), ("Betekenis volgens de catalogus", "Meaning according to the catalogue")], [
            (("precies", "exact"), "190", ("er is een stelling in het bewijs met precies deze uitspraak", "there is a theorem in the proof with exactly this statement")),
            (("als conclusie", "as conclusion"), "207", ("een stelling heeft dit als conclusie, na aannames", "a theorem has it as its conclusion, after hypotheses")),
            (("geen van beide", "neither"), "63", ("alleen opgeschreven", "only written down")),
        ])
        + P("Van de 460 gebruikt de hoofdlijn er 252: 187 in de vorm ‘precies’ en 65 ‘als conclusie’. De overige 208 worden door de vijf eindstellingen niet gebruikt.",
            "Of the 460 the main line uses 252: 187 in the form ‘exact’ and 65 ‘as conclusion’. The other 208 are not used by the five final theorems.")
        + P("Wat betekent dat? Het bewijs gebruikt geen extra axioma's (les 2.1), dus een bekend resultaat kan niet zomaar worden aangenomen. De vorm ‘precies’ zegt dat er in de eerste versie een door Lean geaccepteerde stelling met die uitspraak staat. Of die uitspraak <b>werkelijk dezelfde is</b> als de stelling uit de literatuur waar haar naam naar verwijst, is een leesvraag: de titels zijn door een model bedacht, en niemand heeft ze nagekeken. Dat is hetzelfde soort vraag als in <a href=\"proef.html\">de proef</a> van deze cursus, maar dan 460 keer en voor zware stellingen.",
            "What does that mean? The proof uses no extra axioms (lesson 2.1), so a known result cannot simply be assumed. The form ‘exact’ says that the first version contains a theorem accepted by Lean with that statement. Whether that statement <b>really is the same</b> as the theorem from the literature its name refers to is a reading question: the titles were made up by a model, and nobody has checked them. That is the same kind of question as in <a href=\"proef.html\">the pilot</a> of this course, but 460 times over and for heavy theorems.")
        + src('<a href="' + GL + '/blob/main/results/riemann-hypothesis-first-release/published/statements.md">de tabel van benoemde resultaten</a> · alle 460 regels geteld door mij', '<a href="' + GL + '/blob/main/results/riemann-hypothesis-first-release/published/statements.md">the table of named results</a> · all 460 rows tallied by me'))
    b += subject(5, "Wat je hier wel en niet aan hebt", "What this does and does not give you",
        '<ol><li>' + N("<b>Wel:</b> een ingang in de eerste versie. Je kunt zoeken in gewone woorden, en ruim 81 000 stellingen zijn los te gebruiken met hun bewijs.", "<b>It does:</b> a way into the first version. You can search in plain words, and over 81,000 theorems can be used on their own with their proofs.") + '</li><li>'
        + N("<b>Wel:</b> een lijst van precies de plekken waar het bewijs op bekende wiskunde zegt te leunen. Voor wie het wil nalezen is dat een werklijst.", "<b>It does:</b> a list of exactly the places where the proof says it leans on known mathematics. For anyone who wants to check it, that is a worklist.") + '</li><li>'
        + N("<b>Niet:</b> een oordeel over het bewijs. De makers zeggen dat zelf.", "<b>It does not:</b> a verdict on the proof. The makers say so themselves.") + '</li><li>'
        + N("<b>Niet:</b> iets over de compacte editie van deze cursus. Die is een herschrijving; namen en indeling zijn anders, en de catalogus gaat er niet over.", "<b>It does not:</b> anything about the compact edition of this course. That is a rewrite; names and organisation differ, and the catalogue does not cover it.") + '</li></ol>')
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat doet Gleaner met het bewijs?", "What does Gleaner do with the proof?", "b",
         [("het beoordeelt of het klopt", "it assesses whether it is right"), ("het inventariseert wat erin staat en wat los te gebruiken is", "it takes inventory of what is in it and what can be used on its own"), ("het herschrijft het", "it rewrites it")]),
        ("Uit welk vakgebied komen de meeste benoemde resultaten?", "From which field do most named results come?", "a",
         [("automorfe vormen en representatietheorie", "automorphic forms and representation theory"), ("analytische getaltheorie", "analytic number theory"), ("meetkunde van de middelbare school", "school geometry")]),
        ("Wat zegt de vorm ‘precies’ bij een benoemd resultaat?", "What does the form ‘exact’ say about a named result?", "c",
         [("dat het is aangenomen zonder bewijs", "that it was assumed without proof"), ("dat een wiskundige het heeft nagelezen", "that a mathematician has checked it"), ("dat er een door Lean geaccepteerde stelling met die uitspraak in het bewijs staat; of die bij de literatuur past is niet nagekeken", "that a theorem accepted by Lean with that statement is in the proof; whether it matches the literature has not been checked")])]))
    L["l5-6"] = page("5.6", "l5-5.html", "l6-1.html",
        ("De eerste versie, gezien door een catalogus", "The first version, seen through a catalogue"),
        ("Wat de catalogus Gleaner laat zien van de zeventien miljoen regels: de top, de bekende wiskunde die bij naam wordt genoemd, en wat dat wel en niet zegt.", "What the Gleaner catalogue shows of the seventeen million lines: the top, the known mathematics that is named, and what that does and does not say."),
        b, "", end=("Volgende: blok 6, waar het idee vandaan komt", "Next: block 6, where the idea comes from"), status=status)
    return L
