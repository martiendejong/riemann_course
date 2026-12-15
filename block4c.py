# -*- coding: utf-8 -*-
"""Block 4, lesson 4.3: Ribet's method, Taylor-Wiles primes and the even classes. Source: header comments of
New/Selmer/{TwistForRows,RibetElement,TrianglePrimes,ReciprocityLaw}.lean and Lib/ClassField/GreenbergWiles/GreenbergWilesBound.lean
at the pinned commit (read as text; nothing built; proofs not worked through)."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    STATUS4 = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. Deze les geeft weer wat de koppen van de Lean-bestanden zeggen (commit <code>72fead1</code>, gelezen als tekst, niets gebouwd). Dit is een van de moeilijkste delen en ik leg alleen uit welke rol elk onderdeel speelt. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. This lesson reports what the headers of the Lean files say (commit <code>72fead1</code>, read as text, nothing built). This is one of the hardest parts and I only explain the role each component plays. No mathematician has read this.")))

    def src(a, b, *args):
        return '<p class="src">%s</p>' % N(a % args, b % args)

    b = ""
    b += subject(1, "Waar we waren", "Where we were",
        P("In les 4.1 kwam naar voren dat het bewijs de Selmer-groepen <b>kort</b> moet maken met een twist en met een begrensd aantal gebonden priemgetallen. Deze les kijkt naar de gereedschappen die daarvoor in de bron staan: een twist, de methode van Ribet, en Taylor–Wiles-priemgetallen.",
          "In lesson 4.1 it appeared that the proof has to make the Selmer groups <b>short</b> with a twist and with a bounded number of tied primes. This lesson looks at the tools the source has for that: a twist, Ribet's method, and Taylor–Wiles primes."))
    b += subject(2, "Eén twist voor alle groepen", "One twist for all groups",
        P("Volgens de kop van <code>TwistForRows.lean</code> bestaat er voor eindig veel blokken van Galois-representaties één twist van eindige orde, verrampt bij nieuwe priemgetallen, die voor elk van de eerste <i>m</i> machten alle Selmer-groepen modulo een gegeven macht van <i>l</i> kort maakt. Ook worden de verhoudingen van getwiste en ongetwiste Hecke-waarden ‘nauwelijks deelbaar door <i>l</i>’, wat congruenties beperkt.",
          "According to the header of <code>TwistForRows.lean</code> there is, for finitely many blocks of Galois representations, one twist of finite order, ramified at new primes, that for each of the first <i>m</i> powers makes all Selmer groups modulo a given power of <i>l</i> short. The ratios of twisted and untwisted Hecke values also become ‘barely divisible by <i>l</i>’, which limits congruences.")
        + P("Dat twists van <i>l</i>-machtorde bij nieuwe priemgetallen een Selmer-groep kunnen doden of L-waarden nauwelijks deelbaar kunnen houden, is volgens de bron bekend (verwant werk: Mazur–Rubin 2018, Kriz–Nordentoft 2023, Hida 2004).",
            "That twists of <i>l</i>-power order at new primes can kill a Selmer group or keep L-values barely divisible is known according to the source (related work: Mazur–Rubin 2018, Kriz–Nordentoft 2023, Hida 2004).")
        + src('<a href="%sNew/Selmer/TwistForRows.lean">TwistForRows.lean</a> · zelf gelezen', '<a href="%sNew/Selmer/TwistForRows.lean">TwistForRows.lean</a> · read by me', GH))
    b += subject(3, "De methode van Ribet", "Ribet's method",
        P("De kop van <code>RibetElement.lean</code> zegt: in elke rang geeft de methode een <b>Hecke-element</b>, polynomiaal in de bindingsparameters, dat een determinant doodt die op lifts modulo de bindingen verdwijnt. Op lifts heeft het geen term onder het product van alle parameters, en de coëfficiënt daarvan heeft een begrensde valuatie, zonder dat de even klassen nodig zijn.",
          "The header of <code>RibetElement.lean</code> says: in any rank the method gives a <b>Hecke element</b>, polynomial in the tie parameters, that kills a determinant vanishing on lifts modulo the ties. On lifts it has no term below the product of all parameters, and the coefficient of that has bounded valuation, without needing the even classes.")
        + P("Bekend volgens de bron: vormen met een Fitting-ideaal voor verschillende blokken in elke rang en voor congruente karakters in rang 2 (verwant: Dasgupta–Kakde–Silliman–Wang 2023, Bellaïche–Chenevier 2009, Urban 2001).",
            "Known according to the source: Fitting-ideal forms for distinct blocks in any rank and for congruent characters in rank 2 (related: Dasgupta–Kakde–Silliman–Wang 2023, Bellaïche–Chenevier 2009, Urban 2001).")
        + src('<a href="%sNew/Selmer/RibetElement.lean">RibetElement.lean</a> · zelf gelezen', '<a href="%sNew/Selmer/RibetElement.lean">RibetElement.lean</a> · read by me', GH))
    b += subject(4, "Taylor–Wiles-priemgetallen en de even klassen", "Taylor–Wiles primes and the even classes",
        P("Wat overblijft zijn de <b>even klassen</b>. De kop van <code>TrianglePrimes.lean</code> beschrijft hoe men ze verwijdert zonder er een grens voor te hebben: een telling over het reële deellichaam geeft reciprociteitswetten voor even klassen, en men kiest <b>Taylor–Wiles-priemgetallen</b>, evenveel op elk niveau van <i>l</i>-machten, zo dat elk nieuw Frobenius de eerdere wetten doodt maar niet de nieuwe. De naam ‘driehoekig’ komt van die trapsgewijze keuze.",
          "What remains are the <b>even classes</b>. The header of <code>TrianglePrimes.lean</code> describes how to remove them without having a bound for them: a count over the real subfield gives reciprocity laws for even classes, and one chooses <b>Taylor–Wiles primes</b>, equally many at every level of <i>l</i>-powers, such that each new Frobenius kills the earlier laws but not the new one. The name ‘triangular’ comes from that step-by-step choice.")
        + P("Bekend volgens de bron: tame vertakking bestuurd door Frobenius in het Kummer-lichaam van eenheden, en de inductieve keuze van priemgetallen (verwant: Gras–Munnier 1998, Hajir–Maire–Ramakrishna 2022, Taylor–Wiles 1995, Darmon–Diamond–Taylor 1995, Dotto–Thorne 2026).",
            "Known according to the source: tame ramification governed by Frobenius in the Kummer field of units, and the inductive choice of primes (related: Gras–Munnier 1998, Hajir–Maire–Ramakrishna 2022, Taylor–Wiles 1995, Darmon–Diamond–Taylor 1995, Dotto–Thorne 2026).")
        + src('<a href="%sNew/Selmer/TrianglePrimes.lean">TrianglePrimes.lean</a> · <a href="%sNew/Selmer/ReciprocityLaw.lean">ReciprocityLaw.lean</a> · zelf gelezen', '<a href="%sNew/Selmer/TrianglePrimes.lean">TrianglePrimes.lean</a> · <a href="%sNew/Selmer/ReciprocityLaw.lean">ReciprocityLaw.lean</a> · read by me', GH, GH))
    b += subject(5, "Een lagere grens van Greenberg–Wiles", "A Greenberg–Wiles lower bound",
        P("In <code>Lib</code> staat een bekend resultaat, de <b>Greenberg–Wiles-formule</b>, maar de bron bewijst er alleen de <b>ondergrens</b> van, onder de aanname dat een centraal element zonder vaste vectoren werkt. De duale Selmer-groep wordt vervangen door relaties tussen waarden op tame inertie bij hulppriemgetallen die splitsen, en er wordt geen lokale dualiteit gebruikt.",
          "In <code>Lib</code> there is a known result, the <b>Greenberg–Wiles formula</b>, but the source proves only the <b>lower bound</b> of it, under the assumption that a central element acts without fixed vectors. The dual Selmer group is replaced by relations among values on tame inertia at auxiliary primes that split, and no local duality is used.")
        + src('<a href="%sLib/ClassField/GreenbergWiles/GreenbergWilesBound.lean">GreenbergWilesBound.lean</a> · zelf gelezen', '<a href="%sLib/ClassField/GreenbergWiles/GreenbergWilesBound.lean">GreenbergWilesBound.lean</a> · read by me', GH))
    b += subject(6, "Een correctie op mijn eigen plan", "A correction to my own plan",
        P("In de README van riemann-rev heet stap 6 ‘Iwasawa-theorie’, met de stelling van Ferrero–Washington. Dat beschrijft het <b>oorspronkelijke archief</b>. In de compacte bron heb ik de namen Iwasawa-theorie en Ferrero–Washington niet gevonden als onderdeel van het argument: er staan alleen ‘Iwasawa-decompositie’ en ‘Iwasawa-integratie’ in <code>Lib</code>. De compacte editie lost die rol op met Selmer-groepen, de methode van Ribet en Taylor–Wiles-priemgetallen. Ik had Iwasawa-theorie als aparte les gepland; die les laat ik daarom vervallen.",
          "In riemann-rev's README step 6 is called ‘Iwasawa theory’, with the theorem of Ferrero–Washington. That describes the <b>original archive</b>. In the compact source I did not find the names Iwasawa theory and Ferrero–Washington as part of the argument: there are only ‘Iwasawa decomposition’ and ‘Iwasawa integration’ in <code>Lib</code>. The compact edition solves that role with Selmer groups, Ribet's method and Taylor–Wiles primes. I had planned Iwasawa theory as a separate lesson; I therefore drop that lesson.")
        + P("Dit is het resultaat van een tekstzoekopdracht in de gepinde bron, geen bewijs dat het onderwerp nergens impliciet voorkomt.", "This is the result of a text search in the pinned source, not proof that the subject occurs nowhere implicitly.", "caption"))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat doet de twist uit TwistForRows volgens de kop?", "What does the twist from TwistForRows do according to the header?", "b",
         [("het maakt Lean sneller", "it makes Lean faster"), ("het maakt alle Selmer-groepen modulo een macht van l kort", "it makes all Selmer groups modulo a power of l short"), ("het telt priemgetallen", "it counts primes")]),
        ("Wat zijn Taylor–Wiles-priemgetallen hier voor?", "What are Taylor–Wiles primes for here?", "a",
         [("om de even klassen te verwijderen zonder er een grens voor te hebben", "to remove the even classes without having a bound for them"), ("om x te schalen", "to scale x"), ("om de kernel te testen", "to test the kernel")]),
        ("Welk deel van de Greenberg–Wiles-formule wordt in de bron bewezen?", "Which part of the Greenberg–Wiles formula is proved in the source?", "c",
         [("de hele formule", "the whole formula"), ("niets", "nothing"), ("alleen de ondergrens", "only the lower bound")])]))
    L["l4-3"] = page("4.3", "l4-2.html", "l4-4.html",
        ("Ribet, Taylor–Wiles en de even klassen", "Ribet, Taylor–Wiles and the even classes"),
        ("De gereedschappen waarmee het bewijs Selmer-groepen kort maakt, en een correctie op mijn eigen plan.", "The tools with which the proof makes Selmer groups short, and a correction to my own plan."),
        b, "", end=("Volgende: waar de Galois-representaties vandaan komen", "Next: where the Galois representations come from"), status=STATUS4)
    return L
