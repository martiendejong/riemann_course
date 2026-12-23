# -*- coding: utf-8 -*-
"""Generates lessons 1.2 to 1.5 (bilingual NL/EN) and the index. Lesson 1.1 is hand-written (l1-1.html).
Source material: riemann-rev write-up, units 151, 153, 154, 155 and the overview (pinned grh-lean commit 72fead1)."""
import io, os

PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
GH = "https://github.com/lsernau/grh-lean/blob/" + PIN + "/grh-compact/src/"
RR = "https://github.com/nasqret/riemann-rev/tree/main/writeup/structured-proofs"


def N(nl, en):
    return '<span class="nl">%s</span><span class="en">%s</span>' % (nl, en)


def P(nl, en, cls=""):
    c = (" " + cls) if cls else ""
    return '<p class="nl%s">%s</p>\n    <p class="en%s">%s</p>' % (c, nl, c, en)


def subject(num, nl, en, body):
    return ('  <div class="subject">\n    <h2><span class="snum">%s</span>%s</h2>\n    %s\n  </div>\n'
            % (num, N(nl, en), body))


def quiz(qs):
    out = ['<div class="quiz">']
    for i, (qnl, qen, ans, opts) in enumerate(qs, 1):
        out.append('<div class="q" data-answer="%s"><p class="qq">%s</p>' % (ans, N(qnl, qen)))
        for letter, (onl, oen) in zip("abc", opts):
            out.append('<label><input type="radio" name="q%d" value="%s"> %s</label>' % (i, letter, N(onl, oen)))
        out.append('</div>')
    out.append('<button onclick="checkQuiz(this)">%s</button><div class="quiz-result"></div></div>' % N("Controleer", "Check"))
    return "\n".join(out)


STATUS = ('<div class="callout warn"><div class="title">%s</div>%s</div>' % (
    N("Eerlijk vooraf", "Honest up front"),
    P("Geen bewijs, en niet door een mens nagekeken: deze les is door AI geschreven uit de gestructureerde bewijzen van riemann-rev en de gepinde Lean-bron (commit 72fead1). Het argument is niet door referenten beoordeeld, en deze les is door geen wiskundige gelezen. Wat 'gecontroleerd' wel en niet betekent, staat in les 2.1.",
      "Not a proof, and not checked by a human: this lesson was written by AI from riemann-rev's structured proofs and the pinned Lean source (commit 72fead1). The argument has not been refereed, and no mathematician has read this lesson. What 'checked' does and does not mean is in lesson 2.1.")))


def page(num, prev_href, next_href, title, lead, body, script="", end=("Einde van blok 1", "End of block 1"), status=None):
    nl_t, en_t = title
    nl_l, en_l = lead
    nxt = ('<a href="%s">%s →</a>' % (next_href, N("Volgende les", "Next lesson"))) if next_href else '<span style="opacity:.6">%s</span>' % N(*end)
    return u"""<!DOCTYPE html>
<html lang="nl" data-lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Les {num} · {nl_t}</title>
<link rel="stylesheet" href="style.css">
<script src="lang.js"></script>
<script src="quiz.js"></script>
</head>
<body>
<div class="topbar">
  <div class="brand"><a href="index.html" style="color:inherit">RIEMANN<span class="dot">·</span>CURSUS</a></div>
  <div class="langswitch"><button data-lang="nl">NL</button><button data-lang="en">EN</button></div>
</div>
<div class="wrap">
  <div class="lesson-header">
    <div class="crumbs"><a href="index.html">{cursus}</a> › <b>{num}</b></div>
    <h1 class="nl">{nl_t}</h1><h1 class="en">{en_t}</h1>
    <p class="lead nl">{nl_l}</p><p class="lead en">{en_l}</p>
  </div>
  {status}
{body}
  <p class="src">{fb}</p>
  <div class="lesson-nav"><a href="{prev}">← {vorige}</a> {nxt}</div>
</div>
<script>
{script}
</script>
</body>
</html>
""".format(num=num, nl_t=nl_t, en_t=en_t, nl_l=nl_l, en_l=en_l, status=(status or STATUS), body=body, script=script,
           fb=N("Fout gevonden of iets onduidelijk? <a href=\"https://github.com/martiendejong/riemann_course/issues\">Meld het als issue</a>.", "Found a mistake or something unclear? <a href=\"https://github.com/martiendejong/riemann_course/issues\">Report it as an issue</a>."),
           prev=prev_href, nxt=nxt, cursus=N("Cursus", "Course"), vorige=N("Vorige les", "Previous lesson"))


lessons = {}

# ---------------------------------------------------------------- 1.2
b = ""
b += subject(1, "Waar het zware werk zit", "Where the heavy work sits",
  P("In les 1.1 stonden er vijf stellingen. Eén daarvan, <b>stelling 3</b>, zegt: <i>rechts van de lijn zit geen enkel nulpunt.</i> De andere vier volgen daar vrij snel uit. In deze les zie je hoe.",
    "In lesson 1.1 there were five theorems. One of them, <b>theorem 3</b>, says: <i>there is no zero to the right of the line.</i> The other four follow from it fairly quickly. In this lesson you see how."))
b += subject(2, "De spiegel", "The mirror",
  P("De functie heeft een bijzondere eigenschap: de kaart is <b>gespiegeld</b> rond de lijn. Een punt links van de lijn en zijn spiegelbeeld rechts ervan horen bij elkaar: is er een nulpunt aan de ene kant, dan ook aan de andere. (Dit heet de functionaalvergelijking; de saaie nulpunten −2, −4, −6 … vallen hier buiten.)",
    "The function has a special property: the map is <b>mirrored</b> around the line. A point left of the line and its mirror image on the right belong together: if there is a zero on one side, there is one on the other. (This is called the functional equation; the dull zeros −2, −4, −6 … fall outside it.)")
  + P("Probeer het: kies een plek in de strook en kijk waar het spiegelbeeld ligt.", "Try it: pick a spot in the strip and see where its mirror image lies.")
  + '''<div class="figure"><svg viewBox="0 0 560 180" role="img" aria-label="mirror">
      <rect x="80" y="10" width="400" height="160" fill="#8882"/>
      <line x1="280" y1="10" x2="280" y2="170" stroke="#d33" stroke-width="3"/>
      <text x="286" y="24" font-size="12" fill="#d33">½</text>
      <circle id="pt" cx="200" cy="90" r="8" fill="#36c"/><circle id="mp" cx="360" cy="90" r="8" fill="none" stroke="#36c" stroke-width="3"/>
      <text x="84" y="164" font-size="11" fill="currentColor">0</text><text x="468" y="164" font-size="11" fill="currentColor">1</text></svg>
    <div class="controls"><label>%s <input id="re" type="range" min="0.05" max="0.95" step="0.01" value="0.30" oninput="mirror()"> <b id="rv">0.30</b></label></div>
    <p id="mt" class="caption"></p></div>''' % N("Plaats van het punt:", "Position of the point:"))
b += subject(3, "Het trucje", "The trick",
  P("Neem aan dat stelling 3 waar is (geen nulpunt rechts). Stel dat er toch een nulpunt <i>links</i> van de lijn zat. Dan zit zijn spiegelbeeld <i>rechts</i>. Maar daar mag niets zitten. Dat kan dus niet, en er blijft alleen de lijn zelf over.",
    "Assume theorem 3 is true (no zero on the right). Suppose there were a zero <i>left</i> of the line. Then its mirror image sits <i>right</i> of it. But nothing may sit there. So that cannot happen, and only the line itself remains.")
  + P("In de Lean-tekst staat dit bijna letterlijk: het bewijs past stelling 3 toe op het punt <i>s</i> én op het spiegelpunt <i>1 − s</i>. Hetzelfde gebeurt voor de hele familie verwante functies; daar is het spiegelbeeld een nauwe verwant uit dezelfde familie.",
      "In the Lean text this appears almost literally: the proof applies theorem 3 to the point <i>s</i> <i>and</i> to the mirror point <i>1 − s</i>. The same happens for the whole family of related functions; there the mirror image is a close relative from the same family.")
  + P("De bron behandelt de randgevallen apart (het punt 0 en de saaie nulpunten), zodat de uitspraak niet te veel zegt. Daar gaan we hier niet op in.",
      "The source treats edge cases separately (the point 0 and the dull zeros) so that the statement does not claim too much. We skip those here."))
b += subject(4, "Wat dit betekent", "What this means",
  P("Alle vijf stellingen komen uit <b>één</b> zware stelling plus een korte spiegelredenering. In de bron zijn dat <code>New.grh</code> (stelling 3) en de twee korte gevolgen <code>New.zeros_on_line</code> en <code>New.zeta_zeros_on_line</code>. Alles wat nog komt in de cursus gaat over het bewijs van die ene stelling.",
    "All five theorems come from <b>one</b> heavy theorem plus a short mirror argument. In the source these are <code>New.grh</code> (theorem 3) and the two short consequences <code>New.zeros_on_line</code> and <code>New.zeta_zeros_on_line</code>. Everything still to come in the course is about proving that one theorem.")
  + P("In de leeskaart van riemann-rev is dit stap 1 (\"Reflection\") van de route.", "In riemann-rev's reading map this is step 1 (\"Reflection\") of the route.", "caption")
  + '<p><a href="%sNew/Main.lean#L174-L204">Main.lean, 174-204</a> · <a href="%s">riemann-rev, units 154/155</a></p>' % (GH, RR))
b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
    ("Waarom is er rechts van de lijn niets, links ook niets?", "Why is there nothing left of the line if there is nothing right of it?", "b",
     [("omdat Lean het zegt", "because Lean says so"), ("omdat een nulpunt links een spiegelbeeld rechts heeft", "because a zero on the left has a mirror image on the right"), ("omdat links geen getallen bestaan", "because no numbers exist on the left")]),
    ("Hoeveel zware stellingen blijven er over na de spiegelredenering?", "How many heavy theorems remain after the mirror argument?", "a",
     [("één", "one"), ("vijf", "five"), ("geen", "none")]),
    ("Wat blijft er over als beide zijden zijn uitgesloten?", "What remains once both sides are excluded?", "c",
     [("niets", "nothing"), ("de hele strook", "the whole strip"), ("de lijn zelf", "the line itself")])]))
js = """function mirror(){var r=parseFloat(document.getElementById('re').value);document.getElementById('rv').textContent=r.toFixed(2);
var x=80+r*400,m=80+(1-r)*400;document.getElementById('pt').setAttribute('cx',x);document.getElementById('mp').setAttribute('cx',m);
var nl,en;if(Math.abs(r-0.5)<0.015){nl='Op de lijn: hier mogen nulpunten zitten.';en='On the line: zeros are allowed here.';}
else if(r>0.5){nl='Rechts van de lijn: stelling 3 verbiedt hier een nulpunt.';en='Right of the line: theorem 3 forbids a zero here.';}
else{nl='Links van de lijn: het spiegelbeeld ligt rechts, waar niets mag zitten. Dus ook hier niet.';en='Left of the line: the mirror image lies on the right, where nothing may sit. So not here either.';}
document.getElementById('mt').innerHTML='<span class="nl">'+nl+'</span><span class="en">'+en+'</span>';}
document.addEventListener('DOMContentLoaded',mirror);"""
lessons["l1-2"] = page("1.2", "l1-1.html", "l1-3.html",
    ("Eén stelling doet het zware werk", "One theorem does the heavy work"),
    ("Een spiegel verbergt de helft van het werk.", "A mirror hides half the work."), b, js)

# ---------------------------------------------------------------- 1.3
b = ""
b += subject(1, "Waarom priemgetallen?", "Why primes?",
  P("Priemgetallen (2, 3, 5, 7, 11 …) zijn de bouwstenen van alle gehele getallen. De som uit les 1.1 is stiekem een boekhouding van priemgetallen. Daarom zegt iets over de priemgetallen ook iets over de nulpunten.",
    "Primes (2, 3, 5, 7, 11 …) are the building blocks of all whole numbers. The sum from lesson 1.1 is secretly a bookkeeping of primes. That is why something about primes also says something about zeros.")
  + P("Probeer: hoeveel priemgetallen zijn er tot een grens? Ze liggen onregelmatig, maar een nette vuistregel (ongeveer x gedeeld door ln x) zit er al dicht bij.",
      "Try: how many primes are there up to a limit? They are irregular, but a neat rule of thumb (about x divided by ln x) comes close.")
  + '''<div class="figure"><div class="controls"><label>%s <input id="x" type="range" min="10" max="5000" step="10" value="100" oninput="primes()"> <b id="xv">100</b></label></div>
    <div class="stat-row"><div class="stat">%s <b id="cnt">–</b></div><div class="stat">%s <b id="est">–</b></div></div></div>''' % (
      N("Grens x:", "Limit x:"), N("priemgetallen tot x: ", "primes up to x: "), N("vuistregel: ", "rule of thumb: ")))
b += subject(2, "Het idee in één beeld", "The idea in one picture",
  P("Denk aan de nulpunten als verborgen tonen in een geluid. Het geluid is de manier waarop de priemgetallen verdeeld zijn. Als het geluid heel zuiver is (de fout in het priemtelwerk is klein), dan kunnen er geen losse tonen zijn die ver van de lijn zitten. Dit is een <b>vergelijking</b>, geen bewijs.",
    "Think of the zeros as hidden notes in a sound. The sound is the way the primes are distributed. If the sound is very clean (the error in the prime count is small), no stray notes can be hiding far from the line. This is an <b>analogy</b>, not a proof."))
b += subject(3, "Wat het bewijs precies telt", "What the proof actually counts",
  P("Het bewijs telt niet gewoon priemgetallen. Het neemt een priemgetal <i>d</i> en een modulus <i>M</i>, en geeft elke macht van een priemgetal een gewicht. Het gewicht is alleen niet nul voor getallen die rest 1 geven bij deling door <i>M</i>, en dan alleen voor machten van <i>d</i> zelf en voor oneven machten van priemgetallen die in het getalstelsel van ℚ(√−d) niet 'splitsen'. Priemgetallen die wel splitsen krijgen gewicht 0. Daarna kijkt het naar het verschil tussen wat die som zou moeten zijn en wat ze is: de <b>restfout</b>.",
    "The proof does not just count primes. It takes a prime <i>d</i> and a modulus <i>M</i>, and gives each power of a prime a weight. The weight is non-zero only for numbers that leave remainder 1 on division by <i>M</i>, and then only for powers of <i>d</i> itself and for odd powers of primes that do not 'split' in the number system of ℚ(√−d). Primes that do split get weight 0. Then it looks at the difference between what that sum should be and what it is: the <b>remainder</b>.")
  + P("Belangrijk: men hoeft maar naar <b>één kant</b> van de fout te kijken; een bovengrens is genoeg. Dat komt door een oud lemma van Landau, dat vraagt dat alle storende bijdragen hetzelfde teken hebben. De nulpunten van de gewone L-functies tellen hier met het ene teken, die van hun 'twists' met <i>d</i> met het andere. Het bewijs kiest <i>d</i> zo dat de twists in het gebied dat ertoe doet geen nulpunt hebben (les 2.5). Een eerdere versie van deze les zei dat het aan de niet-negatieve gewichten lag; dat was te simpel.",
      "Important: one only needs to look at <b>one side</b> of the error; an upper bound is enough. That is due to an old lemma of Landau, which asks that all disturbing contributions have the same sign. The zeros of the plain L-functions count with one sign here, those of their 'twists' by <i>d</i> with the other. The proof chooses <i>d</i> so that the twists have no zero in the region that matters (lesson 2.5). An earlier version of this lesson said it was due to the non-negative weights; that was too simple."))
b += subject(4, "De omzetting: kleine fout geeft geen nulpunt", "The switch: small error means no zero",
  P("Het kernlemma (<code>entireL_ne_zero_of_primeError_le</code>) zegt, in gewone taal: als de restfout voor grote x hoogstens <i>x</i> tot de macht (β − 1) is, waarbij β iets boven ½ ligt, dan heeft geen enkele van de L-functies een nulpunt rechts van β. Hoe kleiner de toegestane fout, hoe verder naar links de uitgesloten zone reikt.",
    "The key lemma (<code>entireL_ne_zero_of_primeError_le</code>) says, in plain words: if the remainder for large x is at most <i>x</i> to the power (β − 1), with β a little above ½, then none of the L-functions has a zero to the right of β. The smaller the allowed error, the further left the excluded zone reaches.")
  + P("Het bewijs laat daarna zien dat de fout klein genoeg is: hoogstens x tot de macht (8ε − ½), met ε zo klein als je wilt. Zo kom je bij elk β boven ½. Dat is stelling 3.",
      "The proof then shows the error is small enough: at most x to the power (8ε − ½), with ε as small as you like. That gets you to any β above ½. That is theorem 3.")
  + P("Eén extra detail: de grens moet gelden voor <b>elk</b> priemgetal <i>d</i> uit een vaste klasse. Het lemma kiest daaruit zelf één <i>d</i>, afhankelijk van het nulpunt dat het wil uitsluiten, met een stelling over hoe vaak zulke functies nulpunten hebben (les 2.5).",
      "One extra detail: the bound has to hold for <b>every</b> prime <i>d</i> in a fixed class. The lemma itself picks one <i>d</i> from it, depending on the zero it wants to exclude, using a theorem about how often such functions have zeros (lesson 2.5).")
  + '<p><a href="%sNew/Endgame/OneSidedCriterion.lean">OneSidedCriterion.lean</a> · <a href="%sNew/Endgame/PrimeError.lean">PrimeError.lean</a> · <a href="%s">riemann-rev, unit 151</a></p>' % (GH, GH, RR))
b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
    ("Waarom is één bovengrens voor de fout genoeg?", "Why is one upper bound on the error enough?", "c",
     [("omdat de ondergrens altijd 0 is", "because the lower bound is always 0"), ("omdat Lean beide kanten checkt", "because Lean checks both sides"), ("door het lemma van Landau, nadat de twists onschadelijk zijn gemaakt", "by Landau's lemma, once the twists have been made harmless")]),
    ("Wat volgt uit een kleine restfout?", "What follows from a small remainder?", "a",
     [("een zone zonder nulpunten rechts van ½", "a zone with no zeros right of ½"), ("dat er geen priemgetallen zijn", "that there are no primes"), ("dat alle nulpunten reëel zijn", "that all zeros are real")]),
    ("Is het beeld van 'verborgen tonen' een bewijs?", "Is the 'hidden notes' picture a proof?", "b",
     [("ja", "yes"), ("nee, het is een vergelijking", "no, it is an analogy"), ("alleen voor ζ", "only for ζ")])]))
js = """function primes(){var x=parseInt(document.getElementById('x').value,10);document.getElementById('xv').textContent=x;
var s=new Array(x+1).fill(true),c=0;s[0]=s[1]=false;for(var i=2;i<=x;i++){if(s[i]){c++;for(var j=i*i;j<=x;j+=i)s[j]=false;}}
document.getElementById('cnt').textContent=c;document.getElementById('est').textContent=(x/Math.log(x)).toFixed(0);}
document.addEventListener('DOMContentLoaded',primes);"""
lessons["l1-3"] = page("1.3", "l1-2.html", "l1-4.html",
    ("Van priemgetallen naar nulpunten", "From primes to zeros"),
    ("Een kleine fout in het priemtelwerk laat geen nulpunt toe.", "A small error in the prime count leaves no room for a zero."), b, js)

# ---------------------------------------------------------------- 1.4
b = ""
b += subject(1, "Het probleem dat nog overblijft", "The problem that remains",
  P("Uit les 1.3: we moeten laten zien dat de restfout van de priemsom klein is. Hoe bewijs je dat? Dit bewijs doet het met een <b>sandwich</b>: één getal wordt tussen een plafond en een vloer geklemd. Dan kan het plafond niet lager zijn dan de vloer, en dat dwingt de fout klein te zijn.",
    "From lesson 1.3: we must show that the remainder of the prime sum is small. How do you prove that? This proof does it with a <b>sandwich</b>: one number is squeezed between a ceiling and a floor. The ceiling cannot be lower than the floor, and that forces the error to be small."))
b += subject(2, "Plafond en vloer", "Ceiling and floor",
  P("Het getal dat wordt geklemd is een <b>volume</b> (een inhoud) van een blok dat uit speciale objecten ('vormen') is opgebouwd. De objecten zelf zijn zeer abstract; je hoeft ze nu niet te kennen. Wat telt is de rol van drie stellingen:",
    "The number being squeezed is a <b>volume</b> of a block built from special objects ('forms'). The objects themselves are very abstract; you do not need them yet. What matters is the role of three theorems:")
  + '''<table class="nice"><tr><th>%s</th><th>%s</th></tr>
      <tr><td><b>A</b> · %s</td><td>%s</td></tr>
      <tr><td><b>B</b> · %s</td><td>%s</td></tr>
      <tr><td><b>C</b> · %s</td><td>%s</td></tr></table>''' % (
      N("Stelling", "Theorem"), N("Wat ze zegt, in gewone taal", "What it says, in plain words"),
      N("korte vormen", "short forms"), N("Je kunt vormen vinden die allemaal klein zijn. Dat geeft een <b>plafond</b> voor het volume.", "You can find forms that are all small. That gives a <b>ceiling</b> for the volume."),
      N("genoeg vormen", "enough forms"), N("Er zijn er genoeg om het blok echt te vullen, zodat het plafond meetelt.", "There are enough of them to really fill the block, so the ceiling counts."),
      N("gehele vormen zijn lang", "integral forms are long"), N("Vormen die aan een gehelen-eis voldoen kunnen niet klein zijn. Dat geeft een <b>vloer</b>.", "Forms that satisfy an integrality requirement cannot be small. That gives a <b>floor</b>.")))
b += subject(3, "Waarom het werkt: het grote getal valt weg", "Why it works: the big number cancels",
  P("Het blok heeft een grote hoofdgrootte. Die komt <b>zowel in het plafond als in de vloer</b> voor, en verdwijnt dus als je ze naast elkaar legt. Wat overblijft is een kleine ongelijkheid, <b>(⋆)</b>: de restfout (maal het aantal theta-liften <i>m</i>, ongeveer √x) is hoogstens een foutmarge. Die marge is op zichzelf een groot getal; klein wordt het geheel pas na delen (zie hieronder).",
    "The block has a large main size. It appears <b>in both the ceiling and the floor</b>, so it disappears when you set them side by side. What remains is a small inequality, <b>(⋆)</b>: the remainder (times the number of theta lifts <i>m</i>, about √x) is at most an error margin. That margin is a large number in itself; the whole becomes small only after dividing (see below).")
  + P("Verschuif de hoofdgrootte hieronder: plafond en vloer bewegen samen, en het gat ertussen blijft even groot. De getallen zijn <b>alleen ter illustratie</b>, niet uit het bewijs.",
      "Move the main size below: ceiling and floor move together, and the gap between them stays the same. The numbers are <b>illustration only</b>, not from the proof.")
  + '''<div class="figure"><svg viewBox="0 0 560 220"><rect x="60" y="10" width="440" height="200" fill="none" stroke="currentColor" stroke-opacity=".3"/>
      <rect id="gap" x="60" y="80" width="440" height="40" fill="#36c3"/>
      <line id="ceil" x1="60" y1="80" x2="500" y2="80" stroke="#d33" stroke-width="3"/><line id="flr" x1="60" y1="120" x2="500" y2="120" stroke="#3a3" stroke-width="3"/>
      <text id="tc" x="66" y="72" font-size="12" fill="#d33"></text><text id="tf" x="66" y="138" font-size="12" fill="#3a3"></text></svg>
    <div class="controls"><label>%s <input id="H" type="range" min="0" max="100" value="50" oninput="sand()"> <b id="hv">50</b></label></div>
    <p class="caption">%s</p></div>''' % (N("Hoofdgrootte:", "Main size:"),
        N("De blauwe strook is het gat; de ongelijkheid (⋆) zegt dat dit gat niet negatief kan zijn.", "The blue band is the gap; inequality (⋆) says this gap cannot be negative.")))
b += subject(4, "Waarom een wortel?", "Why a square root?",
  P("De ongelijkheid (⋆) begrenst niet de restfout zelf maar <i>m</i> keer de restfout, waarbij <i>m</i> het aantal theta-liften is. Deel dus door <i>m</i>. De bron legt vast dat <i>m</i> tussen √<i>x</i> en 2√<i>x</i> ligt, en dus komt er een factor 1/√<i>x</i> uit. De Lean-tekst zegt het in één regel: ‘the saving x^(-1/2) is 1/m’. Dat is de wortel uit de Riemann-hypothese.",
    "Inequality (⋆) does not bound the remainder itself but <i>m</i> times the remainder, where <i>m</i> is the number of theta lifts. So divide by <i>m</i>. The source fixes <i>m</i> between √<i>x</i> and 2√<i>x</i>, and so a factor 1/√<i>x</i> comes out. The Lean text says it in one line: ‘the saving x^(-1/2) is 1/m’. That is the square root of the Riemann hypothesis.")
  + P("Waarom mag <i>m</i> niet groter zijn? In de bron is de bovengrens 2√<i>x</i> een eis, geen uitkomst van een afweging. Volgens de uiteenzetting van W. D. Banks (arXiv 2612.09198, sectie 9.1) is ze vooral nodig in stelling C: daar kost elke lift iets dat met <i>m</i> meegroeit, en dat moet binnen een budget passen. Een eerdere versie van deze les gaf een uitleg met twee kosten die elkaar in evenwicht houden; Banks noemt dat beeld een vuistregel en geen uitspraak van de bron.",
      "Why may <i>m</i> not be larger? In the source the upper bound 2√<i>x</i> is a requirement, not the outcome of a trade-off. According to the exposition by W. D. Banks (arXiv 2612.09198, section 9.1) it is needed chiefly in theorem C: there every lift costs something that grows with <i>m</i>, and that has to fit within a budget. An earlier version of this lesson gave an explanation with two costs in balance; Banks calls that picture a heuristic and not a statement of the source.")
  + P("In de Lean-tekst staat ook wat er na het delen overblijft: de eerste term is hoogstens een constante maal log<sup>6</sup> <i>b</i> / √<i>x</i>.", "The Lean text also says what remains after dividing: the first term is at most a constant times log<sup>6</sup> <i>b</i> / √<i>x</i>.", "caption"))
b += subject(5, "Wat we hier nog niet uitleggen", "What we do not explain yet",
  P("Wát de vormen precies zijn, en waarom de stellingen A, B en C waar zijn, vraagt veel meer wiskunde (theta-liften, hoogten en Galois-representaties). Dat komt in latere blokken, of we behandelen het als zwarte doos met bron. Deze les geeft alleen de <b>vorm</b> van de redenering. De lessen 3.2 en 3.3 laten zien hoe dit er in Lean uitziet.",
    "What the forms are exactly, and why theorems A, B and C are true, takes much more mathematics (theta lifts, heights and Galois representations). That comes in later blocks, or we treat it as a black box with a source. This lesson gives only the <b>shape</b> of the reasoning. Lessons 3.2 and 3.3 show what it looks like in Lean.")
  + '<p><a href="%sNew/Main.lean">Main.lean (⋆)</a> · <a href="%sNew/Endgame/ShortAndEnough.lean">ShortAndEnough.lean (A, B)</a> · <a href="%sNew/Endgame/LongForms.lean">LongForms.lean (C)</a> · <a href="%s">riemann-rev, units 151/154</a></p>' % (GH, GH, GH, RR))
b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
    ("Wat klemt de sandwich?", "What does the sandwich squeeze?", "a",
     [("een volume tussen plafond en vloer", "a volume between ceiling and floor"), ("een priemgetal", "a prime"), ("de lijn Re s = ½", "the line Re s = ½")]),
    ("Wat gebeurt er met het grote getal?", "What happens to the big number?", "c",
     [("het wordt nul gemaakt door Lean", "Lean sets it to zero"), ("het blijft staan", "it stays"), ("het valt aan beide kanten weg", "it cancels on both sides")]),
    ("Welke stelling geeft de vloer?", "Which theorem gives the floor?", "b",
     [("A", "A"), ("C", "C"), ("B", "B")])]))
js = """function sand(){var h=parseInt(document.getElementById('H').value,10);document.getElementById('hv').textContent=h;
var y=190-h*1.6;var c=y-20,f=y+20;
document.getElementById('ceil').setAttribute('y1',c);document.getElementById('ceil').setAttribute('y2',c);
document.getElementById('flr').setAttribute('y1',f);document.getElementById('flr').setAttribute('y2',f);
document.getElementById('gap').setAttribute('y',c);document.getElementById('gap').setAttribute('height',40);
document.getElementById('tc').setAttribute('y',c-6);document.getElementById('tf').setAttribute('y',f+16);
document.getElementById('tc').textContent='plafond / ceiling: '+(h+10);document.getElementById('tf').textContent='vloer / floor: '+(h-10);}
document.addEventListener('DOMContentLoaded',sand);"""
lessons["l1-4"] = page("1.4", "l1-3.html", "l1-5.html",
    ("De sandwich", "The sandwich"),
    ("Een volume tussen plafond en vloer dwingt de fout klein te zijn.", "A volume between ceiling and floor forces the error to be small."), b, js)

# ---------------------------------------------------------------- 1.5
b = ""
b += subject(1, "De hele route in vijf stappen", "The whole route in five steps",
  P("Nu kun je de route van boven naar beneden volgen. Klik een stap open voor de korte uitleg.",
    "Now you can follow the route from top to bottom. Click a step open for the short explanation.")
  + '''<details class="faq-item" open><summary>%s</summary>%s</details>
    <details class="faq-item"><summary>%s</summary>%s</details>
    <details class="faq-item"><summary>%s</summary>%s</details>
    <details class="faq-item"><summary>%s</summary>%s</details>
    <details class="faq-item"><summary>%s</summary>%s</details>''' % (
    N("1 · Alle vijf stellingen komen uit één stelling", "1 · All five theorems come from one theorem"), P("Dat was les 1.2: stelling 3 plus een spiegelredenering. Regel voor regel in de Lean-tekst: les <a href='l3-11.html'>3.11</a>.", "That was lesson 1.2: theorem 3 plus a mirror argument. Line by line in the Lean text: lesson <a href='l3-11.html'>3.11</a>."),
    N("2 · Stelling 3 komt uit een kleine fout in een priemsom", "2 · Theorem 3 comes from a small error in a prime sum"), P("Les 1.3: een kleine restfout laat geen nulpunt rechts van ½ toe. Dieper: het criterium van binnen (les <a href='l3-12.html'>3.12</a>) en waarom \u00e9\u00e9n kant genoeg is (les <a href='l3-13.html'>3.13</a>).", "Lesson 1.3: a small remainder leaves no zero right of ½. Deeper: inside the criterion (lesson <a href='l3-12.html'>3.12</a>) and why one side is enough (lesson <a href='l3-13.html'>3.13</a>)."),
    N("3 · De fout is klein door een ongelijkheid (⋆)", "3 · The error is small because of an inequality (⋆)"), P("Les 1.4: een sandwich tussen plafond en vloer. Het aantal 'liften' is ongeveer de wortel uit x. Dieper: de rekening regel voor regel (les <a href='l3-10.html'>3.10</a>) en van de ongelijkheid naar de priemsom (les <a href='l3-9.html'>3.9</a>).", "Lesson 1.4: a sandwich between ceiling and floor. The number of 'lifts' is about the square root of x. Deeper: the calculation line by line (lesson <a href='l3-10.html'>3.10</a>) and from the inequality to the prime sum (lesson <a href='l3-9.html'>3.9</a>)."),
    N("4 · Het plafond: korte en genoeg vormen (A en B)", "4 · The ceiling: short and enough forms (A and B)"), P("Dit komt uit zware theorie over vormen op rijke wiskundige objecten. Hier begint de moeilijke wiskunde. Wat de cursus ervan volgt: hoe A en B samen het plafond geven (les <a href='l7-3.html'>7.3</a>), de rekening onder A (lessen <a href='l7-4.html'>7.4</a> en <a href='l7-6.html'>7.6</a>) en de lineaire algebra onder B (les <a href='l7-1.html'>7.1</a>).", "This comes from heavy theory about forms on rich mathematical objects. This is where the hard mathematics begins. What the course follows of it: how A and B together give the ceiling (lesson <a href='l7-3.html'>7.3</a>), the calculation under A (lessons <a href='l7-4.html'>7.4</a> and <a href='l7-6.html'>7.6</a>) and the linear algebra under B (lesson <a href='l7-1.html'>7.1</a>)."),
    N("5 · De vloer: gehele vormen zijn lang (C)", "5 · The floor: integral forms are long (C)"), P("Het bewijs gebruikt hoogten en een productformule, met een aangepaste keuze per priemgetal via Galois-representaties en Selmer-groepen. Ook dit is zwaar. Wat de cursus ervan volgt: de slotzet (les <a href='l7-2.html'>7.2</a>) en de eerste hoogtegrens (les <a href='l7-5.html'>7.5</a>).", "The proof uses heights and a product formula, with a tailored choice per prime via Galois representations and Selmer groups. This is also heavy. What the course follows of it: the final move (lesson <a href='l7-2.html'>7.2</a>) and the first height bound (lesson <a href='l7-5.html'>7.5</a>).")))
b += subject(2, "Waar de acht hoofdstukken bij horen", "Where the eight chapters fit",
  P("De leeskaart van riemann-rev verdeelt de compacte editie in acht hoofdstukken. De titels en paginatallen hieronder komen uit het bestand <code>MANIFEST.json</code> van edition 40 (5 december 2026). Let op hoe de pagina's verdeeld zijn: bijna alles zit in de hoofdstukken V tot en met VIII.",
    "riemann-rev's reading map splits the compact edition into eight chapters. The titles and page counts below come from the file <code>MANIFEST.json</code> of edition 40 (5 December 2026). Note how the pages are distributed: nearly everything is in chapters V to VIII.")
  + '''<table class="nice"><tr><th>#</th><th>%s</th><th>%s</th><th>%s</th></tr>
    <tr><td>I</td><td>The theorems, and what one must trust</td><td>32</td><td>%s</td></tr>
    <tr><td>II</td><td>From a one-sided bound for primes to a zero-free half-plane</td><td>37</td><td>%s</td></tr>
    <tr><td>III</td><td>The data: parameters, fields and scales</td><td>38</td><td>%s</td></tr>
    <tr><td>IV</td><td>Heights and twisted lattices</td><td>22</td><td>%s</td></tr>
    <tr><td>V</td><td>Theorem A: short forms</td><td>270</td><td>%s</td></tr>
    <tr><td>VI</td><td>Theorem B: enough forms</td><td>388</td><td>%s</td></tr>
    <tr><td>VII</td><td>Theorem C: integral forms are long</td><td>283</td><td>%s</td></tr>
    <tr><td>VIII</td><td>The twists: congruences, Selmer groups, lifting</td><td>206</td><td>%s</td></tr></table>''' % (
    N("Titel (zoals in de bron)", "Title (as in the source)"), N("Pagina's", "Pages"), N("Past bij", "Fits"),
    N("lessen 1.1 en 1.2, en blok 2", "lessons 1.1 and 1.2, and block 2"), N("lessen 1.3, <a href='l3-12.html'>3.12</a> en <a href='l3-13.html'>3.13</a>", "lessons 1.3, <a href='l3-12.html'>3.12</a> and <a href='l3-13.html'>3.13</a>"),
    N("lessen <a href='l3-1.html'>3.1</a> en <a href='l3-9.html'>3.9</a>", "lessons <a href='l3-1.html'>3.1</a> and <a href='l3-9.html'>3.9</a>"), N("lessen <a href='l3-4.html'>3.4</a> en <a href='l6-3.html'>6.3</a>", "lessons <a href='l3-4.html'>3.4</a> and <a href='l6-3.html'>6.3</a>"),
    N("stelling A: lessen <a href='l3-7.html'>3.7</a>, <a href='l7-4.html'>7.4</a>, <a href='l7-6.html'>7.6</a>", "theorem A: lessons <a href='l3-7.html'>3.7</a>, <a href='l7-4.html'>7.4</a>, <a href='l7-6.html'>7.6</a>"), N("stelling B: lessen <a href='l3-6.html'>3.6</a>, <a href='l7-1.html'>7.1</a>", "theorem B: lessons <a href='l3-6.html'>3.6</a>, <a href='l7-1.html'>7.1</a>"),
    N("stelling C: lessen <a href='l3-8.html'>3.8</a>, <a href='l7-2.html'>7.2</a>, <a href='l7-5.html'>7.5</a>", "theorem C: lessons <a href='l3-8.html'>3.8</a>, <a href='l7-2.html'>7.2</a>, <a href='l7-5.html'>7.5</a>"), N("blok 4: lessen <a href='l4-1.html'>4.1</a> tot <a href='l4-4.html'>4.4</a>", "block 4: lessons <a href='l4-1.html'>4.1</a> to <a href='l4-4.html'>4.4</a>"))
  + P("Een overzicht in zes delen staat op <a href='kaart.html'>de kaart</a>.", "An overview in six parts is on <a href='kaart.html'>the map</a>.")
  + P("De eerste vier hoofdstukken zijn samen ruim 100 van de ruim 1300 pagina's; daar volgt deze cursus het meeste van. De diepe wiskunde zit in de ongeveer 1150 pagina's van de hoofdstukken V tot en met VIII. Daarvan volgt de cursus alleen de bovenste laag; de rest is naverteld of als gegeven genomen. Per onderdeel staat dat in de <a href='index.html#stand'>stand van de cursus</a>.",
      "The first four chapters together are a little over 100 of the more than 1300 pages; that is where this course follows the most. The deep mathematics sits in the roughly 1150 pages of chapters V to VIII. Of that the course follows only the top layer; the rest is retold or taken as given. Per part this is in the <a href='index.html#stand'>state of the course</a>.")
  + P("Eén waarschuwing: de zevenstappenroute in de README van riemann-rev beschrijft het <b>oorspronkelijke archief</b>. De compacte editie volgt dezelfde methode, maar bewijst veel stappen op een andere manier (zo zegt de gids van de compacte editie zelf). Deze lessen volgen de compacte editie.",
      "One warning: the seven-step route in riemann-rev's README describes the <b>original archive</b>. The compact edition follows the same method but proves many steps in a different way (so the compact edition's own guide says). These lessons follow the compact edition.")
  + '<p class="src"><a href="https://github.com/nasqret/riemann-rev/blob/main/writeup/MANIFEST.json">MANIFEST.json</a> · <a href="%sGUIDE.md">GUIDE.md</a></p>' % GH[:-len("src/")])
b += subject(3, "Wat gecontroleerd is, en wat niet", "What is checked, and what is not",
  '''<table class="nice"><tr><th>%s</th><th>%s</th></tr>
    <tr><td>%s</td><td>%s</td></tr><tr><td>%s</td><td>%s</td></tr><tr><td>%s</td><td><b>%s</b></td></tr></table>''' % (
    N("Wat", "What"), N("Status", "Status"),
    N("Lean accepteert alle vijf stellingen", "Lean accepts all five theorems"), N("door de auteurs gemeld; herhaald door onafhankelijke checkers (les 2.2)", "reported by the authors; repeated by independent checkers (lesson 2.2)"),
    N("De formele tekst is Mathlib's eigen uitspraak", "The formal text is Mathlib's own statement"), N("vergeleken door programma's en een tweede lezer", "compared by programs and a second reader"),
    N("Het wiskundige argument en deze lessen", "The mathematical argument and these lessons"), N("het argument is niet door referenten beoordeeld; deze lessen zijn door geen mens gelezen", "the argument has not been refereed; these lessons have been read by no human")))
b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
    ("Welke volgorde klopt?", "Which order is right?", "c",
     [("fout klein → sandwich → vijf stellingen", "error small → sandwich → five theorems"), ("vijf stellingen → sandwich → fout klein", "five theorems → sandwich → error small"), ("sandwich → fout klein → stelling 3 → vijf stellingen", "sandwich → error small → theorem 3 → five theorems")]),
    ("Waar begint de moeilijke wiskunde?", "Where does the hard mathematics begin?", "b",
     [("bij de spiegel", "at the mirror"), ("bij het plafond en de vloer (A, B, C)", "at the ceiling and floor (A, B, C)"), ("bij de quiz", "at the quiz")]),
    ("Is het bewijs door wiskundigen goedgekeurd?", "Has the proof been approved by mathematicians?", "a",
     [("nee, niet door referenten beoordeeld", "no, not refereed"), ("ja, volledig", "yes, fully"), ("alleen voor ζ", "only for ζ")])]))
lessons["l1-5"] = page("1.5", "l1-4.html", "l2-1.html",
    ("De hele route", "The whole route"),
    ("Vijf stappen van de vijf stellingen naar het diepste werk.", "Five steps from the five theorems to the deepest work."), b, "")


import block2, block2b, block3, block3b, block3c, block3d, block3e, block3f, block3g, block3h, block3i, block4, block4b, block4c, block4d, block5, block5b, block5c, block5d, block5e, block5f, block6, block6b, block7, block7b, block7c, block7d, block7e, block7f, block8a, block8b, block8c, block8d, block8e, block8f, block9a, block9b, block9c, block10a, block10b, block10c, block11a, block11b, block11c, blockp1, blockp2, blockp3, blockp4, blockp5, glossary, kaart, correcties, kort, diep, wegwijzer, proef
lessons.update(block2.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block2b.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block3.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block3b.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block3c.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block3d.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block3e.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block3f.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block3g.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block3h.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block3i.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block4.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block4b.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block4c.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block4d.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block5.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block5b.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block5c.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block5d.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block5e.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block5f.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block6.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block6b.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block7.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block7b.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block7c.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block7d.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block7e.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block7f.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block8a.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block8b.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block8c.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block8d.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block8e.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block8f.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block9a.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block9b.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block9c.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block10a.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block10b.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block10c.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block11a.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block11b.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(block11c.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(blockp1.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(blockp2.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(blockp3.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(blockp4.build(N, P, subject, quiz, page, PIN, GH, RR))
lessons.update(blockp5.build(N, P, subject, quiz, page, PIN, GH, RR))


# ---------------------------------------------------------------- index
import stand
ROADMAP = stand.fragment(N, P)


PRE = [
    ("Cursus P1 · Priemgetallen, zèta en de nulpunten", "Course P1 · Primes, zeta and the zeros", [
        ("p1-1.html", "P1.1", "Priemgetallen en hoeveel er zijn", "Primes and how many there are"),
        ("p1-2.html", "P1.2", "Complexe getallen in tien minuten", "Complex numbers in ten minutes"),
        ("p1-3.html", "P1.3", "De zèta-functie", "The zeta function"),
        ("p1-4.html", "P1.4", "Voortzetting en de nulpunten", "Continuation and the zeros"),
        ("p1-5.html", "P1.5", "Wat de hypothese zegt en waarom ze de priemgetallen stuurt", "What the hypothesis says and why it steers the primes")]),
    ("Cursus P2 · Resten, karakters en L-functies", "Course P2 · Remainders, characters and L-functions", [
        ("p2-1.html", "P2.1", "Resten en klokrekenen", "Remainders and clock arithmetic"),
        ("p2-2.html", "P2.2", "Dirichlet-karakters", "Dirichlet characters"),
        ("p2-3.html", "P2.3", "L-functies", "L-functions"),
        ("p2-4.html", "P2.4", "Priemgetallen in restklassen", "Primes in residue classes"),
        ("p2-5.html", "P2.5", "De gegeneraliseerde Riemann-hypothese en de stelling", "The generalised Riemann hypothesis and the theorem")]),
    ("Cursus P3 · Getallenlichamen en Galoisgroepen", "Course P3 · Number fields and Galois groups", [
        ("p3-1.html", "P3.1", "Getallenlichamen", "Number fields"),
        ("p3-2.html", "P3.2", "Gehele getallen, idealen en klassegetal", "Integers, ideals and the class number"),
        ("p3-3.html", "P3.3", "Priemgetallen in een groter lichaam, en plaatsen", "Primes in a bigger field, and places"),
        ("p3-4.html", "P3.4", "Cyclotomische lichamen", "Cyclotomic fields"),
        ("p3-5.html", "P3.5", "Galoisgroepen en Frobenius", "Galois groups and Frobenius"),
        ("p3-6.html", "P3.6", "De grootte van een lichaam", "The size of a number field")]),
    ("Cursus P4 · Vormen en representaties", "Course P4 · Forms and representations", [
        ('p4-1.html', 'P4.1', 'Modulaire vormen aan de hand van voorbeelden', 'Modular forms by example'),
        ('p4-2.html', 'P4.2', 'Hecke-operatoren en eigenvormen', 'Hecke operators and eigenforms'),
        ('p4-3.html', 'P4.3', 'Congruenties tussen vormen', 'Congruences between forms'),
        ('p4-4.html', 'P4.4', 'Representaties van groepen', 'Representations of groups'),
        ('p4-5.html', 'P4.5', 'Galois-representaties', 'Galois representations'),
        ('p4-6.html', 'P4.6', 'Thetaliften en automorfe vormen', 'Theta lifts and automorphic forms'),
    ]),
    ("Cursus P5 · Lean lezen", "Course P5 · Reading Lean", [
        ('p5-1.html', 'P5.1', 'Wat een bewijsassistent is', 'What a proof assistant is'),
        ('p5-2.html', 'P5.2', 'Definities, stellingen en structuren', 'Definitions, theorems and structures'),
        ('p5-3.html', 'P5.3', 'De hoofdstelling lezen', 'Reading the main theorem'),
        ('p5-4.html', 'P5.4', 'Vertrouwen, en zelf nacontroleren', 'Trusting it, and checking it yourself'),
    ]),
]


def pre_fragment():
    out = ['<div class="subject" id="voor"><h2><span class="snum">P</span>%s</h2>' % N("Voor je begint", "Before you start"),
           '<p class="nl">Nog nooit van priemgetallen, getallenlichamen of L-functies gehoord? Begin hier. Vijf korte cursussen, in deze volgorde, standaardwiskunde en een eerste kennismaking met Lean, die leiden naar les 1.1. Door AI geschreven, door geen mens nagelezen.</p>',
           '<p class="en">Never met primes, number fields or L-functions? Start here. Five short courses, in this order, standard mathematics and a first look at Lean, leading to lesson 1.1. Written by AI, read by no human.</p>']
    for nl, en, items in PRE:
        out.append('<h3>%s</h3>' % N(nl, en))
        out.append(chr(10).join('<p><a href="%s">%s %s</a></p>' % (h, n, N(a, b)) for h, n, a, b in items))
    return chr(10).join(out) + '</div>'


def idx():
    b1 = [("l1-1.html", "1.1", "Waar gaat het over?", "What is this about?"),
          ("l1-2.html", "1.2", "Eén stelling doet het zware werk", "One theorem does the heavy work"),
          ("l1-3.html", "1.3", "Van priemgetallen naar nulpunten", "From primes to zeros"),
          ("l1-4.html", "1.4", "De sandwich", "The sandwich"),
          ("l1-5.html", "1.5", "De hele route", "The whole route")]
    b2 = [("l2-1.html", "2.1", "Wat betekent: Lean heeft het gecontroleerd?", "What does 'Lean checked it' mean?"),
          ("l2-2.html", "2.2", "De controles door anderen", "The checks by others"),
          ("l2-3.html", "2.3", "De discussie over een altijd-ware voorwaarde", "The debate about an always-true condition"),
          ("l2-4.html", "2.4", "Is er een cirkelredenering?", "Is there a circular argument?"),
          ("l2-5.html", "2.5", "Waarop leunt het bewijs?", "What does the proof lean on?"),
          ("l2-6.html", "2.6", "Zo volg je het zelf", "How to follow it yourself"),
          ("l2-7.html", "2.7", "Zelf controleren, in vijf treden", "Checking it yourself, in five rungs")]
    b3 = [("l3-1.html", "3.1", "De gegevens: het toneel", "The data: setting the stage"),
          ("l3-2.html", "3.2", "De spil van het bewijs", "The spine of the proof"),
          ("l3-3.html", "3.3", "A, B en C zoals ze er staan", "A, B and C as stated"),
          ("l3-4.html", "3.4", "Hoogten en de productformule", "Heights and the product formula"),
          ("l3-5.html", "3.5", "Rijen, kolommen en de keten van liften", "Rows, columns and the chain of lifts"),
          ("l3-6.html", "3.6", "Het idee achter stelling B", "The idea behind theorem B"),
          ("l3-7.html", "3.7", "Het idee achter stelling A", "The idea behind theorem A"),
          ("l3-8.html", "3.8", "Het idee achter stelling C", "The idea behind theorem C"),
          ("l3-9.html", "3.9", "Van (\u22c6) naar de priemfout", "From (\u22c6) to the prime error"),
          ("l3-10.html", "3.10", "Het bewijs van (\u22c6), regel voor regel", "The proof of (\u22c6), line by line"),
          ("l3-11.html", "3.11", "De eindstelling, regel voor regel", "The final theorem, line by line"),
          ("l3-12.html", "3.12", "Het criterium van binnen", "Inside the criterion"),
          ("l3-13.html", "3.13", "Het lemma van Landau: waarom \u00e9\u00e9n kant genoeg is", "Landau's lemma: why one side is enough")]
    b4 = [("l4-1.html", "4.1", "Twists, congruenties en Selmer-groepen", "Twists, congruences and Selmer groups"),
          ("l4-2.html", "4.2", "Kristallijne verliezen en Kisin-modules", "Crystalline losses and Kisin modules"),
          ("l4-3.html", "4.3", "Ribet, Taylor\u2013Wiles en de even klassen", "Ribet, Taylor\u2013Wiles and the even classes"),
          ("l4-4.html", "4.4", "Galois-representaties: waar ze vandaan komen", "Galois representations: where they come from")]
    b5 = [("l5-1.html", "5.1", "Een Lean-regel lezen", "Reading a Lean line"),
          ("l5-2.html", "5.2", "Lib en New", "Lib and New"),
          ("l5-3.html", "5.3", "Het bewijs in 17 lagen", "The proof in 17 layers"),
          ("l5-4.html", "5.4", "Wat er bestaat en hoe je bijdraagt", "What exists and how to contribute"),
          ("l5-5.html", "5.5", "Het bewijs in cijfers", "The proof in numbers"),
          ("l5-6.html", "5.6", "De eerste versie, gezien door een catalogus", "The first version, seen through a catalogue")]
    b6 = [("l6-1.html", "6.1", "Het idee in het klein", "The idea in miniature"),
          ("l6-2.html", "6.2", "E\u00e9n maat groter: krommen over eindige lichamen", "One size up: curves over finite fields"),
          ("l6-3.html", "6.3", "E\u00e9n echt Lean-bewijs, stap voor stap", "One real Lean proof, step by step"),
          ("l6-4.html", "6.4", "Wat het grote bewijs erbij moet doen", "What the big proof has to add"),
          ("l6-5.html", "6.5", "Chebyshev, met een rest", "Chebyshev, with a rest"),
          ("l6-6.html", "6.6", "Pijlen en oppervlakte", "Arrows and area")]
    b7 = [("l7-1.html", "7.1", "Stelling B: weinig verschuivingen volstaan", "Theorem B: few translates suffice"),
          ("l7-2.html", "7.2", "Stelling C: de slotzet, regel voor regel", "Theorem C: the final move, line by line"),
          ("l7-3.html", "7.3", "Het plafond: van korte vormen naar een klein volume", "The ceiling: from short forms to a small volume"),
          ("l7-4.html", "7.4", "Stelling A van binnen: grootte min deelbaarheid", "Inside theorem A: size minus divisibility"),
          ("l7-5.html", "7.5", "Stelling C: de eerste hoogtegrens", "Theorem C: the first height bound"),
          ("l7-6.html", "7.6", "Stelling A: de priemsom per priemgetal", "Theorem A: the prime sum per prime")]

    b8 = [("l8-1.html", "8.1", "Gereedschap voor de top", "Toolbox for the top"),
          ("l8-2.html", "8.2", "Van (⋆) naar de priemfout, regel voor regel", "From (⋆) to the prime error, line by line"),
          ("l8-3.html", "8.3", "Het criterium, regel voor regel", "The criterion, line by line"),
          ("l8-4.html", "8.4", "Het lemma van Landau, regel voor regel", "Landau's lemma, line by line"),
          ("l8-5.html", "8.5", "De telling voor de twists: wat het is en wat de bron bevat", "The twist count: what it is and what the source contains"),
          ("l8-6.html", "8.6", "De hele top in één blik", "The whole top at a glance")]

    b9 = [("l9-1.html", "9.1", "Wat is een theta-lift?", "What is a theta lift?"),
          ("l9-2.html", "9.2", "De Weil-representatie en haar modellen", "The Weil representation and its models"),
          ("l9-3.html", "9.3", "De Siegel–Weil-formule", "The Siegel–Weil formula"),
          ("l9-4.html", "9.4", "Het inproduct van Rallis en de toren", "The Rallis inner product and the tower"),
          ("l9-5.html", "9.5", "Tellen hoe een getal door een vorm wordt voorgesteld", "Counting how a number is represented by a form"),
          ("l9-6.html", "9.6", "Hoe het bewijs het gebruikt: de New-bestanden", "How the proof uses it: the New files")]

    b10 = [("l10-1.html", "10.1", "Schur-modules en gewichten", "Schur modules and weights"),
           ("l10-2.html", "10.2", "Van GL(n+1) naar GL(n): vertakking en duaal", "From GL(n+1) to GL(n): branching and the dual"),
           ("l10-3.html", "10.3", "GLₙ over een eindig lichaam: Green en Shintani", "GLₙ over a finite field: Green and Shintani"),
           ("l10-4.html", "10.4", "De lokale kant: Iwahori, Tadić, Taylor-Wiles en het spoor", "The local side: Iwahori, Tadić, Taylor-Wiles and the trace formula"),
           ("l10-5.html", "10.5", "Discrete reeks op unitaire groepen", "Discrete series on unitary groups"),
           ("l10-6.html", "10.6", "Hoe het bewijs het gebruikt: de New-bestanden over discrete reeks", "How the proof uses it: the New files on discrete series")]

    b11 = [("l11-1.html", "11.1", "Perioden, gewichten en Frobenius: de p-adische kant", "Periods, weights and Frobenius: the p-adic side"),
           ("l11-2.html", "11.2", "Wat de map bewijst, en waar stelling C het gebruikt", "What the folder proves, and where theorem C uses it"),
           ("l11-3.html", "11.3", "Twee talen, één boek: wat een vergelijkingsstelling zegt", "Two languages, one book: what a comparison theorem says"),
           ("l11-4.html", "11.4", "De hoofdstellingen en waar het bewijs ze aanroept", "The main statements and where the proof calls them"),
           ("l11-5.html", "11.5", "Cyclotomische tekens en Stickelberger-getallen", "Cyclotomic characters and Stickelberger numbers"),
           ("l11-6.html", "11.6", "Complexe vermenigvuldiging: krommen, thetafuncties en lokale hoogten", "Complex multiplication: curves, theta functions and local heights")]

    def li(items):
        return "\n".join('<p><a href="%s">%s %s</a></p>' % (h, n, N(a, b)) for h, n, a, b in items)
    return u"""<!DOCTYPE html>
<html lang="nl" data-lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Riemann-cursus</title><link rel="stylesheet" href="style.css"><script src="lang.js"></script></head>
<body><div class="topbar"><div class="brand">RIEMANN<span class="dot">·</span>CURSUS</div>
<div class="langswitch"><button data-lang="nl">NL</button><button data-lang="en">EN</button></div></div>
<div class="wrap"><div class="lesson-header"><h1 class="nl">Het Lean-bewijs van de Riemann-hypothese, in lessen</h1><h1 class="en">The Lean proof of the Riemann hypothesis, in lessons</h1>
<p class="lead nl">Door AI geschreven uit de gestructureerde bewijzen van riemann-rev en de gepinde Lean-bron; nog niet door een wiskundige gelezen. Dit is geen bewijs dat de Riemann-hypothese waar is.</p>
<p class="lead en">Written by AI from riemann-rev's structured proofs and the pinned Lean source; not yet read by a mathematician. This is not a proof that the Riemann hypothesis is true.</p>
<p class="nl">Te veel om in één keer te lezen? Begin bij <a href="kaart.html"><b>de kaart</b></a>: het bewijs in zes delen, elk met wat het nodig heeft en wat het oplevert. Wat van het bewijs gevolgd is en hoe diep, staat <a href="#stand">onderaan deze pagina</a>.</p>
<p class="en">Too much to read in one go? Start at <a href="kaart.html"><b>the map</b></a>: the proof in six parts, each with what it needs and what it delivers. What of the proof has been followed and how deeply is <a href="#stand">at the bottom of this page</a>.</p></div>
<div class="subject"><h2><span class="snum">1</span>%s</h2>
%s</div>
<div class="subject"><h2><span class="snum">2</span>%s</h2>
%s</div>
<div class="subject"><h2><span class="snum">3</span>%s</h2>%s</div>
<div class="subject"><h2><span class="snum">4</span>%s</h2>%s</div>
<div class="subject"><h2><span class="snum">5</span>%s</h2>%s</div>
<div class="subject"><h2><span class="snum">6</span>%s</h2>%s</div>
<div class="subject"><h2><span class="snum">7</span>%s</h2>%s</div>
<div class="subject"><h2><span class="snum">8</span>%s</h2>%s</div>
<div class="subject"><h2><span class="snum">9</span>%s</h2>%s</div>
<div class="subject"><h2><span class="snum">10</span>%s</h2>%s</div>
<div class="subject"><h2><span class="snum">11</span>%s</h2>%s</div>
<div class="subject" id="stand"><h2><span class="snum">+</span>%s</h2>%s</div>
<p><a href="kaart.html"><b>%s</b></a> \u00b7 <a href="woordenlijst.html">%s</a> \u00b7 <a href="correcties.html">%s</a></p>
<p style="opacity:.6">%s</p></div></body></html>
""" % (N("De bovenkant", "The top"), li(b1), N("Wat 'gecontroleerd' betekent, en de discussies", "What 'checked' means, and the debates"), li(b2),
       N("De schatting", "The estimate"), li(b3),
       N("De prijs van deelbaarheid", "The price of divisibility"), li(b4),
       N("Zelf lezen", "Reading it yourself"), li(b5),
       N("Waar het idee vandaan komt", "Where the idea comes from"), li(b6),
       N("Afdalen: de drie stellingen van binnen", "Descending: inside the three theorems"), li(b7),
       N("De top volledig uitgelegd", "The top explained in full"), li(b8),
       N("Theta-liften en de Weil-representatie", "Theta lifts and the Weil representation"), li(b9),
       N("Representaties van GLₙ en unitaire groepen", "Representations of GLₙ and unitary groups"), li(b10),
       N("De p-adische kant", "The p-adic side"), li(b11),
       N("Stand van de cursus", "State of the course"), ROADMAP,
       N("De kaart: het bewijs in zes delen", "The map: the proof in six parts"), N("Woordenlijst", "Glossary"), N("Correcties", "Corrections"),
       N("Bron: github.com/lsernau/grh-lean (commit 72fead1) en github.com/nasqret/riemann-rev. Fouten melden kan als issue in de repository van deze cursus.",
         "Sources: github.com/lsernau/grh-lean (commit 72fead1) and github.com/nasqret/riemann-rev. Report mistakes as an issue in this course's repository."))


os.chdir(os.path.dirname(os.path.abspath(__file__)))
for k, v in lessons.items():
    _z = diep.LESSON_OF.get(k)
    if _z:
        _c = '</a> \u203a <b>'
        assert _c in v, k
        v = v.replace(_c, '</a> \u203a <a href="k%d.html">%s</a> \u203a <b>' % (_z, N('zin %d' % _z, 'sentence %d' % _z)), 1)
    _d = diep.deeper_box(N, k)
    if _d:
        _n = '<div class="lesson-nav">'
        assert v.count(_n) == 1, k
        v = v.replace(_n, _d + _n, 1)
    with io.open(k + ".html", "w", encoding="utf-8", newline="\n") as f:
        f.write(v)
for k, v in diep.pages(N, GH, [(a, b) for a, b, _c1, _c2, _c3 in kort.STEPS]).items():
    with io.open(k + ".html", "w", encoding="utf-8", newline="\n") as f:
        f.write(v)
with io.open("index.html", "w", encoding="utf-8", newline="\n") as f:
    _i = idx()
    _w = '<a href="woordenlijst.html">'
    assert _w in _i
    _i = _i.replace(_w, '<a href="wegwijzer.html">' + N('Wegwijzer', 'Signpost') + '</a> ' + chr(183) + ' ' + _w, 1)
    _m = '<div class="subject"><h2><span class="snum">1</span>'
    assert _m in _i
    f.write(_i.replace(_m, kort.fragment(N, P) + '\n' + pre_fragment() + '\n' + _m, 1))
with io.open("proef.html", "w", encoding="utf-8", newline="\n") as f:
    f.write(proef.build(N, P, GH))
with io.open("wegwijzer.html", "w", encoding="utf-8", newline="\n") as f:
    f.write(wegwijzer.build(N, P, GH))
with io.open("kort.html", "w", encoding="utf-8", newline="\n") as f:
    f.write(kort.build(N, P))
with io.open("woordenlijst.html", "w", encoding="utf-8", newline="\n") as f:
    f.write(glossary.build(N))
with io.open("kaart.html", "w", encoding="utf-8", newline="\n") as f:
    f.write(kaart.build(N, P, GH))
with io.open("correcties.html", "w", encoding="utf-8", newline=chr(10)) as f:
    f.write(correcties.build(N, P))
print("written:", ", ".join(sorted(lessons)) + ", index")
