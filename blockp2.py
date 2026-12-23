# -*- coding: utf-8 -*-
"""Prerequisite course P2: remainders, characters and L-functions. Five lessons for a reader who has read P1.
Source: standard textbook mathematics (nothing here comes from the Lean source, except the plain-words reading of the final
statement in P2.5, which follows lessons 1.1, 2.1 and 8.1 of this course). Every number (tables, counts, partial sums) was
recomputed in Python (sieve to 10^6, exact modular arithmetic, partial sums in floating point). Written by AI, read by no human."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def status(nl, en):
        return ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>' + P(nl, en) + '</div>')

    STD = status("Dit is standaardwiskunde uit elk leerboek over getaltheorie, geen onderdeel van het Lean-bewijs. Door AI geschreven; de getallen zijn nagerekend, maar geen mens heeft de les nagelezen.",
                 "This is standard mathematics from any number theory textbook, not part of the Lean proof. Written by AI; the numbers were recomputed, but no human has read the lesson.")

    # ------------------------------------------------------------------ P2.1
    b = ""
    b += subject(1, "Rest en klokrekenen", "Remainders and clock arithmetic",
        P("Op een klok van 12 uur is 15:00 gewoon 3 uur. Je telt door en begint bij 12 weer opnieuw. Dat is rekenen met <b>resten</b>. We zeggen: <i>a</i> is <b>congruent</b> met <i>b</i> modulo <i>N</i> (geschreven <i>a</i> ≡ <i>b</i> mod <i>N</i>) als <i>N</i> het verschil <i>a</i> − <i>b</i> deelt. Dus 17 ≡ 5 mod 12, want 17 − 5 = 12. En 100 ≡ 2 mod 7, want 100 = 14 · 7 + 2.",
          "On a 12-hour clock, 15:00 is simply 3 o'clock. You keep counting and start again at 12. That is calculating with <b>remainders</b>. We say: <i>a</i> is <b>congruent</b> to <i>b</i> modulo <i>N</i> (written <i>a</i> ≡ <i>b</i> mod <i>N</i>) if <i>N</i> divides the difference <i>a</i> − <i>b</i>. So 17 ≡ 5 mod 12, because 17 − 5 = 12. And 100 ≡ 2 mod 7, because 100 = 14 · 7 + 2.")
        + P("Het handige is dat optellen en vermenigvuldigen met resten werkt. Voorbeeld modulo 12: 17 · 19 = 323, en 323 = 26 · 12 + 11, dus de rest is 11. Reken je alleen met de resten, dan krijg je hetzelfde: 5 · 7 = 35 = 2 · 12 + 11. Je mag dus eerst de resten nemen en dan vermenigvuldigen.",
            "The handy thing is that adding and multiplying works with remainders. Example modulo 12: 17 · 19 = 323, and 323 = 26 · 12 + 11, so the remainder is 11. If you only calculate with the remainders you get the same: 5 · 7 = 35 = 2 · 12 + 11. So you may take remainders first and multiply afterwards."))
    b += subject(2, "Eenheden: getallen die je kunt terugdraaien", "Units: numbers you can undo",
        P("Kun je ook delen modulo <i>N</i>? Soms. Een getal <i>a</i> heet een <b>eenheid</b> modulo <i>N</i> als er een <i>b</i> bestaat met <i>a</i> · <i>b</i> ≡ 1 mod <i>N</i>. Dat gebeurt precies als <i>a</i> en <i>N</i> <b>geen gemeenschappelijke deler</b> groter dan 1 hebben (ze zijn <b>onderling ondeelbaar</b>, 'coprime'). Dat is een standaardfeit.",
          "Can you also divide modulo <i>N</i>? Sometimes. A number <i>a</i> is called a <b>unit</b> modulo <i>N</i> if some <i>b</i> exists with <i>a</i> · <i>b</i> ≡ 1 mod <i>N</i>. That happens exactly when <i>a</i> and <i>N</i> have <b>no common divisor</b> greater than 1 (they are <b>coprime</b>). This is a standard fact.")
        + P("<b>Voorbeeld <i>N</i> = 12.</b> De getallen 1 tot en met 12 zonder gemeenschappelijke deler met 12 zijn 1, 5, 7 en 11. Dat zijn de eenheden. Elk is zijn eigen omgekeerde: 5 · 5 = 25 ≡ 1, 7 · 7 = 49 ≡ 1 en 11 · 11 = 121 ≡ 1 (mod 12). Het getal 2 is geen eenheid: 2 · <i>x</i> is altijd even, dus nooit gelijk aan 1 plus een veelvoud van 12.",
            "<b>Example <i>N</i> = 12.</b> The numbers 1 up to 12 with no common divisor with 12 are 1, 5, 7 and 11. Those are the units. Each is its own inverse: 5 · 5 = 25 ≡ 1, 7 · 7 = 49 ≡ 1 and 11 · 11 = 121 ≡ 1 (mod 12). The number 2 is not a unit: 2 · <i>x</i> is always even, so never 1 plus a multiple of 12.")
        + P("<b>Voorbeeld <i>N</i> = 7.</b> Omdat 7 priem is, zijn alle getallen 1 tot en met 6 eenheden. De omgekeerden: 2 en 4 horen bij elkaar (2 · 4 = 8 ≡ 1), 3 en 5 ook (3 · 5 = 15 ≡ 1), en 1 en 6 zijn hun eigen omgekeerde (6 · 6 = 36 ≡ 1).",
            "<b>Example <i>N</i> = 7.</b> Because 7 is prime, all of 1 up to 6 are units. The inverses: 2 and 4 belong together (2 · 4 = 8 ≡ 1), so do 3 and 5 (3 · 5 = 15 ≡ 1), and 1 and 6 are their own inverse (6 · 6 = 36 ≡ 1).")
        + P("Het aantal eenheden heet <b>φ(<i>N</i>)</b> (de totiëntfunctie van Euler; deze φ heeft niets met het gulden-snede-getal te maken). Dus φ(12) = 4, φ(7) = 6 en φ(8) = 4. Voor een priemgetal <i>p</i> geldt φ(<i>p</i>) = <i>p</i> − 1.",
            "The number of units is called <b>φ(<i>N</i>)</b> (Euler's totient function; this φ has nothing to do with the golden ratio). So φ(12) = 4, φ(7) = 6 and φ(8) = 4. For a prime <i>p</i> we have φ(<i>p</i>) = <i>p</i> − 1."))
    b += subject(3, "Twee vermenigvuldigingstabellen", "Two multiplication tables",
        P("Hieronder de eenheden modulo 7 en modulo 8, met het product (steeds als rest) in het kruispunt van rij en kolom.",
          "Below are the units modulo 7 and modulo 8, with the product (always as a remainder) at the crossing of row and column.")
        + """<table class="nice"><tr><th>mod 7</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr>
<tr><th>1</th><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td></tr>
<tr><th>2</th><td>2</td><td>4</td><td>6</td><td>1</td><td>3</td><td>5</td></tr>
<tr><th>3</th><td>3</td><td>6</td><td>2</td><td>5</td><td>1</td><td>4</td></tr>
<tr><th>4</th><td>4</td><td>1</td><td>5</td><td>2</td><td>6</td><td>3</td></tr>
<tr><th>5</th><td>5</td><td>3</td><td>1</td><td>6</td><td>4</td><td>2</td></tr>
<tr><th>6</th><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td></tr></table>
<table class="nice"><tr><th>mod 8</th><th>1</th><th>3</th><th>5</th><th>7</th></tr>
<tr><th>1</th><td>1</td><td>3</td><td>5</td><td>7</td></tr>
<tr><th>3</th><td>3</td><td>1</td><td>7</td><td>5</td></tr>
<tr><th>5</th><td>5</td><td>7</td><td>1</td><td>3</td></tr>
<tr><th>7</th><td>7</td><td>5</td><td>3</td><td>1</td></tr></table>"""
        + P("Wat valt op? In elke rij en elke kolom komt elke eenheid precies één keer voor (een product met een eenheid husselt de eenheden alleen door elkaar). Modulo 7 loopt de reeks machten van 3 door alle eenheden: 3, 2, 6, 4, 5, 1. Modulo 8 niet: elke eenheid is zijn eigen omgekeerde (de diagonaal bestaat uit enen), dus geen enkel getal levert door machten alle vier de eenheden op. Dat verschil komt terug in les P2.2.",
            "What stands out? In every row and every column each unit occurs exactly once (multiplying by a unit only shuffles the units). Modulo 7 the powers of 3 run through all the units: 3, 2, 6, 4, 5, 1. Modulo 8 they do not: every unit is its own inverse (the diagonal is all ones), so no single number produces all four units by taking powers. That difference returns in lesson P2.2."))
    b += subject(4, "Het groepsidee in gewone woorden", "The group idea in plain words",
        P("Wat de eenheden modulo <i>N</i> samen doen, heeft een naam: een <b>groep</b>. Een groep is een verzameling met een vermenigvuldiging waarvoor vier dingen gelden. (1) Het product van twee elementen zit weer in de verzameling. (2) Er is een element 1 dat niets verandert. (3) Elk element heeft een omgekeerde. (4) Haakjes doen er niet toe: (<i>a</i> · <i>b</i>) · <i>c</i> = <i>a</i> · (<i>b</i> · <i>c</i>).",
          "What the units modulo <i>N</i> do together has a name: a <b>group</b>. A group is a set with a multiplication for which four things hold. (1) The product of two elements is again in the set. (2) There is an element 1 that changes nothing. (3) Every element has an inverse. (4) Brackets do not matter: (<i>a</i> · <i>b</i>) · <i>c</i> = <i>a</i> · (<i>b</i> · <i>c</i>).")
        + P("Dat voldoet voor de eenheden: een product van twee eenheden is weer een eenheid, 1 is een eenheid, en de omgekeerde van een eenheid is zelf een eenheid. Hier komt de volgorde er ook niet toe (<i>a</i> · <i>b</i> = <i>b</i> · <i>a</i>). De groep van eenheden modulo <i>N</i> heeft φ(<i>N</i>) elementen. In de volgende les zoeken we afbeeldingen van deze groep naar de eenheidscirkel in de complexe getallen.",
            "That holds for the units: a product of two units is again a unit, 1 is a unit, and the inverse of a unit is itself a unit. Here the order does not matter either (<i>a</i> · <i>b</i> = <i>b</i> · <i>a</i>). The group of units modulo <i>N</i> has φ(<i>N</i>) elements. In the next lesson we look for maps from this group to the unit circle in the complex numbers."))
    b += subject(5, "Fermat en Euler, met een controle", "Fermat and Euler, with a check",
        P("<b>Stelling van Euler</b> (standaard): als <i>a</i> een eenheid is modulo <i>N</i>, dan is <i>a</i><sup>φ(<i>N</i>)</sup> ≡ 1 mod <i>N</i>. Is <i>N</i> een priemgetal <i>p</i>, dan heet dit de <b>kleine stelling van Fermat</b>: <i>a</i><sup><i>p</i>−1</sup> ≡ 1 mod <i>p</i> voor elke <i>a</i> die geen veelvoud van <i>p</i> is.",
          "<b>Euler's theorem</b> (standard): if <i>a</i> is a unit modulo <i>N</i>, then <i>a</i><sup>φ(<i>N</i>)</sup> ≡ 1 mod <i>N</i>. If <i>N</i> is a prime <i>p</i>, this is called <b>Fermat's little theorem</b>: <i>a</i><sup><i>p</i>−1</sup> ≡ 1 mod <i>p</i> for every <i>a</i> that is not a multiple of <i>p</i>.")
        + P("<b>Controle.</b> Modulo 7 (φ = 6): 2<sup>6</sup> = 64 = 9 · 7 + 1, en 3<sup>6</sup> = 729 = 104 · 7 + 1. Modulo 12 (φ = 4): 5<sup>4</sup> = 625 = 52 · 12 + 1. Modulo 8 (φ = 4): 3<sup>4</sup> = 81 = 10 · 8 + 1 (hier werkt zelfs 3<sup>2</sup> = 9 ≡ 1 al). De reden in één zin: vermenigvuldig je alle eenheden met <i>a</i>, dan komen dezelfde eenheden in een andere volgorde terug (zie de tabellen), dus het product van alle eenheden verandert niet, en dat kan alleen als <i>a</i><sup>φ(<i>N</i>)</sup> ≡ 1.",
            "<b>Check.</b> Modulo 7 (φ = 6): 2<sup>6</sup> = 64 = 9 · 7 + 1, and 3<sup>6</sup> = 729 = 104 · 7 + 1. Modulo 12 (φ = 4): 5<sup>4</sup> = 625 = 52 · 12 + 1. Modulo 8 (φ = 4): 3<sup>4</sup> = 81 = 10 · 8 + 1 (here even 3<sup>2</sup> = 9 ≡ 1 already works). The reason in one sentence: if you multiply all units by <i>a</i>, the same units come back in a different order (see the tables), so the product of all units does not change, and that can only be if <i>a</i><sup>φ(<i>N</i>)</sup> ≡ 1.")
        + P("Probeer het zelf: kies <i>N</i>, en de widget toont de eenheden, hun omgekeerden, de tabel en de controle <i>a</i><sup>φ(<i>N</i>)</sup> mod <i>N</i>.",
            "Try it yourself: pick <i>N</i>, and the widget shows the units, their inverses, the table and the check <i>a</i><sup>φ(<i>N</i>)</sup> mod <i>N</i>.")
        + """<div class="figure"><div class="controls"><label>N <select id="un" onchange="unitsw()"><option>5</option><option>6</option><option>7</option><option>8</option><option>9</option><option>10</option><option>11</option><option selected>12</option><option>13</option><option>15</option><option>16</option><option>20</option><option>21</option><option>24</option></select></label></div>
        <div id="uout"></div></div>""")
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Hoeveel eenheden zijn er modulo 12, dus wat is φ(12)?", "How many units are there modulo 12, so what is φ(12)?", "a",
         [("4 (namelijk 1, 5, 7, 11)", "4 (namely 1, 5, 7, 11)"), ("6", "6"), ("11", "11")]),
        ("Welk van deze getallen is géén eenheid modulo 8?", "Which of these numbers is not a unit modulo 8?", "c",
         [("3", "3"), ("5", "5"), ("6 (deelt een factor 2 met 8)", "6 (shares a factor 2 with 8)")]),
        ("Wat is 3<sup>6</sup> mod 7?", "What is 3<sup>6</sup> mod 7?", "b",
         [("0", "0"), ("1 (kleine stelling van Fermat)", "1 (Fermat's little theorem)"), ("6", "6")])]))
    js = r"""function gcd(a,b){while(b){var t=a%b;a=b;b=t;}return a;}
function pw(a,e,n){var r=1%n,i;for(i=0;i<e;i++)r=r*a%n;return r;}
function T(nl,en){return '<span class="nl">'+nl+'</span><span class="en">'+en+'</span>';}
function unitsw(){var n=parseInt(document.getElementById('un').value,10),u=[],i,j,s='';
for(i=1;i<n;i++)if(gcd(i,n)==1)u.push(i);
var phi=u.length;
s+='<p>'+T('Eenheden modulo ','Units modulo ')+n+': <b>'+u.join(', ')+'</b> &nbsp; (φ('+n+') = '+phi+')</p>';
var inv=[];for(i=0;i<phi;i++){for(j=0;j<phi;j++)if(u[i]*u[j]%n==1){inv.push(u[i]+'·'+u[j]);break;}}
s+='<p>'+T('Omgekeerde paren (a·b ≡ 1): ','Inverse pairs (a·b ≡ 1): ')+inv.join(' , ')+'</p>';
var ok=true,chk=[];for(i=0;i<phi;i++){var v=pw(u[i],phi,n);chk.push(u[i]+'^'+phi+' = '+v);if(v!=1%n)ok=false;}
s+='<p>'+T('Controle a^φ(N) mod N: ','Check a^φ(N) mod N: ')+chk.join(' , ')+' &nbsp; <b>'+(ok?T('alle 1','all 1'):T('niet alle 1','not all 1'))+'</b></p>';
if(phi<=12){s+='<table class="nice"><tr><th>mod '+n+'</th>';for(i=0;i<phi;i++)s+='<th>'+u[i]+'</th>';s+='</tr>';
for(i=0;i<phi;i++){s+='<tr><th>'+u[i]+'</th>';for(j=0;j<phi;j++)s+='<td>'+(u[i]*u[j]%n)+'</td>';s+='</tr>';}s+='</table>';}
else s+='<p>'+T('(Tabel te groot om te tonen.)','(Table too large to show.)')+'</p>';
document.getElementById('uout').innerHTML=s;}
document.addEventListener('DOMContentLoaded',unitsw);"""
    L["p2-1"] = page("P2.1", "p1-5.html", "p2-2.html",
        ("Resten en klokrekenen", "Remainders and clock arithmetic"),
        ("Rekenen met resten, de getallen die je kunt terugdraaien, en de eerste groep die je tegenkomt.", "Calculating with remainders, the numbers you can undo, and the first group you meet."),
        b, js, end=("Volgende: Dirichlet-karakters", "Next: Dirichlet characters"), status=STD)

    # ------------------------------------------------------------------ P2.2
    b = ""
    b += subject(1, "Een karakter: een vermenigvuldigbare afbeelding", "A character: a multiplicative map",
        P("De <b>eenheidscirkel</b> bestaat uit de complexe getallen met absolute waarde 1 (zie <a href=\"p1-2.html\">les P1.2</a>). Het product van twee zulke getallen ligt weer op de cirkel. Een <b>Dirichlet-karakter</b> χ modulo <i>N</i> is een afbeelding van de eenheden modulo <i>N</i> naar die cirkel die producten respecteert: χ(<i>a</i> · <i>b</i>) = χ(<i>a</i>) · χ(<i>b</i>).",
          "The <b>unit circle</b> consists of the complex numbers of absolute value 1 (see <a href=\"p1-2.html\">lesson P1.2</a>). The product of two such numbers lies on the circle again. A <b>Dirichlet character</b> χ modulo <i>N</i> is a map from the units modulo <i>N</i> to that circle that respects products: χ(<i>a</i> · <i>b</i>) = χ(<i>a</i>) · χ(<i>b</i>).")
        + P("Voor de getallen die geen eenheid zijn spreken we af: χ(<i>n</i>) = 0. Dan is χ(<i>n</i>) voor <b>elk</b> geheel getal <i>n</i> gedefinieerd, de rij herhaalt zich na <i>N</i> stappen, en χ(<i>a</i> · <i>b</i>) = χ(<i>a</i>) · χ(<i>b</i>) geldt voor alle <i>a</i>, <i>b</i>. Twee gevolgen: χ(1) = 1, en elke waarde is een <b>eenheidswortel</b> (een getal dat na een aantal keer vermenigvuldigen met zichzelf 1 wordt), omdat <i>a</i><sup>φ(<i>N</i>)</sup> ≡ 1 geeft dat χ(<i>a</i>)<sup>φ(<i>N</i>)</sup> = 1.",
            "For the numbers that are not units we agree: χ(<i>n</i>) = 0. Then χ(<i>n</i>) is defined for <b>every</b> whole number <i>n</i>, the sequence repeats after <i>N</i> steps, and χ(<i>a</i> · <i>b</i>) = χ(<i>a</i>) · χ(<i>b</i>) holds for all <i>a</i>, <i>b</i>. Two consequences: χ(1) = 1, and every value is a <b>root of unity</b> (a number that becomes 1 after multiplying it by itself some number of times), because <i>a</i><sup>φ(<i>N</i>)</sup> ≡ 1 gives χ(<i>a</i>)<sup>φ(<i>N</i>)</sup> = 1."))
    b += subject(2, "De twee karakters modulo 4", "The two characters modulo 4",
        P("De eenheden modulo 4 zijn 1 en 3, en 3 · 3 = 9 ≡ 1. Een karakter moet χ(1) = 1 hebben, en χ(3)<sup>2</sup> = χ(9) = χ(1) = 1, dus χ(3) = 1 of χ(3) = −1. Er zijn dus precies twee karakters:",
          "The units modulo 4 are 1 and 3, and 3 · 3 = 9 ≡ 1. A character must have χ(1) = 1, and χ(3)<sup>2</sup> = χ(9) = χ(1) = 1, so χ(3) = 1 or χ(3) = −1. So there are exactly two characters:")
        + """<table class="nice"><tr><th><i>n</i></th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th></tr>
<tr><td>χ<sub>0</sub>(<i>n</i>)</td><td>1</td><td>0</td><td>1</td><td>0</td><td>1</td><td>0</td><td>1</td><td>0</td></tr>
<tr><td>χ<sub>4</sub>(<i>n</i>)</td><td>1</td><td>0</td><td>−1</td><td>0</td><td>1</td><td>0</td><td>−1</td><td>0</td></tr></table>"""
        + P("Het eerste, χ<sub>0</sub>, geeft 1 op alle eenheden en heet het <b>hoofdkarakter</b> (of triviale karakter, 'principal'). Het tweede, χ<sub>4</sub>, geeft +1 op getallen die 1 zijn modulo 4 en −1 op getallen die 3 zijn modulo 4. Het onderscheidt dus priemgetallen als 5, 13, 17 van priemgetallen als 3, 7, 11. Controle van de regel: χ<sub>4</sub>(3 · 7) = χ<sub>4</sub>(21) = χ<sub>4</sub>(1) = 1, en χ<sub>4</sub>(3) · χ<sub>4</sub>(7) = (−1) · (−1) = 1.",
            "The first, χ<sub>0</sub>, gives 1 on all units and is called the <b>principal character</b> (or trivial character). The second, χ<sub>4</sub>, gives +1 on numbers that are 1 modulo 4 and −1 on numbers that are 3 modulo 4. So it tells primes like 5, 13, 17 from primes like 3, 7, 11. Check of the rule: χ<sub>4</sub>(3 · 7) = χ<sub>4</sub>(21) = χ<sub>4</sub>(1) = 1, and χ<sub>4</sub>(3) · χ<sub>4</sub>(7) = (−1) · (−1) = 1."))
    b += subject(3, "De vier karakters modulo 5", "The four characters modulo 5",
        P("Modulo 5 zijn de eenheden 1, 2, 3, 4. De machten van 2 zijn 2, 4, 3, 1 (want 2<sup>1</sup> = 2, 2<sup>2</sup> = 4, 2<sup>3</sup> = 8 ≡ 3, 2<sup>4</sup> = 16 ≡ 1). Dus 2 genereert alle eenheden, en een karakter ligt vast zodra je χ(2) kiest. Omdat 2<sup>4</sup> ≡ 1, moet χ(2)<sup>4</sup> = 1, dus χ(2) is een van 1, <i>i</i>, −1, −<i>i</i>. Dat geeft vier karakters:",
          "Modulo 5 the units are 1, 2, 3, 4. The powers of 2 are 2, 4, 3, 1 (because 2<sup>1</sup> = 2, 2<sup>2</sup> = 4, 2<sup>3</sup> = 8 ≡ 3, 2<sup>4</sup> = 16 ≡ 1). So 2 generates all units, and a character is fixed once you choose χ(2). Because 2<sup>4</sup> ≡ 1, we need χ(2)<sup>4</sup> = 1, so χ(2) is one of 1, <i>i</i>, −1, −<i>i</i>. That gives four characters:")
        + """<table class="nice"><tr><th><i>n</i> mod 5</th><th>1</th><th>2</th><th>3</th><th>4</th></tr>
<tr><td>χ<sub>0</sub> (χ(2) = 1)</td><td>1</td><td>1</td><td>1</td><td>1</td></tr>
<tr><td>χ<sub>1</sub> (χ(2) = <i>i</i>)</td><td>1</td><td><i>i</i></td><td>−<i>i</i></td><td>−1</td></tr>
<tr><td>χ<sub>2</sub> (χ(2) = −1)</td><td>1</td><td>−1</td><td>−1</td><td>1</td></tr>
<tr><td>χ<sub>3</sub> (χ(2) = −<i>i</i>)</td><td>1</td><td>−<i>i</i></td><td><i>i</i></td><td>−1</td></tr></table>"""
        + P("Hoe komen de kolommen? Neem χ<sub>1</sub>: χ(4) = χ(2 · 2) = <i>i</i> · <i>i</i> = −1, en χ(3) = χ(2<sup>3</sup>) = <i>i</i><sup>3</sup> = −<i>i</i>. Controle: χ<sub>1</sub>(2 · 3) = χ<sub>1</sub>(6) = χ<sub>1</sub>(1) = 1, en χ<sub>1</sub>(2) · χ<sub>1</sub>(3) = <i>i</i> · (−<i>i</i>) = 1. Het aantal karakters modulo <i>N</i> is altijd φ(<i>N</i>) (standaardfeit): hier 4, modulo 4 dus 2.",
            "How do the columns come about? Take χ<sub>1</sub>: χ(4) = χ(2 · 2) = <i>i</i> · <i>i</i> = −1, and χ(3) = χ(2<sup>3</sup>) = <i>i</i><sup>3</sup> = −<i>i</i>. Check: χ<sub>1</sub>(2 · 3) = χ<sub>1</sub>(6) = χ<sub>1</sub>(1) = 1, and χ<sub>1</sub>(2) · χ<sub>1</sub>(3) = <i>i</i> · (−<i>i</i>) = 1. The number of characters modulo <i>N</i> is always φ(<i>N</i>) (a standard fact): here 4, modulo 4 it was 2."))
    b += subject(4, "Orthogonaliteit in één zin", "Orthogonality in one sentence",
        P("<b>Orthogonaliteit:</b> de som van χ(<i>a</i>) over alle eenheden <i>a</i> is 0 voor elk karakter behalve het hoofdkarakter, en omgekeerd is de som van χ(<i>a</i>) over alle karakters χ gelijk aan 0 voor elke <i>a</i> behalve <i>a</i> ≡ 1.",
          "<b>Orthogonality:</b> the sum of χ(<i>a</i>) over all units <i>a</i> is 0 for every character except the principal one, and conversely the sum of χ(<i>a</i>) over all characters χ is 0 for every <i>a</i> except <i>a</i> ≡ 1.")
        + P("<b>Gecontroleerd modulo 5.</b> Voor χ<sub>1</sub>: 1 + <i>i</i> + (−<i>i</i>) + (−1) = 0. Voor het hoofdkarakter: 1 + 1 + 1 + 1 = 4 = φ(5). De andere kant, voor <i>a</i> = 2: χ<sub>0</sub>(2) + χ<sub>1</sub>(2) + χ<sub>2</sub>(2) + χ<sub>3</sub>(2) = 1 + <i>i</i> + (−1) + (−<i>i</i>) = 0. Voor <i>a</i> = 1 is de som 1 + 1 + 1 + 1 = 4. Waarom? Kies <i>b</i> met χ(<i>b</i>) ≠ 1 en noem de som <i>S</i>. Vermenigvuldig je alle <i>a</i> met <i>b</i>, dan doorloop je dezelfde eenheden in andere volgorde, dus <i>S</i> = χ(<i>b</i>) · <i>S</i>, en dat kan alleen als <i>S</i> = 0.",
            "<b>Checked modulo 5.</b> For χ<sub>1</sub>: 1 + <i>i</i> + (−<i>i</i>) + (−1) = 0. For the principal character: 1 + 1 + 1 + 1 = 4 = φ(5). The other direction, for <i>a</i> = 2: χ<sub>0</sub>(2) + χ<sub>1</sub>(2) + χ<sub>2</sub>(2) + χ<sub>3</sub>(2) = 1 + <i>i</i> + (−1) + (−<i>i</i>) = 0. For <i>a</i> = 1 the sum is 1 + 1 + 1 + 1 = 4. Why? Pick <i>b</i> with χ(<i>b</i>) ≠ 1 and call the sum <i>S</i>. If you multiply all <i>a</i> by <i>b</i>, you run through the same units in another order, so <i>S</i> = χ(<i>b</i>) · <i>S</i>, and that is only possible if <i>S</i> = 0.")
        + P("Dit is het gereedschap van les P2.4: met karakters kun je uit alle priemgetallen precies de priemgetallen in één restklasse filteren.",
            "This is the tool for lesson P2.4: with characters you can filter out exactly the primes in one residue class from all the primes."))
    b += subject(5, "Primitief en niet-primitief", "Primitive and imprimitive",
        P("Soms 'kijkt' een karakter modulo <i>N</i> eigenlijk alleen naar de rest modulo een kleiner getal. Neem modulo 8 het karakter dat 1, 3, 5, 7 afbeeldt op 1, −1, 1, −1. Dat is precies χ<sub>4</sub> uit sectie 2: χ(<i>n</i>) hangt alleen af van <i>n</i> mod 4 (voor oneven <i>n</i>), en voor even <i>n</i> is het 0. Zo'n karakter heet <b>niet-primitief</b> (imprimitief). Het komt 'van' modulus 4.",
          "Sometimes a character modulo <i>N</i> in fact 'looks' only at the remainder modulo a smaller number. Take modulo 8 the character mapping 1, 3, 5, 7 to 1, −1, 1, −1. That is exactly χ<sub>4</sub> from section 2: χ(<i>n</i>) depends only on <i>n</i> mod 4 (for odd <i>n</i>), and for even <i>n</i> it is 0. Such a character is called <b>imprimitive</b>. It comes 'from' modulus 4.")
        + P("De andere twee niet-hoofdkarakters modulo 8 doen dat niet. Ze geven (op 1, 3, 5, 7) de waarden 1, −1, −1, 1 en 1, 1, −1, −1, en geen van beide is te schrijven met een kleinere modulus. Die heten <b>primitief</b>. De kleinste modulus waar een karakter vandaan komt heet zijn <b>conductor</b>: modulo 8 zijn de conductoren 1 (hoofdkarakter), 4 (het geleende χ<sub>4</sub>), 8 en 8. Een karakter is primitief precies als zijn conductor gelijk is aan <i>N</i>. Het hoofdkarakter modulo <i>N</i> &gt; 1 is dus altijd niet-primitief: het komt van modulus 1. Modulo een priemgetal zijn alle karakters behalve het hoofdkarakter primitief.",
            "The other two non-principal characters modulo 8 do not do that. They give (on 1, 3, 5, 7) the values 1, −1, −1, 1 and 1, 1, −1, −1, and neither can be written with a smaller modulus. These are <b>primitive</b>. The smallest modulus a character comes from is called its <b>conductor</b>: modulo 8 the conductors are 1 (principal), 4 (the borrowed χ<sub>4</sub>), 8 and 8. A character is primitive exactly when its conductor equals <i>N</i>. So the principal character modulo <i>N</i> &gt; 1 is always imprimitive: it comes from modulus 1. Modulo a prime, all characters except the principal one are primitive.")
        + P("Waarom dit ertoe doet: de mooie eigenschappen (in les P2.5 de spiegel) gelden echt voor de primitieve karakters; voor de andere komen er extra factoren bij. Kies hieronder een modulus en bekijk alle karakters, met hun conductor.",
            "Why this matters: the nice properties (in lesson P2.5 the mirror) hold truly for the primitive characters; for the others extra factors appear. Pick a modulus below and look at all the characters, with their conductor.")
        + """<div class="figure"><div class="controls"><label>N <select id="cn" onchange="charsw()"><option>3</option><option>4</option><option selected>5</option><option>7</option><option>8</option></select></label></div>
        <div id="cout" style="overflow-x:auto"></div></div>""")
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Hoeveel Dirichlet-karakters zijn er modulo 5?", "How many Dirichlet characters are there modulo 5?", "a",
         [("4", "4"), ("2", "2"), ("5", "5")]),
        ("Wat is χ<sub>4</sub>(6), met χ<sub>4</sub> het karakter modulo 4?", "What is χ<sub>4</sub>(6), with χ<sub>4</sub> the character modulo 4?", "c",
         [("−1", "−1"), ("1", "1"), ("0, want 6 is geen eenheid modulo 4", "0, because 6 is not a unit modulo 4")]),
        ("Welk karakter modulo 8 is niet-primitief?", "Which character modulo 8 is imprimitive (apart from the principal one)?", "b",
         [("dat met waarden 1, 1, −1, −1 op 1, 3, 5, 7", "the one with values 1, 1, −1, −1 on 1, 3, 5, 7"), ("dat met waarden 1, −1, 1, −1 (hangt alleen af van <i>n</i> mod 4)", "the one with values 1, −1, 1, −1 (depends only on <i>n</i> mod 4)"), ("dat met waarden 1, −1, −1, 1 op 1, 3, 5, 7", "the one with values 1, −1, −1, 1 on 1, 3, 5, 7")])]))
    js = r"""function gcd(a,b){while(b){var t=a%b;a=b;b=t;}return a;}
function T(nl,en){return '<span class="nl">'+nl+'</span><span class="en">'+en+'</span>';}
var DATA={3:{g:[2],o:[2]},4:{g:[3],o:[2]},5:{g:[2],o:[4]},7:{g:[3],o:[6]},8:{g:[3,5],o:[2,2]}};
var VAL={2:['1','−1'],4:['1','i','−1','−i'],6:['1','½+(√3/2)i','−½+(√3/2)i','−1','−½−(√3/2)i','½−(√3/2)i']};
function lcm(a,b){return a*b/gcd(a,b);}
function charsw(){var n=parseInt(document.getElementById('cn').value,10),d=DATA[n],k=d.g.length,m=1,i,j,t;
for(i=0;i<k;i++)m=lcm(m,d.o[i]);
var expo={};var idx=[];for(i=0;i<k;i++)idx.push(0);
function rec(p){if(p==k){var a=1;for(var q=0;q<k;q++)for(var r=0;r<idx[q];r++)a=a*d.g[q]%n;expo[a]=idx.slice();return;}
for(var e=0;e<d.o[p];e++){idx[p]=e;rec(p+1);}}
rec(0);
var units=[];for(i=1;i<=n;i++)if(gcd(i,n)==1)units.push(i);
var chars=[];var js2=[];for(i=0;i<k;i++)js2.push(0);
function rec2(p){if(p==k){chars.push(js2.slice());return;}for(var e=0;e<d.o[p];e++){js2[p]=e;rec2(p+1);}}
rec2(0);
function kk(c,a){var s=0,q;for(q=0;q<k;q++)s+=expo[a][q]*c[q]*(m/d.o[q]);return s%m;}
var s='<table class="nice"><tr><th>χ mod '+n+'</th>';for(i=1;i<=n;i++)s+='<th>'+i+'</th>';
s+='<th>'+T('conductor','conductor')+'</th><th>'+T('primitief?','primitive?')+'</th><th>χ(−1)</th></tr>';
for(j=0;j<chars.length;j++){var c=chars[j];
s+='<tr><td>χ<sub>'+j+'</sub>'+(j==0?' ('+T('hoofd','principal')+')':'')+'</td>';
for(i=1;i<=n;i++)s+='<td>'+(gcd(i,n)==1?VAL[m][kk(c,i)]:'0')+'</td>';
var cond=n;
for(t=1;t<=n;t++){if(n%t)continue;var ok=true;for(i=0;i<units.length;i++){if(units[i]%t==1%t&&kk(c,units[i])!=0){ok=false;break;}}
if(ok){cond=t;break;}}
var par=kk(c,n-1)==0?'+1':'−1';
s+='<td>'+cond+'</td><td>'+(cond==n?T('ja','yes'):T('nee','no'))+'</td><td>'+par+'</td></tr>';}
s+='</table>';
document.getElementById('cout').innerHTML=s;}
document.addEventListener('DOMContentLoaded',charsw);"""
    L["p2-2"] = page("P2.2", "p2-1.html", "p2-3.html",
        ("Dirichlet-karakters", "Dirichlet characters"),
        ("Afbeeldingen van de eenheden naar de eenheidscirkel die producten respecteren, en wanneer zo'n afbeelding 'primitief' is.", "Maps from the units to the unit circle that respect products, and when such a map is 'primitive'."),
        b, js, end=("Volgende: L-functies", "Next: L-functions"), status=STD)

    # ------------------------------------------------------------------ P2.3
    b = ""
    b += subject(1, "De L-functie van een karakter", "The L-function of a character",
        P("De zèta-functie uit <a href=\"p1-3.html\">les P1.3</a> is ζ(<i>s</i>) = 1 + 1/2<sup><i>s</i></sup> + 1/3<sup><i>s</i></sup> + …. Een karakter χ kan elke term een gewicht geven: de <b>L-functie</b> van χ is",
          "The zeta function from <a href=\"p1-3.html\">lesson P1.3</a> is ζ(<i>s</i>) = 1 + 1/2<sup><i>s</i></sup> + 1/3<sup><i>s</i></sup> + …. A character χ can give each term a weight: the <b>L-function</b> of χ is")
        + '<p style="text-align:center"><i>L</i>(<i>s</i>, χ) = χ(1)/1<sup><i>s</i></sup> + χ(2)/2<sup><i>s</i></sup> + χ(3)/3<sup><i>s</i></sup> + … = Σ χ(<i>n</i>) / <i>n</i><sup><i>s</i></sup></p>'
        + P("Omdat |χ(<i>n</i>)| ≤ 1, convergeert deze som voor elk <i>s</i> met reëel deel groter dan 1, net als bij ζ. Voorbeeld: χ<sub>4</sub> uit les P2.2 geeft nul voor even <i>n</i>, en afwisselend +1 en −1 voor de oneven: <i>L</i>(<i>s</i>, χ<sub>4</sub>) = 1 − 1/3<sup><i>s</i></sup> + 1/5<sup><i>s</i></sup> − 1/7<sup><i>s</i></sup> + …. Voor <i>s</i> = 2: 1 − 1/9 + 1/25 − 1/49 + … ; de eerste vier termen geven 0,9085, en de som is 0,915966 (de constante van Catalan).",
            "Because |χ(<i>n</i>)| ≤ 1, this sum converges for every <i>s</i> with real part greater than 1, just like ζ. Example: χ<sub>4</sub> from lesson P2.2 gives zero for even <i>n</i>, and alternately +1 and −1 for the odd ones: <i>L</i>(<i>s</i>, χ<sub>4</sub>) = 1 − 1/3<sup><i>s</i></sup> + 1/5<sup><i>s</i></sup> − 1/7<sup><i>s</i></sup> + …. For <i>s</i> = 2: 1 − 1/9 + 1/25 − 1/49 + … ; the first four terms give 0.9085, and the sum is 0.915966 (Catalan's constant)."))
    b += subject(2, "Het Euler-product", "The Euler product",
        P("Bij ζ was het Euler-product ζ(<i>s</i>) = Π 1/(1 − <i>p</i><sup>−<i>s</i></sup>) over alle priemgetallen <i>p</i>. Dezelfde redenering werkt hier, omdat χ de vermenigvuldigingsregel χ(<i>a</i> · <i>b</i>) = χ(<i>a</i>) · χ(<i>b</i>) volgt voor <b>alle</b> getallen: ontbind elke <i>n</i> in priemfactoren, en de unieke ontbinding doet de rest. Voor Re <i>s</i> &gt; 1:",
          "For ζ the Euler product was ζ(<i>s</i>) = Π 1/(1 − <i>p</i><sup>−<i>s</i></sup>) over all primes <i>p</i>. The same reasoning works here, because χ follows the rule χ(<i>a</i> · <i>b</i>) = χ(<i>a</i>) · χ(<i>b</i>) for <b>all</b> numbers: factor every <i>n</i> into primes, and the unique factorisation does the rest. For Re <i>s</i> &gt; 1:")
        + '<p style="text-align:center"><i>L</i>(<i>s</i>, χ) = Π<sub><i>p</i></sub> 1 / (1 − χ(<i>p</i>) <i>p</i><sup>−<i>s</i></sup>)</p>'
        + P("<b>Controle voor χ<sub>4</sub> en <i>s</i> = 2.</b> De factor voor <i>p</i> = 2 is 1 (want χ<sub>4</sub>(2) = 0). Voor <i>p</i> = 3: 1/(1 + 1/9) = 0,9. Voor <i>p</i> = 5: 1/(1 − 1/25) = 25/24. Voor <i>p</i> = 7: 1/(1 + 1/49) = 49/50. De producten over de priemgetallen tot en met 3, 5, 7, 11, 13 zijn 0,9; 0,9375; 0,91875; 0,911219; 0,916643. Tot en met 100 is het product 0,916025, tegen de echte waarde 0,915966. Het product en de som benaderen dus hetzelfde getal.",
            "<b>Check for χ<sub>4</sub> and <i>s</i> = 2.</b> The factor for <i>p</i> = 2 is 1 (since χ<sub>4</sub>(2) = 0). For <i>p</i> = 3: 1/(1 + 1/9) = 0.9. For <i>p</i> = 5: 1/(1 − 1/25) = 25/24. For <i>p</i> = 7: 1/(1 + 1/49) = 49/50. The products over the primes up to 3, 5, 7, 11, 13 are 0.9; 0.9375; 0.91875; 0.911219; 0.916643. Up to 100 the product is 0.916025, against the true value 0.915966. So the product and the sum approach the same number."))
    b += subject(3, "Leibniz: L(1, χ<sub>4</sub>) = π/4", "Leibniz: L(1, χ<sub>4</sub>) = π/4",
        P("Neem <i>s</i> = 1. Dan staat er 1 − 1/3 + 1/5 − 1/7 + … Dit is de reeks van Leibniz, en haar som is <b>π/4</b> = 0,785398…. De som convergeert hier trager: de termen worden klein, maar de som ligt na <i>n</i> termen nog ongeveer 1/(4<i>n</i>) van het eindgetal. Dat zie je als je de eerste <i>n</i> termen optelt:",
          "Take <i>s</i> = 1. Then it reads 1 − 1/3 + 1/5 − 1/7 + … This is Leibniz's series, and its sum is <b>π/4</b> = 0.785398…. The sum converges more slowly here: the terms get small, but after <i>n</i> terms the sum is still about 1/(4<i>n</i>) away from the end value. You can see this if you add the first <i>n</i> terms:")
        + """<table class="nice"><tr><th><i>n</i></th><th>10</th><th>100</th><th>1 000</th><th>10 000</th><th>100 000</th></tr>
<tr><td>""" + N("som van de eerste <i>n</i> termen", "sum of the first <i>n</i> terms") + """</td><td>""" + N("0,760460", "0.760460") + """</td><td>""" + N("0,782898", "0.782898") + """</td><td>""" + N("0,785148", "0.785148") + """</td><td>""" + N("0,785373", "0.785373") + """</td><td>""" + N("0,785396", "0.785396") + """</td></tr>
<tr><td>π/4 − """ + N("som", "sum") + """</td><td>""" + N("0,02494", "0.02494") + """</td><td>""" + N("0,002500", "0.002500") + """</td><td>""" + N("0,000250", "0.000250") + """</td><td>""" + N("0,0000250", "0.0000250") + """</td><td>""" + N("0,0000025", "0.0000025") + """</td></tr></table>"""
        + P("Het belangrijkste punt voor straks: <i>L</i>(1, χ<sub>4</sub>) = π/4 is <b>niet nul</b>. Voor andere karakters is niet zo makkelijk te zien dat <i>L</i>(1, χ) ≠ 0; dat is het moeilijke deel van les P2.4.",
            "The main point for later: <i>L</i>(1, χ<sub>4</sub>) = π/4 is <b>not zero</b>. For other characters it is not so easy to see that <i>L</i>(1, χ) ≠ 0; that is the hard part of lesson P2.4."))
    b += subject(4, "ζ is ook een L-functie", "ζ is also an L-function",
        P("Het hoofdkarakter modulo 1 geeft χ(<i>n</i>) = 1 voor alle <i>n</i>. Dan is <i>L</i>(<i>s</i>, χ) = Σ 1/<i>n</i><sup><i>s</i></sup> = ζ(<i>s</i>). De zèta-functie is dus de L-functie van het eenvoudigste karakter. Het hoofdkarakter χ<sub>0</sub> modulo <i>N</i> geeft de zèta-functie met een paar priemfactoren eruit: <i>L</i>(<i>s</i>, χ<sub>0</sub>) = ζ(<i>s</i>) · Π<sub><i>p</i> | <i>N</i></sub> (1 − <i>p</i><sup>−<i>s</i></sup>). Modulo 4 is dat ζ(<i>s</i>) · (1 − 2<sup>−<i>s</i></sup>), de som over alleen de oneven <i>n</i>.",
          "The principal character modulo 1 gives χ(<i>n</i>) = 1 for all <i>n</i>. Then <i>L</i>(<i>s</i>, χ) = Σ 1/<i>n</i><sup><i>s</i></sup> = ζ(<i>s</i>). So the zeta function is the L-function of the simplest character. The principal character χ<sub>0</sub> modulo <i>N</i> gives the zeta function with a few prime factors removed: <i>L</i>(<i>s</i>, χ<sub>0</sub>) = ζ(<i>s</i>) · Π<sub><i>p</i> | <i>N</i></sub> (1 − <i>p</i><sup>−<i>s</i></sup>). Modulo 4 that is ζ(<i>s</i>) · (1 − 2<sup>−<i>s</i></sup>), the sum over only the odd <i>n</i>.")
        + P("Controle bij <i>s</i> = 2: ζ(2) = π²/6 = 1,644934, en 1,644934 · (1 − 1/4) = 1,233701 = π²/8, de som 1 + 1/9 + 1/25 + 1/49 + … over de oneven getallen.",
            "Check at <i>s</i> = 2: ζ(2) = π²/6 = 1.644934, and 1.644934 · (1 − 1/4) = 1.233701 = π²/8, the sum 1 + 1/9 + 1/25 + 1/49 + … over the odd numbers."))
    b += subject(5, "Verder dan Re s > 1: de analytische voortzetting", "Beyond Re s > 1: analytic continuation",
        P("Net als ζ (zie <a href=\"p1-4.html\">les P1.4</a>) is <i>L</i>(<i>s</i>, χ) met de som alleen gedefinieerd voor Re <i>s</i> &gt; 1, en kan hij worden voortgezet naar de rest van het complexe vlak. Het verschil zit in de pool. Dit is standaardwiskunde die ik hier niet bewijs:",
          "Just like ζ (see <a href=\"p1-4.html\">lesson P1.4</a>), <i>L</i>(<i>s</i>, χ) given by the sum is defined only for Re <i>s</i> &gt; 1, and can be continued to the rest of the complex plane. The difference is in the pole. This is standard mathematics that I do not prove here:")
        + '<ul><li class="nl"><b>Niet-hoofdkarakter:</b> <i>L</i>(<i>s</i>, χ) heeft een voortzetting zonder enige pool; hij is een gewone (&lsquo;gehele&rsquo;) functie op heel het complexe vlak. De reden voor de kleine stap naar Re <i>s</i> &gt; 0 is te zien: de som van χ over één volledige periode van lengte <i>N</i> is 0 (orthogonaliteit), dus de deelsommen van χ blijven begrensd en de reeks convergeert ook al voor Re <i>s</i> &gt; 0 (voorwaardelijk, zoals Leibniz bij <i>s</i> = 1).</li>'
        + '<li class="en"><b>Non-principal character:</b> <i>L</i>(<i>s</i>, χ) has a continuation without any pole; it is an ordinary (&lsquo;entire&rsquo;) function on the whole complex plane. The reason for the small step to Re <i>s</i> &gt; 0 can be seen: the sum of χ over one full period of length <i>N</i> is 0 (orthogonality), so the partial sums of χ stay bounded and the series converges already for Re <i>s</i> &gt; 0 (conditionally, as Leibniz does at <i>s</i> = 1).</li>'
        + '<li class="nl"><b>Hoofdkarakter:</b> <i>L</i>(<i>s</i>, χ<sub>0</sub>) = ζ(<i>s</i>) · (eindig product), dus precies één pool, bij <i>s</i> = 1, net als ζ. Het residu is φ(<i>N</i>)/<i>N</i> (bij <i>N</i> = 1 is dat 1, zoals voor ζ).</li>'
        + '<li class="en"><b>Principal character:</b> <i>L</i>(<i>s</i>, χ<sub>0</sub>) = ζ(<i>s</i>) · (finite product), so exactly one pole, at <i>s</i> = 1, just like ζ. The residue is φ(<i>N</i>)/<i>N</i> (for <i>N</i> = 1 that is 1, as for ζ).</li></ul>'
        + P("Dit onderscheid keert terug in les P2.5: de pool bij <i>s</i> = 1 is het ene punt dat uit de bewering over nulpunten gehaald moet worden. Probeer nu zelf: kies een karakter, een <i>s</i> &gt; 1 en een aantal termen, en vergelijk de som met het Euler-product.",
            "This distinction returns in lesson P2.5: the pole at <i>s</i> = 1 is the one point that must be left out of the claim about zeros. Now try it yourself: pick a character, an <i>s</i> &gt; 1 and a number of terms, and compare the sum with the Euler product.")
        + """<div class="figure"><div class="controls">
        <label>χ <select id="lc" onchange="lfun()"><option value="0" selected>χ4 (mod 4)</option><option value="1">mod 3: (1, −1)</option><option value="2">mod 5: (1, −1, −1, 1)</option><option value="3">mod 5: χ(2) = i</option></select></label>
        <label>s <select id="ls" onchange="lfun()"><option>1.5</option><option selected>2</option><option>3</option></select></label>
        <label>n <select id="ln" onchange="lfun()"><option>10</option><option>100</option><option selected>1000</option><option>10000</option></select></label></div>
        <div id="lout"></div></div>""")
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat is <i>L</i>(1, χ<sub>4</sub>) = 1 − 1/3 + 1/5 − 1/7 + …?", "What is <i>L</i>(1, χ<sub>4</sub>) = 1 − 1/3 + 1/5 − 1/7 + …?", "c",
         [("0", "0"), ("1", "1"), ("π/4 ≈ 0,785", "π/4 ≈ 0.785")]),
        ("Van welk karakter is ζ de L-functie?", "Of which character is ζ the L-function?", "a",
         [("het hoofdkarakter modulo 1", "the principal character modulo 1"), ("χ<sub>4</sub>", "χ<sub>4</sub>"), ("geen enkel karakter", "no character")]),
        ("Welke L-functies hebben een pool bij <i>s</i> = 1?", "Which L-functions have a pole at <i>s</i> = 1?", "b",
         [("alle", "all of them"), ("alleen die van een hoofdkarakter", "only those of a principal character"), ("geen enkele", "none")])]))
    js = r"""function T(nl,en){return '<span class="nl">'+nl+'</span><span class="en">'+en+'</span>';}
var CH={0:{n:4,re:[0,1,0,-1],im:[0,0,0,0]},1:{n:3,re:[0,1,-1],im:[0,0,0]},2:{n:5,re:[0,1,-1,-1,1],im:[0,0,0,0,0]},3:{n:5,re:[0,1,0,0,-1],im:[0,0,1,-1,0]}};
function dual(x,dg){var a=x.toFixed(dg);return '<span class="nl">'+a.replace('.',',')+'</span><span class="en">'+a+'</span>';}
function cplx(r,i,dg){if(Math.abs(i)<1e-12)return dual(r,dg);return dual(r,dg)+(i<0?' − ':' + ')+dual(Math.abs(i),dg)+'i';}
function lfun(){var c=CH[document.getElementById('lc').value],s=parseFloat(document.getElementById('ls').value),n=parseInt(document.getElementById('ln').value,10),i,m;
var sr=0,si=0;for(i=1;i<=n;i++){m=i%c.n;var w=Math.pow(i,-s);sr+=c.re[m]*w;si+=c.im[m]*w;}
var sv=new Uint8Array(n+1),pr=1,pi2=0,cnt=0,j;
for(i=2;i<=n;i++){if(!sv[i]){for(j=i*i;j<=n;j+=i)sv[j]=1;
m=i%c.n;var w2=Math.pow(i,-s);var dr=1-c.re[m]*w2,di=-c.im[m]*w2;var q=dr*dr+di*di;
var fr=dr/q,fi=-di/q;var nr=pr*fr-pi2*fi,ni=pr*fi+pi2*fr;pr=nr;pi2=ni;cnt++;}}
var d=Math.sqrt((sr-pr)*(sr-pr)+(si-pi2)*(si-pi2));
document.getElementById('lout').innerHTML='<table class="nice">'
+'<tr><td>'+T('som over n ≤ ','sum over n ≤ ')+n+'</td><td>'+cplx(sr,si,6)+'</td></tr>'
+'<tr><td>'+T('Euler-product over priemgetallen ≤ ','Euler product over primes ≤ ')+n+' ('+cnt+' '+T('priemgetallen','primes')+')</td><td>'+cplx(pr,pi2,6)+'</td></tr>'
+'<tr><td>'+T('verschil','difference')+'</td><td>'+dual(d,6)+'</td></tr></table>';}
document.addEventListener('DOMContentLoaded',lfun);"""
    L["p2-3"] = page("P2.3", "p2-2.html", "p2-4.html",
        ("L-functies", "L-functions"),
        ("Een som waarin elke term het gewicht van een karakter krijgt, een Euler-product, en ζ als eenvoudigste voorbeeld.", "A sum in which each term gets the weight of a character, an Euler product, and ζ as the simplest example."),
        b, js, end=("Volgende: priemgetallen in restklassen", "Next: primes in residue classes"), status=STD)

    # ------------------------------------------------------------------ P2.4
    b = ""
    b += subject(1, "De vraag en de stelling van Dirichlet", "The question and Dirichlet's theorem",
        P("Priemgetallen die 1 zijn modulo 4: 5, 13, 17, 29, 37, 41, 53, 61, …. Priemgetallen die 3 zijn modulo 4: 3, 7, 11, 19, 23, 31, 43, 47, 59, …. Houden beide rijen ooit op? Euclides' bewijs uit <a href=\"p1-1.html\">les P1.1</a> is voor een willekeurige rekenkundige rij niet zomaar aan te passen. Het antwoord geeft Dirichlet (1837):",
          "Primes that are 1 modulo 4: 5, 13, 17, 29, 37, 41, 53, 61, …. Primes that are 3 modulo 4: 3, 7, 11, 19, 23, 31, 43, 47, 59, …. Does either list ever stop? Euclid's proof from <a href=\"p1-1.html\">lesson P1.1</a> cannot simply be adapted to an arbitrary arithmetic progression. The answer was given by Dirichlet (1837):")
        + '<div class="callout"><div class="title">' + N("Stelling van Dirichlet over priemgetallen in rekenkundige rijen", "Dirichlet's theorem on primes in arithmetic progressions") + '</div>'
        + P("Als <i>a</i> en <i>N</i> geen gemeenschappelijke deler groter dan 1 hebben (dus <i>a</i> is een eenheid modulo <i>N</i>), dan zijn er oneindig veel priemgetallen <i>p</i> met <i>p</i> ≡ <i>a</i> mod <i>N</i>.",
            "If <i>a</i> and <i>N</i> have no common divisor greater than 1 (so <i>a</i> is a unit modulo <i>N</i>), then there are infinitely many primes <i>p</i> with <i>p</i> ≡ <i>a</i> mod <i>N</i>.") + '</div>'
        + P("De voorwaarde is nodig. Heeft <i>a</i> een gemeenschappelijke deler <i>d</i> &gt; 1 met <i>N</i>, dan zijn alle getallen <i>a</i> + <i>kN</i> deelbaar door <i>d</i>, dus er is hooguit één priemgetal in die rij. Voorbeelden: 2 mod 4 bevat alleen het priemgetal 2, en 0 mod 5 alleen het priemgetal 5.",
            "The condition is needed. If <i>a</i> has a common divisor <i>d</i> &gt; 1 with <i>N</i>, then all numbers <i>a</i> + <i>kN</i> are divisible by <i>d</i>, so there is at most one prime in that progression. Examples: 2 mod 4 contains only the prime 2, and 0 mod 5 only the prime 5."))
    b += subject(2, "Hoe karakters één klasse isoleren", "How characters isolate one class",
        P("Uit de orthogonaliteit van les P2.2 volgt: voor een eenheid <i>a</i> modulo <i>N</i> en een getal <i>n</i> is",
          "From the orthogonality of lesson P2.2 it follows: for a unit <i>a</i> modulo <i>N</i> and a number <i>n</i>,")
        + '<p style="text-align:center">(1/φ(<i>N</i>)) · Σ<sub>χ</sub> conj(χ(<i>a</i>)) · χ(<i>n</i>) = 1 ' + N("als <i>n</i> ≡ <i>a</i> mod <i>N</i>, en 0 anders", "if <i>n</i> ≡ <i>a</i> mod <i>N</i>, and 0 otherwise") + '</p>'
        + P("(conj betekent: de complex geconjugeerde; voor reële waarden verandert er niets.) Modulo 4 wordt dit heel eenvoudig. Voor oneven priemgetallen <i>p</i> geldt: 'p ≡ 1 mod 4' is gelijk aan (χ<sub>0</sub>(<i>p</i>) + χ<sub>4</sub>(<i>p</i>))/2 en 'p ≡ 3 mod 4' is gelijk aan (χ<sub>0</sub>(<i>p</i>) − χ<sub>4</sub>(<i>p</i>))/2. Controle: <i>p</i> = 5 geeft (1 + 1)/2 = 1 en (1 − 1)/2 = 0; <i>p</i> = 7 geeft (1 − 1)/2 = 0 en (1 + 1)/2 = 1.",
            "(conj means: the complex conjugate; for real values nothing changes.) Modulo 4 this becomes very simple. For odd primes <i>p</i>, 'p ≡ 1 mod 4' equals (χ<sub>0</sub>(<i>p</i>) + χ<sub>4</sub>(<i>p</i>))/2 and 'p ≡ 3 mod 4' equals (χ<sub>0</sub>(<i>p</i>) − χ<sub>4</sub>(<i>p</i>))/2. Check: <i>p</i> = 5 gives (1 + 1)/2 = 1 and (1 − 1)/2 = 0; <i>p</i> = 7 gives (1 − 1)/2 = 0 and (1 + 1)/2 = 1.")
        + P("<b>Klein voorbeeld: de oneven priemgetallen tot en met 30.</b> Dat zijn 3, 5, 7, 11, 13, 17, 19, 23, 29: negen stuks. Σ χ<sub>0</sub>(<i>p</i>) = 9. De priemgetallen ≡ 1 mod 4 zijn 5, 13, 17, 29 (vier), en die ≡ 3 mod 4 zijn 3, 7, 11, 19, 23 (vijf), dus Σ χ<sub>4</sub>(<i>p</i>) = 4 − 5 = −1. Dan telt (9 + (−1))/2 = 4 de klasse 1 mod 4 en (9 − (−1))/2 = 5 de klasse 3 mod 4. Dat klopt met de lijst.",
            "<b>Small example: the odd primes up to and including 30.</b> These are 3, 5, 7, 11, 13, 17, 19, 23, 29: nine of them. Σ χ<sub>0</sub>(<i>p</i>) = 9. The primes ≡ 1 mod 4 are 5, 13, 17, 29 (four), and those ≡ 3 mod 4 are 3, 7, 11, 19, 23 (five), so Σ χ<sub>4</sub>(<i>p</i>) = 4 − 5 = −1. Then (9 + (−1))/2 = 4 counts class 1 mod 4 and (9 − (−1))/2 = 5 counts class 3 mod 4. That matches the list."))
    b += subject(3, "Het hart van het bewijs: L(1, χ) ≠ 0", "The heart of the proof: L(1, χ) ≠ 0",
        P("Dirichlet's idee: tel niet de priemgetallen zelf, maar de som Σ 1/<i>p</i><sup><i>s</i></sup> over de priemgetallen in een klasse, voor <i>s</i> iets groter dan 1. Zijn er maar eindig veel priemgetallen in de klasse, dan blijft die som begrensd als <i>s</i> naar 1 gaat. Gaat de som juist naar oneindig, dan zijn er dus oneindig veel. Dat is wat Dirichlet laat zien.",
          "Dirichlet's idea: do not count the primes themselves, but the sum Σ 1/<i>p</i><sup><i>s</i></sup> over the primes in a class, for <i>s</i> slightly greater than 1. If there are only finitely many primes in the class, that sum stays bounded as <i>s</i> goes to 1. If the sum does go to infinity, there must be infinitely many. That is what Dirichlet shows.")
        + P("Het Euler-product uit les P2.3 verbindt dit met L-functies. Neem de logaritme: log <i>L</i>(<i>s</i>, χ) = Σ<sub><i>p</i></sub> χ(<i>p</i>)/<i>p</i><sup><i>s</i></sup> + (een begrensd restant, dat uit de machten <i>p</i><sup>2</sup>, <i>p</i><sup>3</sup>, … komt). Met de formule uit sectie 2 geeft dat, op een begrensd restant na (dit is een schets van het standaardargument):",
            "The Euler product from lesson P2.3 links this to L-functions. Take the logarithm: log <i>L</i>(<i>s</i>, χ) = Σ<sub><i>p</i></sub> χ(<i>p</i>)/<i>p</i><sup><i>s</i></sup> + (a bounded remainder coming from the powers <i>p</i><sup>2</sup>, <i>p</i><sup>3</sup>, …). With the formula from section 2 that gives, up to a bounded remainder (this is a sketch of the standard argument):")
        + '<p style="text-align:center">Σ<sub><i>p</i> ≡ <i>a</i></sub> 1/<i>p</i><sup><i>s</i></sup> ≈ (1/φ(<i>N</i>)) · [ log <i>L</i>(<i>s</i>, χ<sub>0</sub>) + Σ<sub>χ ≠ χ<sub>0</sub></sub> conj(χ(<i>a</i>)) · log <i>L</i>(<i>s</i>, χ) ]</p>'
        + P("Het eerste deel gaat naar oneindig als <i>s</i> naar 1 gaat, want <i>L</i>(<i>s</i>, χ<sub>0</sub>) heeft daar een pool (les P2.3). De andere termen zijn gewone functies van <i>s</i> bij <i>s</i> = 1, en ze blijven netjes begrensd <b>als</b> <i>L</i>(1, χ) niet nul is. Is <i>L</i>(1, χ) wel nul voor een χ ≠ χ<sub>0</sub>, dan gaat log <i>L</i>(<i>s</i>, χ) naar min oneindig, en dat kan in sommige klassen de pool van het eerste deel opheffen: het argument zou niet meer laten zien dat die klasse oneindig veel priemgetallen heeft. Daarom is <b><i>L</i>(1, χ) ≠ 0</b> het hart van het bewijs. Voor modulo 4 doet Leibniz het werk: <i>L</i>(1, χ<sub>4</sub>) = π/4. Voor andere karakters is het bewijs van <i>L</i>(1, χ) ≠ 0 moeilijker (en dat bewijs sla ik hier over).",
            "The first part goes to infinity as <i>s</i> goes to 1, because <i>L</i>(<i>s</i>, χ<sub>0</sub>) has a pole there (lesson P2.3). The other terms are ordinary functions of <i>s</i> near <i>s</i> = 1, and they stay nicely bounded <b>if</b> <i>L</i>(1, χ) is not zero. If <i>L</i>(1, χ) were zero for some χ ≠ χ<sub>0</sub>, then log <i>L</i>(<i>s</i>, χ) would go to minus infinity, and in some classes that could cancel the pole of the first part: the argument would no longer show that that class has infinitely many primes. That is why <b><i>L</i>(1, χ) ≠ 0</b> is the heart of the proof. For modulo 4, Leibniz does the work: <i>L</i>(1, χ<sub>4</sub>) = π/4. For other characters the proof that <i>L</i>(1, χ) ≠ 0 is harder (and I skip that proof here)."))
    b += subject(4, "De priemrace modulo 4, tot een miljoen", "The prime race modulo 4, up to a million",
        P("Hoe verdelen de priemgetallen zich over de twee klassen? Dit is het werkelijke aantal, met een zeef berekend (het priemgetal 2 telt in geen van beide klassen mee):",
          "How do the primes divide over the two classes? These are the real counts, computed with a sieve (the prime 2 counts in neither class):")
        + """<table class="nice"><tr><td><i>x</i></td><td>100</td><td>1 000</td><td>10 000</td><td>100 000</td><td>1 000 000</td></tr>
<tr><td>π(<i>x</i>)</td><td>25</td><td>168</td><td>1 229</td><td>9 592</td><td>78 498</td></tr>
<tr><td>≡ 1 mod 4</td><td>11</td><td>80</td><td>609</td><td>4 783</td><td>39 175</td></tr>
<tr><td>≡ 3 mod 4</td><td>13</td><td>87</td><td>619</td><td>4 808</td><td>39 322</td></tr></table>"""
        + P("De twee klassen zijn bijna even groot, zoals de stelling van Dirichlet in zijn sterke vorm voorspelt: elk krijgt ongeveer de helft. Maar de klasse 3 mod 4 loopt vrijwel altijd voor, een verschijnsel dat bekendstaat als de <b>priemrace</b> (of Chebyshev-bias). Tot een miljoen: na 78 497 oneven priemgetallen was de klasse 3 mod 4 bij 78 147 daarvan strikt voor (99,55 %), de klasse 1 mod 4 bij 239 van hen, en gelijk bij 111. Het eerste priemgetal waarna 1 mod 4 voorloopt is 26 861. Dat de voorsprong uiteindelijk oneindig vaak wisselt is een bekend resultaat; hoe precies de bias zich gedraagt wordt meestal bewezen onder hypotheses als de gegeneraliseerde Riemann-hypothese (zie de volgende les), en dat valt buiten deze cursus.",
            "The two classes are nearly equal, as Dirichlet's theorem in its strong form predicts: each gets about half. But the class 3 mod 4 is ahead almost always, a phenomenon known as the <b>prime race</b> (or Chebyshev bias). Up to a million: after 78,497 odd primes, the class 3 mod 4 was strictly ahead at 78,147 of them (99.55%), the class 1 mod 4 at 239 of them, and they were tied at 111. The first prime after which 1 mod 4 leads is 26,861. That the lead changes hands infinitely often is a known result; how exactly the bias behaves is usually proved under hypotheses such as the generalised Riemann hypothesis (see the next lesson), and that lies outside this course."))
    b += subject(5, "Tel zelf mee", "Count along",
        P("Kies een modulus en een grens <i>x</i>. De widget telt met een zeef hoeveel priemgetallen in elke eenheidsklasse vallen, en welk aandeel dat is van alle priemgetallen tot <i>x</i> (verwacht: ongeveer 1/φ(<i>N</i>) per klasse).",
          "Pick a modulus and a bound <i>x</i>. The widget uses a sieve to count how many primes fall in each unit class, and what share that is of all primes up to <i>x</i> (expected: about 1/φ(<i>N</i>) per class).")
        + """<div class="figure"><div class="controls"><label>N <select id="pm" onchange="cls()"><option>3</option><option selected>4</option><option>5</option><option>8</option></select></label>
        <label>x <select id="px2" onchange="cls()"><option>100</option><option>1000</option><option>10000</option><option>100000</option><option selected>1000000</option></select></label></div>
        <div id="pcout"></div></div>""")
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("In welke rij zitten oneindig veel priemgetallen?", "Which progression contains infinitely many primes?", "c",
         [("4 mod 10 (4, 14, 24, …)", "4 mod 10 (4, 14, 24, …)"), ("6 mod 9 (6, 15, 24, …)", "6 mod 9 (6, 15, 24, …)"), ("7 mod 10 (7, 17, 27, …)", "7 mod 10 (7, 17, 27, …)")]),
        ("Waarom is <i>L</i>(1, χ) ≠ 0 zo belangrijk in het bewijs van Dirichlet?", "Why is <i>L</i>(1, χ) ≠ 0 so important in Dirichlet's proof?", "b",
         [("anders zou het Euler-product niet bestaan", "otherwise the Euler product would not exist"), ("anders kan een term de pool van het hoofdkarakter in een klasse opheffen", "otherwise a term could cancel the pole of the principal character in a class"), ("anders is χ niet vermenigvuldigbaar", "otherwise χ would not be multiplicative")]),
        ("Welke klasse heeft tot 10<sup>6</sup> meer priemgetallen?", "Which class has more primes up to 10<sup>6</sup>?", "a",
         [("3 mod 4 (39 322 tegen 39 175)", "3 mod 4 (39,322 against 39,175)"), ("1 mod 4", "1 mod 4"), ("ze zijn precies gelijk", "they are exactly equal")])]))
    js = r"""function T(nl,en){return '<span class="nl">'+nl+'</span><span class="en">'+en+'</span>';}
function gcd(a,b){while(b){var t=a%b;a=b;b=t;}return a;}
function dual(x,dg){var a=x.toFixed(dg);return '<span class="nl">'+a.replace('.',',')+'</span><span class="en">'+a+'</span>';}
function cls(){var n=parseInt(document.getElementById('pm').value,10),x=parseInt(document.getElementById('px2').value,10),i,j;
var sv=new Uint8Array(x+1),tot=0,cnt={},ex=[];
for(i=2;i<=x;i++){if(!sv[i]){tot++;for(j=i*i;j<=x;j+=i)sv[j]=1;
if(n%i==0)ex.push(i);else{var r=i%n;cnt[r]=(cnt[r]||0)+1;}}}
var u=[];for(i=1;i<n;i++)if(gcd(i,n)==1)u.push(i);
var s='<p>π('+x+') = <b>'+tot+'</b>; φ('+n+') = '+u.length+'</p><table class="nice"><tr><th>'+T('klasse','class')+'</th><th>'+T('aantal','count')+'</th><th>'+T('aandeel','share')+'</th></tr>';
var best=-1,bestc=-1;
for(i=0;i<u.length;i++){var c=cnt[u[i]]||0;if(c>bestc){bestc=c;best=u[i];}
s+='<tr><td>'+u[i]+' mod '+n+'</td><td>'+c+'</td><td>'+dual(100*c/tot,2)+' %</td></tr>';}
s+='<tr><td>'+T('priemgetallen die ','primes dividing ')+n+T(' delen',' ')+'</td><td>'+ex.join(', ')+'</td><td></td></tr></table>';
s+='<p>'+T('Meeste priemgetallen: ','Most primes: ')+best+' mod '+n+'. '+T('Verwacht aandeel per klasse: ','Expected share per class: ')+dual(100/u.length,2)+' %</p>';
document.getElementById('pcout').innerHTML=s;}
document.addEventListener('DOMContentLoaded',cls);"""
    L["p2-4"] = page("P2.4", "p2-3.html", "p2-5.html",
        ("Priemgetallen in restklassen", "Primes in residue classes"),
        ("De stelling van Dirichlet, hoe karakters één klasse uit de priemgetallen filteren, en waarom L(1, χ) ≠ 0 het hart is.", "Dirichlet's theorem, how characters filter one class out of the primes, and why L(1, χ) ≠ 0 is the heart."),
        b, js, end=("Volgende: getallenlichamen", "Next: number fields"), status=STD)

    # ------------------------------------------------------------------ P2.5
    b = ""
    b += subject(1, "De gegeneraliseerde Riemann-hypothese", "The generalised Riemann hypothesis",
        P("De Riemann-hypothese (<a href=\"l1-1.html\">les 1.1</a>) zegt: elk niet-triviaal nulpunt van ζ heeft reëel deel ½. De <b>gegeneraliseerde Riemann-hypothese</b> (GRH) zegt hetzelfde voor <b>alle</b> L-functies van Dirichlet-karakters: voor elk karakter χ, modulo elke <i>N</i>, heeft elk niet-triviaal nulpunt van <i>L</i>(<i>s</i>, χ) reëel deel ½. Met 'niet-triviaal' bedoelen we de nulpunten in de kritieke strook 0 &lt; Re <i>s</i> &lt; 1; de saaie nulpunten op de reële as links van de strook (bij 0 of bij negatieve gehele getallen, afhankelijk van het karakter) horen daar niet bij.",
          "The Riemann hypothesis (<a href=\"l1-1.html\">lesson 1.1</a>) says: every non-trivial zero of ζ has real part ½. The <b>generalised Riemann hypothesis</b> (GRH) says the same for <b>all</b> L-functions of Dirichlet characters: for every character χ, modulo every <i>N</i>, every non-trivial zero of <i>L</i>(<i>s</i>, χ) has real part ½. By 'non-trivial' we mean the zeros in the critical strip 0 &lt; Re <i>s</i> &lt; 1; the dull zeros on the real axis left of the strip (at 0 or at negative whole numbers, depending on the character) do not count.")
        + P("In de gewone literatuur is dit een open vraag. Deze cursus gaat over een bestand in Lean dat volgens meldingen het bewijst; we komen in sectie 5 op die status terug. Waarom ook de andere karakters? Omdat de priemgetallen in rekenkundige rijen (les P2.4) van deze nulpunten afhangen: onder de GRH is de fout in het aantal priemgetallen in een klasse ongeveer √<i>x</i>, tot een logaritmische factor, net als in les P1.1.",
            "In the usual literature this is an open question. This course is about a Lean file that is reported to prove it; we come back to that status in section 5. Why the other characters too? Because the primes in arithmetic progressions (lesson P2.4) depend on these zeros: under the GRH the error in the number of primes in a class is about √<i>x</i>, up to a logarithmic factor, just as in lesson P1.1."))
    b += subject(2, "De functionaalvergelijking, in woorden", "The functional equation, in words",
        P("Dit is wat je weet uit les P1.4 voor ζ: er is een spiegel tussen <i>s</i> en 1 − <i>s</i>. Voor een <b>primitief</b> karakter χ modulo <i>N</i> (les P2.2) bestaat dezelfde spiegel. Maak van <i>L</i>(<i>s</i>, χ) de 'afgemaakte' functie Λ(<i>s</i>, χ): vermenigvuldig met een macht van de modulus en een gamma-factor (de gamma-functie is een voortzetting van het faculteitsbegrip; dat is standaard en hier niet nodig). Dan geldt:",
          "From lesson P1.4 you know for ζ: there is a mirror between <i>s</i> and 1 − <i>s</i>. For a <b>primitive</b> character χ modulo <i>N</i> (lesson P2.2) the same mirror exists. Turn <i>L</i>(<i>s</i>, χ) into the 'completed' function Λ(<i>s</i>, χ): multiply by a power of the modulus and a gamma factor (the gamma function extends the idea of the factorial; that is standard and not needed here). Then:")
        + '<p style="text-align:center">Λ(<i>s</i>, χ) = ε · Λ(1 − <i>s</i>, conj(χ))</p>'
        + P("Hier is conj(χ) het geconjugeerde karakter (alle waarden complex geconjugeerd) en ε een getal met absolute waarde 1. In woorden: de waarde bij <i>s</i> is, op een draaiing na, de waarde bij 1 − <i>s</i> van het geconjugeerde karakter. Ik bewijs dit niet; het is standaard (elk leerboek over analytische getaltheorie).",
            "Here conj(χ) is the conjugate character (all values complex conjugated) and ε is a number of absolute value 1. In words: the value at <i>s</i> is, up to a rotation, the value at 1 − <i>s</i> of the conjugate character. I do not prove this; it is standard (any textbook on analytic number theory).")
        + P("Gevolg voor nulpunten in de kritieke strook (daar is de gamma-factor niet nul en niet oneindig): <i>s</i> is een nulpunt van <i>L</i>(·, χ) precies als 1 − <i>s</i> een nulpunt is van <i>L</i>(·, conj(χ)). Neem daar de complexe conjugatie bij, die de nulpunten van één L-functie ook onderling verwisselt, en je krijgt de spiegel binnen één karakter: is <i>s</i> een nulpunt van <i>L</i>(·, χ), dan ook 1 − conj(<i>s</i>). Het reële deel σ gaat daarbij naar 1 − σ, het imaginaire deel blijft gelijk. Dat is een spiegeling in de lijn Re <i>s</i> = ½.",
            "Consequence for zeros in the critical strip (there the gamma factor is neither zero nor infinite): <i>s</i> is a zero of <i>L</i>(·, χ) exactly when 1 − <i>s</i> is a zero of <i>L</i>(·, conj(χ)). Add complex conjugation, which also swaps zeros of one L-function among themselves, and you get the mirror within one character: if <i>s</i> is a zero of <i>L</i>(·, χ), then so is 1 − conj(<i>s</i>). The real part σ goes to 1 − σ, the imaginary part stays the same. That is a reflection in the line Re <i>s</i> = ½.")
        + P("Probeer het met een <b>gedachte</b>-nulpunt (we weten niet dat zo'n nulpunt bestaat; dat is juist de vraag). Kies σ en <i>t</i>, en bekijk de punten die er dan ook een nulpunt zouden zijn.",
            "Try it with a <b>hypothetical</b> zero (we do not know that such a zero exists; that is precisely the question). Pick σ and <i>t</i>, and see the points that would then also be zeros.")
        + """<div class="figure"><div class="controls"><label>σ <input id="ms" type="range" min="0.05" max="0.95" step="0.01" value="0.70" oninput="mir()"> <b id="msv">0.70</b></label>
        <label>t <input id="mt2" type="number" value="14" step="1" style="width:5em" oninput="mir()"></label></div>
        <div id="mout"></div></div>""")
    b += subject(3, "Waarom 'geen nulpunt rechts van ½' hetzelfde is als de GRH", "Why 'no zero right of ½' is the same as the GRH",
        P("De uitspraak <b>(R)</b>: voor elk primitief karakter χ en elk <i>s</i> met Re <i>s</i> &gt; ½ is <i>L</i>(<i>s</i>, χ) ≠ 0 (met één uitzondering: het punt <i>s</i> = 1 voor de zèta-functie zelf, het primitieve hoofdkarakter, waar een pool zit en geen nulpunt).",
          "The statement <b>(R)</b>: for every primitive character χ and every <i>s</i> with Re <i>s</i> &gt; ½ we have <i>L</i>(<i>s</i>, χ) ≠ 0 (with one exception: the point <i>s</i> = 1 for the zeta function itself, the primitive principal character, where there is a pole and no zero).")
        + '<ul><li class="nl"><b>GRH ⇒ (R).</b> Een nulpunt met Re <i>s</i> &gt; ½ zou, als het in de strook ligt, de GRH schenden. Daarbuiten zit niets: voor Re <i>s</i> &gt; 1 is er geen nulpunt (Euler-product), op Re <i>s</i> = 1 is er geen nulpunt (een klassieke stelling, het gereedschap dat ook de priemgetalstelling bewijst), en de saaie nulpunten liggen op Re <i>s</i> ≤ 0.</li>'
        + '<li class="en"><b>GRH ⇒ (R).</b> A zero with Re <i>s</i> &gt; ½ would, if it lies in the strip, violate the GRH. Outside it there is nothing: for Re <i>s</i> &gt; 1 there is no zero (Euler product), on Re <i>s</i> = 1 there is no zero (a classical theorem, the tool that also proves the prime number theorem), and the dull zeros lie on Re <i>s</i> ≤ 0.</li>'
        + '<li class="nl"><b>(R) ⇒ GRH.</b> Stel dat een niet-triviaal nulpunt <i>s</i> een reëel deel kleiner dan ½ had. Dan is volgens de spiegel 1 − conj(<i>s</i>) ook een nulpunt, met reëel deel groter dan ½. Dat verbiedt (R). Dus alle niet-triviale nulpunten liggen op Re <i>s</i> = ½.</li>'
        + '<li class="en"><b>(R) ⇒ GRH.</b> Suppose a non-trivial zero <i>s</i> had real part smaller than ½. Then by the mirror 1 − conj(<i>s</i>) is also a zero, with real part greater than ½. That is forbidden by (R). So all non-trivial zeros lie on Re <i>s</i> = ½.</li></ul>'
        + P("Zo wordt 'het is genoeg om de rechterkant uit te sluiten' (zie ook <a href=\"l1-2.html\">les 1.2</a>) een volledige uitspraak: de linkerkant volgt uit de spiegel.",
            "That is how 'it is enough to rule out the right-hand side' (see also <a href=\"l1-2.html\">lesson 1.2</a>) becomes a complete statement: the left-hand side follows from the mirror."))
    b += subject(4, "De subtiliteit: niet-primitieve karakters", "The subtlety: imprimitive characters",
        P("De spiegel geldt voor primitieve karakters. Een niet-primitief karakter χ modulo <i>N</i> komt van een primitief karakter χ* met conductor <i>q</i> (les P2.2), en dan is (standaard, het volgt uit het Euler-product)",
          "The mirror holds for primitive characters. An imprimitive character χ modulo <i>N</i> comes from a primitive character χ* with conductor <i>q</i> (lesson P2.2), and then (standard, it follows from the Euler product)")
        + '<p style="text-align:center"><i>L</i>(<i>s</i>, χ) = <i>L</i>(<i>s</i>, χ*) · Π<sub><i>p</i> | <i>N</i></sub> (1 − χ*(<i>p</i>) <i>p</i><sup>−<i>s</i></sup>)</p>'
        + P("De extra factoren zijn alleen ongelijk aan 1 voor priemgetallen <i>p</i> die <i>N</i> delen maar niet de conductor. Zo'n factor is nul als <i>p</i><sup><i>s</i></sup> = χ*(<i>p</i>). Omdat |χ*(<i>p</i>)| = 1 en |<i>p</i><sup><i>s</i></sup>| = <i>p</i><sup>Re <i>s</i></sup>, kan dat alleen als <b>Re <i>s</i> = 0</b>. Voorbeeld: het hoofdkarakter modulo 4 geeft <i>L</i>(<i>s</i>, χ<sub>0</sub>) = ζ(<i>s</i>) · (1 − 2<sup>−<i>s</i></sup>), met extra nulpunten waar 2<sup><i>s</i></sup> = 1, dus <i>s</i> = 2π<i>ik</i>/ln 2 voor elk geheel getal <i>k</i> (inclusief <i>s</i> = 0). Een ander voorbeeld: het karakter χ<sub>4</sub> opgevat modulo 12 krijgt de extra factor 1 + 3<sup>−<i>s</i></sup>, met nulpunten waar 3<sup><i>s</i></sup> = −1, dus Re <i>s</i> = 0. (Modulo 8 is de extra factor voor χ<sub>4</sub> gelijk aan 1: het enige priemgetal dat 8 deelt, 2, deelt ook de conductor 4.)",
            "The extra factors differ from 1 only for primes <i>p</i> that divide <i>N</i> but not the conductor. Such a factor is zero when <i>p</i><sup><i>s</i></sup> = χ*(<i>p</i>). Because |χ*(<i>p</i>)| = 1 and |<i>p</i><sup><i>s</i></sup>| = <i>p</i><sup>Re <i>s</i></sup>, that can only happen if <b>Re <i>s</i> = 0</b>. Example: the principal character modulo 4 gives <i>L</i>(<i>s</i>, χ<sub>0</sub>) = ζ(<i>s</i>) · (1 − 2<sup>−<i>s</i></sup>), with extra zeros where 2<sup><i>s</i></sup> = 1, so <i>s</i> = 2π<i>ik</i>/ln 2 for every whole number <i>k</i> (including <i>s</i> = 0). Another example: the character χ<sub>4</sub> viewed modulo 12 gets the extra factor 1 + 3<sup>−<i>s</i></sup>, with zeros where 3<sup><i>s</i></sup> = −1, so Re <i>s</i> = 0. (Modulo 8 the extra factor for χ<sub>4</sub> equals 1: the only prime dividing 8, namely 2, also divides the conductor 4.)")
        + P("Twee gevolgen. (1) 'Alle nulpunten in de strook liggen op Re <i>s</i> = ½' moet voor niet-primitieve karakters met zorg worden gelezen: de extra nulpunten staan op Re <i>s</i> = 0, dus op de rand, niet op de lijn ½. Daarom formuleert men de GRH voor primitieve karakters, of voor de nulpunten in de open strook. (2) De uitspraak '<i>L</i>(<i>s</i>, χ) ≠ 0 voor Re <i>s</i> &gt; ½' wordt door die extra factoren <b>niet</b> verstoord, want ze zitten allemaal links van de lijn. Hij geldt voor een niet-primitief karakter precies dan als hij geldt voor het primitieve karakter waar het vandaan komt. Dat maakt de rechterkant-formulering de nette: ze is voor alle karakters tegelijk waar of onwaar, zonder uitzonderingen op de lijn Re <i>s</i> = 0.",
            "Two consequences. (1) 'All zeros in the strip lie on Re <i>s</i> = ½' must be read with care for imprimitive characters: the extra zeros sit on Re <i>s</i> = 0, so on the edge, not on the line ½. That is why the GRH is formulated for primitive characters, or for the zeros in the open strip. (2) The statement '<i>L</i>(<i>s</i>, χ) ≠ 0 for Re <i>s</i> &gt; ½' is <b>not</b> disturbed by those extra factors, because they are all left of the line. For an imprimitive character it holds exactly when it holds for the primitive character it comes from. That makes the right-hand-side formulation the clean one: it is true or false for all characters at once, without exceptions on the line Re <i>s</i> = 0."))
    b += subject(5, "De stelling in het bewijs, in gewone woorden", "The theorem in the proof, in plain words",
        P("De derde eindstelling in het Lean-bestand (zie <a href=\"l8-1.html\">les 8.1</a>) is precies de uitspraak (R), maar dan voor <b>alle</b> karakters en <b>alle</b> moduli in één keer. In gewone woorden:",
          "The third final theorem in the Lean file (see <a href=\"l8-1.html\">lesson 8.1</a>) is exactly the statement (R), but for <b>all</b> characters and <b>all</b> moduli in one go. In plain words:")
        + '<div class="callout"><div class="title">' + N("De uitspraak", "The statement") + '</div>'
        + P("Voor elk geheel getal <i>N</i> ≥ 1, elk Dirichlet-karakter χ modulo <i>N</i> (primitief of niet) en elk complex getal <i>s</i> met reëel deel groter dan ½: als χ niet het hoofdkarakter is, of als <i>s</i> ongelijk is aan 1, dan is <i>L</i>(<i>s</i>, χ) niet nul.",
            "For every whole number <i>N</i> ≥ 1, every Dirichlet character χ modulo <i>N</i> (primitive or not) and every complex number <i>s</i> with real part greater than ½: if χ is not the principal character, or if <i>s</i> is not equal to 1, then <i>L</i>(<i>s</i>, χ) is not zero.") + '</div>'
        + P("De voorwaarde 'χ niet het hoofdkarakter, <i>of</i> <i>s</i> ≠ 1' haalt precies het ene punt weg waar de pool uit les P2.3 zit. Met de spiegel uit sectie 2 en 3 (en de zorg van sectie 4) volgt uit deze ene uitspraak de GRH voor de primitieve karakters, en voor ζ de Riemann-hypothese. In <a href=\"l8-3.html\">les 8.3</a> staat het criterium dat de zware stap doet: het zet een bovengrens op de fout bij het tellen van priemgetallen in een klasse (zoals in les P2.4) om in de uitspraak dat <i>L</i> daar niet nul is.",
            "The condition 'χ not the principal character, <i>or</i> <i>s</i> ≠ 1' removes exactly the one point where the pole from lesson P2.3 sits. With the mirror from sections 2 and 3 (and the care of section 4), this one statement gives the GRH for the primitive characters, and for ζ the Riemann hypothesis. In <a href=\"l8-3.html\">lesson 8.3</a> stands the criterion that does the heavy step: it turns an upper bound on the error when counting primes in a class (as in lesson P2.4) into the statement that <i>L</i> is not zero there.")
        + P("<b>Wat 'bewezen in Lean' hier betekent.</b> Volgens de melding die in <a href=\"l1-1.html\">les 1.1</a> staat, is dit bewijs op 20 november 2026 gemeld, geschreven met een AI, als bestand in Lean. Lean is een programma dat elke stap nakijkt; meerdere mensen buiten de auteurs hebben het bestand zelf laten nakijken, en volgens nieuwsberichten bevestigden de Lean FRO en het Mathlib Initiative de uitkomst. Dat noem ik hier <b>machinaal gecontroleerd, zoals door anderen gemeld</b>: deze cursus heeft de controle niet zelf herhaald. Het betekent <b>niet</b> dat vakgenoten het argument hebben beoordeeld: er is geen referent, geen tijdschrift, en er is geen leesbaar bewijs door een mens gecontroleerd. En de machine controleert alleen of het bestand de opgeschreven stelling bewijst; of de opgeschreven stelling betekent wat wij bedoelen, moet een mens lezen (zie <a href=\"l2-1.html\">les 2.1</a>). Deze cursus beweert dus nergens dat de Riemann-hypothese bewezen <i>is</i>. Ze legt uit wat er volgens het bestand staat.",
            "<b>What 'proved in Lean' means here.</b> According to the report mentioned in <a href=\"l1-1.html\">lesson 1.1</a>, this proof was announced on 20 November 2026, written with an AI, as a file in Lean. Lean is a program that checks every step; several people outside the authors have had the file checked themselves, and according to news reports the Lean FRO and the Mathlib Initiative confirmed the outcome. I call that here <b>machine-checked, as reported by others</b>: this course has not repeated the check itself. It does <b>not</b> mean that fellow mathematicians have judged the argument: there is no referee, no journal, and no readable proof checked by a human. And the machine only checks that the file proves the statement as written down; whether the written statement means what we intend, a human must read (see <a href=\"l2-1.html\">lesson 2.1</a>). So this course nowhere claims that the Riemann hypothesis <i>is</i> proved. It explains what the file says."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat doet de spiegel binnen één primitief karakter met een nulpunt in de kritieke strook?", "What does the mirror do to a zero in the critical strip, within one primitive character?", "b",
         [("het verplaatst het naar Re <i>s</i> = 0", "it moves it to Re <i>s</i> = 0"), ("het geeft ook een nulpunt bij 1 − conj(<i>s</i>), met reëel deel 1 − σ", "it also gives a zero at 1 − conj(<i>s</i>), with real part 1 − σ"), ("het verwijdert het nulpunt", "it removes the zero")]),
        ("Waar liggen de extra nulpunten van een niet-primitief karakter?", "Where do the extra zeros of an imprimitive character lie?", "a",
         [("op Re <i>s</i> = 0, links van de lijn ½", "on Re <i>s</i> = 0, left of the line ½"), ("op Re <i>s</i> = ½", "on Re <i>s</i> = ½"), ("op Re <i>s</i> = 1", "on Re <i>s</i> = 1")]),
        ("Wat betekent 'bewezen in Lean, machinaal gecontroleerd zoals door anderen gemeld, niet door mensen beoordeeld'?", "What does 'proved in Lean, machine-checked as reported by others, not refereed by humans' mean?", "c",
         [("de Riemann-hypothese is zeker bewezen", "the Riemann hypothesis is definitely proved"), ("een mens heeft elke regel gelezen", "a human has read every line"), ("een programma accepteerde de stappen, maar vakgenoten hebben het argument niet beoordeeld", "a program accepted the steps, but fellow mathematicians have not judged the argument")])]))
    js = r"""function T(nl,en){return '<span class="nl">'+nl+'</span><span class="en">'+en+'</span>';}
function dual(x,dg){var a=x.toFixed(dg);return '<span class="nl">'+a.replace('.',',')+'</span><span class="en">'+a+'</span>';}
function pt(a,t){return '('+dual(a,2)+(t<0?' − ':' + ')+dual(Math.abs(t),2)+'i)';}
function mir(){var s=parseFloat(document.getElementById('ms').value),t=parseFloat(document.getElementById('mt2').value);
if(isNaN(t))t=0;
document.getElementById('msv').innerHTML=dual(s,2);
var r=1-s;
var h='<table class="nice"><tr><th>'+T('punt','point')+'</th><th>'+T('reëel deel','real part')+'</th><th>'+T('waarom','why')+'</th></tr>'
+'<tr><td>s = '+pt(s,t)+'</td><td>'+dual(s,2)+'</td><td>'+T('het gedachte nulpunt','the hypothetical zero')+'</td></tr>'
+'<tr><td>1 − s̄ = '+pt(r,t)+'</td><td>'+dual(r,2)+'</td><td>'+T('spiegel in de lijn ½','mirror in the line ½')+'</td></tr>'
+'<tr><td>s̄ = '+pt(s,-t)+'</td><td>'+dual(s,2)+'</td><td>'+T('complexe conjugatie (voor reële karakters)','complex conjugation (for real characters)')+'</td></tr>'
+'<tr><td>1 − s = '+pt(r,-t)+'</td><td>'+dual(r,2)+'</td><td>'+T('beide samen','both together')+'</td></tr></table>';
var msg;if(Math.abs(s-0.5)<0.005)msg=T('Op de lijn: de spiegel brengt het punt naar zichzelf (en naar zijn geconjugeerde).','On the line: the mirror maps the point to itself (and to its conjugate).');
else msg=T('Een nulpunt links van de lijn heeft een spiegelbeeld rechts ervan. Als rechts niets mag zitten, kan er links dus ook niets zitten.','A zero left of the line has a mirror image right of it. If nothing may sit on the right, nothing can sit on the left either.');
document.getElementById('mout').innerHTML=h+'<p class="caption">'+msg+'</p>';}
document.addEventListener('DOMContentLoaded',mir);"""
    L["p2-5"] = page("P2.5", "p2-4.html", "p3-1.html",
        ("De gegeneraliseerde Riemann-hypothese en de stelling", "The generalised Riemann hypothesis and the theorem"),
        ("Alle nulpunten van alle L-functies, de spiegel, de subtiliteit bij niet-primitieve karakters, en wat de stelling in het bewijs zegt.", "All zeros of all L-functions, the mirror, the subtlety for imprimitive characters, and what the theorem in the proof says."),
        b, js, end=("Volgende: getallenlichamen", "Next: number fields"), status=STD)
    return L
