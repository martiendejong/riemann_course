# -*- coding: utf-8 -*-
"""Corrections log (correcties.html): what turned out wrong in this course and how it was corrected.
A practice taken over from the Collatz course of the same author, where retracted claims stay in the log.
Add new entries at the top of ENTRIES; never remove one."""

ENTRIES = [
    ("2026-12-16", "lessen 1.1 tot 1.5, 5.4, 5.5 en 6.4", "lessons 1.1 to 1.5, 5.4, 5.5 and 6.4",
     "Op meerdere plekken stond dat geen wiskundige het argument heeft gelezen. Dat was overgenomen uit de stand van riemann-rev van eind november en is inmiddels te stellig: er bestaan uiteenzettingen door wiskundigen (W. D. Banks, arXiv 2612.09198; M. O. Rubinstein). Er staat nu wat ik wel kan onderbouwen: het argument is niet door referenten beoordeeld, en deze lessen zijn door geen mens gelezen.",
     "In several places it said that no mathematician has read the argument. That was taken over from the state of riemann-rev in late November and is by now too strong: expositions by mathematicians exist (W. D. Banks, arXiv 2612.09198; M. O. Rubinstein). It now says what I can support: the argument has not been refereed, and these lessons have been read by no human."),
    ("2026-12-16", "lessen 3.1 en 3.2", "lessons 3.1 and 3.2",
     "Drie aangehaalde Lean-regels weken af van de bron. In les 3.2 had ik bij <code>star_inequality</code> de argumenten <code>{P} {D : Data P}</code> weggelaten en in de keten van ongelijkheden de tekens verfraaid; in les 3.1 stond een spatie te veel. Ze staan er nu letterlijk, en bij de ingekorte definitie in les 3.1 staat dat ze ingekort is. Gevonden door alle aangehaalde regels automatisch naast de bron te leggen.",
     "Three quoted Lean lines deviated from the source. In lesson 3.2 I had dropped the arguments <code>{P} {D : Data P}</code> of <code>star_inequality</code> and prettified the symbols in the chain of inequalities; in lesson 3.1 there was one space too many. They are now verbatim, and the abridged definition in lesson 3.1 says that it is abridged. Found by automatically laying all quoted lines beside the source."),
    ("2026-12-15", "les 4.3 en het plan", "lesson 4.3 and the plan",
     "Ik had een aparte les over Iwasawa-theorie gepland, naar de zevenstappenroute van riemann-rev. Die route beschrijft het oorspronkelijke archief. In de compacte bron komt Iwasawa-theorie niet als stap voor; de les is geschrapt.",
     "I had planned a separate lesson on Iwasawa theory, after riemann-rev's seven-step route. That route describes the original archive. In the compact source Iwasawa theory does not occur as a step; the lesson was dropped."),
    ("2026-12-15", "les 1.5", "lesson 1.5",
     "De eerste versie koppelde de hoofdstukken V, VI en VII aan de stellingen A, B en C ‘volgens de titel’, zonder controle. Dat is nu nagekeken in het MANIFEST van riemann-rev en klopt.",
     "The first version linked chapters V, VI and VII to theorems A, B and C ‘by the title’, unchecked. That has now been checked in riemann-rev's MANIFEST and is right."),
    ("2026-12-15", "les 1.3", "lesson 1.3",
     "Bij het lemma van Landau stond het jaartal 1905. Dat jaartal had ik niet in de bron geverifieerd; het is weggehaald.",
     "The lemma of Landau carried the year 1905. I had not verified that year in the source; it was removed."),
    ("2026-12-15", "les 1.1", "lesson 1.1",
     "Er stond ‘niemand begrijpt nog waarom het waar is’. Dat is sterker dan ik kan weten. Er staat nu: er bestaat nog geen leesbaar bewijs dat een wiskundige heeft nagelezen.",
     "It said ‘nobody yet understands why it is true’. That is stronger than I can know. It now says: there is not yet a readable proof that a mathematician has checked."),
    ("2026-12-15", "les 1.1", "lesson 1.1",
     "In de figuur stonden de nulpunten −2, −4, −6 binnen de strook getekend. Ze horen links ervan. De figuur is aangepast.",
     "In the figure the zeros −2, −4, −6 were drawn inside the strip. They belong to the left of it. The figure was fixed."),
]


def build(N, P):
    rows = "".join('<tr><td style="white-space:nowrap">%s</td><td>%s</td><td>%s</td></tr>' % (d, N(wn, we), N(nl, en)) for d, wn, we, nl, en in ENTRIES)
    return u"""<!DOCTYPE html>
<html lang="nl" data-lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Correcties</title><link rel="stylesheet" href="style.css"><script src="lang.js"></script></head>
<body><div class="topbar"><div class="brand"><a href="index.html" style="color:inherit">RIEMANN<span class="dot">·</span>CURSUS</a></div>
<div class="langswitch"><button data-lang="nl">NL</button><button data-lang="en">EN</button></div></div>
<div class="wrap"><div class="lesson-header"><div class="crumbs"><a href="index.html">%s</a> › <b>%s</b></div>
<h1 class="nl">Correcties</h1><h1 class="en">Corrections</h1>
<p class="lead nl">Wat in deze cursus fout bleek en hoe het is hersteld. Een fout die is verbeterd, blijft hier staan.</p>
<p class="lead en">What turned out wrong in this course and how it was fixed. A mistake that has been corrected stays listed here.</p></div>
<div class="callout warn"><div class="title">%s</div>%s</div>
<div class="subject"><table class="nice"><tr><th>%s</th><th>%s</th><th>%s</th></tr>%s</table></div>
<p class="src">%s</p>
<div class="lesson-nav"><a href="index.html">← %s</a><span></span></div></div></body></html>
""" % (N("Cursus", "Course"), N("Correcties", "Corrections"),
       N("Waarom deze pagina", "Why this page"),
       P("Deze cursus is door een AI geschreven en door geen mens nagelezen. Alle correcties hieronder heeft de AI zelf gevonden, bij het narekenen tegen de bron. Dat zegt niets over fouten die nog niet gevonden zijn. De werkwijze komt uit de Collatz-cursus van dezelfde maker, waar ingetrokken beweringen in het logboek blijven staan.",
         "This course was written by an AI and read by no human. All corrections below were found by the AI itself, when checking against the source. That says nothing about mistakes not yet found. The practice comes from the Collatz course by the same author, where retracted claims stay in the log."),
       N("Datum", "Date"), N("Waar", "Where"), N("Wat er fout was en wat er nu staat", "What was wrong and what it says now"), rows,
       N("Zelf een fout gevonden? <a href=\"https://github.com/martiendejong/riemann_course/issues\">Meld het als issue</a>; ze komt dan in deze lijst.", "Found a mistake yourself? <a href=\"https://github.com/martiendejong/riemann_course/issues\">Report it as an issue</a>; it will then be added to this list."),
       N("Index", "Index"))
