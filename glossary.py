# -*- coding: utf-8 -*-
"""Glossary page (woordenlijst.html). Only entries that are plain and safe; details are in the lessons."""


def build(N):
    E = [
        ("zèta-functie", "zeta function", "Een beroemde functie. Voor getallen ver genoeg rechts is ze de som 1 + 1/2ˢ + 1/3ˢ + …; voor de rest van de kaart gebruikt men de voortzetting (les 1.1).",
         "A famous function. For numbers far enough to the right it is the sum 1 + 1/2ˢ + 1/3ˢ + …; for the rest of the map one uses its continuation (lesson 1.1)."),
        ("nulpunt", "zero", "Een punt van de kaart waar de functie 0 geeft.", "A point on the map where the function gives 0."),
        ("kritieke lijn", "critical line", "De lijn waar het reële deel van het getal gelijk is aan ½. De Riemann-hypothese zegt dat alle bijzondere nulpunten daarop liggen.",
         "The line where the real part of the number equals ½. The Riemann hypothesis says all the special zeros lie on it."),
        ("triviale nulpunten", "trivial zeros", "De saaie nulpunten −2, −4, −6, …, die al lang begrepen zijn en buiten de claim vallen.", "The dull zeros −2, −4, −6, … that have long been understood and fall outside the claim."),
        ("functionaalvergelijking", "functional equation", "Een symmetrie die het punt <i>s</i> en zijn spiegelbeeld 1 − <i>s</i> aan elkaar koppelt (les 1.2).", "A symmetry that links the point <i>s</i> and its mirror image 1 − <i>s</i> (lesson 1.2)."),
        ("Dirichlet-karakter", "Dirichlet character", "Een hulpmiddel dat de priemgetallen in een rekenkundige rij uitkiest, zoals die eindigend op 7. Elk karakter heeft zijn eigen L-functie.", "A tool that picks out the primes in an arithmetic progression, such as those ending in 7. Each character has its own L-function."),
        ("L-functie", "L-function", "De verwante functie bij een Dirichlet-karakter, met haar eigen nulpunten. De zèta-functie is het eenvoudigste geval.", "The related function for a Dirichlet character, with its own zeros. The zeta function is the simplest case."),
        ("GRH", "GRH", "De gegeneraliseerde Riemann-hypothese: dezelfde claim voor alle L-functies van Dirichlet-karakters.", "The generalised Riemann hypothesis: the same claim for all L-functions of Dirichlet characters."),
        ("restfout", "remainder (error)", "Een priemsom min haar verwachte waarde (les 1.3).", "A prime sum minus its expected value (lesson 1.3)."),
        ("sandwich", "sandwich", "Het beeld voor het bewijs: één getal wordt tussen een plafond en een vloer geklemd (les 1.4).", "The picture for the proof: one number is squeezed between a ceiling and a floor (lesson 1.4)."),
        ("Lean", "Lean", "Een programma dat bewijzen stap voor stap nakijkt (les 2.1).", "A program that checks proofs step by step (lesson 2.1)."),
        ("kernel", "kernel", "Het kleine deel van Lean dat de regels toepast en dus vertrouwd moet worden (les 2.1).", "The small part of Lean that applies the rules and so has to be trusted (lesson 2.1)."),
        ("Mathlib", "Mathlib", "De grote gemeenschapsbibliotheek van Lean. Daar staan de definities van ζ en van de L-functies in.", "Lean's large community library. It holds the definitions of ζ and of the L-functions."),
        ("axioma", "axiom", "Een aangenomen feit zonder bewijs. Het bewijs gebruikt alleen de drie standaardaxioma's van Lean (les 2.2).", "An assumed fact without proof. The proof uses only Lean's three standard axioms (lesson 2.2)."),
        ("sorry", "sorry", "Een plek in Lean-tekst waar het bewijs nog ontbreekt (les 2.1).", "A place in Lean text where the proof is still missing (lesson 2.1)."),
        ("commit (pin)", "commit (pin)", "Een exacte versie van een bestandenverzameling. Alle lessen verwijzen naar commit <code>72fead1</code>, zodat iedereen hetzelfde leest.", "An exact version of a set of files. All lessons refer to commit <code>72fead1</code> so everyone reads the same thing."),
        ("theta-lift", "theta lift", "Een constructie die uit een vorm op het ene object een vorm op een ander object maakt. Wat dat precies is, komt in een latere les (les 1.4).", "A construction that makes a form on one object from a form on another. What exactly that is comes in a later lesson (lesson 1.4)."),
        ("covolume", "covolume", "Een soort inhoud van een familie vormen (les 1.4 en 3.2).", "A kind of volume of a family of forms (lessons 1.4 and 3.2)."),
        ("p-adische grootte", "p-adic size", "Een manier om de grootte van een getal te meten voor een priemgetal <i>p</i>: hoe vaker <i>p</i> erin zit, hoe kleiner (les 3.4).", "A way to measure the size of a number for a prime <i>p</i>: the more often <i>p</i> occurs in it, the smaller (lesson 3.4)."),
        ("productformule", "product formula", "De logaritmen van de gewone en alle p-adische groottes van een breuk tellen op tot 0 (les 3.4).", "The logarithms of the ordinary and all p-adic sizes of a fraction add up to 0 (lesson 3.4)."),
        ("hoogte", "height", "Een gezamenlijke maat voor de grootte van een familie getallen, over alle plaatsen tegelijk (les 3.4).", "A joint measure of the size of a family of numbers, over all places at once (lesson 3.4)."),
        ("kolom en rij", "column and row", "In de bron: kolommen zijn algebra\u00efsche vormen op een definiete groep (de kleine kant), rijen zijn goede vormen op een onbepaalde groep (het doel). Les 3.5.", "In the source: columns are algebraic forms on a definite group (the small side), rows are good forms on an indefinite group (the target). Lesson 3.5."),
        ("keten van liften", "chain of lifts", "Het bewijs past een theta-lift <i>m</i> keer achter elkaar toe, met <i>m</i> ongeveer \u221a<i>x</i>. Les 3.5.", "The proof applies a theta lift <i>m</i> times in a row, with <i>m</i> about \u221a<i>x</i>. Lesson 3.5."),
        ("seesaw-identiteit", "seesaw identity", "Dezelfde keten van liften kun je langs twee kanten berekenen, tot op een vaste constante. Les 3.5.", "The same chain of lifts can be computed from two sides, up to a fixed constant. Lesson 3.5."),
        ("twist", "twist", "Een vermenigvuldiging met een karakter, een soort kleurcode op de getallen. In het bewijs is er voor elke vergelijking met de l-adische getallen een twist nodig (les 4.1).", "A multiplication by a character, a kind of colour code on the numbers. In the proof there is a twist needed for every comparison with the l-adic numbers (lesson 4.1)."),
        ("congruentie", "congruence", "Twee getallen zijn congruent modulo <i>m</i> als hun verschil een veelvoud van <i>m</i> is (les 4.1).", "Two numbers are congruent modulo <i>m</i> if their difference is a multiple of <i>m</i> (lesson 4.1)."),
        ("Selmer-groep", "Selmer group", "Een groep klassen uit de Galois-cohomologie die aan lokale voorwaarden voldoen. De noemers van projecties geven zulke klassen; korte Selmer-groepen laten weinig ruimte voor grote noemers (les 4.1, mijn lezing).", "A group of Galois cohomology classes that satisfy local conditions. The denominators of projections give such classes; short Selmer groups leave little room for large denominators (lesson 4.1, my reading)."),
        ("Hodge\u2013Tate-gewicht (jump)", "Hodge\u2013Tate weight (jump)", "In de bron een \u2018sprong\u2019: een geheel getal dat bij een rooster hoort (les 4.2).", "In the source a \u2018jump\u2019: an integer that belongs to a lattice (lesson 4.2)."),
        ("kristallijn", "crystalline", "Een eigenschap van Galois-representaties; de klassen waar het in blok 4 om gaat zijn kristallijn (les 4.2).", "A property of Galois representations; the classes of interest in block 4 are crystalline (lesson 4.2)."),
        ("Kisin-module", "Kisin module", "Een algebra\u00efsch hulpmiddel om kristallijne roosters te beschrijven; volgens de bron een bekend resultaat (les 4.2).", "An algebraic tool for describing crystalline lattices; a known result according to the source (lesson 4.2)."),
        ("stelling (theorem, lemma)", "theorem, lemma", "In Lean een uitspraak met een bewijs. Een lemma is een kleinere stelling die voor een grotere dient (les 5.1).", "In Lean a statement with a proof. A lemma is a smaller theorem that serves a bigger one (lesson 5.1)."),
        ("tactiek", "tactic", "Een kant-en-klare werkwijze waarmee Lean zelf een bewijs bouwt, zoals <code>refine</code>, <code>exact</code> of <code>grind</code>. De kernel controleert wat ze bouwen (les 5.1).", "A ready-made method with which Lean builds a proof itself, such as <code>refine</code>, <code>exact</code> or <code>grind</code>. The kernel checks what they build (lesson 5.1)."),
        ("docstring", "docstring", "Uitleg voor mensen tussen <code>/-- \u2026 -/</code> boven een stelling. Lean controleert die tekst niet (les 5.1).", "Explanation for humans between <code>/-- \u2026 -/</code> above a theorem. Lean does not check that text (lesson 5.1)."),
        ("Lib en New", "Lib and New", "De twee mappen van de bron: <code>Lib</code> is achtergrond die Mathlib mist, <code>New</code> is het eigenlijke argument (les 5.2).", "The two folders of the source: <code>Lib</code> is background that Mathlib lacks, <code>New</code> is the argument itself (lesson 5.2)."),
        ("Known result", "Known result", "Boven een stelling: een verwijzing naar een gepubliceerde stelling die in Lean ook een eigen bewijs heeft (les 2.5 en 5.2).", "Above a theorem: a reference to a published theorem that also has its own proof in Lean (lessons 2.5 and 5.2)."),
        ("catalogus", "catalogue", "De lijst van riemann-rev met alle achtergrondverklaringen die het argument gebruikt, ingedeeld naar soort (les 5.2).", "riemann-rev's list of all background declarations the argument uses, classified by kind (lesson 5.2)."),
        ("methode van Ribet", "Ribet's method", "Een methode om Hecke-elementen te maken die congruenties tussen vormen controleren; het bewijs gebruikt een variant met gebonden hulppriemgetallen (les 4.3, volgens de bron).", "A method to make Hecke elements that control congruences between forms; the proof uses a variant with tied auxiliary primes (lesson 4.3, according to the source)."),
        ("Taylor\u2013Wiles-priemgetal", "Taylor\u2013Wiles prime", "Een hulppriemgetal dat zo gekozen wordt dat een extra voorwaarde de Selmer-groepen verkleint. Het bewijs kiest ze trapsgewijs ('driehoekig') om de even klassen te verwijderen (les 4.3).", "An auxiliary prime chosen so that an extra condition shrinks the Selmer groups. The proof chooses them step by step ('triangular') to remove the even classes (lesson 4.3)."),
        ("laag", "layer", "Op de lagenpagina van riemann-rev is laag 0 de Riemann-hypothese en bevat elke volgende laag de resultaten die de laag erboven gebruikt; er zijn 17 lagen (les 5.3).", "On riemann-rev's layers page layer 0 is the Riemann hypothesis and each next layer holds the results used by the layer above; there are 17 layers (lesson 5.3)."),
        ("vorm", "form", "Een wiskundig object waarop men kan rekenen. Voor rijen en kolommen: les 3.5. Verder legt deze cursus het nog niet uit.", "A mathematical object one can compute with. For rows and columns: lesson 3.5. Beyond that this course does not explain it yet."),
    ]
    rows = "".join('<tr><td><b>%s</b></td><td>%s</td></tr>' % (N(a, b), N(c, d)) for a, b, c, d in E)
    return u"""<!DOCTYPE html>
<html lang="nl" data-lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Woordenlijst</title><link rel="stylesheet" href="style.css"><script src="lang.js"></script></head>
<body><div class="topbar"><div class="brand"><a href="index.html" style="color:inherit">RIEMANN<span class="dot">·</span>CURSUS</a></div>
<div class="langswitch"><button data-lang="nl">NL</button><button data-lang="en">EN</button></div></div>
<div class="wrap"><div class="lesson-header"><div class="crumbs"><a href="index.html">%s</a> › <b>%s</b></div>
<h1 class="nl">Woordenlijst</h1><h1 class="en">Glossary</h1>
<p class="lead nl">De woorden uit de lessen, kort uitgelegd. Alleen wat in de lessen zelf al staat; de rest volgt in latere lessen.</p>
<p class="lead en">The words from the lessons, briefly explained. Only what is already in the lessons themselves; the rest follows in later lessons.</p></div>
<div class="subject"><table class="nice">%s</table></div>
<p class="src">%s</p>
<div class="lesson-nav"><a href="index.html">← %s</a><span></span></div></div></body></html>
""" % (N("Cursus", "Course"), N("Woordenlijst", "Glossary"), rows,
       N("Fout gevonden of iets onduidelijk? <a href=\"https://github.com/martiendejong/riemann_course/issues\">Meld het als issue</a>.", "Found a mistake or something unclear? <a href=\"https://github.com/martiendejong/riemann_course/issues\">Report it as an issue</a>."),
       N("Index", "Index"))
