# -*- coding: utf-8 -*-
"""Second level under 'the proof in seven sentences' (kort.py): one page per sentence (k1.html .. k7.html).
Each page splits its sentence into a few steps; each step opens to a paragraph, with links to the lessons and to
the exact place in the pinned Lean source (commit 72fead1). Asked for by the first human reader on 2026-12-16:
continue into the proof in more detail, with handy links through.
The Lean names and line numbers were looked up by me in the local copy of the pinned source; the paragraphs retell
statements and docstrings, not proofs. Nothing here says that the Riemann hypothesis is proved."""

# lesson id -> sentence it belongs to (used for the breadcrumb on lesson pages)
LESSON_OF = {}
for _n, _ids in ((1, "l1-1 l1-2"), (2, "l1-3 l2-5 l3-11 l3-12 l3-13"), (3, "l1-4 l3-1 l3-3 l3-4 l3-5 l3-6 l3-7 l3-8 l6-1 l6-2 l6-3 l6-4"),
                 (4, "l3-2 l3-10"), (5, "l3-9"), (6, "l4-1 l4-2 l4-3 l4-4 l5-2 l5-3 l5-5 l7-1 l7-2 l7-3 l7-4 l7-5 l7-6"),
                 (7, "l2-1 l2-2 l2-3 l2-4 l2-6 l2-7 l5-1 l5-4 l5-6")):
    for _i in _ids.split():
        LESSON_OF[_i] = _n

TITLES = [
    ("Geen nulpunt rechts van de lijn", "No zero to the right of the line"),
    ("Een som over priemgetallen", "A sum over primes"),
    ("Eén getal, van twee kanten ingeklemd", "One number, squeezed from two sides"),
    ("De hoofdterm valt weg", "The main term cancels"),
    ("Een keten van ongeveer √x stappen", "A chain of about √x steps"),
    ("Wat dan nog bewezen moet worden", "What then remains to be proved"),
    ("Hoe zeker is dit?", "How certain is this?"),
]


def L(n, nl, en):
    return ("l%s.html" % n.replace(".", "-"), "les %s: %s" % (n, nl), "lesson %s: %s" % (n, en))


# per sentence: list of steps (title nl, title en, text nl, text en, [lesson links], [(lean path#line, name)])
DEEP = {
    1: [
        ("De uitspraak komt uit de bibliotheek", "The statement comes from the library",
         "De Riemann-hypothese is hier niet door de makers van het bewijs opgeschreven. De hoofdstelling heeft als uitspraak de definitie die al in de bibliotheek Mathlib stond. Het bestand met de eindstellingen telt er vijf, en ze zijn samen een halve bladzijde.",
         "The Riemann hypothesis is not written down here by the makers of the proof. The main theorem has as its statement the definition that was already in the library Mathlib. The file with the final theorems has five of them, together half a page.",
         [L("2.1", "wat ‘Lean heeft het gecontroleerd’ betekent", "what ‘Lean checked it’ means")],
         [("Main.lean", "Main.lean"), ("Statements.lean", "Statements.lean")]),
        ("Een hele familie functies tegelijk", "A whole family of functions at once",
         "Het bewijs gaat niet alleen over de zèta-functie maar over alle Dirichlet-L-functies. De centrale stelling zegt: zo'n functie heeft geen nulpunt met reëel deel groter dan ½ (de pool van de zèta-functie bij 1 uitgezonderd). In de Lean-tekst heet ze <code>New.grh</code> en ze heeft geen voorwaarden.",
         "The proof is not only about the zeta function but about all Dirichlet L-functions. The central theorem says: such a function has no zero with real part greater than ½ (the pole of the zeta function at 1 excepted). In the Lean text it is called <code>New.grh</code> and it has no hypotheses.",
         [L("1.2", "één stelling doet het zware werk", "one theorem does the heavy work"), L("3.11", "de eindstelling regel voor regel", "the final theorem line by line")],
         [("New/Main.lean#L169-L174", "New.grh")]),
        ("Van ‘rechts niets’ naar ‘alles op de lijn’", "From ‘nothing on the right’ to ‘everything on the line’",
         "Een bekende symmetrie (de functionaalvergelijking) spiegelt een nulpunt links van de lijn naar een nulpunt rechts ervan. Als er rechts niets ligt, ligt er dus links ook niets, en blijft alleen de lijn zelf over. Dat zijn twee korte lemma's aan het eind van hetzelfde bestand.",
         "A known symmetry (the functional equation) mirrors a zero left of the line to a zero right of it. If nothing lies on the right, nothing lies on the left either, and only the line itself remains. These are two short lemmas at the end of the same file.",
         [L("1.2", "één stelling doet het zware werk", "one theorem does the heavy work"), L("1.1", "waar gaat het over", "what is this about")],
         [("New/Main.lean#L194-L204", "New.zeros_on_line, New.zeta_zeros_on_line")]),
    ],
    2: [
        ("Welke priemgetallen tellen mee", "Which primes count",
         "De som geeft elke macht van een priemgetal een gewicht. Kies een priemgetal <i>d</i> en een modulus <i>M</i>. Alleen getallen die rest 1 geven bij deling door <i>M</i> tellen mee, en dan alleen machten van <i>d</i> zelf en oneven machten van priemgetallen die in het getalstelsel bij <i>d</i> niet ‘splitsen’.",
         "The sum gives every power of a prime a weight. Choose a prime <i>d</i> and a modulus <i>M</i>. Only numbers that leave remainder 1 on division by <i>M</i> count, and then only powers of <i>d</i> itself and odd powers of primes that do not ‘split’ in the number system belonging to <i>d</i>.",
         [L("1.3", "van priemgetallen naar nulpunten", "from primes to zeros")],
         [("New/Endgame/PrimeError.lean#L23-L25", "lambdaClass")]),
        ("De restfout", "The remainder",
         "Tel de gewichten op tot <i>x</i>, elk maal 1/<i>ν</i> − 1/<i>x</i>, en trek af wat je zou verwachten (een logaritme en een constante). Wat overblijft is de restfout <i>R</i>(<i>x</i>). Elk nulpunt rechts van de lijn zou daarin een zichtbare bijdrage geven.",
         "Add up the weights up to <i>x</i>, each times 1/<i>ν</i> − 1/<i>x</i>, and subtract what you would expect (a logarithm and a constant). What remains is the remainder <i>R</i>(<i>x</i>). Every zero to the right of the line would give a visible contribution to it.",
         [L("1.3", "van priemgetallen naar nulpunten", "from primes to zeros")],
         [("New/Endgame/PrimeError.lean#L36-L39", "primeError")]),
        ("Het criterium: een bovengrens geeft een gebied zonder nulpunten", "The criterion: an upper bound gives a region without zeros",
         "Het kernlemma zegt: als de restfout voor elk priemgetal <i>d</i> uit een vaste klasse hoogstens <i>x</i><sup><i>β</i>−1</sup> is, dan heeft geen L-functie bij die modulus een nulpunt rechts van <i>β</i>. Alleen een bovengrens is nodig.",
         "The key lemma says: if the remainder is at most <i>x</i><sup><i>β</i>−1</sup> for every prime <i>d</i> in a fixed class, then no L-function for that modulus has a zero to the right of <i>β</i>. Only an upper bound is needed.",
         [L("1.3", "van priemgetallen naar nulpunten", "from primes to zeros"), L("2.5", "waarop leunt het bewijs", "what the proof leans on")],
         [("New/Endgame/OneSidedCriterion.lean#L23-L30", "entireL_ne_zero_of_primeError_le")]),
        ("Waarom één kant genoeg is", "Why one side is enough",
         "Dat komt door een lemma van Landau. Het vraagt dat storende bijdragen één teken hebben. De nulpunten van de ‘twists’ met <i>d</i> hebben het verkeerde teken; daarom kiest het lemma een <i>d</i> waarvoor die twists in het relevante gebied geen nulpunt hebben. Dat zo'n <i>d</i> bestaat komt uit een stelling over hoe zelden zulke nulpunten voorkomen; de bron verwijst daarvoor naar werk van Jutila uit 1975.",
         "That is due to a lemma of Landau. It asks that disturbing contributions have one sign. The zeros of the ‘twists’ by <i>d</i> have the wrong sign; so the lemma chooses a <i>d</i> for which those twists have no zero in the relevant region. That such a <i>d</i> exists comes from a theorem on how rarely such zeros occur; for it the source refers to work of Jutila from 1975.",
         [L("3.13", "het lemma van Landau, het idee", "Landau's lemma, the idea"), L("3.12", "het criterium van binnen", "inside the criterion"), L("2.5", "waarop leunt het bewijs", "what the proof leans on")],
         [("Lib/Analytic/Landau/PolarLandau.lean#L88", "IsPolar.landau"), ("Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean#L193", "exists_entireL_quadTwist_ne_zero"), ("Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean#L147", "zero_density_quadTwist")]),
        ("De grens die het bewijs levert", "The bound the proof delivers",
         "De rest van het bewijs dient om precies zo'n bovengrens te leveren: de restfout is hoogstens <i>x</i> tot de macht 8<i>ε</i> − ½, voor elke kleine <i>ε</i>. Daarmee kom je willekeurig dicht bij de lijn ½.",
         "The rest of the proof serves to deliver exactly such an upper bound: the remainder is at most <i>x</i> to the power 8<i>ε</i> − ½, for every small <i>ε</i>. That gets you arbitrarily close to the line ½.",
         [L("3.9", "van de ongelijkheid naar de priemsom", "from the inequality to the prime sum"), L("3.11", "de eindstelling regel voor regel", "the final theorem line by line")],
         [("New/Main.lean#L146-L150", "eventually_primeError_le_rpow")]),
    ],
    3: [
        ("Het toneel: kolommen, rijen en liften", "The stage: columns, rows and lifts",
         "Er zijn twee soorten vormen. Kolommen leven op een kleine groep, rijen op een grote; de rijen zijn het doel. Een ‘lift’ (een theta-lift) maakt van een vorm een nieuwe vorm waarvan je de grootte kunt meten. Het getal dat wordt ingeklemd is het volume dat een familie zulke liften opspant.",
         "There are two kinds of forms. Columns live on a small group, rows on a large one; the rows are the target. A ‘lift’ (a theta lift) turns a form into a new form whose size you can measure. The number that gets squeezed is the volume spanned by a family of such lifts.",
         [L("3.1", "de gegevens", "the data"), L("3.5", "rijen, kolommen en de keten", "rows, columns and the chain")],
         [("New/Main.lean#L27-L40", "Main.lean, ‘The spine of the proof’")]),
        ("Stelling A: er zijn korte vormen", "Theorem A: there are short forms",
         "Er bestaat een verzameling vormen waarvan elke lift kort is, en waarvan de noemers beheerst zijn (een kleine ‘index’). De kortheid komt van deelbaarheid bij de priemgetallen die niet splitsen: daar komt de priemsom het bewijs binnen.",
         "There is a set of forms whose every lift is short, and whose denominators are under control (a small ‘index’). The shortness comes from divisibility at the primes that do not split: that is where the prime sum enters the proof.",
         [L("3.3", "A, B en C zoals ze er staan", "A, B and C as stated"), L("3.7", "het idee achter A", "the idea behind A")],
         [("New/Endgame/ShortAndEnough.lean#L134-L141", "Data.short_forms")]),
        ("Stelling B: het zijn er genoeg", "Theorem B: there are enough of them",
         "Met weinig verschuivingen vullen die korte vormen bijna de hele ruimte van rijen: alles op een deel 4/<i>b</i>² na. Zonder dit zou de familie te klein zijn om een volume te hebben waar stelling C iets over zegt.",
         "With few translates those short forms fill almost the whole space of rows: all but a share 4/<i>b</i>². Without this the family would be too small to have a volume that theorem C says anything about.",
         [L("3.6", "het idee achter B", "the idea behind B")],
         [("New/Endgame/ShortAndEnough.lean#L173", "Data.enough_forms")]),
        ("Samen: het plafond", "Together: the ceiling",
         "Uit A en B samen komt één familie die bijna volledig is, kleine noemers heeft en waarvan het volume klein is. Dat is de bovengrens.",
         "From A and B together comes one family that is almost complete, has small denominators and whose volume is small. That is the upper bound.",
         [L("7.3", "het plafond, stap voor stap", "the ceiling, step by step"), L("3.10", "de rekening regel voor regel", "the calculation line by line")],
         [("New/Endgame/LongForms.lean#L75-L81", "Data.exists_family_covolumeSq_le"), ("Lib/Adelic/CuspForms/LevelForms.lean#L227-L233", "covolumeSq_le (Hadamard)")]),
        ("Stelling C: de vloer", "Theorem C: the floor",
         "Een bijna volledige familie met kleine noemers kan geen klein volume hebben. Het bewijs daarvan gebruikt de productformule: voor een gewoon getal heffen de groottes bij alle priemgetallen en de gewone grootte elkaar precies op, dus iets dat overal ‘geheel’ is kan niet klein zijn.",
         "An almost complete family with small denominators cannot have a small volume. Its proof uses the product formula: for an ordinary number the sizes at all primes and the ordinary size cancel exactly, so something that is ‘integral’ everywhere cannot be small.",
         [L("3.8", "het idee achter C", "the idea behind C"), L("3.4", "hoogten en de productformule", "heights and the product formula"), L("6.3", "één echt Lean-bewijs, stap voor stap", "one real Lean proof, step by step")],
         [("New/Endgame/LongForms.lean#L63", "Data.integral_forms_long"), ("New/Heights/Heights.lean#L21-L28", "HeightLe, log_product_formula")]),
        ("Hetzelfde idee in het klein", "The same idea in miniature",
         "‘Klein en toch geheel’ is een oud idee. Les 6.1 geeft er een volledig bewijs van één bladzijde mee, en les 6.2 laat zien hoe hetzelfde idee een verwante hypothese voor krommen bewijst.",
         "‘Small and yet integral’ is an old idea. Lesson 6.1 gives a complete one-page proof with it, and lesson 6.2 shows how the same idea proves a related hypothesis for curves.",
         [L("6.1", "het idee in het klein", "the idea in miniature"), L("6.2", "krommen over eindige lichamen", "curves over finite fields"), L("6.4", "wat het grote bewijs erbij moet doen", "what the big proof has to add")],
         []),
    ],
    4: [
        ("De ongelijkheid die overblijft", "The inequality that remains",
         "Plafond en vloer samen geven de hoofdongelijkheid (⋆): het aantal liften maal de restterm is hoogstens een foutmarge. In Lean is dat één lemma.",
         "Ceiling and floor together give the main inequality (⋆): the number of lifts times the remainder is at most an error margin. In Lean that is one lemma.",
         [L("3.2", "de spil van het bewijs", "the spine of the proof")],
         [("New/Main.lean#L121", "star_inequality")]),
        ("De rekening", "The calculation",
         "De rekening is 25 regels: vul het plafond in de vloer in, deel door de dimensie, en de hoofdgrootheid staat links en rechts en verdwijnt. De bron zegt het in een commentaarregel: ‘h_main cancels’.",
         "The calculation is 25 lines: put the ceiling into the floor, divide by the dimension, and the main amount stands on the left and on the right and disappears. The source says it in a comment line: ‘h_main cancels’.",
         [L("3.10", "die rekening regel voor regel", "that calculation line by line")],
         [("New/Main.lean#L121-L145", "star_inequality, het bewijs")]),
        ("Een grove grens is genoeg", "A crude bound is enough",
         "Het plafond telt iets minder dimensies dan de vloer. Voor dat restje gebruikt de rekening een reusachtig grove grens; dat kost bijna niets omdat het restje zelf minuscuul is.",
         "The ceiling counts slightly fewer dimensions than the floor. For that remnant the calculation uses an enormously crude bound; that costs almost nothing because the remnant itself is tiny.",
         [L("3.10", "die rekening regel voor regel", "that calculation line by line")],
         [("New/Endgame/ShortAndEnough.lean#L72-L74", "Data.abs_mainHeight_add_remainder_le")]),
        ("Is dat geen cirkelredenering?", "Is that not a circular argument?",
         "Die vraag is openbaar gesteld. Wegvallen is iets anders dan een cirkel: de twee kanten komen uit aparte stellingen, en de eindstelling heeft haar conclusie niet als voorwaarde.",
         "That question has been raised in public. Cancelling is not the same as a circle: the two sides come from separate theorems, and the final theorem does not have its conclusion as a hypothesis.",
         [L("2.4", "is er een cirkelredenering", "is there a circular argument")],
         []),
        ("Wat er nog meer wegvalt", "What else cancels",
         "De bron houdt zelf een lijstje bij van wat waar wegvalt: de hoofdgrootheid, een constante uit een periode, de hoofdterm van het niveau, en de logaritmen in de priemsommen.",
         "The source itself keeps a list of what cancels where: the main amount, a constant from a period, the main term of the level, and the logarithms in the prime sums.",
         [L("3.2", "de spil van het bewijs", "the spine of the proof")],
         [("New/Main.lean#L77-L84", "Main.lean, ‘What cancels, and where’")]),
    ],
    5: [
        ("Het aantal stappen ligt vast", "The number of steps is fixed",
         "Het aantal liften <i>m</i> ligt tussen √<i>x</i> en 2√<i>x</i>. De hoofdongelijkheid begrenst <i>m</i> keer de restterm, dus delen door <i>m</i> geeft een factor 1/√<i>x</i>. De Lean-tekst zegt: ‘the saving x^(-1/2) is 1/m’.",
         "The number of lifts <i>m</i> lies between √<i>x</i> and 2√<i>x</i>. The main inequality bounds <i>m</i> times the remainder, so dividing by <i>m</i> gives a factor 1/√<i>x</i>. The Lean text says: ‘the saving x^(-1/2) is 1/m’.",
         [L("1.4", "de sandwich", "the sandwich"), L("3.5", "de keten van liften", "the chain of lifts")],
         [("New/Main.lean#L94", "Main.lean, de schalen")]),
        ("Van de restterm naar de priemsom", "From the remainder to the prime sum",
         "De restterm in de hoofdongelijkheid is een mengsel van drie priemsommen: één gewenste en twee storende. De storende twee worden niet apart begrensd; het bewijs verschuift een schaal naar een punt waar hun combinatie piepklein is.",
         "The remainder in the main inequality is a mixture of three prime sums: one wanted and two disturbing. The disturbing two are not bounded separately; the proof moves a scale to a point where their combination is tiny.",
         [L("3.9", "van de ongelijkheid naar de priemsom", "from the inequality to the prime sum")],
         [("New/Endgame/ShortAndEnough.lean#L84-L87", "Data.remainder_eq"), ("New/Endgame/OneSidedCriterion.lean#L69-L75", "IsPolar.exists_window_sub_mul_le"), ("New/Data/DataExist.lean#L47-L51", "exists_data")]),
        ("Waarom niet nog meer stappen?", "Why not even more steps?",
         "In de bron is de bovengrens 2√<i>x</i> een eis. Volgens de uiteenzetting van W. D. Banks is ze vooral nodig in stelling C, waar elke stap iets kost dat met het aantal stappen meegroeit. Dat is zijn lezing; ik heb het niet in de Lean-tekst nagelopen.",
         "In the source the upper bound 2√<i>x</i> is a requirement. According to the exposition by W. D. Banks it is needed chiefly in theorem C, where every step costs something that grows with the number of steps. That is his reading; I have not traced it in the Lean text.",
         [L("4.2", "kristallijne verliezen", "crystalline losses"), L("5.4", "wat er bestaat", "what exists")],
         []),
        ("Hoe dicht bij de lijn", "How close to the line",
         "De uitkomst is een grens <i>x</i><sup>8<i>ε</i> − ½</sup>. Met het criterium uit zin 2 sluit dat nulpunten uit rechts van ½ + 8<i>ε</i>, en <i>ε</i> mag zo klein als je wilt.",
         "The outcome is a bound <i>x</i><sup>8<i>ε</i> − ½</sup>. With the criterion from sentence 2 that excludes zeros to the right of ½ + 8<i>ε</i>, and <i>ε</i> may be as small as you like.",
         [L("3.9", "van de ongelijkheid naar de priemsom", "from the inequality to the prime sum")],
         [("New/Main.lean#L146-L150", "eventually_primeError_le_rpow")]),
    ],
    6: [
        ("Wat er na zin 5 nog open staat", "What is still open after sentence 5",
         "De zinnen 1 tot 5 leiden het eindresultaat af uit drie stellingen die daar als gegeven zijn gebruikt: er zijn korte vormen (A), het zijn er genoeg (B), en zo'n familie kan geen klein volume hebben (C). Wat overblijft is die drie te bewijzen. In mijn telling is de afleiding zelf 1,6 procent van de code; de rest is dit.",
         "Sentences 1 to 5 derive the final result from three theorems that are used there as given: there are short forms (A), there are enough of them (B), and such a family cannot have a small volume (C). What remains is to prove those three. In my count the derivation itself is 1.6 per cent of the code; the rest is this.",
         [L("3.3", "A, B en C zoals ze er staan", "A, B and C as stated"), L("5.5", "het bewijs in cijfers", "the proof in numbers"), ("kaart.html", "de kaart", "the map")],
         [("New/Main.lean#L42-L46", "Main.lean, ‘Inputs’")]),
        ("Stelling A bewijzen: klein door deelbaarheid", "Proving theorem A: small through divisibility",
         "Te bewijzen: elke lift van een geschikte vorm is kort. De bron haalt dat uit deelbaarheid: afgeleiden (‘jets’) van de vormen zijn deelbaar door machten van de priemgetallen die niet splitsen, en die deelbaarheid wordt omgezet in kortheid. Waar de deelbaarheid tekortschiet zijn reparaties nodig. Ongeveer 10 procent van de code.",
         "To prove: every lift of a suitable form is short. The source gets that from divisibility: derivatives (‘jets’) of the forms are divisible by powers of the primes that do not split, and that divisibility is turned into shortness. Where the divisibility falls short, repairs are needed. About 10 per cent of the code.",
         [L("7.4", "grootte min deelbaarheid, de rekening gevolgd", "size minus divisibility, the calculation followed"), L("7.6", "de priemsom per priemgetal", "the prime sum per prime"), L("3.7", "het idee achter A", "the idea behind A")],
         [("New/Endgame/ShortAndEnough.lean#L134-L141", "Data.short_forms"), ("New/Endgame/ShortAndEnough.lean#L46-L71", "Data.heightPerRow_le"), ("New/Curve/JetDivisibility.lean", "JetDivisibility.lean")]),
        ("Stelling B bewijzen: bijna alles gevuld", "Proving theorem B: almost everything filled",
         "Te bewijzen: de korte vormen vullen met weinig verschuivingen bijna alle rijen. Dat gaat in twee delen. Een stuk lineaire algebra zegt: als de beelden goed ‘gespreid’ liggen, volstaan weinig verschuivingen. Het zware deel is aantonen dat ze gespreid liggen, met een gemiddelde over alle vormen. Ongeveer 12 procent van de code.",
         "To prove: with few translates the short forms fill almost all rows. That goes in two parts. A piece of linear algebra says: if the images are well ‘spread’, few translates suffice. The heavy part is showing that they are spread, by an average over all forms. About 12 per cent of the code.",
         [L("3.6", "het idee achter B", "the idea behind B"), L("7.1", "weinig verschuivingen volstaan, helemaal gevolgd", "few translates suffice, followed in full")],
         [("New/Endgame/ShortAndEnough.lean#L173", "Data.enough_forms"), ("New/Heights/OneDeterminant.lean#L90-L97", "IsSpread, exists_few_translates"), ("New/Filling/FillingTheorem.lean#L22", "Data.ramifiedColumns_fill_rows")]),
        ("Stelling C bewijzen: de kern", "Proving theorem C: the core",
         "Te bewijzen: een bijna volledige familie met kleine noemers heeft geen klein volume. De kern is de productformule, toegepast op een verhouding van twee volumes. Daarvoor moet de familie bij <b>elk priemgetal apart</b> ‘bijna geheel’ zijn, en dat is waar het werk zit. De kern zelf is ongeveer 11 procent van de code.",
         "To prove: an almost complete family with small denominators does not have a small volume. The core is the product formula, applied to a ratio of two volumes. For that the family has to be ‘almost integral’ at <b>each prime separately</b>, and that is where the work is. The core itself is about 11 per cent of the code.",
         [L("7.2", "de slotzet van C, regel voor regel", "the final move of C, line by line"), L("7.5", "de eerste hoogtegrens", "the first height bound"), L("3.8", "het idee achter C", "the idea behind C"), L("3.4", "hoogten en de productformule", "heights and the product formula")],
         [("New/Endgame/LongForms.lean#L63", "Data.integral_forms_long"), ("New/Endgame/ShortAndEnough.lean#L128-L132", "Data.IndexLe")]),
        ("Onder C: bij elk priemgetal een andere twist", "Under C: a different twist at each prime",
         "Om bij elk priemgetal geheelheid te krijgen wordt de constructie per priemgetal ‘gedraaid’ met een twist, zo gekozen dat er weinig ongewenste samenvallen (congruenties) zijn. Of dat lukt wordt gemeten met Selmer-groepen; één goed gekozen twist houdt die voor alle benodigde machten kort. De methoden dragen de namen van Ribet en van Taylor en Wiles. Ongeveer 9 procent van de code.",
         "To get integrality at each prime, the construction is ‘turned’ per prime by a twist, chosen so that there are few unwanted coincidences (congruences). Whether that works is measured by Selmer groups; one well-chosen twist keeps them short for all the powers needed. The methods carry the names of Ribet and of Taylor and Wiles. About 9 per cent of the code.",
         [L("4.1", "twists, congruenties en Selmer-groepen", "twists, congruences and Selmer groups"), L("4.3", "Ribet, Taylor–Wiles en de even klassen", "Ribet, Taylor–Wiles and the even classes")],
         [("New/Selmer/FitTwistsExist.lean#L24", "exists_isFitFamily"), ("New/Selmer/TwistForRows.lean#L8-L19", "exists_mFoldTwist_selmerLengthLe")]),
        ("Onder C: wat elke lift kost", "Under C: what each lift costs",
         "Bij elke lift gaat een beetje deelbaarheid verloren. Die verliezen worden begrensd met Kisin-modules, een stuk gehele p-adische Hodge-theorie. Omdat er ongeveer √<i>x</i> liften zijn, moet het verlies per lift klein blijven; volgens de uiteenzetting van W. D. Banks is dit ook waarom er niet meer liften mogen zijn.",
         "At each lift a little divisibility is lost. Those losses are bounded with Kisin modules, a piece of integral p-adic Hodge theory. Because there are about √<i>x</i> lifts, the loss per lift has to stay small; according to the exposition by W. D. Banks this is also why there may not be more lifts.",
         [L("4.2", "kristallijne verliezen en Kisin-modules", "crystalline losses and Kisin modules")],
         []),
        ("Onder C: Galois-representaties", "Under C: Galois representations",
         "Selmer-groepen horen bij Galois-representaties, en die moeten eerst uit de vormen gemaakt worden. Dat is bekende maar zware wiskunde, hier helemaal in Lean uitgeschreven. In mijn telling het grootste losse onderdeel: 23 procent van de code.",
         "Selmer groups belong to Galois representations, and those first have to be made from the forms. That is known but heavy mathematics, written out entirely in Lean here. In my count the largest single part: 23 per cent of the code.",
         [L("4.4", "Galois-representaties: waar ze vandaan komen", "Galois representations: where they come from"), L("5.3", "het bewijs in 17 lagen", "the proof in 17 layers"), L("5.2", "Lib en New", "Lib and New")],
         []),
        ("Hoe betrouwbaar deze cijfers zijn", "How reliable these figures are",
         "De percentages zijn mijn eigen telling: hoeveel code alleen voor dat onderdeel nodig is. Wat meerdere onderdelen delen (ongeveer 34 procent) is niet toegerekend. Op bestandsniveau zijn de onderdelen niet volledig los van elkaar, dus de grenzen zijn niet scherp. Niemand heeft de telling nagerekend.",
         "The percentages are my own count: how much code is needed for that part alone. What several parts share (about 34 per cent) is not attributed. At file level the parts are not fully separate, so the boundaries are not sharp. Nobody has rechecked the count.",
         [L("5.5", "het bewijs in cijfers", "the proof in numbers"), ("kaart.html", "de kaart", "the map")],
         []),
    ],
    7: [
        ("Wat Lean controleert", "What Lean checks",
         "Een klein programma, de kernel, controleert elke stap. De eindstellingen hangen volgens de meldingen alleen af van de drie standaardaxioma's. Wat Lean niet controleert: of de uitspraak is wat je bedoelt, en of namen en toelichting zeggen wat de formules zeggen.",
         "A small program, the kernel, checks every step. According to the reports the final theorems depend only on the three standard axioms. What Lean does not check: whether the statement is what you mean, and whether names and commentary say what the formulas say.",
         [L("2.1", "wat ‘Lean heeft het gecontroleerd’ betekent", "what ‘Lean checked it’ means"), ("proef.html", "proef: toelichting tegen uitspraak voor 18 stellingen", "pilot: commentary against statement for 18 theorems")],
         [("Statements.lean", "Statements.lean")]),
        ("Controles door anderen", "Checks by others",
         "Anderen melden dat ze het bewijs zelf hebben gebouwd en met onafhankelijke controleurs hebben nagelopen. Ik heb dat niet zelf gedaan. Les 2.7 beschrijft in vijf treden hoe je het zelf kunt doen en wat elke trede wel en niet vaststelt.",
         "Others report having built the proof themselves and checked it with independent checkers. I have not done that myself. Lesson 2.7 describes in five rungs how you can do it yourself and what each rung does and does not establish.",
         [L("2.2", "de controles door anderen", "the checks by others"), L("2.7", "zelf controleren in vijf treden", "checking it yourself in five rungs")],
         []),
        ("De kritiek", "The criticism",
         "Er zijn twee openbare bezwaren: een voorwaarde in het oorspronkelijke archief die altijd waar is, en de bewering dat het bewijs in een cirkel loopt. De lessen geven weer wat er beweerd is, wat een onafhankelijke audit vond, en wat ik zelf in de bron kon nalopen.",
         "There are two public objections: a condition in the original archive that is always true, and the claim that the proof runs in a circle. The lessons report what was claimed, what an independent audit found, and what I could trace in the source myself.",
         [L("2.3", "de altijd-ware voorwaarde", "the always-true condition"), L("2.4", "is er een cirkelredenering", "is there a circular argument")],
         []),
        ("Wat mensen ermee deden", "What people did with it",
         "Wiskundigen hebben uiteenzettingen geschreven, en er zijn projecten die het bewijs in gewone wiskundige taal uitschrijven of het nalezen verdelen. Geen tijdschrift of referent heeft het beoordeeld.",
         "Mathematicians have written expositions, and there are projects that write the proof out in ordinary mathematical language or divide the reading. No journal or referee has assessed it.",
         [L("5.4", "wat er bestaat en hoe je bijdraagt", "what exists and how to contribute"), L("5.6", "de eerste versie, gezien door een catalogus", "the first version, seen through a catalogue"), ("wegwijzer.html", "de wegwijzer: waar staat wat in elk project", "the signpost: what is where in each project"), L("2.6", "zo volg je het zelf", "how to follow it yourself")],
         []),
        ("Hoe betrouwbaar deze cursus is", "How reliable this course is",
         "Deze cursus is door AI geschreven en door geen wiskundige nagelezen. Een leesronde langs de artikelen vond ruim twintig fouten, die zijn hersteld en op de correctiepagina staan. Reken erop dat er meer zijn.",
         "This course is written by AI and has not been read by a mathematician. A reading round through the papers found over twenty errors, which have been fixed and are listed on the corrections page. Expect there to be more.",
         [("correcties.html", "de correctiepagina", "the corrections page"), L("5.5", "het bewijs in cijfers", "the proof in numbers")],
         []),
    ],
}


# older lesson -> newer lessons that follow that part from the source (shown as a 'go deeper' box)
DEEPER = {
    "l1-3": [("l3-12.html", "3.12 Het criterium van binnen", "3.12 Inside the criterion"), ("l3-13.html", "3.13 Het lemma van Landau: waarom één kant genoeg is", "3.13 Landau's lemma: why one side is enough")],
    "l1-4": [("l3-10.html", "3.10 Het bewijs van (⋆), regel voor regel", "3.10 The proof of (⋆), line by line"), ("l3-9.html", "3.9 Van (⋆) naar de priemfout", "3.9 From (⋆) to the prime error")],
    "l2-1": [("proef.html", "Proef: toelichting tegen uitspraak voor 18 stellingen", "Pilot: commentary against statement for 18 theorems")],
    "l2-5": [("l3-12.html", "3.12 Het criterium van binnen", "3.12 Inside the criterion"), ("l3-13.html", "3.13 Het lemma van Landau", "3.13 Landau's lemma")],
    "l3-2": [("l3-10.html", "3.10 Het bewijs van (⋆), regel voor regel", "3.10 The proof of (⋆), line by line"), ("l3-9.html", "3.9 Van (⋆) naar de priemfout", "3.9 From (⋆) to the prime error"), ("l3-11.html", "3.11 De eindstelling, regel voor regel", "3.11 The final theorem, line by line")],
    "l3-3": [("l7-3.html", "7.3 Het plafond: hoe A en B samen één familie geven", "7.3 The ceiling: how A and B together give one family"), ("l7-4.html", "7.4 Stelling A van binnen", "7.4 Inside theorem A"), ("l7-1.html", "7.1 Stelling B: weinig verschuivingen volstaan", "7.1 Theorem B: few translates suffice"), ("l7-2.html", "7.2 Stelling C: de slotzet", "7.2 Theorem C: the final move")],
    "l3-4": [("l6-3.html", "6.3 Eén echt Lean-bewijs: hoogten tellen op", "6.3 One real Lean proof: heights add"), ("l7-2.html", "7.2 Stelling C: de slotzet met de productformule", "7.2 Theorem C: the final move with the product formula")],
    "l3-5": [("l7-3.html", "7.3 Het plafond", "7.3 The ceiling"), ("l7-4.html", "7.4 Stelling A van binnen", "7.4 Inside theorem A")],
    "l3-6": [("l7-1.html", "7.1 Weinig verschuivingen volstaan, helemaal gevolgd", "7.1 Few translates suffice, followed in full")],
    "l3-7": [("l7-4.html", "7.4 Grootte min deelbaarheid, de rekening gevolgd", "7.4 Size minus divisibility, the calculation followed"), ("l7-6.html", "7.6 De priemsom per priemgetal", "7.6 The prime sum per prime")],
    "l3-8": [("l7-2.html", "7.2 De slotzet, regel voor regel", "7.2 The final move, line by line"), ("l7-5.html", "7.5 De eerste hoogtegrens", "7.5 The first height bound")],
    "l4-1": [("l7-5.html", "7.5 Waar de twists in stelling C binnenkomen", "7.5 Where the twists enter theorem C"), ("l7-2.html", "7.2 De slotzet van stelling C", "7.2 The final move of theorem C")],
    "l5-4": [("wegwijzer.html", "De wegwijzer: waar staat wat in elk project", "The signpost: what is where in each project"), ("l5-6.html", "5.6 De eerste versie, gezien door een catalogus", "5.6 The first version, seen through a catalogue")],
}


def deeper_box(N, key):
    items = DEEPER.get(key)
    if not items:
        return ""
    return ('<div class="callout"><div class="title">' + N("Dieper", "Go deeper") + '</div><p>'
            + N("Latere lessen volgen dit onderdeel uit de Lean-bron:", "Later lessons follow this part from the Lean source:") + '</p><ul>'
            + "".join('<li><a href="%s">%s</a></li>' % (h, N(a, b)) for h, a, b in items) + '</ul></div>\n')


def pages(N, GH, sentences):
    """sentences: list of (nl, en) for the seven sentences of kort.py."""
    out = {}
    css = ('<style>.kort details{border-top:1px solid rgba(128,128,128,.3);padding:.55em 0}.kort summary{cursor:pointer;list-style-position:outside;margin-left:1.2em}'
           '.kort details p{margin:.5em 0 .3em 1.2em}.kort .more a{margin-right:1em;white-space:nowrap}.kort .lean a{margin-right:1em;font-family:monospace;font-size:.92em}</style>')
    for n in range(1, 8):
        tn, te = TITLES[n - 1]
        parts = []
        for j, (sn, se, dn, de, links, lean) in enumerate(DEEP[n], 1):
            more = " ".join('<a href="%s">%s</a>' % (h, N(a, b)) for h, a, b in links)
            src = " ".join('<a href="%s%s">%s</a>' % (GH, p, name) for p, name in lean)
            parts.append('<details%s><summary><b>%d%s</b> %s</summary><p>%s</p>%s%s</details>' % (
                " open" if j == 1 else "", n, "abcdefgh"[j - 1], N("<b>" + sn + "</b>", "<b>" + se + "</b>"), N(dn, de),
                ('<p class="more">' + N("Uitleg: ", "Explanation: ") + more + '</p>') if more else "",
                ('<p class="lean">' + N("In de Lean-bron: ", "In the Lean source: ") + src + '</p>') if src else ""))
        prev = '<a href="k%d.html">← %s</a>' % (n - 1, N("zin %d" % (n - 1), "sentence %d" % (n - 1))) if n > 1 else '<a href="kort.html">← %s</a>' % N("alle zeven zinnen", "all seven sentences")
        nxt = '<a href="k%d.html">%s →</a>' % (n + 1, N("zin %d" % (n + 1), "sentence %d" % (n + 1))) if n < 7 else '<a href="kaart.html">%s →</a>' % N("de kaart", "the map")
        steps = " · ".join('<a href="k%d.html"%s>%d</a>' % (i, ' style="font-weight:700;text-decoration:underline"' if i == n else "", i) for i in range(1, 8))
        out["k%d" % n] = u"""<!DOCTYPE html>
<html lang="nl" data-lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>""" + tn + u"""</title><link rel="stylesheet" href="style.css"><script src="lang.js"></script></head>
<body><div class="topbar"><div class="brand"><a href="index.html" style="color:inherit">RIEMANN<span class="dot">·</span>CURSUS</a></div>
<div class="langswitch"><button data-lang="nl">NL</button><button data-lang="en">EN</button></div></div>
<div class="wrap"><div class="lesson-header"><div class="crumbs"><a href="index.html">""" + N("Cursus", "Course") + u"""</a> › <a href="kort.html">""" + N("In het kort", "In brief") + u"""</a> › <b>""" + N("zin %d" % n, "sentence %d" % n) + u"""</b></div>
<h1 class="nl">""" + tn + u"""</h1><h1 class="en">""" + te + u"""</h1>
<p class="lead nl">""" + sentences[n - 1][0] + u"""</p><p class="lead en">""" + sentences[n - 1][1] + u"""</p>
<p>""" + N("De zeven zinnen: ", "The seven sentences: ") + steps + u"""</p></div>
""" + css + u"""<div class="subject kort"><h2>""" + N("Stap voor stap", "Step by step") + u"""</h2>
<p class="caption">""" + N("Klik op een stap. Onder elke stap staan de lessen met de uitleg en de plek in de Lean-bron (commit 72fead1).", "Click a step. Under each step are the lessons with the explanation and the place in the Lean source (commit 72fead1).") + u"""</p>
""" + "\n".join(parts) + u"""
<p class="caption">""" + N("Deze stappen beschrijven wat het Lean-bewijs doet, naverteld uit uitspraken en toelichting. Ze zeggen niet dat de Riemann-hypothese bewezen is. Door AI geschreven, door geen wiskundige nagelezen.",
                           "These steps describe what the Lean proof does, retold from statements and commentary. They do not say that the Riemann hypothesis is proved. Written by AI, not read by a mathematician.") + u"""</p></div>
<div class="lesson-nav">""" + prev + nxt + u"""</div></div></body></html>
"""
    return out
