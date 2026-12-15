# -*- coding: utf-8 -*-
"""Block 4, lesson 4.4: where the Galois representations come from. Source: header comments of
Lib/GaloisRep/Main/{AvatarCompatibility,SeedRepresentation}.lean, Lib/Cohomology/PointClass/GaloisRep.lean and
Lib/Shimura/IntegralModel/ModelExistence.lean at the pinned commit (read as text; nothing built; proofs not worked through).
The size figure (17,554 code lines, 23.1 %) is my own module-level count of 2026-12-15, not a figure from the source."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    STATUS4 = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
        N("Eerlijk vooraf", "Honest up front"),
        P("Geen bewijs, en niet door een mens nagekeken. Deze les geeft weer wat de koppen van de Lean-bestanden zeggen (commit <code>72fead1</code>, gelezen als tekst, niets gebouwd). Het beeld van een Galois-representatie is een vergelijking, geen definitie. Geen wiskundige heeft dit gelezen.",
          "Not a proof, and not checked by a human. This lesson reports what the headers of the Lean files say (commit <code>72fead1</code>, read as text, nothing built). The picture of a Galois representation is an analogy, not a definition. No mathematician has read this.")))

    def src(a, b, *args):
        return '<p class="src">%s</p>' % N(a % args, b % args)

    b = ""
    b += subject(1, "Waar we waren", "Where we were",
        P("De lessen 4.1 tot en met 4.3 gebruikten steeds <b>Galois-representaties</b> zonder te zeggen wat dat zijn of waar ze vandaan komen. Deze les doet dat, in gewone taal, en laat zien hoeveel van het hele bewijs hieraan opgaat.",
          "Lessons 4.1 to 4.3 kept using <b>Galois representations</b> without saying what they are or where they come from. This lesson does that, in plain language, and shows how much of the whole proof goes into it."))
    b += subject(2, "Het idee: symmetrieën als matrices", "The idea: symmetries as matrices",
        P("Een getalstelsel zoals <i>E</i> uit les 3.1 heeft <b>symmetrieën</b>: manieren om de getallen te verwisselen zonder dat de rekenregels breken. Samen vormen ze de Galois-groep. Een <b>Galois-representatie</b> koppelt aan elke symmetrie een <b>matrix</b> (een vierkant blok getallen), zo dat achter elkaar uitvoeren overeenkomt met matrices vermenigvuldigen. Zo wordt iets abstracts iets waarmee je kunt rekenen.",
          "A number system such as <i>E</i> from lesson 3.1 has <b>symmetries</b>: ways of permuting the numbers without breaking the rules of arithmetic. Together they form the Galois group. A <b>Galois representation</b> attaches a <b>matrix</b> (a square block of numbers) to every symmetry, such that doing one after another corresponds to multiplying matrices. That turns something abstract into something you can compute with.")
        + P("Bij (bijna) elk priemgetal hoort één bijzondere symmetrie, het <b>Frobenius-element</b>. Van zijn matrix kijkt men vooral naar het <b>karakteristieke polynoom</b>: een korte formule die de matrix samenvat. Probeer het voor een matrix van 2 bij 2:",
            "With (almost) every prime goes one special symmetry, the <b>Frobenius element</b>. Of its matrix one mainly looks at the <b>characteristic polynomial</b>: a short formula that summarises the matrix. Try it for a 2 by 2 matrix:")
        + """<div class="figure"><div class="controls">
        <label>a <input id="ma" type="number" value="2" style="width:4em" oninput="cp()"></label>
        <label>b <input id="mb" type="number" value="1" style="width:4em" oninput="cp()"></label>
        <label>c <input id="mc" type="number" value="1" style="width:4em" oninput="cp()"></label>
        <label>d <input id="md" type="number" value="3" style="width:4em" oninput="cp()"></label></div>
        <p id="cpout" class="caption"></p></div>""")
    b += subject(3, "Wat het bewijs ervan nodig heeft", "What the proof needs from them",
        P("Een vorm uit het bewijs heeft bij elk priemgetal een eigen korte formule: het <b>Hecke-polynoom</b>. De stelling die het bewijs gebruikt, zegt volgens de kop van <code>AvatarCompatibility.lean</code>: voor vormen op een definiete unitaire groep zijn de Hecke-polynomen <i>l</i>-adisch dicht bij de karakteristieke polynomen bij de meeste Frobenius-elementen. Vorm en matrix vertellen dus bij elk priemgetal hetzelfde.",
          "A form from the proof has, at every prime, its own short formula: the <b>Hecke polynomial</b>. The theorem the proof uses says, according to the header of <code>AvatarCompatibility.lean</code>: for forms on a definite unitary group the Hecke polynomials are <i>l</i>-adically close to the characteristic polynomials at most Frobenius elements. So form and matrix tell the same thing at every prime.")
        + P("Daardoor kan het bewijs vragen over vormen (zijn twee vormen congruent?) vertalen naar vragen over matrices en cohomologie, en daar werken de gereedschappen uit de lessen 4.1 tot en met 4.3.",
            "That lets the proof translate questions about forms (are two forms congruent?) into questions about matrices and cohomology, and that is where the tools from lessons 4.1 to 4.3 work.")
        + src('<a href="%sLib/GaloisRep/Main/AvatarCompatibility.lean">AvatarCompatibility.lean</a> · zelf gelezen', '<a href="%sLib/GaloisRep/Main/AvatarCompatibility.lean">AvatarCompatibility.lean</a> · read by me', GH))
    b += subject(4, "Waar ze vandaan komen: meetkunde", "Where they come from: geometry",
        P("Zulke representaties bestaan niet vanzelf: ze moeten worden <b>geconstrueerd</b>, en dat gaat via meetkunde. De koppen beschrijven een keten:",
          "Such representations do not exist by themselves: they have to be <b>constructed</b>, and that goes through geometry. The headers describe a chain:")
        + "<ol><li>%s</li><li>%s</li><li>%s</li><li>%s</li></ol>" % (
            N("<b>Een meetkundig object</b>: integrale Kuga–Sato-modellen voor de groep GU(1, n−1), met een congruentierelatie (<code>Lib/Shimura</code>).", "<b>A geometric object</b>: integral Kuga–Sato models for the group GU(1, n−1), with a congruence relation (<code>Lib/Shimura</code>)."),
            N("<b>Cohomologie</b> van dat object: een Hecke-eigensysteem snijdt er een Galois-representatie uit (<code>Lib/Cohomology</code>).", "<b>Cohomology</b> of that object: a Hecke eigensystem cuts a Galois representation out of it (<code>Lib/Cohomology</code>)."),
            N("<b>‘Zaden’</b>: zo ontstaat de representatie eerst voor vormen van oneven rang van een speciaal type (<code>SeedRepresentation</code>).", "<b>‘Seeds’</b>: this first gives the representation for forms of odd rank of a special type (<code>SeedRepresentation</code>)."),
            N("<b>Uitbreiden</b>: door <i>l</i>-adische limieten voor alle eigenvormen van oneven rang, en met één kwadratische afdaling en theta-liften voor even rang.", "<b>Extending</b>: by <i>l</i>-adic limits to all eigenforms of odd rank, and with one quadratic descent and theta lifts for even rank."))
        + src('<a href="%sLib/GaloisRep/Main/SeedRepresentation.lean">SeedRepresentation.lean</a> · <a href="%sLib/Cohomology/PointClass/GaloisRep.lean">PointClass/GaloisRep.lean</a> · <a href="%sLib/Shimura/IntegralModel/ModelExistence.lean">ModelExistence.lean</a> · zelf gelezen', '<a href="%sLib/GaloisRep/Main/SeedRepresentation.lean">SeedRepresentation.lean</a> · <a href="%sLib/Cohomology/PointClass/GaloisRep.lean">PointClass/GaloisRep.lean</a> · <a href="%sLib/Shimura/IntegralModel/ModelExistence.lean">ModelExistence.lean</a> · read by me', GH, GH, GH))
    b += subject(5, "Bekend, maar in een zuinige vorm", "Known, but in a frugal form",
        P("De bron noemt dit een <b>bekend resultaat</b> en verwijst naar Chenevier–Harris (2013), Labesse (2011) en Barnet-Lamb–Gee–Geraghty–Taylor (2014), en voor de meetkunde naar Harris–Taylor (2001), Kottwitz (1992) en Deligne (1969). Maar de Lean-versie bewijst telkens <b>minder dan de literatuur</b>: ‘with no eigenvariety or patching’, en voor de representatie uit cohomologie ‘no dimension or semisimplicity is claimed’. Alleen wat het bewijs nodig heeft, wordt bewezen.",
          "The source calls this a <b>known result</b> and refers to Chenevier–Harris (2013), Labesse (2011) and Barnet-Lamb–Gee–Geraghty–Taylor (2014), and for the geometry to Harris–Taylor (2001), Kottwitz (1992) and Deligne (1969). But the Lean version each time proves <b>less than the literature</b>: ‘with no eigenvariety or patching’, and for the representation from cohomology ‘no dimension or semisimplicity is claimed’. Only what the proof needs is proved.")
        + P("Dat is een patroon in de hele achtergrondbibliotheek, en riemann-rev waarschuwt er ook voor: de formele resultaten zijn vaak zwakkere vormen van klassieke stellingen.",
            "That is a pattern throughout the background library, and riemann-rev warns about it too: the formal results are often weaker forms of classical theorems.", "caption"))
    b += subject(6, "Hoeveel van het bewijs is dit?", "How much of the proof is this?",
        P("Ik heb geteld wat er uit de compacte editie onbereikbaar wordt als je de map <code>Lib/GaloisRep</code> weghaalt: ongeveer <b>17 500 van de 76 100 coderegels, dat is 23 procent</b>. Bijna een kwart van het hele Lean-bewijs dient dus om deze representaties te construeren. Ter vergelijking: de analytische top uit blok 1 is ongeveer 1 250 regels, nog geen 2 procent.",
          "I counted what becomes unreachable in the compact edition if you remove the folder <code>Lib/GaloisRep</code>: about <b>17,500 of the 76,100 lines of code, which is 23 per cent</b>. So almost a quarter of the whole Lean proof serves to construct these representations. For comparison: the analytic top from block 1 is about 1,250 lines, not even 2 per cent.")
        + '<div class="figure"><div style="display:flex;height:1.6em;border-radius:6px;overflow:hidden;font-size:.8em;line-height:1.6em;text-align:center;color:#fff"><span style="width:23%%;background:#a74">23 %%</span><span style="width:2%%;background:#49a"></span><span style="width:75%%;background:#5558">%s</span></div><p class="caption">%s</p></div>' % (
            N("de rest", "the rest"),
            N("oranje: Galois-representaties en wat ze meetrekken; blauw: de analytische top; grijs: al het andere", "orange: Galois representations and what they pull in; blue: the analytic top; grey: everything else"))
        + P("Dit is mijn eigen telling op het niveau van bestanden (welk bestand leest welk bestand), gemaakt op 15 december 2026. Ze is grover dan een telling per stelling, die alleen met Lean zelf kan.",
            "This is my own count at the level of files (which file reads which file), made on 15 December 2026. It is cruder than a count per theorem, which can only be done with Lean itself.", "caption"))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat doet een Galois-representatie, in gewone taal?", "What does a Galois representation do, in plain language?", "a",
         [("ze koppelt aan elke symmetrie van een getalstelsel een matrix", "it attaches a matrix to every symmetry of a number system"), ("ze telt priemgetallen", "it counts primes"), ("ze controleert Lean-bewijzen", "it checks Lean proofs")]),
        ("Wat is het karakteristieke polynoom van de matrix met a = 2, b = 1, c = 1, d = 3?", "What is the characteristic polynomial of the matrix with a = 2, b = 1, c = 1, d = 3?", "c",
         [("X² + 5X + 5", "X² + 5X + 5"), ("X² − 6X + 5", "X² − 6X + 5"), ("X² − 5X + 5", "X² − 5X + 5")]),
        ("Hoe groot is dit onderdeel in mijn telling?", "How large is this part in my count?", "b",
         [("ongeveer 2 procent", "about 2 per cent"), ("ongeveer 23 procent", "about 23 per cent"), ("ongeveer 90 procent", "about 90 per cent")])]))
    js = """function cp(){function v(i){var x=parseInt(document.getElementById(i).value,10);return isNaN(x)?0:x;}
var a=v('ma'),b=v('mb'),c=v('mc'),d=v('md'),t=a+d,dt=a*d-b*c;
function term(n,s){if(n===0)return '';var m=Math.abs(n);return (n<0?' + ':' − ')+(m===1&&s?'':m)+s;}
var poly='X²'+term(t,'X')+(dt===0?'':(dt<0?' − ':' + ')+Math.abs(dt));
document.getElementById('cpout').innerHTML='<span class="nl">spoor a + d = '+t+', determinant ad − bc = '+dt+'. Karakteristiek polynoom: <b>'+poly+'</b></span><span class="en">trace a + d = '+t+', determinant ad − bc = '+dt+'. Characteristic polynomial: <b>'+poly+'</b></span>';}
document.addEventListener('DOMContentLoaded',cp);"""
    L["l4-4"] = page("4.4", "l4-3.html", "l5-1.html",
        ("Galois-representaties: waar ze vandaan komen", "Galois representations: where they come from"),
        ("Wat een Galois-representatie is, hoe het bewijs ze construeert, en hoeveel van het geheel daaraan opgaat.", "What a Galois representation is, how the proof constructs them, and how much of the whole goes into it."),
        b, js, end=("Volgende: blok 5, zelf lezen", "Next: block 5, reading it yourself"), status=STATUS4)
    return L
