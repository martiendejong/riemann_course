# -*- coding: utf-8 -*-
"""Block 4, lesson 4.2: crystalline losses and Kisin modules. Source: header comments of New/Lift/*.lean at the pinned
commit (read as text; nothing built; proofs not worked through)."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    STATUS4 = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. Deze les geeft weer wat de koppen van de Lean-bestanden in <code>New/Lift</code> zeggen (commit <code>72fead1</code>, gelezen als tekst, niets gebouwd). Het is een van de technisch zwaarste delen en ik leg alleen de rol uit, niet het werk zelf. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. This lesson reports what the headers of the Lean files in <code>New/Lift</code> say (commit <code>72fead1</code>, read as text, nothing built). It is one of the technically heaviest parts and I only explain the role, not the work itself. No mathematician has read this.")))

    def src(a, b, *args):
        return '<p class="src">%s</p>' % N(a % args, b % args)

    b = ""
    b += subject(1, "De rol van dit onderdeel", "The role of this part",
        P("In les 4.1 gaf een Selmer-groep een maat voor de noemers. De bron zegt dat een deel van die Selmer-grens het <b>verlies boven <i>l</i></b> betreft: wat er gebeurt bij priemgetallen <i>l</i> die klein zijn vergeleken met de gewichten die voorkomen. De bestanden in <code>New/Lift</code> beperken dat verlies. In hun koppen staat dat steeds: ‘these tools bound the loss above ℓ in the Selmer bound’.",
          "In lesson 4.1 a Selmer group gave a measure of the denominators. The source says that part of that Selmer bound concerns the <b>loss above <i>l</i></b>: what happens at primes <i>l</i> that are small compared with the weights that occur. The files in <code>New/Lift</code> limit that loss. Their headers keep saying: ‘these tools bound the loss above ℓ in the Selmer bound’.")
        + src('<a href="%sNew/Lift/LongGap.lean">LongGap.lean</a> · zelf gelezen', '<a href="%sNew/Lift/LongGap.lean">LongGap.lean</a> · read by me', GH))
    b += subject(2, "Een paar woorden", "A few words",
        '<ul><li>%s</li><li>%s</li><li>%s</li></ul>' % (
            N("<b>Gewicht (jump):</b> in de bron noemt men een sprong een Hodge–Tate-gewicht. Dat zijn gehele getallen die bij een rooster horen.", "<b>Weight (jump):</b> in the source a jump is a Hodge–Tate weight. These are integers that belong to a lattice."),
            N("<b>Kristallijn:</b> een eigenschap van Galois-representaties die in dit deel van het bewijs alle klassen krijgen waar het om gaat (de ‘kristallijne klassen’).", "<b>Crystalline:</b> a property of Galois representations that the classes of interest in this part of the proof have (the ‘crystalline classes’)."),
            N("<b>Kisin-module (Breuil–Kisin-module):</b> een algebraïsch hulpmiddel om kristallijne roosters te beschrijven. De bron noemt dit een bekend resultaat.", "<b>Kisin module (Breuil–Kisin module):</b> an algebraic tool for describing crystalline lattices. The source calls this a known result."))
        + P("Dit zijn korte vertalingen van termen uit de koppen, geen volledige definities.", "These are short translations of terms from the headers, not full definitions.", "caption"))
    b += subject(3, "Wat de resultaten zeggen", "What the results say",
        '<ul><li>%s</li><li>%s</li><li>%s</li></ul>' % (
            N("<b>Cokernels worden gedood.</b> Expliciete machten van <i>p</i> en van het Eisenstein-polynoom doden de cokernels van Kisin-modules op kristallijne uitbreidingen (<code>LongGap</code>).", "<b>Cokernels are killed.</b> Explicit powers of <i>p</i> and of the Eisenstein polynomial kill the cokernels of Kisin modules on crystalline extensions (<code>LongGap</code>)."),
            N("<b>Cupproducten verdwijnen, tot op een macht van <i>l</i>.</b> Een wandeling langs Frobenius-banen maakt cupproducten van kristallijne klassen nul (<code>LongGap</code>).", "<b>Cup products vanish, up to a power of <i>l</i>.</b> A walk along Frobenius orbits makes cup products of crystalline classes zero (<code>LongGap</code>)."),
            N("<b>Een lengtegrens.</b> Kristallijne klassen die niet met congruente duale roosters tot nul cuppen, hebben lengte O(groot gewicht/<i>l</i>) per laag gewicht plus O(rang × vensterbreedte), en lengte nul als er geen kleine negatieve gewichten zijn (<code>ExponentTheorems</code>).", "<b>A length bound.</b> Crystalline classes that do not cup to zero with congruent dual lattices have length O(large weight/<i>l</i>) per low weight plus O(rank × window width), and length zero when there are no small negative weights (<code>ExponentTheorems</code>)."))
        + src('<a href="%sNew/Lift/ExponentTheorems.lean">ExponentTheorems.lean</a> · zelf gelezen', '<a href="%sNew/Lift/ExponentTheorems.lean">ExponentTheorems.lean</a> · read by me', GH))
    b += subject(4, "Waarom ‘onafhankelijk van rang’ telt", "Why ‘independent of the rank’ matters",
        P("De bron benadrukt twee dingen: de exponent is <b>onafhankelijk van de vertakkingsindex</b> (voor tame typen) en er zijn <b>rangvrije</b> exponenten (<code>SparseThickLetters</code>). Mijn lezing van waarom dat uitmaakt: de rang <i>r</i> van de groep waarop de rijen leven is ongeveer <i>x</i>⁵ (les 3.1) en groeit dus met <i>x</i>. Een kost die met de rang meegroeit zou niet betaalbaar zijn. Dat is mijn interpretatie en staat zo niet in de bron.",
          "The source stresses two things: the exponent is <b>independent of the ramification index</b> (for tame types) and there are <b>rank-free</b> exponents (<code>SparseThickLetters</code>). My reading of why that matters: the rank <i>r</i> of the group the rows live on is about <i>x</i>⁵ (lesson 3.1) and therefore grows with <i>x</i>. A cost that grows with the rank would not be affordable. That is my interpretation and it is not stated like this in the source.")
        + src('<a href="%sNew/Lift/SparseThickLetters.lean">SparseThickLetters.lean</a> · zelf gelezen', '<a href="%sNew/Lift/SparseThickLetters.lean">SparseThickLetters.lean</a> · read by me', GH))
    b += subject(5, "De acht bestanden", "The eight files",
        '''<table class="nice"><tr><th>%s</th><th>%s</th></tr>
        <tr><td><code>CokernelKillers</code></td><td>%s</td></tr>
        <tr><td><code>CupProductBound</code></td><td>%s</td></tr>
        <tr><td><code>ExponentLattices</code></td><td>%s</td></tr>
        <tr><td><code>ExponentTheorems</code></td><td>%s</td></tr>
        <tr><td><code>FewLowJumps</code></td><td>%s</td></tr>
        <tr><td><code>HodgeExpansion</code></td><td>%s</td></tr>
        <tr><td><code>LongGap</code></td><td>%s</td></tr>
        <tr><td><code>SparseThickLetters</code></td><td>%s</td></tr></table>''' % (
            N("Bestand", "File"), N("Wat de kop zegt", "What the header says"),
            N("lage en verre gewichtsvensters; machten van <i>p</i> en het Eisenstein-polynoom doden cokernels", "low and far weight windows; powers of <i>p</i> and of the Eisenstein polynomial kill cokernels"),
            N("een cupproduct is een coketen als de klassen lifts hebben waarvan de verschillen netjes paren", "a cup product is a coboundary if the classes have lifts whose differences pair nicely"),
            N("roosters met voorgeschreven exponenten en de kosten van Galois-stappen", "lattices with prescribed exponents and the cost of Galois steps"),
            N("de uiteindelijke exponent- en lengtegrenzen tegen congruente duale roosters", "the final exponent and length bounds against congruent dual lattices"),
            N("een kolengtegrens; cupproducten verdwijnen op die deelmodule", "a colength bound; cup products vanish on that submodule"),
            N("Galois-operatoren verdiepen elementen van Kisin-modules tegen expliciete kosten in <i>p</i>", "Galois operators deepen elements of Kisin modules at explicit cost in <i>p</i>"),
            N("punten, strikte paren en de wandeling langs Frobenius-banen die cupproducten doodt", "points, strictness, safe pairs and the walk along Frobenius orbits that kills cup products"),
            N("een polynoom in de tame generator doodt cokernels onafhankelijk van de vertakkingsindex; rangvrije exponenten", "a polynomial in the tame generator kills cokernels independently of the ramification index; rank-free exponents")))
    b += subject(6, "Wat bekend is", "What is known",
        P("De koppen vermelden dat veel onderdelen bekend zijn: nul cokernel voor gewichten van één teken, cupproducten via Ext, torsiegrenzen via Sen-operatoren. Verwant werk volgens de bron: Čoupek–Gazaki–Marmora (2026), Gao–Liu (2024), Chang–Diamond (2011) en Iovita–Marmora (2015). Nieuw is volgens de bron het samenstellen, met expliciete machten en exponenten die niet van vertakking of rang afhangen.",
          "The headers mention that many components are known: zero cokernel for weights of one sign, cup products via Ext, torsion bounds via Sen operators. Related work according to the source: Čoupek–Gazaki–Marmora (2026), Gao–Liu (2024), Chang–Diamond (2011) and Iovita–Marmora (2015). New according to the source is the assembly, with explicit powers and exponents that do not depend on ramification or rank.")
        + P("Of ‘nieuw’ klopt, kan ik niet beoordelen.", "Whether ‘new’ is right I cannot judge.", "caption"))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Waarvoor dienen de bestanden in New/Lift in het bewijs?", "What are the files in New/Lift for in the proof?", "c",
         [("om priemgetallen te tellen", "to count primes"), ("om Lean te testen", "to test Lean"), ("om het verlies boven l in de Selmer-grens te begrenzen", "to bound the loss above l in the Selmer bound")]),
        ("Wat bedoelt de bron met een ‘jump’?", "What does the source mean by a ‘jump’?", "a",
         [("een Hodge–Tate-gewicht", "a Hodge–Tate weight"), ("een fout in het bewijs", "an error in the proof"), ("een sprong in de grafiek van ζ", "a jump in the graph of ζ")]),
        ("Waarom is een rangvrije exponent nuttig volgens mijn lezing?", "Why is a rank-free exponent useful in my reading?", "b",
         [("omdat de rang klein is", "because the rank is small"), ("omdat de rang ongeveer x⁵ groeit en kosten daar niet van mogen afhangen", "because the rank grows about x⁵ and costs must not depend on it"), ("omdat Lean het eist", "because Lean demands it")])]))
    L["l4-2"] = page("4.2", "l4-1.html", "l4-3.html",
        ("Kristallijne verliezen en Kisin-modules", "Crystalline losses and Kisin modules"),
        ("Hoe het bewijs het verlies bij kleine priemgetallen begrenst, en waarom de kosten niet van rang of vertakking mogen afhangen.", "How the proof bounds the loss at small primes, and why the costs must not depend on rank or ramification."),
        b, "", end=("Volgende: Ribet, Taylor\u2013Wiles en de even klassen", "Next: Ribet, Taylor\u2013Wiles and the even classes"), status=STATUS4)
    return L
