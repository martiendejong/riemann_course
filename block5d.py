# -*- coding: utf-8 -*-
"""Block 5, lesson 5.4: what exists and how to contribute. Sources: riemann-rev writeup/AGENTS.md (the rules and the six kinds of
evidence), riemann-rev README ('Check it yourself', 'Transparency', 'Corrections'), titles of arXiv preprints seen in a web search
on 2026-12-14 (not read by me beyond titles)."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    RRREPO = "https://github.com/nasqret/riemann-rev"
    STATUS5 = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. De regels en het zes-gradige vocabulaire hieronder komen uit <code>AGENTS.md</code> van riemann-rev. De artikelen die ik noem heb ik alleen aan de titel gezien, niet gelezen. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. The rules and the six-grade vocabulary below come from riemann-rev's <code>AGENTS.md</code>. The papers I mention I have seen only by title, not read. No mathematician has read this.")))

    b = ""
    b += subject(1, "Wat er al bestaat", "What already exists",
        '<table class="nice"><tr><th>%s</th><th>%s</th></tr>%s</table>' % (N("Wat", "What"), N("Waar het voor dient", "What it is for"), "".join('<tr><td>%s</td><td>%s</td></tr>' % (a, N(c, d)) for a, c, d in [
            ('<a href="https://github.com/lsernau/grh-lean">lsernau/grh-lean</a>', "de Lean-code zelf, met openbare issues", "the Lean code itself, with public issues"),
            ('<a href="%s">nasqret/riemann-rev</a>' % RRREPO, "een leesversie in gewone wiskundetaal, met de Lean-regels per stap, de lagenpagina, drie pdf's en de catalogus", "a reading in ordinary mathematical language, with the Lean lines per step, the layers page, three PDFs and the catalogue"),
            ('<a href="https://nasqret.github.io/riemann-proof-atlas/">proof atlas</a>', "de stellingen van het archief op een kaart van de wiskundige literatuur, per vakgebied", "the theorems of the archive on a map of the mathematical literature, by field"),
            ("Lean Zulip", "het gesprek van de Lean-gemeenschap en de eerste verificatiemeldingen", "the Lean community's conversation and the first verification reports"),
            ('<a href="https://math.mit.edu/~drew/grh/">Sutherland (MIT)</a>', "een verificatie met logboeken en checksums, door een buitenstaander", "a verification with logs and checksums, by an outsider"),
            ('<a href="https://arxiv.org/abs/2612.08225">arXiv 2612.08225</a>', "een opzet om het nalezen door mensen te <b>verdelen</b> (A. B. Hassanat, 4 december 2026). Volgens de samenvatting: de leesbare editie van ongeveer 300 000 regels is in 802 bestanden opgedeeld, elk een leeseenheid; een eenheid is klaar na goedkeuring door twee verschillende accounts; de stand telt op in een leeskaart van 16 stappen. De samenvatting zegt zelf dat de menselijke audit nog moet gebeuren. Ik heb alleen de samenvatting gelezen.", "a set-up for <b>dividing</b> the human reading (A. B. Hassanat, 4 December 2026). According to the abstract: the readable edition of about 300,000 lines is split into 802 files, each a review unit; a unit is done after approval by two distinct accounts; the status rolls up into a reading map of 16 steps. The abstract itself says the human audit is still pending. I have read the abstract only."),
            ('<a href="https://arxiv.org/abs/2612.13303">arXiv 2612.13303</a>', "het bewijs samengevat voor een masterstudent wiskunde (Zhou, Terzopoulos, Wu; 8 december 2026). Volgens de samenvatting: een \u2018Proof Breakdown\u2019 van 113 stellingen, elk in één alinea en gecontroleerd door hem in Lean opnieuw op te bouwen, en een \u2018Proof Roadmap\u2019 van zeven vakken. De controle vond 32 kleine onvolkomenheden in namen en toelichting van het origineel, geen ervan een logische fout. Ik heb alleen de samenvatting gelezen.", "the proof summarised for a mathematics graduate student (Zhou, Terzopoulos, Wu; 8 December 2026). According to the abstract: a \u2018Proof Breakdown\u2019 of 113 theorems, each in one paragraph and checked by rebuilding it in Lean, and a \u2018Proof Roadmap\u2019 of seven boxes. The check found 32 minor issues in the names and documentation of the original, none of them a logical error. I have read the abstract only."),
            ('<a href="https://arxiv.org/abs/2612.17783">arXiv 2612.17783</a>', "een strengere nacontrole, QED_LEAF (Bajpai, Rheinbach; 10 december 2026). Volgens de samenvatting: beide edities van het bewijs voor Dirichlet-L-functies kwamen erdoor in 2 en 4 uur, de grote formalisering in 8 uur en 39 minuten, waarbij twee controles op die omvang niet zijn gedraaid. Zie les 2.2.", "a stricter re-check, QED_LEAF (Bajpai, Rheinbach; 10 December 2026). According to the abstract: both editions of the proof for Dirichlet L-functions passed in 2 and 4 hours, the large formalization in 8 hours and 39 minutes, with two checks not run at that size. See lesson 2.2."),
            ('<a href="https://arxiv.org/abs/2612.18066">arXiv 2612.18066</a>', "Gleaner, een doorzoekbare catalogus van de oorspronkelijke inzending (Shen, Shi, Gan; 11 december 2026). Volgens de samenvatting: ruim 81 000 stellingen gecatalogiseerd uit een inzending van 17,4 miljoen regels en ongeveer 825 000 stellingen. Het artikel beoordeelt het bewijs niet.", "Gleaner, a searchable catalogue of the original submission (Shen, Shi, Gan; 11 December 2026). According to the abstract: over 81,000 theorems catalogued from a submission of 17.4 million lines and about 825,000 theorems. The paper does not assess the proof."),
            ("arXiv", "commentaar en audits, bijvoorbeeld 2611.37492 (een altijd-ware voorwaarde), 2611.38553 (‘The Referee Was Right, and So Was Lean’), 2611.38669 en 2611.39024. Ik heb alleen de titels gezien.", "commentary and audits, for example 2611.37492 (an always-true condition), 2611.38553 (‘The Referee Was Right, and So Was Lean’), 2611.38669 and 2611.39024. I have seen the titles only.")]))
        + P("Deze cursus voegt daar één ding aan toe: een rustige, stapsgewijze weg voor wie geen specialist is.", "This course adds one thing to that: a calm, step-by-step road for those who are not specialists."))
    b += subject(2, "Zes soorten zekerheid", "Six kinds of certainty",
        P("Riemann-rev vraagt iedereen die het bewijs uitlegt om bij elke zin te zeggen <b>welk soort bewijsmateriaal erachter staat</b>. Er zijn zes soorten, van sterk naar zwak:",
          "riemann-rev asks everyone who explains the proof to say, for each sentence, <b>what kind of evidence stands behind it</b>. There are six kinds, from strong to weak:")
        + '<table class="nice"><tr><th>%s</th><th>%s</th></tr>%s</table>' % (N("Soort", "Kind"), N("Wat het betekent", "What it means"), "".join('<tr><td><b>%s</b></td><td>%s</td></tr>' % (N(a, bb), N(c, d)) for a, bb, c, d in [
            ("door de kernel gecontroleerd, zoals gemeld door de auteurs", "kernel-checked as reported by the authors", "Lean's kernel accepteert het, volgens degenen die het draaiden.", "Lean's kernel accepts it, according to those who ran it."),
            ("citaat door een programma gecontroleerd", "quotation checked by program", "een programma controleerde dat de aangehaalde Lean-regels kloppen. Niet dat de uitleg klopt.", "a program checked that the quoted Lean lines are right. Not that the explanation is right."),
            ("gelezen door een AI-lezer", "read by an AI reader", "een AI-lezer heeft het naast de bron gelegd.", "an AI reader laid it beside the source."),
            ("beoordeeld door een AI-referent", "refereed by an AI referee", "een onafhankelijke AI heeft het als referent gelezen.", "an independent AI read it as a referee."),
            ("aangenomen (een invoer of een geciteerd klassiek resultaat)", "taken for granted (an Input, or a quoted classical result)", "het wordt niet bewezen maar gebruikt.", "it is not proved but used."),
            ("niet gecontroleerd", "not checked", "niemand heeft het nagekeken.", "nobody has checked it.")]))
        + P("Let op: er staat geen ‘door een mens gelezen’ in de lijst. Dat komt doordat er nog geen mens is die het hele argument heeft nagelezen (les 2.6).",
            "Note that ‘read by a human’ is not in the list. That is because there is not yet a human who has read the whole argument (lesson 2.6)."))
    b += subject(3, "De vier regels voor wie het uitlegt", "The four rules for whoever explains it",
        '<ol><li>%s</li><li>%s</li><li>%s</li><li>%s</li></ol>' % (
            N("<b>De kop is een bewering.</b> Schrijf of suggereer nooit dat de Riemann-hypothese bewezen is.", "<b>The headline is a claim.</b> Never write or imply that the Riemann hypothesis is proved."),
            N("<b>Citeer Lean alleen uit de gepinde commit.</b>", "<b>Quote Lean only from the pinned commit.</b>"),
            N("<b>Houd elk argument en elke hypothese.</b> Een herschrijving die er één weglaat (‘voor vaste P …’) geeft het formele resultaat verkeerd weer.", "<b>Keep every argument and every hypothesis.</b> A rewrite that drops one (‘for fixed P …’) misstates the formal result."),
            N("<b>Noem je bron:</b> de notitie en de Lean-declaratie met regels.", "<b>Cite your source:</b> the note and the Lean declaration with lines."))
        + P("Deze cursus probeert dat te doen: de statusblokken, de pin <code>72fead1</code> en de bronregels onder de lessen. Maar mijn lessen zijn <b>parafrasen</b>. De exacte stelling staat altijd achter de link, en waar ik afwijk, hoor ik het graag.",
            "This course tries to do that: the status blocks, the pin <code>72fead1</code> and the source lines under the lessons. But my lessons are <b>paraphrases</b>. The exact statement is always behind the link, and where I deviate I would like to hear it."))
    b += subject(4, "Hoe je zelf bijdraagt", "How you can contribute yourself",
        '<ul><li>%s</li><li>%s</li><li>%s</li></ul>' % (
            N("<b>Een fout of onduidelijkheid in riemann-rev melden:</b> open een issue in die repository, met de notitie en de Lean-regels. Dat vraagt de README zelf.", "<b>Reporting a mistake or unclear point in riemann-rev:</b> open an issue in that repository, with the note and the Lean lines. The README itself asks for that."),
            N("<b>Een fout in deze cursus melden:</b> een issue in <a href=\"https://github.com/martiendejong/riemann_course/issues\">martiendejong/riemann_course</a>.", "<b>Reporting a mistake in this course:</b> an issue in <a href=\"https://github.com/martiendejong/riemann_course/issues\">martiendejong/riemann_course</a>."),
            N("<b>Zelf nabouwen:</b> dat kan, maar het volledige archief kost uren rekentijd en tientallen gigabytes. De README van riemann-rev geeft de vingerafdrukken (checksums) zodat je zeker weet dat je hetzelfde object controleert.", "<b>Building it yourself:</b> that is possible, but the full archive costs hours of computing and tens of gigabytes. riemann-rev's README gives the fingerprints (checksums) so you can be sure you are checking the same object."))
        + P("Voor de hele keten in één oogopslag: begin bij les 1.1, lees tot en met 1.5, en ga daarna naar de lagenpagina (les 5.3).", "For the whole chain at a glance: start at lesson 1.1, read to 1.5, and then go to the layers page (lesson 5.3)."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Een programma heeft nagegaan dat de aangehaalde Lean-regels kloppen. Welk soort zekerheid is dat?", "A program has checked that the quoted Lean lines are right. What kind of certainty is that?", "b",
         [("door de kernel gecontroleerd", "kernel-checked"), ("citaat door een programma gecontroleerd", "quotation checked by program"), ("door een mens gelezen", "read by a human")]),
        ("Waarom staat ‘door een mens gelezen’ niet in de lijst?", "Why is ‘read by a human’ not in the list?", "c",
         [("omdat mensen niet kunnen lezen", "because humans cannot read"), ("omdat het niet nodig is", "because it is not needed"), ("omdat nog geen mens het hele argument heeft nagelezen", "because no human has yet read the whole argument")]),
        ("Mag je schrijven dat de Riemann-hypothese bewezen is?", "May you write that the Riemann hypothesis is proved?", "a",
         [("nee: de kop is een bewering van de auteurs", "no: the headline is a claim by the authors"), ("ja, altijd", "yes, always"), ("alleen als Lean het zegt", "only if Lean says so")])]))
    L["l5-4"] = page("5.4", "l5-3.html", "l5-5.html",
        ("Wat er bestaat en hoe je bijdraagt", "What exists and how to contribute"),
        ("De hulpmiddelen van anderen, zes soorten zekerheid, vier regels voor wie het uitlegt, en hoe je zelf helpt.", "The tools of others, six kinds of certainty, four rules for whoever explains it, and how you can help."),
        b, "", end=("Volgende: het bewijs in cijfers", "Next: the proof in numbers"), status=STATUS5)
    return L
