# -*- coding: utf-8 -*-
"""The proof in a few sentences, with more detail on demand (asked for by the first human reader, 2026-12-16).
Three levels: a sentence, a paragraph that opens under it, and links to the lessons.
fragment() is shown at the top of the index; build() is the same content as a page of its own (kort.html).
Every sentence describes what the Lean proof does, as read in the pinned source or as reported; none of them says
that the Riemann hypothesis is proved."""

# (sentence nl, sentence en, detail nl, detail en, [(href, label nl, label en), ...])
STEPS = [
    ("De Riemann-hypothese zegt dat alle belangrijke nulpunten van de zèta-functie op één lijn liggen. Het bewijs laat zien dat er <b>rechts van die lijn geen nulpunt</b> ligt, voor een hele familie verwante functies tegelijk.",
     "The Riemann hypothesis says that all important zeros of the zeta function lie on one line. The proof shows that there is <b>no zero to the right of that line</b>, for a whole family of related functions at once.",
     "Links van de lijn hoeft niet apart: een bekende symmetrie spiegelt een nulpunt links naar een nulpunt rechts. De familie bestaat uit de Dirichlet-L-functies; de zèta-functie is er één van. In de Lean-tekst is dit de stelling <code>New.grh</code>, en de uitspraak van de Riemann-hypothese zelf is die van de bibliotheek Mathlib, niet van de makers van het bewijs.",
     "The left of the line needs no separate treatment: a known symmetry mirrors a zero on the left to a zero on the right. The family consists of the Dirichlet L-functions; the zeta function is one of them. In the Lean text this is the theorem <code>New.grh</code>, and the statement of the Riemann hypothesis itself is the one from the library Mathlib, not one by the makers of the proof.",
     [("l1-1.html", "les 1.1: waar gaat het over", "lesson 1.1: what is this about"), ("l1-2.html", "les 1.2: één stelling doet het zware werk", "lesson 1.2: one theorem does the heavy work")]),
    ("Dat volgt zodra één bepaalde <b>som over priemgetallen</b> niet te groot uitvalt. Een bovengrens is daarvoor genoeg.",
     "That follows as soon as one particular <b>sum over primes</b> does not come out too large. An upper bound is enough for that.",
     "Nulpunten en priemgetallen zijn twee kanten van dezelfde boekhouding: een nulpunt rechts van de lijn zou de som zichtbaar te groot maken. Dat één kant genoeg is, komt door een oud lemma van Landau. De grens moet wel gelden voor elk priemgetal uit een vaste klasse; het bewijs kiest daaruit telkens een geschikt priemgetal.",
     "Zeros and primes are two sides of the same bookkeeping: a zero to the right of the line would make the sum visibly too large. That one side is enough is due to an old lemma of Landau. The bound does have to hold for every prime in a fixed class; the proof picks a suitable prime from it each time.",
     [("l1-3.html", "les 1.3: van priemgetallen naar nulpunten", "lesson 1.3: from primes to zeros"), ("l2-5.html", "les 2.5: waarop leunt het bewijs", "lesson 2.5: what the proof leans on")]),
    ("Die bovengrens komt uit <b>één getal dat van twee kanten wordt ingeklemd</b>: het is klein, en het kan niet te klein zijn.",
     "That upper bound comes from <b>one number that is squeezed from two sides</b>: it is small, and it cannot be too small.",
     "Het getal is het volume van een familie wiskundige objecten die ‘vormen’ heten. Klein is het door twee stellingen: er zijn korte vormen (A) en het zijn er genoeg (B). Niet te klein is het door een derde (C): het getal is bijna geheel en niet nul, en zoiets kan niet klein zijn. Dat laatste is hetzelfde idee als ‘een positief geheel getal is minstens 1’. Les 6.1 laat dat idee zien in een bewijs van één bladzijde dat je zelf kunt narekenen.",
     "The number is the volume of a family of mathematical objects called ‘forms’. It is small because of two theorems: there are short forms (A) and there are enough of them (B). It is not too small because of a third (C): the number is almost integral and not zero, and such a thing cannot be small. The latter is the same idea as ‘a positive integer is at least 1’. Lesson 6.1 shows that idea in a one-page proof you can check yourself.",
     [("l1-4.html", "les 1.4: de sandwich", "lesson 1.4: the sandwich"), ("l6-1.html", "les 6.1: het idee in het klein", "lesson 6.1: the idea in miniature"), ("l3-3.html", "les 3.3: A, B en C zoals ze er staan", "lesson 3.3: A, B and C as stated")]),
    ("In plafond en vloer zit dezelfde grote hoofdterm. Die <b>valt weg</b>, en wat overblijft is de priemsom.",
     "Ceiling and floor contain the same large main term. It <b>cancels</b>, and what remains is the prime sum.",
     "De rekening is 25 regels lang: zet plafond en vloer naast elkaar, deel, en de hoofdterm verdwijnt. Wat overblijft is een ongelijkheid voor het aantal stappen maal de priemsom. Dit wegvallen is geen cirkelredenering: de twee kanten komen uit aparte stellingen.",
     "The calculation is 25 lines long: put ceiling and floor side by side, divide, and the main term disappears. What remains is an inequality for the number of steps times the prime sum. This cancelling is not a circular argument: the two sides come from separate theorems.",
     [("l3-10.html", "les 3.10: die rekening regel voor regel", "lesson 3.10: that calculation line by line"), ("l3-2.html", "les 3.2: de spil van het bewijs", "lesson 3.2: the spine of the proof"), ("l2-4.html", "les 2.4: is er een cirkelredenering", "lesson 2.4: is there a circular argument")]),
    ("Het inklemmen gebeurt in een keten van ongeveer <b>√x stappen</b>. Delen door dat aantal geeft precies de nauwkeurigheid die de hypothese vraagt.",
     "The squeezing happens in a chain of about <b>√x steps</b>. Dividing by that number gives exactly the precision the hypothesis asks for.",
     "De Riemann-hypothese komt overeen met een fout van ongeveer 1 gedeeld door de wortel van <i>x</i>. In het bewijs komt die wortel van het aantal stappen in de keten (elke stap is een ‘theta-lift’): dat aantal ligt tussen √<i>x</i> en 2√<i>x</i>, en de Lean-tekst zegt het in één regel: de winst is 1 gedeeld door het aantal stappen.",
     "The Riemann hypothesis corresponds to an error of about 1 divided by the square root of <i>x</i>. In the proof that square root comes from the number of steps in the chain (each step is a ‘theta lift’): that number lies between √<i>x</i> and 2√<i>x</i>, and the Lean text says it in one line: the saving is 1 divided by the number of steps.",
     [("l3-9.html", "les 3.9: van de ongelijkheid naar de priemsom", "lesson 3.9: from the inequality to the prime sum"), ("l3-5.html", "les 3.5: de keten van liften", "lesson 3.5: the chain of lifts")]),
    ("Daarmee is de afleiding rond, maar onder drie beloften: de stellingen A, B en C uit zin 3. <b>Die drie bewijzen is bijna het hele bewijs.</b>",
     "With that the derivation is complete, but under three promises: theorems A, B and C from sentence 3. <b>Proving those three is nearly all of the proof.</b>",
     "De zinnen 1 tot 5 zijn in mijn telling nog geen 2 procent van de 76 000 regels code. De rest: stelling C met de twists en de Galois-representaties eronder ongeveer 43 procent, stelling B 12 procent, stelling A 10 procent, en ongeveer 34 procent gedeelde onderbouw. Het zwaarst is aantonen dat de vormen ‘bijna geheel’ zijn, bij elk priemgetal apart; dat is wat stelling C nodig heeft.",
     "Sentences 1 to 5 are under 2 per cent of the 76,000 lines of code in my count. The rest: theorem C with the twists and the Galois representations underneath about 43 per cent, theorem B 12 per cent, theorem A 10 per cent, and about 34 per cent shared groundwork. The heaviest part is showing that the forms are ‘almost integral’, at each prime separately; that is what theorem C needs.",
     [("kaart.html", "de kaart: het bewijs in zes delen", "the map: the proof in six parts"), ("l3-7.html", "les 3.7: het idee achter A", "lesson 3.7: the idea behind A"), ("l3-6.html", "les 3.6: het idee achter B", "lesson 3.6: the idea behind B"), ("l3-8.html", "les 3.8: het idee achter C", "lesson 3.8: the idea behind C"), ("l4-1.html", "blok 4: wat onder C ligt", "block 4: what lies under C")]),
    ("Hoe zeker is dit? <b>Het programma Lean accepteert het bewijs</b>; of wiskundigen het begrijpen en onderschrijven is nog open.",
     "How certain is this? <b>The program Lean accepts the proof</b>; whether mathematicians understand and endorse it is still open.",
     "Lean controleert elke stap mechanisch, en anderen melden dat ze die controle onafhankelijk hebben herhaald. Dat zegt niets over of mensen het argument begrijpen. Er bestaan uiteenzettingen door wiskundigen, maar geen tijdschrift of referent heeft het beoordeeld. Deze cursus is door AI geschreven en door geen wiskundige nagelezen.",
     "Lean checks every step mechanically, and others report having repeated that check independently. That says nothing about whether people understand the argument. Expositions by mathematicians exist, but no journal or referee has assessed it. This course is written by AI and has not been read by a mathematician.",
     [("l2-1.html", "les 2.1: wat betekent ‘Lean heeft het gecontroleerd’", "lesson 2.1: what ‘Lean checked it’ means"), ("l2-7.html", "les 2.7: zelf controleren in vijf treden", "lesson 2.7: checking it yourself in five rungs"), ("l5-4.html", "les 5.4: wat er bestaat", "lesson 5.4: what exists")]),
]

ONE = ("Het bewijs klemt één getal in tussen een plafond en een vloer; dat getal komt uit een keten van ongeveer √x stappen. Wat daarbij overblijft is een grens voor een som over priemgetallen, en die grens sluit nulpunten naast de lijn uit.",
       "The proof squeezes one number between a ceiling and a floor; that number comes from a chain of about √x steps. What remains is a bound for a sum over primes, and that bound excludes zeros beside the line.")

CSS = ('<style>.kort details{border-top:1px solid rgba(128,128,128,.3);padding:.55em 0}.kort summary{cursor:pointer;list-style-position:outside;margin-left:1.2em}'
       '.kort details p{margin:.5em 0 .3em 1.2em}.kort .more a{margin-right:1em;white-space:nowrap}</style>')


def fragment(N, P):
    out = [CSS, '<div class="subject kort"><h2>', N("Het bewijs in zeven zinnen", "The proof in seven sentences"), '</h2>',
           '<p>', N("<b>In één zin:</b> ", "<b>In one sentence:</b> "), N(*ONE), '</p>',
           '<p class="caption">', N("De zeven zinnen vormen een keten: elke zin vervangt de vraag door een volgende vraag. Eerst alleen de rechterkant; die volgt uit een grens voor een priemsom; die grens volgt uit het inklemmen; enzovoort. Klik op een zin voor een alinea uitleg, en ga daaronder stap voor stap dieper.", "The seven sentences form a chain: each sentence replaces the question by a next question. First only the right-hand side; that follows from a bound for a prime sum; that bound follows from the squeezing; and so on. Click a sentence for a paragraph of explanation, and go deeper step by step below it."), '</p>']
    for i, (sn, se, dn, de, links) in enumerate(STEPS, 1):
        more = " ".join('<a href="%s">%s</a>' % (h, N(a, b)) for h, a, b in links)
        out += ['<details><summary><b>%d.</b> ' % i, N(sn, se), '</summary><p>', N(dn, de), '</p><p class="more"><a href="k%d.html"><b>' % i, N("Stap voor stap, met de plek in de Lean-bron →", "Step by step, with the place in the Lean source →"), '</b></a></p><p class="more">', N("Lessen: ", "Lessons: "), more, '</p></details>']
    out += ['<p class="caption">', N("Deze zinnen beschrijven wat het Lean-bewijs doet. Ze zeggen niet dat de Riemann-hypothese bewezen is. Door AI geschreven, door geen wiskundige nagelezen.",
                                   "These sentences describe what the Lean proof does. They do not say that the Riemann hypothesis is proved. Written by AI, not read by a mathematician."), '</p></div>']
    return "".join(out)


def build(N, P):
    return u"""<!DOCTYPE html>
<html lang="nl" data-lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Het bewijs in het kort</title><link rel="stylesheet" href="style.css"><script src="lang.js"></script></head>
<body><div class="topbar"><div class="brand"><a href="index.html" style="color:inherit">RIEMANN<span class="dot">·</span>CURSUS</a></div>
<div class="langswitch"><button data-lang="nl">NL</button><button data-lang="en">EN</button></div></div>
<div class="wrap"><div class="lesson-header"><div class="crumbs"><a href="index.html">""" + N("Cursus", "Course") + u"""</a> › <b>""" + N("In het kort", "In brief") + u"""</b></div>
<h1 class="nl">Het bewijs in het kort</h1><h1 class="en">The proof in brief</h1>
<p class="lead nl">Eerst een paar zinnen. Meer detail als je erom vraagt.</p>
<p class="lead en">A few sentences first. More detail when you ask for it.</p></div>
""" + fragment(N, P) + u"""
<div class="lesson-nav"><a href="index.html">← """ + N("Cursus", "Course") + u"""</a><a href="kaart.html">""" + N("De kaart", "The map") + u""" →</a></div></div></body></html>
"""
