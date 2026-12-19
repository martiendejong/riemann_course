# -*- coding: utf-8 -*-
"""Block 2: what 'checked by Lean' means, the checks by others, the open discussions, what the proof leans on.
Facts marked 'checked by me' were read in the pinned source (grh-lean commit 72fead1, grh-compact) by text search;
nothing was built. Facts marked 'reported' come from riemann-rev's README and public issues."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    GC = GH[:-len("src/")]
    L = {}
    RRREPO = "https://github.com/nasqret/riemann-rev"
    GRH = "https://github.com/lsernau/grh-lean"
    STATUS2 = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. Deze les is door AI geschreven uit de gepinde Lean-bron (commit <code>72fead1</code>), riemann-rev en openbare discussies. Wat ik in de bron zelf heb nagezocht, zeg ik erbij; wat anderen melden (nabouwen, controles) heb ik niet zelf herhaald. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. This lesson was written by AI from the pinned Lean source (commit <code>72fead1</code>), riemann-rev and public discussions. Where I looked something up in the source myself I say so; what others report (rebuilds, checks) I have not repeated myself. No mathematician has read this.")))

    class _Src(object):
        def __init__(self, a, b):
            self.a, self.b = a, b

        def __mod__(self, args):
            if not isinstance(args, tuple):
                args = (args,)
            return '<p class="src">%s</p>' % N(self.a % args[:self.a.count('%s')], self.b % args[:self.b.count('%s')])

    def src(a, b):
        return _Src(a, b)

    # ------------------------------------------------------------ 2.1
    b = ""
    b += subject(1, "Een scheidsrechter voor bewijzen", "A referee for proofs",
        P("Lean is een programma dat een bewijs <b>stap voor stap nakijkt</b>. Een bewijs is hier geen verhaal maar een tekst in een strenge taal. Elke stap moet passen op een paar vaste regels. Past een stap niet, dan zegt Lean nee. Past alles, dan zegt Lean ja.",
          "Lean is a program that <b>checks a proof step by step</b>. A proof here is not a story but a text in a strict language. Every step must fit a few fixed rules. If a step does not fit, Lean says no. If everything fits, Lean says yes.")
        + P("Het kleine deel dat de regels toepast heet de <b>kernel</b>. Het is bewust klein gehouden, zodat veel mensen het kunnen controleren. Alles wat daarbuiten gebeurt (slimme hulpjes die bewijzen vinden) hoeft niet vertrouwd te worden: wat zij maken, moet toch door de kernel.",
            "The small part that applies the rules is called the <b>kernel</b>. It is kept small on purpose so that many people can inspect it. Everything outside it (clever helpers that find proofs) does not have to be trusted: whatever they produce must still pass the kernel."))
    b += subject(2, "Wat Lean niet kan nakijken", "What Lean cannot check",
        P("Lean controleert dat het bewijs <b>de stelling bewijst zoals die is opgeschreven</b>. Lean kan niet controleren dat de opgeschreven stelling betekent wat jij bedoelt. Daarom moet een mens altijd de stelling zelf lezen.",
          "Lean checks that the proof <b>proves the statement as written</b>. Lean cannot check that the written statement means what you intend. That is why a human must always read the statement itself.")
        + P("Hier is dat meevallend kort. In het bestand <code>Statements.lean</code> staan vier korte definities en dat bestand leest alleen Mathlib (de grote gemeenschapsbibliotheek van Lean). De eerste staat er zo:",
            "Here that is mercifully short. The file <code>Statements.lean</code> holds four short definitions and it reads only Mathlib (Lean's big community library). The first one reads:")
        + '<pre>def RiemannZetaZerosOnLine : Prop :=\n  ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1))\n    → s ≠ 1 → s.re = 1 / 2</pre>'
        + P("In gewoon Nederlands: voor elk getal <i>s</i>: als ζ(<i>s</i>) = 0, en <i>s</i> is niet −2, −4, −6 …, en <i>s</i> ≠ 1, dan is het reële deel van <i>s</i> gelijk aan ½. Dat is de Riemann-hypothese uit les 1.1 zoals Mathlib haar opschrijft. Of die formulering precies de klassieke is, is een leesvraag voor een specialist (les 2.7, trede 1); een artikel over het verdelen van het nalezen (arXiv 2612.08225) maakt daar zijn eerste leeseenheid van.",
            "In plain English: for every number <i>s</i>: if ζ(<i>s</i>) = 0, and <i>s</i> is not −2, −4, −6 …, and <i>s</i> ≠ 1, then the real part of <i>s</i> equals ½. That is the Riemann hypothesis from lesson 1.1 as Mathlib writes it down. Whether that formulation is exactly the classical one is a reading question for a specialist (lesson 2.7, rung 1); a paper on dividing the human reading (arXiv 2612.08225) makes it its first review unit.")
        + src('<a href="%sStatements.lean">Statements.lean</a> · zelf gelezen in de gepinde bron', '<a href="%sStatements.lean">Statements.lean</a> · read by me in the pinned source') % (GH, GH))
    b += subject(3, "Waarop je dan nog vertrouwt", "What you still trust",
        P("Drie dingen: (1) <b>Lean's kernel</b> werkt zoals bedoeld; (2) <b>Mathlibs definities</b> van ζ en van de L-functies zijn goed; (3) de <b>vijf stellingen</b> zijn zoals opgeschreven. Dat is veel minder dan 'het hele bewijs geloven', maar het is geen nul.",
          "Three things: (1) <b>Lean's kernel</b> works as intended; (2) <b>Mathlib's definitions</b> of ζ and of the L-functions are right; (3) the <b>five statements</b> are as written. That is far less than 'believing the whole proof', but it is not nothing.")
        + P("De gids van de compacte editie zegt het zelf: Lean controleert noch commentaar, noch de gids.",
            "The guide of the compact edition says it itself: Lean checks neither comments nor the guide.")
        + src('<a href="%sGUIDE.md">GUIDE.md, §1</a>', '<a href="%sGUIDE.md">GUIDE.md, §1</a>') % GC)
    b += subject(4, "Wat er niet in de tekst staat", "What is not in the text",
        P("Er zijn drie manieren om vals te spelen die je met een tekstzoekopdracht kunt opsporen: <code>sorry</code> (een belofte 'dit bewijs komt later'), <code>axiom</code> (een extra aangenomen feit) en <code>native_decide</code> (een controle buiten de kernel om). Ik heb in de 794 Lean-bestanden van de compacte editie naar alledrie gezocht: <b>geen enkel treffer</b>.",
          "There are three ways to cheat that a text search can find: <code>sorry</code> (a promise 'this proof comes later'), <code>axiom</code> (an extra assumed fact) and <code>native_decide</code> (a check outside the kernel). I searched the 794 Lean files of the compact edition for all three: <b>not a single hit</b>.")
        + P("Let op: dit is een zoekopdracht, geen bouwpoging. Ik heb Lean hier niet draaien. Sterker is dat <code>#print axioms</code> na een bouw alleen de drie standaardaxioma's toont; dat melden anderen (les 2.2). Ook dat is niet sluitend: een zoekopdracht op drie woorden mist omwegen, en de axiomalijst zegt waarvan een stelling afhangt, niet dat elke declaratie langs de kernel is gegaan. Daarvoor dient het opnieuw afspelen door een onafhankelijke controleur (les 2.2 en 2.7).",
            "Note: this is a text search, not a build. I do not have Lean running here. Stronger is that <code>#print axioms</code> shows only the three standard axioms after a build; others report that (lesson 2.2). That is not conclusive either: a search for three words misses detours, and the axiom list says what a theorem depends on, not that every declaration went through the kernel. That is what replay by an independent checker is for (lessons 2.2 and 2.7)."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat controleert Lean niet?", "What does Lean not check?", "c",
         [("of elke stap past op de regels", "whether every step fits the rules"), ("of het bewijs af is", "whether the proof is finished"), ("of de opgeschreven stelling betekent wat je bedoelt", "whether the written statement means what you intend")]),
        ("Hoeveel bestanden moet je lezen om de vijf stellingen te begrijpen?", "How many files must you read to understand the five statements?", "a",
         [("één kort bestand (Statements.lean)", "one short file (Statements.lean)"), ("alle 794", "all 794"), ("geen", "none")]),
        ("Wat betekent <code>sorry</code> in een Lean-bewijs?", "What does <code>sorry</code> mean in a Lean proof?", "b",
         [("het bewijs is erg moeilijk", "the proof is very hard"), ("een plek waar het bewijs nog ontbreekt", "a place where the proof is still missing"), ("een extra axioma", "an extra axiom")])]))
    L["l2-1"] = page("2.1", "l1-5.html", "l2-2.html",
        ("Wat betekent: Lean heeft het gecontroleerd?", "What does 'Lean checked it' mean?"),
        ("Wat een proefcontrole wel en niet vaststelt, en waarop je dan nog vertrouwt.", "What a proof check does and does not establish, and what you still rely on."),
        b, "", end=("Volgende: de controles door anderen", "Next: the checks by others"), status=STATUS2)

    # ------------------------------------------------------------ 2.2
    b = ""
    b += subject(1, "De proefopdracht met lege plekken", "The challenge with blanks",
        P("In de compacte editie staat een bestand <code>Challenge.lean</code>. Het bevat dezelfde vijf stellingen, maar met <code>sorry</code> op de plek van het bewijs. Het leest alleen <code>Statements.lean</code>, dus alleen Mathlib. Het is een opdrachtblad: 'bewijs precies dit'. De compacte editie hoort bij Lean 4.35.0 en een vaste versie van Mathlib (commit <code>56a0058</code>).",
          "The compact edition holds a file <code>Challenge.lean</code>. It has the same five statements, but with <code>sorry</code> where the proof goes. It reads only <code>Statements.lean</code>, so only Mathlib. It is an exam sheet: 'prove exactly this'. The compact edition belongs to Lean 4.35.0 and a fixed version of Mathlib (commit <code>56a0058</code>).")
        + src('<a href="%sChallenge.lean">Challenge.lean</a> · zelf gelezen', '<a href="%sChallenge.lean">Challenge.lean</a> · read by me') % GC)
    b += subject(2, "De vergelijker", "The comparator",
        P("Een hulpprogramma, <b>Comparator</b>, legt het opdrachtblad naast het echte bewijs en vraagt drie dingen: lost het bewijs <b>precies deze vijf stellingen</b> op? Gebruikt het alleen de <b>drie standaardaxioma's</b> (<code>propext</code>, <code>Quot.sound</code>, <code>Classical.choice</code>)? Komt een tweede, onafhankelijke kernel (<b>nanoda</b>) tot hetzelfde oordeel?",
          "A helper program, <b>Comparator</b>, lays the exam sheet next to the real proof and asks three things: does the proof solve <b>exactly these five statements</b>? Does it use only the <b>three standard axioms</b> (<code>propext</code>, <code>Quot.sound</code>, <code>Classical.choice</code>)? Does a second, independent kernel (<b>nanoda</b>) reach the same verdict?")
        + P("Die instellingen staan in <code>comparator.json</code>. Elke lezer kan de controle dus met dezelfde vragen herhalen.",
            "Those settings are in <code>comparator.json</code>. Any reader can therefore repeat the check with the same questions.")
        + src('<a href="%scomparator.json">comparator.json</a> · zelf gelezen', '<a href="%scomparator.json">comparator.json</a> · read by me') % GC)
    b += subject(3, "Een goede controle moet ook kunnen falen", "A good check must also be able to fail",
        P("Een controleur die altijd 'ja' zegt, bewijst niets. Daarom doen serieuze controleurs ook <b>proeven die moeten mislukken</b>. Eén verificatie meldt twee zulke proeven: de stelling vervangen door het triviale <code>True</code>, en een extra axioma toevoegen dat de hypothese gewoon aanneemt (<code>assumeRH</code>). Beide werden verworpen.",
          "A checker that always says 'yes' proves nothing. That is why serious checkers also run <b>tests that must fail</b>. One verification reports two such tests: replacing the statement by the trivial <code>True</code>, and adding an extra axiom that simply assumes the hypothesis (<code>assumeRH</code>). Both were rejected.")
        + src('gemeld in <a href="%s/issues/13">riemann-rev #13</a>; niet door mij herhaald', 'reported in <a href="%s/issues/13">riemann-rev #13</a>; not repeated by me') % RRREPO)
    b += subject(4, "Wie meldt wat", "Who reports what",
        P("Volgens de README van riemann-rev staan er 20 geregistreerde controles van het volledige bewijs: 10 door het leesproject zelf en 10 door anderen. De meeste gaan over het oorspronkelijke archief. Enkele voorbeelden, steeds <b>zoals gemeld</b>:",
          "According to riemann-rev's README there are 20 recorded checks of the complete proof: 10 by the reading project itself and 10 by others. Most concern the original archive. A few examples, each <b>as reported</b>:")
        + '<ul><li>%s</li><li>%s</li><li>%s</li><li>%s</li><li>%s</li></ul>' % (
            N("Andrew Sutherland (MIT): de originele Lean-bouw geaccepteerd.", "Andrew Sutherland (MIT): the original Lean build accepted."),
            N("Simon DeDeo: een tweede volledige replay van de kernel, 175.187 van 175.187 bestanden geaccepteerd.", "Simon DeDeo: a second full kernel replay, 175,187 of 175,187 accepted."),
            N("Een bouw van de compacte editie op commit 72fead10 met nanoda en Lean's strenge kernel, door een derde partij (jungdaesuh).", "A build of the compact edition at commit 72fead10 with nanoda and Lean's hardened kernel, by a third party (jungdaesuh)."),
            N("Een verificatierapport van de compacte editie door een (andere) indiener, met zes checkers die accepteren (riemann-rev #17).", "A verification report on the compact edition by an (other) submitter, with six checkers that accept (riemann-rev #17)."),
            N("Een strengere nacontrole met het gereedschap QED_LEAF (arXiv 2612.17783, 10 december 2026): beide edities kwamen erdoor in 2 en 4 uur. Het gereedschap wijst ook geldige bewijzen af die gecompileerde code gebruiken die het profiel niet toestaat; dat gaat over testgevallen van de makers zelf, van het Riemann-materiaal is niets afgewezen. De grote formalisering die erdoor kwam is een tussenversie van de gemeenschap, in \u00e9\u00e9n run, met twee controles weggelaten. Volledig gelezen door een AI-leesopdracht.", "A stricter re-check with the tool QED_LEAF (arXiv 2612.17783, 10 December 2026): both editions passed in 2 and 4 hours. The tool also rejects valid proofs that use compiled code the profile does not allow; that concerns the makers' own test cases, nothing of the Riemann material was rejected. The large formalization that passed is an intermediate community version, in a single run, with two checks omitted. Read in full by an AI reading task."))
        + src('<a href="%s#readme">README van riemann-rev</a>', '<a href="%s#readme">riemann-rev README</a>') % RRREPO)
    b += subject(5, "Wat dit nog steeds niet is", "What this still is not",
        P("Veel onafhankelijke controles maken <b>een fout van de machine</b> onwaarschijnlijk. Ze zeggen niets over of een wiskundige het argument <b>begrijpt</b> of heeft nagelezen. Een tijdschrift of referent heeft dat nog niet gedaan. Dat is precies het gat waarvoor deze cursus bestaat.",
          "Many independent checks make <b>a machine error</b> unlikely. They say nothing about whether a mathematician <b>understands</b> or has read the argument. No journal or referee has done that yet. That is exactly the gap this course exists for."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat staat er in Challenge.lean op de plek van het bewijs?", "What is in Challenge.lean where the proof goes?", "b",
         [("het echte bewijs", "the real proof"), ("sorry", "sorry"), ("niets", "nothing")]),
        ("Waarom doet men proeven die moeten mislukken?", "Why run tests that must fail?", "a",
         [("om te zien dat de controleur kan afwijzen", "to see that the checker can reject"), ("om tijd te verspillen", "to waste time"), ("omdat Lean dat vraagt", "because Lean asks for it")]),
        ("Wat zeggen veel geslaagde controles níét?", "What do many successful checks not say?", "c",
         [("dat Lean werkt", "that Lean works"), ("dat de stelling in Lean staat", "that the statement is in Lean"), ("dat een wiskundige het argument heeft nagelezen", "that a mathematician has read the argument")])]))
    L["l2-2"] = page("2.2", "l2-1.html", "l2-3.html",
        ("De controles door anderen", "The checks by others"),
        ("Hoe de uitkomst 'geaccepteerd' tot stand komt, en waarom een goede controle ook moet kunnen falen.", "How the outcome 'accepted' comes about, and why a good check must also be able to fail."),
        b, "", end=("Volgende: de discussie over een altijd-ware voorwaarde", "Next: the debate about an always-true condition"), status=STATUS2)

    # ------------------------------------------------------------ 2.3
    b = ""
    b += subject(1, "Wat 'altijd waar' betekent", "What 'always true' means",
        P("Stel een regel zegt: 'als aan voorwaarde V is voldaan, dan geldt het resultaat'. Is V <b>altijd</b> waar, dan controleert V niets: het resultaat geldt dan overal. Een voorwaarde die niets controleert is <b>triviaal waar</b>. De Engelse term <i>vacuous</i> hoort strikt genomen bij een bewering die waar is omdat haar voorwaarde nooit geldt; in de discussie over dit bewijs wordt het woord losser gebruikt voor een voorwaarde die niets uitsluit.",
          "Suppose a rule says: 'if condition V holds, then the result holds'. If V is <b>always</b> true, V checks nothing: the result then holds everywhere. A condition that checks nothing is <b>trivially true</b>. Strictly, the term <i>vacuous</i> belongs to a statement that is true because its condition never holds; in the discussion of this proof the word is used more loosely for a condition that excludes nothing."))
    b += subject(2, "Wat de critici zeggen", "What the critics say",
        P("In het oorspronkelijke archief (175.187 bestanden) gebruikte een stap een plaatsvervanger genaamd <code>anyGeometry</code>, die voor elke invoer <code>True</code> teruggeeft. Volgens J. L. Nielsen controleerde een meetkundige stap daardoor niets en is de hele stelling een tautologie; zo beschrijft Schiller diens manuscript, dat ik zelf niet heb kunnen lezen. E. Schiller onderzocht dit in een eigen bouw en afhankelijkheidsaudit van het oorspronkelijke archief. Zijn uitkomst: de voorwaarde ligt op de route naar de eindstelling, maar hij vond geen plek waar het bewijs er iets uit afleidt. Zijn conclusie: zo'n triviale tussenstap maakt een bewijs dat door een deugdelijke controleketen is geaccepteerd niet vanzelf ongeldig. Hij zegt erbij dat zijn artikel het bewijs niet certificeert.",
          "In the original archive (175,187 files) a step used a placeholder called <code>anyGeometry</code> that returns <code>True</code> for every input. According to J. L. Nielsen a geometric step therefore checked nothing and the whole theorem is a tautology; that is how Schiller describes his manuscript, which I could not read myself. E. Schiller examined this in an independent build and dependency audit of the original archive. His result: the condition lies on the route to the final theorem, but he found no place where the proof derives anything from it. His conclusion: such a trivial intermediate step does not by itself invalidate a proof accepted by a sound verification chain. He adds that his paper does not certify the proof.")
        + src('bron: <a href="https://arxiv.org/pdf/2611.37492">arXiv 2611.37492</a> en <a href="%s/issues/15">riemann-rev #15</a>', 'source: <a href="https://arxiv.org/pdf/2611.37492">arXiv 2611.37492</a> and <a href="%s/issues/15">riemann-rev #15</a>') % RRREPO)
    b += subject(3, "Maakt dat het bewijs ongeldig?", "Does that invalidate the proof?",
        P("<b>Mijn lezing, niet bevestigd door de betrokkenen:</b> een voorwaarde die altijd waar is, kan een bewijs niet vals maken. Je kunt een resultaat met zo'n voorwaarde gewoon gebruiken, en Lean controleert de rest. Wat er mis kan zijn, is dat het model waarover het bewijs gaat <b>niet het bedoelde model</b> is. Dan bewijst het bewijs iets over een zwakkere constructie dan het verhaal belooft.",
          "<b>My reading, not confirmed by those involved:</b> a condition that is always true cannot make a proof false. You may simply use a result with such a condition, and Lean checks the rest. What can be wrong is that the model the proof is about is <b>not the intended model</b>. Then the proof establishes something about a weaker construction than the story promises.")
        + P("De betekenis van de vijf eindstellingen verandert er niet door: die gaan alleen over ζ en de L-functies uit Mathlib (les 2.1). Of ze geldig bewezen zijn hangt af van de controleketen (een deugdelijke kernel, geen omweg, de bedoelde uitspraak), niet van deze voorwaarde. Het raakt wel de vraag of het Lean-bewijs <b>hetzelfde is als het menselijke argument</b>.",
            "The meaning of the five final statements is not changed by it: they are only about ζ and the L-functions from Mathlib (lesson 2.1). Whether they are validly proved depends on the verification chain (a sound kernel, no detour, the intended statement), not on this condition. It does touch the question of whether the Lean proof <b>is the same as the human argument</b>."))
    b += subject(4, "Een aanvulling van een derde partij", "An addition by a third party",
        P("Eén deelnemer (jungdaesuh) meldt dat de oorspronkelijke geometrische opzet de strengere voorwaarde <code>geoOf</code> <b>niet</b> haalde, omdat ze elke deler een niet-negatieve graad gaf. Diezelfde deelnemer meldt dat hij de plaatsvervanger in 24 bestanden verving door een echte voorwaarde en dat alle vijf stellingen daarna <b>nog steeds</b> door de controle kwamen.",
          "One participant (jungdaesuh) reports that the original geometric set-up did <b>not</b> meet the stricter condition <code>geoOf</code>, because it gave every divisor a non-negative degree. The same participant reports replacing the placeholder in 24 files by a real condition, after which all five theorems <b>still</b> passed the check.")
        + P("Kanttekeningen die de maker zelf noemt: er zijn 94 modules herbouwd en de rest is hergebruikt, een volledig schone herbouw is nog niet getest, de vervanging vroeg een andere deler, en de controle is gedaan met de controleur con-leche. De gemeenschapsversie van het archief koos de omgekeerde weg en haalde de hele constructie er op 24 november uit (pull request 466); een deelnemer meldt daarbij een proef waarin het veld is geschrapt en de vijf stellingen bleven staan. Alles zoals gemeld.", "Caveats the maker states himself: 94 modules were rebuilt and the rest reused, a full clean rebuild has not been tested, the replacement needed a different divisor, and the check was done with the checker con-leche. The community version of the archive took the opposite road and removed the whole construction on 24 November (pull request 466); a participant reports a test in which the field was deleted and the five theorems still stood. All as reported.", "caption")
        + src('gemeld in <a href="%s/issues/15">riemann-rev #15</a>; ik heb dit niet nagebouwd', 'reported in <a href="%s/issues/15">riemann-rev #15</a>; I have not rebuilt this') % RRREPO)
    b += subject(5, "Waar staat de compacte editie?", "Where does the compact edition stand?",
        P("De compacte editie is een herschrijving. Ik heb in de bron van commit <code>72fead1</code> gezocht: de namen <code>anyGeometry</code> en <code>geoOf</code> komen er <b>niet</b> in voor. Dat bewijst niet dat het probleem er niet kan zijn: een andere naam kan hetzelfde doen. Het betekent wel dat dit specifieke debat het oorspronkelijke archief betreft.",
          "The compact edition is a rewrite. I searched the source at commit <code>72fead1</code>: the names <code>anyGeometry</code> and <code>geoOf</code> do <b>not</b> occur. That does not prove the problem cannot be there: another name could do the same. It does mean this specific debate concerns the original archive."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat is een triviaal ware (in de discussie ‘vacuous’) voorwaarde?", "What is a trivially true (in the discussion ‘vacuous’) condition?", "a",
         [("een voorwaarde die altijd waar is en dus niets controleert", "a condition that is always true and so checks nothing"), ("een voorwaarde die nooit waar is", "a condition that is never true"), ("een voorwaarde zonder naam", "a condition without a name")]),
        ("Waarover gaan de vijf eindstellingen?", "What are the five final statements about?", "c",
         [("over meetkunde", "about geometry"), ("over Lean zelf", "about Lean itself"), ("alleen over ζ en de L-functies uit Mathlib", "only about ζ and the L-functions from Mathlib")]),
        ("Mag je uit het ontbreken van de naam anyGeometry concluderen dat de compacte editie geen soortgelijk probleem heeft?", "May you conclude from the absence of the name anyGeometry that the compact edition has no similar problem?", "b",
         [("ja, zeker", "yes, certainly"), ("nee, een andere naam kan hetzelfde doen", "no, another name could do the same"), ("alleen op maandag", "only on Mondays")])]))
    L["l2-3"] = page("2.3", "l2-2.html", "l2-4.html",
        ("De discussie over een altijd-ware voorwaarde", "The debate about an always-true condition"),
        ("Wat de kritiek op het oorspronkelijke archief is, wat ze wel en niet raakt, en wat een derde partij meldt.", "What the criticism of the original archive is, what it does and does not touch, and what a third party reports."),
        b, "", end=("Volgende: is er een cirkelredenering?", "Next: is there a circular argument?"), status=STATUS2)

    # ------------------------------------------------------------ 2.4
    b = ""
    b += subject(1, "De beschuldiging", "The accusation",
        P("In het openbare issue <a href=\"%s/issues/4\">grh-lean #4</a> beweert iemand dat het bewijs <b>in een cirkel</b> redeneert: een identiteit <code>h = h</code> en een grootheid met de naam <code>MAINHEIGHT</code> zouden een tautologie verbergen, en het hernoemen van variabelen zou dat verhullen. Het issue heeft 15 reacties en een scherpe toon.",
          "In the public issue <a href=\"%s/issues/4\">grh-lean #4</a> someone claims the proof <b>argues in a circle</b>: an identity <code>h = h</code> and a quantity named <code>MAINHEIGHT</code> are said to hide a tautology, and renaming variables is said to conceal that. The issue has 15 comments and a sharp tone.") % (GRH, GRH))
    b += subject(2, "Wat een cirkel is", "What a circle is",
        P("Een cirkelredenering is: A bewijst B en B bewijst A, zodat je nooit ergens begint. In Lean kan dat <b>niet letterlijk</b>: een stelling mag alleen eerdere stellingen gebruiken, en een definitie mag zichzelf alleen noemen via een recursie waarvan Lean aantoont dat ze eindigt. Een echte cirkel wordt door de kernel verworpen.",
          "A circular argument is: A proves B and B proves A, so you never actually start. In Lean that <b>cannot happen literally</b>: a theorem may only use earlier theorems, and a definition may only refer to itself through a recursion that Lean shows to terminate. A genuine circle is rejected by the kernel."))
    b += subject(3, "De verborgen vorm: een aangenomen conclusie", "The hidden form: an assumed conclusion",
        P("Wat wél kan, is een <b>verborgen aanname</b>: de conclusie komt er al in als voorwaarde. In Lean is dat zichtbaar op twee plekken: als <code>axiom</code> (dan toont <code>#print axioms</code> het) of als voorwaarde in de stelling zelf. Kijk dus naar de stelling.",
          "What can happen is a <b>hidden assumption</b>: the conclusion is already in as a condition. In Lean that is visible in two places: as an <code>axiom</code> (then <code>#print axioms</code> shows it) or as a condition in the statement itself. So look at the statement.")
        + P("Voor de hoofdstelling <code>New.grh</code> heb ik dat zelf gedaan. Haar kop is <code>lemma New.grh : DirichletLNonvanishingRightOfHalf</code>, <b>zonder enige voorwaarde</b>: wat wordt bewezen is precies stelling 3 uit les 1.2, zonder dat die als aanname meekomt.",
            "For the main theorem <code>New.grh</code> I did that myself. Its header is <code>lemma New.grh : DirichletLNonvanishingRightOfHalf</code>, <b>with no conditions at all</b>: what is proved is exactly theorem 3 from lesson 1.2, without it coming along as an assumption.")
        + src('<a href="%sNew/Main.lean#L174-L204">New/Main.lean, 174-204</a> · zelf gelezen', '<a href="%sNew/Main.lean#L174-L204">New/Main.lean, 174-204</a> · read by me') % GH)
    b += subject(4, "Hernoemen verandert niets", "Renaming changes nothing",
        P("Lean kijkt naar de <b>structuur</b>, niet naar de namen. Twee teksten die alleen in variabelenamen verschillen zijn voor de kernel hetzelfde. Een beweerd 'hernoemen om iets te verstoppen' kun je dus nalopen: vergelijk de versies en kijk of er iets inhoudelijks veranderde.",
          "Lean looks at the <b>structure</b>, not at names. Two texts that differ only in variable names are the same to the kernel. A claimed 'renaming to hide something' can therefore be checked: compare the versions and see whether anything of substance changed."))
    b += subject(5, "De genoemde grootheid zelf", "The named quantity itself",
        P("De naam <code>mainHeight</code> bestaat in de compacte editie. De definitie is een <b>product van drie grootheden</b>: <code>D.m * D.k * D.dirCost</code>. Dat is geen <code>h = h</code>. Wel staat deze grootheid in het bewijs aan <b>beide kanten</b> van een afschatting en valt ze daar weg; een commentaarregel in <code>New/Main.lean</code> zegt dat zelf. Wegvallen is iets anders dan een cirkel. Een cirkel zou betekenen dat de eindstelling haar eigen conclusie als voorwaarde krijgt, en de kop van <code>New.grh</code> heeft geen voorwaarden. Of dit is waar de klacht op doelt weet ik niet: het issue noemt geen bestand, regel of commit. Of de twee afschattingen inhoudelijk kloppen heb ik niet beoordeeld. Les 3.10 volgt de rekening waarin dit gebeurt regel voor regel. Voor het oorspronkelijke archief toont de catalogus Gleaner de top van het bewijs bij naam, waaronder de stelling <code>rhOfAll</code> die in het issue wordt genoemd (les 5.6).",
          "The name <code>mainHeight</code> exists in the compact edition. Its definition is a <b>product of three quantities</b>: <code>D.m * D.k * D.dirCost</code>. That is not an <code>h = h</code>. This quantity does appear in the proof on <b>both sides</b> of an estimate, where it cancels; a comment line in <code>New/Main.lean</code> says so itself. Cancelling is not the same as a circle. A circle would mean that the final theorem receives its own conclusion as a condition, and the header of <code>New.grh</code> has no conditions. Whether this is what the complaint is aimed at I do not know: the issue names no file, line or commit. Whether the two estimates are right in substance I have not judged. Lesson 3.10 follows the calculation in which this happens line by line. For the original archive the Gleaner catalogue shows the top of the proof by name, including the theorem <code>rhOfAll</code> that the issue mentions (lesson 5.6).")
        + src('<a href="%sNew/Endgame/ShortAndEnough.lean#L32">ShortAndEnough.lean, regel 32</a> · zelf gelezen', '<a href="%sNew/Endgame/ShortAndEnough.lean#L32">ShortAndEnough.lean, line 32</a> · read by me') % GH)
    b += subject(6, "Hoe je een claim als deze toetst", "How to test a claim like this",
        '<ol><li>%s</li><li>%s</li><li>%s</li><li>%s</li></ol>' % (
            N("Welke declaratie, welke regel, welke commit?", "Which declaration, which line, which commit?"),
            N("Staat de bewering als voorwaarde of axioma in de stelling?", "Is the claim a condition or axiom in the statement?"),
            N("Heeft iemand de versies naast elkaar gelegd?", "Has anyone laid the versions side by side?"),
            N("Zijn er controles die moesten mislukken, en deden ze dat?", "Are there checks that had to fail, and did they?")))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Kan Lean een letterlijke cirkelredenering accepteren?", "Can Lean accept a literal circular argument?", "b",
         [("ja", "yes"), ("nee, de kernel verwerpt het", "no, the kernel rejects it"), ("alleen als het lang genoeg is", "only if it is long enough")]),
        ("Waar kijk je naar om een verborgen aanname te vinden?", "Where do you look for a hidden assumption?", "a",
         [("de voorwaarden in de stelling en de axioma's", "the conditions in the statement and the axioms"), ("de lengte van het bestand", "the length of the file"), ("de variabelenamen", "the variable names")]),
        ("Is mainHeight gedefinieerd als h = h?", "Is mainHeight defined as h = h?", "c",
         [("ja", "yes"), ("dat is niet te vinden", "it cannot be found"), ("nee, als een product van drie grootheden", "no, as a product of three quantities")])]))
    L["l2-4"] = page("2.4", "l2-3.html", "l2-5.html",
        ("Is er een cirkelredenering?", "Is there a circular argument?"),
        ("Wat een cirkel in Lean kan en niet kan zijn, en hoe je een beschuldiging toetst.", "What a circle can and cannot be in Lean, and how to test an accusation."),
        b, "", end=("Volgende: waarop leunt het bewijs?", "Next: what does the proof lean on?"), status=STATUS2)

    # ------------------------------------------------------------ 2.5
    b = ""
    b += subject(1, "Een scherpe opmerking", "A sharp remark",
        P("In <a href=\"%s/issues/13\">riemann-rev #13</a> merkt <code>wohu-crypto</code> op dat het compacte bewijs <b>RH niet uit Mathlib importeert</b>, maar dat het steunt op <b>een statistiek over nulpunten</b>: een telling van hoe vaak een bepaald soort functie een nulpunt heeft in een bepaald gebied. Ik heb de genoemde plekken nagelopen.",
          "In <a href=\"%s/issues/13\">riemann-rev #13</a> <code>wohu-crypto</code> observes that the compact proof <b>does not import RH from Mathlib</b>, but leans on <b>a statistic about zeros</b>: a count of how often a certain kind of function has a zero in a certain region. I followed up the places mentioned.") % (RRREPO, RRREPO))
    b += subject(2, "De keten die ik zie", "The chain I see",
        '<ol><li>%s</li><li>%s</li><li>%s</li><li>%s</li></ol>' % (
            N("<code>New.grh</code> roept <code>entireL_ne_zero_of_primeError_le</code> aan (OneSidedCriterion.lean).", "<code>New.grh</code> calls <code>entireL_ne_zero_of_primeError_le</code> (OneSidedCriterion.lean)."),
            N("Die vraagt de kleine foutterm voor <b>elk</b> priemgetal <i>d</i> in de goede klasse. Het lemma kiest daaruit zelf een <i>d</i> waarvoor de twist een nulvrij gebied heeft.", "That asks for the small error term for <b>every</b> prime <i>d</i> in the right class. The lemma itself picks from it a <i>d</i> for which the twist has a zero-free region."),
            N("Het nulvrije gebied komt uit <code>exists_entireL_quadTwist_ne_zero</code>, dat leunt op <code>zero_density_quadTwist</code>: voor een vast karakter ξ modulo N hebben slechts O(x<sup>1−η/2</sup>) priemgetallen d ≤ x (met d ≡ 7 mod 8 en ondeelbaar met N) een twist met een nulpunt met Re s ≥ ½ + 9η en |Im s| ≤ y. Dat er daarna één goed priemgetal in de klasse overblijft, komt uit nog een feit: de som van log p / p over de klasse divergeert (les 8.5).", "The zero-free region comes from <code>exists_entireL_quadTwist_ne_zero</code>, which leans on <code>zero_density_quadTwist</code>: for a fixed character ξ modulo N only O(x<sup>1−η/2</sup>) primes d ≤ x (with d ≡ 7 mod 8 and coprime to N) have a twist with a zero with Re s ≥ ½ + 9η and |Im s| ≤ y. That one good prime in the class remains after that comes from one more fact: the sum of log p / p over the class diverges (lesson 8.5)."),
            N("Landau's lemma (<code>IsPolar.landau</code>) zet een eenzijdige schatting om in 'geen nulpunt rechts van β'.", "Landau's lemma (<code>IsPolar.landau</code>) turns a one-sided estimate into 'no zero right of β'."))
        + src('zelf gelezen: <a href="%sNew/Endgame/OneSidedCriterion.lean">OneSidedCriterion</a> · <a href="%sLib/Analytic/QuadraticTwist/ZeroFreeTwist.lean">ZeroFreeTwist</a> · <a href="%sLib/Analytic/Landau/PolarLandau.lean">PolarLandau</a>', 'read by me: <a href="%sNew/Endgame/OneSidedCriterion.lean">OneSidedCriterion</a> · <a href="%sLib/Analytic/QuadraticTwist/ZeroFreeTwist.lean">ZeroFreeTwist</a> · <a href="%sLib/Analytic/Landau/PolarLandau.lean">PolarLandau</a>') % (GH, GH, GH))
    b += subject(3, "Wat 'Known result' betekent", "What 'Known result' means",
        P("Boven <code>zero_density_quadTwist</code> en Landau's lemma staat 'Known result: …'. Dat is een <b>verwijzing</b> naar een gepubliceerde stelling, geen aanname. De stellingen hebben in Lean een eigen bewijs; er is in de hele editie geen <code>sorry</code> of <code>axiom</code> (les 2.1). Wat bevestigd moet worden is of het Lean-bewijs echt bij die publicatie past: dat staat als open punt in riemann-rev. Het artikel van riemann-rev over de top van het bewijs (door AI geschreven, sectie 8) meldt dat het voor het nulvrije gebied van de twists geen gepubliceerde stelling in precies deze algemeenheid heeft gevonden, en noemt dit de plek waar een onafhankelijke controle van het analytische deel moet beginnen. Zoals gemeld; ik heb die literatuur niet gelezen.",
          "Above <code>zero_density_quadTwist</code> and Landau's lemma it says 'Known result: …'. That is a <b>reference</b> to a published theorem, not an assumption. In Lean these theorems have their own proofs; the whole edition has no <code>sorry</code> or <code>axiom</code> (lesson 2.1). What has yet to be confirmed is whether the Lean proof really matches that publication: that is an open item in riemann-rev. The riemann-rev paper on the top of the proof (written by AI, section 8) reports that it found no published theorem in exactly this generality for the zero-free region of the twists, and calls this the place where an independent check of the analytic part should begin. As reported; I have not read that literature."))
    b += subject(4, "Is dat 'de beslissende premisse'?", "Is that 'the decisive premise'?",
        P("Dat de nulpuntstatistiek een centraal ingrediënt is, klopt met wat ik in de bron zie. Of het <b>het</b> beslissende is, is een kwestie van woordkeus. Het is een bewezen onderdeel, geen verborgen aanname: het wordt in de bron zelf bewezen. Het nieuwe werk zit in de foutschatting (les 1.4, stellingen A, B, C), die de twee andere ingrediënten laat samenwerken.",
          "That the zero statistic is a central ingredient matches what I see in the source. Whether it is <b>the</b> decisive one is a matter of wording. It is a proved component, not a hidden assumption: it is proved in the source itself. The new work is in the error estimate (lesson 1.4, theorems A, B, C), which makes the other ingredients work together."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat is 'Known result' boven een stelling?", "What is 'Known result' above a theorem?", "c",
         [("een extra axioma", "an extra axiom"), ("een belofte voor later", "a promise for later"), ("een verwijzing naar een gepubliceerde stelling die in Lean ook bewezen is", "a reference to a published theorem that is also proved in Lean")]),
        ("Waar komt het nulvrije gebied voor de twist vandaan?", "Where does the zero-free region for the twist come from?", "a",
         [("uit een nuldichtheidsstelling voor kwadratische twists", "from a zero-density theorem for quadratic twists"), ("uit Mathlib's RiemannHypothesis", "from Mathlib's RiemannHypothesis"), ("uit een axioma", "from an axiom")]),
        ("Wat doet Landau's lemma hier?", "What does Landau's lemma do here?", "b",
         [("het maakt de statistiek", "it produces the statistic"), ("het zet een eenzijdige schatting om in 'geen nulpunt rechts van β'", "it turns a one-sided estimate into 'no zero right of β'"), ("het controleert het bewijs", "it checks the proof")])]))
    L["l2-5"] = page("2.5", "l2-4.html", "l2-6.html",
        ("Waarop leunt het bewijs?", "What does the proof lean on?"),
        ("De keten van drie ingrediënten achter de hoofdstelling, nagelopen in de bron.", "The chain of three ingredients behind the main theorem, followed up in the source."),
        b, "", end=("Volgende: zo volg je het zelf", "Next: how to follow it yourself"), status=STATUS2)

    # ------------------------------------------------------------ 2.6
    b = ""
    b += subject(1, "Vijf vragen bij elke bewering", "Five questions for any claim",
        '<ol><li>%s</li><li>%s</li><li>%s</li><li>%s</li><li>%s</li></ol>' % (
            N("<b>Welke stelling?</b> Gaat het over de vijf eindstellingen of over een tussenstap?", "<b>Which statement?</b> Is it about the five final statements or an intermediate step?"),
            N("<b>Welke versie?</b> Het oorspronkelijke archief of de compacte editie, en welke commit?", "<b>Which version?</b> The original archive or the compact edition, and which commit?"),
            N("<b>Welke controleur?</b> Lean's kernel, nanoda, een andere?", "<b>Which checker?</b> Lean's kernel, nanoda, another one?"),
            N("<b>Welke axioma's?</b> Alleen de drie standaard?", "<b>Which axioms?</b> Only the three standard ones?"),
            N("<b>Wie heeft het herhaald, en deed een proef die moest mislukken ook mislukken?</b>", "<b>Who repeated it, and did a test that had to fail actually fail?</b>")))
    b += subject(2, "Waar vind je wat", "Where to find what",
        '<table class="nice"><tr><th>%s</th><th>%s</th></tr>%s</table>' % (
            N("Plek", "Place"), N("Wat het is", "What it is"),
            "".join('<tr><td>%s</td><td>%s</td></tr>' % row for row in [
                ('<a href="%s">lsernau/grh-lean</a>' % GRH, N("de Lean-code in twee edities: de leesbare (<code>grh</code>) en de compacte (<code>grh-compact</code>). Het oorspronkelijke archief staat elders: op alpo.ge en, in een versie die verder is bewerkt, in leanprover-community/riemann-hypothesis", "the Lean code in two editions: the readable one (<code>grh</code>) and the compact one (<code>grh-compact</code>). The original archive lives elsewhere: at alpo.ge and, in a version that has been worked on further, in leanprover-community/riemann-hypothesis")),
                ('<a href="%s">nasqret/riemann-rev</a>' % RRREPO, N("een uitgeschreven leesversie in gewone wiskundige taal, met per stap de Lean-regels", "a written-out reading edition in ordinary mathematical language, with the Lean lines per step")),
                ('<a href="%s/issues">issues</a>' % GRH, N("openbare vragen en kritiek; kwaliteit loopt sterk uiteen", "public questions and criticism; quality varies widely")),
                ('<a href="https://nasqret.github.io/riemann-rev/writeup/browse/layers/">het bewijs in lagen</a>', N("17 lagen, van de vijf stellingen naar beneden, met definities bij hover (riemann-rev)", "17 layers, from the five theorems downward, with definitions on hover (riemann-rev)")),
                ('<a href="https://nasqret.github.io/riemann-rev/writeup/paper/paper.pdf">paper</a> \u00b7 <a href="https://nasqret.github.io/riemann-rev/writeup/paper/paper2.pdf">vervolg</a> \u00b7 <a href="https://nasqret.github.io/riemann-rev/writeup/paper/tour.pdf">tour</a>', N("drie pdf's van 38, 28 en 62 pagina's, voor wiskundigen geschreven (riemann-rev)", "three PDFs of 38, 28 and 62 pages, written for mathematicians (riemann-rev)")),
                ('Lean Zulip', N("het gesprek van de Lean-gemeenschap over de aankondiging", "the Lean community's conversation about the announcement"))])))
    b += subject(3, "Nieuws en bewijs uit elkaar houden", "Keeping news and evidence apart",
        P("Een krantenbericht dat 'Lean heeft het bevestigd' zegt, is <b>nieuws</b>. Een bouwlogboek met een commit, een uitvoer en de axioma's is <b>bewijs</b>. Een README of een issue is <b>een bewering van iemand</b>. Een goede lezer weet bij elke zin welke van de drie hij voor zich heeft.",
          "A news report saying 'Lean confirmed it' is <b>news</b>. A build log with a commit, an output and the axioms is <b>evidence</b>. A README or an issue is <b>someone's claim</b>. A good reader knows for every sentence which of the three is in front of them."))
    b += subject(4, "Wat nog open staat", "What is still open",
        P("Volgens riemann-rev zelf (stand van eind november) is nog niet gedaan: de lezing door een menselijke referent; een onafhankelijke kernelbouw van deze editie (door een clusterstoring onderbroken; een derde partij meldt in riemann-rev #17 wel zo'n controle); en een vergelijking van Lean's eigen lijst van argumenten per declaratie met de lezingen. Daarnaast telt de catalogus 117 achtergrondverklaringen waarvan de plek in de literatuur 'niet bevestigd' is. Er is inmiddels wel een opzet om dat nalezen over veel mensen te verdelen (arXiv 2612.08225, zie les 5.4); volgens de samenvatting daarvan moet de audit zelf nog gebeuren. Deze cursus doet geen van die dingen. Ze helpt je alleen om de vragen te stellen.",
          "According to riemann-rev itself (state of late November), not yet done: a human referee's reading; an independent kernel build of this edition (interrupted by a cluster downtime; a third party does report such a check in riemann-rev #17); and a comparison of Lean's own list of arguments per declaration with the readings. In addition the catalogue counts 117 background declarations whose place in the literature is 'not confirmed'. There is by now a set-up for dividing that reading over many people (arXiv 2612.08225, see lesson 5.4); according to its abstract the audit itself is still pending. This course does none of these. It only helps you ask the questions."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat is een bouwlogboek met commit en axioma's?", "What is a build log with commit and axioms?", "b",
         [("nieuws", "news"), ("bewijs", "evidence"), ("een mening", "an opinion")]),
        ("Waarom vraag je altijd naar de versie?", "Why always ask about the version?", "a",
         [("er zijn meerdere edities (oorspronkelijk, gemeenschapsversie, leesbaar, compact) en die verschillen", "there are several editions (original, community version, readable, compact) and they differ"), ("omdat het zo hoort", "because that is how it is done"), ("omdat versies er mooi uitzien", "because versions look nice")]),
        ("Wat doet deze cursus niet?", "What does this course not do?", "c",
         [("uitleggen", "explain"), ("vragen stellen", "pose questions"), ("als referent het bewijs goedkeuren", "approve the proof as a referee")])]))
    L["l2-6"] = page("2.6", "l2-5.html", "l2-7.html",
        ("Zo volg je het zelf", "How to follow it yourself"),
        ("Vijf vragen om elke bewering te toetsen, en waar je wat vindt.", "Five questions to test any claim, and where to find what."),
        b, "", end=("Volgende: zelf controleren", "Next: checking it yourself"), status=STATUS2)
    return L
