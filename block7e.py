# -*- coding: utf-8 -*-
"""Lesson 7.5: the first height bound under theorem C (Data.heightLe_volume_rows), retold step by step.
Source at the pinned commit 72fead1, read by me: New/Endgame/LongForms.lean lines 36-59 (statement, docstring and
proof with its two comments), New/Heights/OneDeterminant.lean lines 113-115 (extending to a basis) and 123-129
(one_determinant, docstring), Lib/Adelic/CuspForms/LevelForms.lean lines 235-238 (covolumeSq_elim_le),
New/Exchange/CrudeRows.lean lines 186-194 (crude_rows).
This proof is dense. The lesson says which four ingredients it uses and what each contributes, from the statements
and docstrings. I did not follow the terms of the proof one by one, and I did not recompute the final bookkeeping
that turns the bound into V + 2*delta + D*b. Nothing was built."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    status = ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>'
              + P("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Deze les vertelt stap voor stap na hoe de gepinde Lean-bron (commit <code>72fead1</code>) de eerste van de twee hoogtegrenzen onder stelling C krijgt. Het bewijs is compact en lastig; ik volg welke vier bouwstenen het gebruikt en wat elk bijdraagt, uit hun uitspraken en toelichting. De termen van het bewijs heb ik niet een voor een gevolgd, en de slotboekhouding heb ik niet nagerekend. Door AI geschreven.",
                  "Not a proof of the Riemann hypothesis, and not checked by a human. This lesson retells step by step how the pinned Lean source (commit <code>72fead1</code>) obtains the first of the two height bounds under theorem C. The proof is compact and hard; I follow which four ingredients it uses and what each contributes, from their statements and docstrings. I did not follow the terms of the proof one by one, and I did not recompute the final bookkeeping. Written by AI.")
              + '</div>')
    LF = GH + "New/Endgame/LongForms.lean#L36-L59"

    b = ""
    b += subject(1, "Wat er bewezen moet worden", "What has to be proved",
        P("Les 7.2 gebruikte twee hoogtegrenzen als gegeven. Dit is de eerste: de verhouding ‘volume na een twist’ gedeeld door ‘volume zonder twist’ heeft hoogte hoogstens <i>V</i> + 2<i>δ</i> + <i>D</i> · <i>b</i>. Hier komen de aannames van stelling C binnen: de familie heeft klein volume (<i>V</i>) en kleine noemers (index <i>δ</i>). De vraag is waarom die twee samen de verhouding begrenzen.",
          "Lesson 7.2 used two height bounds as given. This is the first: the ratio ‘volume after a twist’ divided by ‘volume without twist’ has height at most <i>V</i> + 2<i>δ</i> + <i>D</i> · <i>b</i>. This is where the hypotheses of theorem C enter: the family has small volume (<i>V</i>) and small denominators (index <i>δ</i>). The question is why those two together bound the ratio.")
        + src('<a href="' + LF + '">LongForms.lean, regels 36 tot 59</a> · zelf gelezen', '<a href="' + LF + '">LongForms.lean, lines 36 to 59</a> · read by me'))
    b += subject(2, "Bouwsteen 1: aanvullen tot een basis", "Ingredient 1: completing to a basis",
        '<pre>/-- In a finite-dimensional complex vector space V, a linearly independent family y of n vectors\nextends to a basis by adding finitely many members of a spanning set S. -/</pre>'
        + P("De familie telt <i>n</i> vormen, maar de ruimte heeft <i>D</i> dimensies. Een volume van alle rijen vraagt een <b>volledige basis</b>. Het bewijs vult de familie dus aan met <i>k</i> = <i>D</i> − <i>n</i> hulpvormen. Omdat de familie al bijna volledig is, zijn dat er weinig: hoogstens het deel 4/<i>b</i>² van <i>D</i>.",
            "The family has <i>n</i> forms, but the space has <i>D</i> dimensions. A volume of all rows requires a <b>complete basis</b>. So the proof completes the family with <i>k</i> = <i>D</i> − <i>n</i> auxiliary forms. Because the family is already almost complete, these are few: at most the share 4/<i>b</i>² of <i>D</i>.")
        + '<pre>  -- the basis: `z a` is the good part of the auxiliary form `ψ a`</pre>'
        + src('<a href="' + GH + 'New/Heights/OneDeterminant.lean#L113-L115">OneDeterminant.lean, regels 113 tot 115</a> · letterlijk aangehaald', '<a href="' + GH + 'New/Heights/OneDeterminant.lean#L113-L115">OneDeterminant.lean, lines 113 to 115</a> · quoted verbatim'))
    b += subject(3, "Bouwsteen 2: grove rijen", "Ingredient 2: crude rows",
        P("Waar komen die hulpvormen vandaan? Uit een aparte stelling, <code>crude_rows</code>. In mijn woorden: de rijen worden opgespannen door vormen waarvan de getwiste liften <b>geheel</b> zijn (na vermenigvuldigen met één vaste factor) en waarvan de grootte hoogstens exp(<i>x</i>₁² · <i>b</i>²) is. Dat is een reusachtige grens, vandaar ‘grof’. De toelichting vat het zo samen:",
          "Where do those auxiliary forms come from? From a separate theorem, <code>crude_rows</code>. In my words: the rows are spanned by forms whose twisted lifts are <b>integral</b> (after multiplying by one fixed factor) and whose size is at most exp(<i>x</i>₁² · <i>b</i>²). That is an enormous bound, hence ‘crude’. The docstring sums it up like this:")
        + '<pre>Crude rows: integral twisted lifts and bounded conjugates. -/</pre>'
        + P("Net als in les 3.10 is grof hier goed genoeg: de grove vormen vullen maar een minuscuul deel van de dimensies.", "As in lesson 3.10, crude is good enough here: the crude forms fill only a tiny share of the dimensions.", "caption")
        + src('<a href="' + GH + 'New/Exchange/CrudeRows.lean#L186-L194">CrudeRows.lean, regels 186 tot 194</a> · zelf gelezen; het bewijs ervan niet gevolgd', '<a href="' + GH + 'New/Exchange/CrudeRows.lean#L186-L194">CrudeRows.lean, lines 186 to 194</a> · read by me; its proof not followed'))
    b += subject(4, "Bouwsteen 3: het volume van de aangevulde basis", "Ingredient 3: the volume of the completed basis",
        '<pre>/-- Adjoining k forms of squared norm at most e^β at σ to a family of squared covolume at most\ne^V gives squared covolume at most e^(V + kβ). -/</pre>'
        + P("De familie had volume hoogstens e<sup><i>V</i></sup> (dat is de aanname van stelling C). Voeg er <i>k</i> vormen bij van grootte hoogstens e<sup><i>β</i></sup>, en het volume groeit hoogstens tot e<sup><i>V</i> + <i>k</i><i>β</i></sup>. Dit is weer de ongelijkheid van Hadamard uit les 7.3, nu voor het aanvullen.",
            "The family had volume at most e<sup><i>V</i></sup> (that is the hypothesis of theorem C). Add <i>k</i> forms of size at most e<sup><i>β</i></sup>, and the volume grows to at most e<sup><i>V</i> + <i>k</i><i>β</i></sup>. This is again Hadamard's inequality from lesson 7.3, now for the completion.")
        + src('<a href="' + GH + 'Lib/Adelic/CuspForms/LevelForms.lean#L235-L238">LevelForms.lean, regels 235 tot 238</a> · letterlijk aangehaald', '<a href="' + GH + 'Lib/Adelic/CuspForms/LevelForms.lean#L235-L238">LevelForms.lean, lines 235 to 238</a> · quoted verbatim'))
    b += subject(5, "Bouwsteen 4: één determinant", "Ingredient 4: one determinant",
        '<pre>  -- size and completion; the matrices of the index, extended by the scalar of the auxiliary forms</pre>'
        + P("Nu de kern, een lemma dat de bron ‘one determinant’ noemt. Het gaat over één basis die op twee manieren wordt gelift: zonder twist en met twist. Het lemma zegt, in mijn woorden: als (1) het volume zonder twist klein is, hoogstens e<sup><i>α</i></sup>, en (2) de basis bij elk priemgetal met een matrix kan worden omgezet in <b>gehele</b> getwiste liften, waarbij die matrix weinig deelbaarheid kost (opgeteld hoogstens <i>δ</i>), dan heeft de verhouding van de twee volumes hoogte hoogstens",
            "Now the core, a lemma the source calls ‘one determinant’. It is about one basis lifted in two ways: without twist and with twist. The lemma says, in my words: if (1) the volume without twist is small, at most e<sup><i>α</i></sup>, and (2) at each prime the basis can be converted by a matrix into <b>integral</b> twisted lifts, where that matrix costs little divisibility (added up at most <i>δ</i>), then the ratio of the two volumes has height at most")
        + '<pre>squared-volume ratios of u (θ ι) to u o have height ≤ α + 2δ + kg. -/</pre>'
        + P("Zo vallen de stukken op hun plek. De <b>index</b> uit stelling A is precies zo'n matrix per priemgetal: hij meet hoeveel deelbaarheid het kost om de familie geheel te maken, en komt hier met een factor 2 terug omdat het om een volume in het kwadraat gaat. De grove rijen zijn al geheel, op hun ene vaste factor na; dat is de term <i>k</i> · <i>g</i>.",
            "This is how the pieces fall into place. The <b>index</b> from theorem A is exactly such a matrix per prime: it measures how much divisibility it costs to make the family integral, and it returns here with a factor 2 because this is about a squared volume. The crude rows are already integral, up to their one fixed factor; that is the term <i>k</i> · <i>g</i>.")
        + P("Waarom zo'n lemma waar is, als vuistregel in één zin: het volume van een stel gehele vormen is zelf een geheel getal, en van een geheel getal weet je bij elk priemgetal dat het niet ‘groter dan 1’ is. Dat is weer het idee van les 6.1. Het bewijs van het lemma heb ik niet gevolgd.",
            "Why such a lemma holds, as a rule of thumb in one sentence: the volume of a set of integral forms is itself an integer, and of an integer you know at each prime that it is not ‘larger than 1’. That is again the idea of lesson 6.1. I have not followed the proof of the lemma.", "caption")
        + src('<a href="' + GH + 'New/Heights/OneDeterminant.lean#L123-L129">OneDeterminant.lean, regels 123 tot 129</a> · de laatste regel van de toelichting letterlijk aangehaald; de samenvatting is mijn lezing', '<a href="' + GH + 'New/Heights/OneDeterminant.lean#L123-L129">OneDeterminant.lean, lines 123 to 129</a> · the last line of the docstring quoted verbatim; the summary is my reading'))
    b += subject(6, "De som", "The sum",
        P("Tel op: <i>α</i> is <i>V</i> plus <i>k</i> keer de grove grootte; daar komt 2<i>δ</i> bij en <i>k</i> · <i>g</i>. Alle termen met <i>k</i> zijn ‘weinig dimensies maal een grove grens’. De laatste regels van het bewijs laten zien dat die samen hoogstens <i>D</i> · <i>b</i> zijn. Die boekhouding heb ik niet nagerekend. Er blijft:",
          "Add up: <i>α</i> is <i>V</i> plus <i>k</i> times the crude size; to that come 2<i>δ</i> and <i>k</i> · <i>g</i>. All terms with <i>k</i> are ‘few dimensions times a crude bound’. The last lines of the proof show that together they are at most <i>D</i> · <i>b</i>. I have not recomputed that bookkeeping. What remains:")
        + '<p style="text-align:center"><b><i>V</i> + 2<i>δ</i> + <i>D</i> · <i>b</i></b></p>'
        + P("Dat is de grens die les 7.2 gebruikte. Van de keten rond stelling C is nu gevolgd: de slotzet (7.2) regel voor regel, en deze eerste hoogtegrens stap voor stap. De tweede hoogtegrens, die alleen over de twists en de keten van liften gaat, en de stellingen over grove rijen en over één determinant staan nog als gegeven.",
            "That is the bound lesson 7.2 used. Of the chain around theorem C, what has now been followed: the final move (7.2) line by line, and this first height bound step by step. The second height bound, which is only about the twists and the chain of lifts, and the theorems on crude rows and on one determinant, still stand as given."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Waarom moet de familie worden aangevuld?", "Why does the family have to be completed?", "b",
         [("omdat ze te groot is", "because it is too large"), ("omdat een volume van alle rijen een volledige basis vraagt", "because a volume of all rows requires a complete basis"), ("omdat de twists dat eisen", "because the twists demand it")]),
        ("Waarom mogen de hulpvormen grof zijn?", "Why may the auxiliary forms be crude?", "a",
         [("omdat het er maar weinig zijn: hoogstens het deel 4/b² van de dimensies", "because there are only few of them: at most the share 4/b² of the dimensions"), ("omdat ze niet meetellen", "because they do not count"), ("omdat ze klein zijn", "because they are small")]),
        ("Waar komt de 2δ vandaan?", "Where does the 2δ come from?", "c",
         [("uit de twee hoogtegrenzen", "from the two height bounds"), ("uit de factor 2 in 2√x", "from the factor 2 in 2√x"), ("uit de index, die dubbel telt omdat het om een volume in het kwadraat gaat", "from the index, which counts double because this is about a squared volume")])]))
    L["l7-5"] = page("7.5", "l7-4.html", None,
        ("Stelling C: de eerste hoogtegrens", "Theorem C: the first height bound"),
        ("Hoe klein volume en kleine noemers samen de verhouding van twee volumes begrenzen: aanvullen, grove rijen, Hadamard en één determinant.", "How small volume and small denominators together bound the ratio of two volumes: completing, crude rows, Hadamard and one determinant."),
        b, "", end=("Einde van wat tot nu toe geschreven is", "End of what has been written so far"), status=status)
    return L
