# -*- coding: utf-8 -*-
"""Block 5, lesson 5.5: the proof in numbers. Figures: my own text-level counts in grh-compact at the pinned commit
(2026-12-15; scripts kept outside this repository), the README of the compact edition (build time, memory, 'written to be short'),
and riemann-rev's README (sizes of the three editions). Nothing was compiled."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    GC = GH[:-len("src/")]
    STATUS5 = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. De tellingen in deze les heb ik zelf gemaakt met een tekstanalyse van de gepinde bron (commit <code>72fead1</code>). Mijn totaal van 76 149 coderegels komt overeen met wat de README van de editie opgeeft; de rest is niet door anderen nageteld. Niets is gecompileerd. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. I made the counts in this lesson myself with a text analysis of the pinned source (commit <code>72fead1</code>). My total of 76,149 lines of code matches what the edition's README states; the rest has not been recounted by others. Nothing was compiled. No mathematician has read this.")))

    def src(a, b, *args):
        return '<p class="src">%s</p>' % N(a % args, b % args)

    def bar(label, pct, colour, text):
        return ('<div style="display:flex;align-items:center;gap:.6em;margin:3px 0"><span style="width:17em;font-size:.85em">%s</span>'
                '<span style="display:inline-block;height:.95em;background:%s;width:%.1f%%"></span><span style="font-size:.85em">%s</span></div>'
                % (label, colour, pct, text))

    b = ""
    b += subject(1, "Drie versies van hetzelfde bewijs", "Three versions of the same proof",
        P("Er bestaan drie Lean-versies die dezelfde vijf stellingen bewijzen. De eerste is de inzending van 20 november; de andere twee zijn herschrijvingen van 25 november.",
          "There are three Lean versions that prove the same five theorems. The first is the submission of 20 November; the other two are rewrites of 25 November.")
        + '<table class="nice"><tr><th>%s</th><th>%s</th><th>%s</th></tr><tr><td>%s</td><td>175 187</td><td>17 374 215 %s</td></tr><tr><td>%s</td><td>803</td><td>299 902 %s</td></tr><tr><td>%s</td><td>794</td><td>76 149 %s</td></tr></table>' % (
            N("Versie", "Version"), N("Bestanden", "Files"), N("Omvang", "Size"),
            N("de inzending", "the submission"), N("regels", "lines"),
            N("de leesbare editie", "the readable edition"), N("coderegels", "lines of code"),
            N("de compacte editie (deze cursus)", "the compact edition (this course)"), N("coderegels", "lines of code"))
        + P("Volgens riemann-rev is de compacte editie in regels 154 keer korter dan de inzending. Van leesbaar naar compact is het nog eens een factor 3,9. Ongeveer de helft daarvan komt uit minder stellingen (23 841 declaraties werden er 10 951), de andere helft uit kortere stellingen.",
            "According to riemann-rev the compact edition is 154 times shorter in lines than the submission. From readable to compact it is another factor of 3.9. About half of that comes from fewer theorems (23,841 declarations became 10,951), the other half from shorter ones.")
        + src('<a href="https://github.com/nasqret/riemann-rev#readme">README van riemann-rev</a> · eigen telling van beide edities', '<a href="https://github.com/nasqret/riemann-rev#readme">riemann-rev README</a> · own count of both editions'))
    b += subject(2, "Hoe lang zou je erover lezen?", "How long would reading it take?",
        P("De compacte editie telt 76 149 regels code. Stel dat je er elke dag een vast aantal echt doorwerkt:",
          "The compact edition has 76,149 lines of code. Suppose you really work through a fixed number each day:")
        + """<div class="figure"><div class="controls"><label>%s <input id="rd" type="range" min="20" max="1000" step="20" value="100" oninput="rdt()"> <b id="rdv">100</b></label></div>
        <p id="rdo" class="caption"></p></div>""" % N("regels per dag:", "lines per day:")
        + P("En dat zijn dichte regels: gemiddeld 77 tekens, bij een maximum van 100. De README zegt het zelf: ‘The proofs are written to be short, not to be easy to read.’",
            "And those are dense lines: 77 characters on average, with a maximum of 100. The README says it itself: ‘The proofs are written to be short, not to be easy to read.’")
        + src('<a href="%sREADME.md">README van de compacte editie</a>', '<a href="%sREADME.md">README of the compact edition</a>', GC))
    b += subject(3, "Veel korte stellingen, een paar lange", "Many short theorems, a few long ones",
        P("De editie bevat ongeveer 7 100 lemma's en stellingen. De helft is <b>hoogstens 3 regels</b> lang en twee derde hoogstens 5. Maar de 679 lemma's van meer dan 20 regels bevatten samen de helft van alle bewijsregels. De langste is 155 regels (<code>ribet_first_order</code>, uit les 4.3).",
          "The edition holds about 7,100 lemmas and theorems. Half of them are <b>at most 3 lines</b> long and two thirds at most 5. But the 679 lemmas of more than 20 lines together hold half of all proof lines. The longest is 155 lines (<code>ribet_first_order</code>, from lesson 4.3).")
        + P("Dat het zo kort kan, komt door automatisering (les 5.1): de tactiek <code>simp</code> komt ruim 12 000 keer voor en <code>grind</code> ruim 2 600 keer. De prijs is rekentijd: de README noemt één tot twee uur bouwen op 12 processorkernen, met 24 GB geheugen.",
            "That it can be so short is due to automation (lesson 5.1): the tactic <code>simp</code> occurs over 12,000 times and <code>grind</code> over 2,600 times. The price is computing time: the README mentions one to two hours of building on 12 processor cores, with 24 GB of memory."))
    b += subject(4, "Waar de regels zitten", "Where the lines are",
        P("Twee derde van de code is achtergrond (<code>Lib</code>, 51 280 regels) en één derde is het eigenlijke argument (<code>New</code>, 24 914 regels). Hieronder staat per onderdeel hoeveel code <b>onbereikbaar wordt als je het weghaalt</b>. De percentages tellen niet op tot 100, omdat een grote gedeelde basis door alles wordt gebruikt.",
          "Two thirds of the code is background (<code>Lib</code>, 51,280 lines) and one third is the argument itself (<code>New</code>, 24,914 lines). Below is, per part, how much code <b>becomes unreachable if you remove it</b>. The percentages do not add up to 100, because a large shared base is used by everything.")
        + '<div class="figure">%s%s%s%s%s%s</div>' % (
            bar(N("Galois-representaties (les 4.4)", "Galois representations (lesson 4.4)"), 23.1 * 3, "#a74", N("23,1 %", "23.1%")),
            bar(N("stelling B (les 3.3)", "theorem B (lesson 3.3)"), 11.6 * 3, "#49a", N("11,6 %", "11.6%")),
            bar(N("stelling C, de kern (les 3.4)", "theorem C, the core (lesson 3.4)"), 11.0 * 3, "#49a", N("11,0 %", "11.0%")),
            bar(N("stelling A (les 3.5)", "theorem A (lesson 3.5)"), 9.7 * 3, "#49a", N("9,7 %", "9.7%")),
            bar(N("de twists (lessen 4.1 tot 4.3)", "the twists (lessons 4.1 to 4.3)"), 9.3 * 3, "#49a", N("9,3 %", "9.3%")),
            bar(N("de analytische top (blok 1)", "the analytic top (block 1)"), 1.6 * 3, "#4a9", N("1,6 %", "1.6%")))
        + P("De top, waar de Riemann-hypothese zelf uit volgt, is dus het kleinste onderdeel. Het werk zit in de diepte.",
            "So the top, from which the Riemann hypothesis itself follows, is the smallest part. The work is in the depth.")
        + P("Geteld op het niveau van bestanden (welk bestand leest welk bestand). Een telling per stelling kan alleen met Lean zelf.", "Counted at the level of files (which file reads which file). A count per theorem can only be done with Lean itself.", "caption"))
    b += subject(5, "Is er nog iets overbodigs?", "Is anything superfluous?",
        P("Ik heb gezocht naar code die weg zou kunnen. De uitkomst: alle 794 bestanden worden gebruikt; er is één lemma van twee regels waarvan de naam nergens anders voorkomt; er zijn geen twee lemma's met dezelfde uitspraak en geen herhaalde bewijsstukken. Het bewijs is dus al tot op het bot ingekort.",
          "I searched for code that could go. The result: all 794 files are used; there is one lemma of two lines whose name occurs nowhere else; there are no two lemmas with the same statement and no repeated proof fragments. So the proof has already been trimmed to the bone.")
        + P("Kort is hier niet hetzelfde als eenvoudig. Het bewijs is kort <i>opgeschreven</i>, maar het steunt op klassenlichamentheorie, Galois-representaties en p-adische Hodge-theorie, en het vraagt uren rekentijd om te controleren.",
            "Short is not the same as simple here. The proof is <i>written</i> short, but it rests on class field theory, Galois representations and p-adic Hodge theory, and it takes hours of computing to check.")
        + P("De zoektocht naar ongebruikte namen is een ondergrens: een korte naam die elders toevallig voorkomt, telt als gebruikt.", "The search for unused names is a lower bound: a short name that happens to occur elsewhere counts as used.", "caption"))
    b += subject(6, "Hoeveel hiervan behandelt deze cursus?", "How much of this does the course cover?",
        P("Eerlijk antwoord: <b>weinig, gemeten in regels</b>. Op 16 december 2026 heb ik geteld wat de lessen aanhalen:",
          "Honest answer: <b>little, measured in lines</b>. On 16 December 2026 I counted what the lessons cite:")
        + '<table class="nice"><tr><th>%s</th><th>%s</th></tr><tr><td>%s</td><td>%s</td></tr><tr><td>%s</td><td>%s</td></tr><tr><td>%s</td><td>%s</td></tr><tr><td>%s</td><td>%s</td></tr></table>' % (
            N("Maat", "Measure"), N("Uitkomst", "Result"),
            N("bronbestanden waar een les naar linkt", "source files a lesson links to"), N("31 van de 794 (3,9 %); daarin staat 5,2 % van de code", "31 of 794 (3.9%); they hold 5.2% of the code"),
            N("stellingen en definities die een les bij naam noemt", "theorems and definitions a lesson names"), N("27 van de 10 951 (0,25 %); samen 0,6 % van de code", "27 of 10,951 (0.25%); together 0.6% of the code"),
            N("mappen waarvan minstens één bestand voorkomt", "folders of which at least one file occurs"), N("14 van de 38", "14 of 38"),
            N("bewijzen die ik stap voor stap heb gevolgd", "proofs I followed step by step"), N("een handvol korte, ruim onder 1 %", "a handful of short ones, well under 1%"))
        + P("Maar regels zijn hier een scheve maat. De cursus volgt de <b>ruggengraat</b>: de hele keten van de Riemann-hypothese naar beneden (les 5.3 koppelt alle 17 lagen van de diepste keten aan een les), en van elk groot onderdeel staat de uitspraak en de rol erin. Wat ontbreekt is de <b>binnenkant</b>: waarom de bewijzen kloppen. Dat is 99 procent van de regels, en dat deel heeft nog geen mens gelezen.",
            "But lines are a skewed measure here. The course follows the <b>spine</b>: the whole chain from the Riemann hypothesis downward (lesson 5.3 links all 17 layers of the deepest chain to a lesson), and for every large part its statement and role are in it. What is missing is the <b>inside</b>: why the proofs are right. That is 99 per cent of the lines, and no human has read that part yet.")
        + P("Geteld met <code>tools/coverage.py</code> in de repository van deze cursus. Een bestand aanhalen of een stelling noemen is niet hetzelfde als haar bewijs uitleggen.", "Counted with <code>tools/coverage.py</code> in this course's repository. Citing a file or naming a theorem is not the same as explaining its proof.", "caption"))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Hoeveel coderegels heeft de compacte editie?", "How many lines of code does the compact edition have?", "b",
         [("ongeveer 17 miljoen", "about 17 million"), ("ongeveer 76 000", "about 76,000"), ("ongeveer 800", "about 800")]),
        ("Welk onderdeel is het kleinst?", "Which part is the smallest?", "c",
         [("de Galois-representaties", "the Galois representations"), ("stelling B", "theorem B"), ("de analytische top, waar de Riemann-hypothese uit volgt", "the analytic top, from which the Riemann hypothesis follows")]),
        ("Wat is de prijs van zo'n kort opgeschreven bewijs?", "What is the price of such a briefly written proof?", "a",
         [("veel rekentijd en minder leesbaarheid", "a lot of computing time and less readability"), ("meer axioma's", "more axioms"), ("geen", "none")])]))
    js = """function rdt(){var r=parseInt(document.getElementById('rd').value,10),n=76149,d=Math.ceil(n/r);document.getElementById('rdv').textContent=r;
var y=(d/365).toFixed(1).replace('.',',');var ye=(d/365).toFixed(1);
document.getElementById('rdo').innerHTML='<span class="nl">'+d+' dagen, dat is ongeveer '+y+' jaar zonder vrije dag.</span><span class="en">'+d+' days, that is about '+ye+' years without a day off.</span>';}
document.addEventListener('DOMContentLoaded',rdt);"""
    L["l5-5"] = page("5.5", "l5-4.html", None,
        ("Het bewijs in cijfers", "The proof in numbers"),
        ("Hoe groot het bewijs is, waar de regels zitten, en waarom kort niet hetzelfde is als eenvoudig.", "How large the proof is, where the lines are, and why short is not the same as simple."),
        b, js, end=("Einde van wat tot nu toe geschreven is", "End of what has been written so far"), status=STATUS5)
    return L
