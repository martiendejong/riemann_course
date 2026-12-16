# -*- coding: utf-8 -*-
"""Block 2, lesson 2.7: checking it yourself, in five rungs. A format taken from the verification protocol of the Collatz
course by the same author ('verify without trusting the AI', in increasing depth). Facts: README.md, scripts/PrintAxioms.lean,
Challenge.lean and comparator.json of grh-compact at the pinned commit (read as text). Rungs 0 to 2 were done by me; rungs 3 and 4
were not (no Lean on this machine) and are as stated by the edition's README."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    GC = GH[:-len("src/")]
    STATUS2 = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. De treden 0 tot en met 2 heb ik zelf uitgevoerd op de gepinde bron (commit <code>72fead1</code>). De treden 3 en 4 heb ik niet uitgevoerd: de tijden en het geheugen daar komen uit de README van de editie. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. I carried out rungs 0 to 2 myself on the pinned source (commit <code>72fead1</code>). I did not carry out rungs 3 and 4: the times and memory there come from the edition's README. No mathematician has read this.")))

    def rung(n, t_nl, t_en, time_nl, time_en, body):
        return ('<details class="faq-item"%s><summary>%s <span style="opacity:.7;font-weight:400">· %s</span></summary>%s</details>'
                % (" open" if n == 0 else "", N("Trede %d: %s" % (n, t_nl), "Rung %d: %s" % (n, t_en)), N(time_nl, time_en), body))

    def tbl(does_nl, does_en, not_nl, not_en, me_nl, me_en):
        return ('<table class="nice"><tr><td><b>%s</b></td><td>%s</td></tr><tr><td><b>%s</b></td><td>%s</td></tr><tr><td><b>%s</b></td><td>%s</td></tr></table>'
                % (N("Wat het vaststelt", "What it establishes"), N(does_nl, does_en), N("Wat het niet vaststelt", "What it does not establish"), N(not_nl, not_en),
                   N("Door mij gedaan?", "Done by me?"), N(me_nl, me_en)))

    b = ""
    b += subject(1, "Je hoeft niemand te geloven", "You do not have to believe anyone",
        P("Je kunt zelf nagaan wat er beweerd wordt, zonder de auteurs, de nieuwsberichten of deze cursus te vertrouwen. Dat kan in treden: elke trede kost meer tijd en geeft meer zekerheid. Kies hoe ver je wilt gaan.",
          "You can check for yourself what is claimed, without trusting the authors, the news reports or this course. It can be done in rungs: each rung costs more time and gives more certainty. Choose how far you want to go.")
        + P("De opzet komt uit de Collatz-cursus van dezelfde maker, waar een record zo te controleren is ‘zonder de AI te vertrouwen’.",
            "The format comes from the Collatz course by the same author, where a record can be checked this way ‘without trusting the AI’.", "caption"))
    ladder = ""
    ladder += rung(0, "de stellingen bestaan", "the theorems exist", "1 minuut, alleen een browser", "1 minute, a browser only",
        P("Open <a href=\"%sMain.lean\">Main.lean</a> op de vaste versie. Je ziet vijf regels die elk met <code>theorem</code> beginnen. De eerste heet <code>riemannHypothesis</code>." % GH,
          "Open <a href=\"%sMain.lean\">Main.lean</a> at the fixed version. You see five lines that each start with <code>theorem</code>. The first is called <code>riemannHypothesis</code>." % GH)
        + tbl("dat de vijf stellingen in de gepubliceerde tekst staan", "that the five theorems are in the published text",
              "dat de bewijzen kloppen, of dat de stellingen zeggen wat je denkt", "that the proofs are right, or that the statements say what you think",
              "ja", "yes"))
    ladder += rung(1, "de stellingen zeggen wat ze moeten zeggen", "the statements say what they should", "10 minuten, alleen een browser", "10 minutes, a browser only",
        P("Open <a href=\"%sStatements.lean\">Statements.lean</a>: vier korte definities, en het bestand leest alleen Mathlib. Lees ze naast les 2.1 en les 5.1. De eerste stelling heeft Mathlibs eigen type <code>RiemannHypothesis</code>; die definitie staat in Mathlib zelf." % GH,
          "Open <a href=\"%sStatements.lean\">Statements.lean</a>: four short definitions, and the file reads only Mathlib. Read them next to lessons 2.1 and 5.1. The first theorem has Mathlib's own type <code>RiemannHypothesis</code>; that definition is in Mathlib itself." % GH)
        + tbl("dat de formele uitspraak overeenkomt met de Riemann-hypothese zoals jij haar kent", "that the formal statement matches the Riemann hypothesis as you know it",
              "dat Mathlibs definities van ζ en de L-functies goed zijn; dat vraagt een lezing van Mathlib", "that Mathlib's definitions of ζ and the L-functions are right; that takes a reading of Mathlib",
              "ja, als leek; geen specialist heeft mijn lezing bevestigd", "yes, as a layperson; no specialist has confirmed my reading"))
    ladder += rung(2, "er staat geen sluiproute in de tekst", "there is no shortcut in the text", "10 minuten, met git", "10 minutes, with git",
        P("Haal de bron op en zoek naar de drie manieren om vals te spelen (les 2.1):", "Fetch the source and search for the three ways to cheat (lesson 2.1):")
        + '<pre>git clone https://github.com/lsernau/grh-lean\ncd grh-lean\ngit checkout 72fead102f663d5c7a407964a13dc0cf9d977207\ngrep -rwn "sorry" --include=*.lean grh-compact/src\ngrep -rnE "^\\s*axiom " --include=*.lean grh-compact/src\ngrep -rn "native_decide" --include=*.lean grh-compact/src</pre>'
        + P("Verwacht: geen enkele treffer. Zo was het bij mij, in 794 bestanden.", "Expected: not a single hit. That is what I got, in 794 files.")
        + tbl("dat de drie zoekwoorden uit les 2.1 niet in de tekst staan. Een zoekopdracht mist omwegen, bijvoorbeeld via een macro", "that the three search words from lesson 2.1 do not occur in the text. A search misses detours, for instance through a macro",
              "dat het bewijs door de kernel komt. Een tekstzoekopdracht is geen bouw.", "that the proof passes the kernel. A text search is not a build.",
              "ja", "yes"))
    ladder += rung(3, "zelf bouwen", "building it yourself", "uren; volgens de README 24 GB geheugen", "hours; 24 GB of memory according to the README",
        P("Volgens de README: installeer Lean v4.35.0 (staat in <code>lean-toolchain</code>), en draai in de map <code>grh-compact</code>:", "According to the README: install Lean v4.35.0 (set in <code>lean-toolchain</code>), and run in the folder <code>grh-compact</code>:")
        + '<pre>lake exe cache get\nlake build\nlake env lean scripts/PrintAxioms.lean</pre>'
        + P("De bouw duurt volgens de README één tot twee uur op 12 processorkernen. Het laatste commando drukt per stelling de gebruikte axioma's af. Verwacht als eerste regel: <code>'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]</code>.",
            "The build takes one to two hours on 12 processor cores according to the README. The last command prints the axioms used per theorem. Expected first line: <code>'riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]</code>.")
        + tbl("dat Lean het project op jouw eigen machine bouwt en daarbij alleen de drie standaardaxioma's meldt. Mathlib komt daarbij kant-en-klaar binnen en wordt niet opnieuw gecontroleerd", "that Lean builds the project on your own machine and reports only the three standard axioms. Mathlib arrives prebuilt in that process and is not re-checked",
              "dat de kernel zelf foutloos is; daarvoor is trede 4", "that the kernel itself is free of bugs; that is what rung 4 is for",
              "nee: Lean staat niet op de machine waar deze cursus is gemaakt. Anderen melden dat het slaagt (les 2.2).", "no: Lean is not on the machine where this course was made. Others report that it succeeds (lesson 2.2)."))
    ladder += rung(4, "een tweede, onafhankelijke controleur", "a second, independent checker", "uren; volgens de README 64 GB geheugen", "hours; 64 GB of memory according to the README",
        P("Het gereedschap Comparator legt <a href=\"%sChallenge.lean\">Challenge.lean</a> naast het bewijs en laat een tweede kernel (nanoda) meekijken; de instellingen staan in <a href=\"%scomparator.json\">comparator.json</a> (les 2.2). De README meldt dat het op Linux is gedraaid, met een vervanger voor de zandbak." % (GC, GC),
          "The tool Comparator lays <a href=\"%sChallenge.lean\">Challenge.lean</a> next to the proof and has a second kernel (nanoda) look along; the settings are in <a href=\"%scomparator.json\">comparator.json</a> (lesson 2.2). The README reports that it was run on Linux, with a stand-in for the sandbox." % (GC, GC))
        + tbl("dat het bewijs precies deze vijf stellingen oplost en dat twee onafhankelijk geschreven kernels het accepteren", "that the proof solves exactly these five theorems and that two independently written kernels accept it",
              "waarom het waar is", "why it is true",
              "nee, zie trede 3", "no, see rung 3"))
    b += subject(2, "De ladder", "The ladder", ladder
        + '<p class="src"><a href="%sREADME.md">README.md</a> · <a href="%sscripts/PrintAxioms.lean">scripts/PrintAxioms.lean</a></p>' % (GC, GC))
    b += subject(3, "Wat geen enkele trede geeft", "What no rung gives",
        P("Alle treden samen stellen vast dat Lean en een tweede kernel het bewijs <b>accepteren</b> voor de opgeschreven stellingen, binnen wat je daarbij vertrouwt: de Lean-programma's, de kant-en-klare Mathlib-bestanden (die je eigen bouw niet opnieuw controleert) en de definities van Mathlib. Geen enkele trede vertelt <b>waarom</b> het waar is. Dat is leeswerk, en daar gaan de kaart en de blokken 3 en 4 over.",
          "All rungs together establish that Lean and a second kernel <b>accept</b> the proof for the statements as written, within what you trust along the way: the Lean binaries, the prebuilt Mathlib files (which your own build does not re-check) and Mathlib's definitions. No rung tells you <b>why</b> it is true. That is reading work, and that is what the map and blocks 3 and 4 are about.")
        + '<p><a href="kaart.html">%s</a></p>' % N("Naar de kaart", "To the map"))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Welke trede kun je doen met alleen een browser?", "Which rung can you do with a browser only?", "a",
         [("trede 0 en 1", "rungs 0 and 1"), ("alleen trede 4", "only rung 4"), ("geen enkele", "none")]),
        ("Wat bewijst een tekstzoekopdracht naar sorry niet?", "What does a text search for sorry not prove?", "c",
         [("dat het woord niet voorkomt", "that the word does not occur"), ("dat er 794 bestanden zijn", "that there are 794 files"), ("dat het bewijs door de kernel komt", "that the proof passes the kernel")]),
        ("Heeft de maker van deze cursus het bewijs zelf gebouwd?", "Did the maker of this course build the proof?", "b",
         [("ja", "yes"), ("nee, alleen de treden 0 tot en met 2 zijn gedaan", "no, only rungs 0 to 2 were done"), ("dat is geheim", "that is a secret")])]))
    L["l2-7"] = page("2.7", "l2-6.html", "l3-1.html",
        ("Zelf controleren, in vijf treden", "Checking it yourself, in five rungs"),
        ("Van één minuut met een browser tot uren rekenen: wat elke trede wel en niet vaststelt.", "From one minute with a browser to hours of computing: what each rung does and does not establish."),
        b, "", end=("Volgende: blok 3, de schatting", "Next: block 3, the estimate"), status=STATUS2)
    return L
