# -*- coding: utf-8 -*-
"""Lesson 7.6: theorem A, the prime sum split per prime, and where the divisibility is said to come from.
Source at the pinned commit 72fead1, read by me: New/Curve/LiveSum.lean lines 17-28 (localAsk, forcedPart, gain),
New/Columns/SizeEstimates.lean lines 27-31 (primeSum_eq_sum_localAsk), New/Curve/JetDivisibility.lean lines 4-13
(file header) and 58-65 (norm_schurJet_le, docstring only).
The identity 'prime sum = sum over primes of 2 * ask_p * log p' was rechecked by me by hand (the case distinction is in
the lesson) and the widget computes both sides. Why the jets really have that divisibility is the heavy part of
theorem A; the lesson only reports what the file header says about it. Nothing was built."""


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    status = ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>'
              + P("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Deze les splitst de priemsom uit per priemgetal, aan de hand van de gepinde Lean-bron (commit <code>72fead1</code>). De gelijkheid die dat doet heb ik met de hand nagerekend; de aangehaalde regels staan letterlijk in de bron. <b>Waarom</b> de bouwstenen werkelijk zo deelbaar zijn is het zware deel van stelling A. Daarvan geef ik alleen weer wat de kop van het bestand zegt. Door AI geschreven.",
                  "Not a proof of the Riemann hypothesis, and not checked by a human. This lesson splits the prime sum per prime, from the pinned Lean source (commit <code>72fead1</code>). I rechecked the identity that does this by hand; the quoted lines stand verbatim in the source. <b>Why</b> the building blocks really are that divisible is the heavy part of theorem A. Of that I only report what the file header says. Written by AI.")
              + '</div>')
    LS = GH + "New/Curve/LiveSum.lean#L17-L28"

    b = ""
    b += subject(1, "Waar we zijn", "Where we are",
        P("Les 7.4 liet zien dat de priemsom een telling van deelbaarheid is. Maar een som over alle priemmachten door elkaar zegt nog niet <b>bij welk priemgetal</b> hoeveel deelbaarheid zit. Voor het wegdelen (het getal <i>q</i> uit les 7.4) is dat precies wat je nodig hebt. Deze les splitst de som uit.",
          "Lesson 7.4 showed that the prime sum is a count of divisibility. But a sum over all prime powers mixed together does not yet say <b>at which prime</b> how much divisibility sits. For dividing out (the number <i>q</i> from lesson 7.4) that is exactly what you need. This lesson splits the sum."))
    b += subject(2, "De vraag aan één priemgetal", "The ask at one prime",
        '<pre>def localAsk (y : ℝ) σ := (1 - chiK P.d p) / 2 * ∑\' e, ite (0 &lt; e ∧ (Odd e ∨ p = P.d))\n    (y / p ^ e - D.nominalWeight (D.placeOfInt (-p ^ e) * σ))⁺ 0</pre>'
        + P("Dit is de ‘vraag’ bij het priemgetal <i>p</i>: hoeveel factoren <i>p</i> een afgeleide van orde <i>y</i> hoort te hebben. Lees het in drie stukken.",
            "This is the ‘ask’ at the prime <i>p</i>: how many factors <i>p</i> a derivative of order <i>y</i> is supposed to have. Read it in three pieces.")
        + '<ol><li>' + N("<b>De voorfactor</b> (1 − χ(<i>p</i>))/2 is 0 als <i>p</i> splitst, 1 als <i>p</i> niet splitst, en ½ voor <i>p</i> = <i>d</i>. Splitsende priemgetallen vragen dus niets.", "<b>The prefactor</b> (1 − χ(<i>p</i>))/2 is 0 if <i>p</i> splits, 1 if <i>p</i> does not split, and ½ for <i>p</i> = <i>d</i>. So splitting primes ask nothing.") + '</li><li>'
        + N("<b>De som</b> loopt over de machten <i>p</i>, <i>p</i>³, <i>p</i>⁵, … (alleen oneven exponenten, behalve voor <i>p</i> = <i>d</i>).", "<b>The sum</b> runs over the powers <i>p</i>, <i>p</i>³, <i>p</i>⁵, … (odd exponents only, except for <i>p</i> = <i>d</i>).") + '</li><li>'
        + N("<b>Elke term</b> is <i>y</i>/<i>p</i><sup><i>e</i></sup> min een drempel, en nooit minder dan nul. Het eerste stuk ken je van faculteiten: in <i>y</i>! zitten ongeveer <i>y</i>/<i>p</i> + <i>y</i>/<i>p</i>² + … factoren <i>p</i>.", "<b>Each term</b> is <i>y</i>/<i>p</i><sup><i>e</i></sup> minus a threshold, and never less than zero. The first piece you know from factorials: <i>y</i>! contains about <i>y</i>/<i>p</i> + <i>y</i>/<i>p</i>² + … factors <i>p</i>.") + '</li></ol>'
        + src('<a href="' + LS + '">LiveSum.lean, regels 17 tot 28</a> · letterlijk aangehaald; de vergelijking met faculteiten is van mij', '<a href="' + LS + '">LiveSum.lean, lines 17 to 28</a> · quoted verbatim; the comparison with factorials is mine'))
    b += subject(3, "De priemsom is de som van de vragen", "The prime sum is the sum of the asks",
        '<pre>lemma primeSum_eq_sum_localAsk {U} (hU : ⌈D.x₁⌉₊ ≤ U) {y} σ (hy : y ≤ ↑D.a) :\n    D.primeSum y σ = ∑ p ∈ range U with p.Prime, 2 * D.localAsk p y σ * .log p := by</pre>'
        + P("De priemsom uit les 7.4 is dus <b>precies</b> de som, over alle priemgetallen, van twee keer de vraag maal log <i>p</i>. Dat kun je narekenen. In de priemsom krijgt een priemmacht <i>p</i><sup><i>e</i></sup> het gewicht log <i>p</i> · (1 − χ(<i>p</i>)<sup><i>e</i></sup>):",
            "So the prime sum from lesson 7.4 is <b>exactly</b> the sum, over all primes, of twice the ask times log <i>p</i>. You can check that. In the prime sum a prime power <i>p</i><sup><i>e</i></sup> gets the weight log <i>p</i> · (1 − χ(<i>p</i>)<sup><i>e</i></sup>):")
        + '<ol><li>' + N("<i>p</i> splitst (χ = 1): gewicht 0 voor elke <i>e</i>. Rechts is de voorfactor 0.", "<i>p</i> splits (χ = 1): weight 0 for every <i>e</i>. On the right the prefactor is 0.") + '</li><li>'
        + N("<i>p</i> splitst niet (χ = −1): gewicht 2 · log <i>p</i> voor oneven <i>e</i>, en 0 voor even <i>e</i>. Rechts: 2 · 1 · log <i>p</i>, over de oneven <i>e</i>.", "<i>p</i> does not split (χ = −1): weight 2 · log <i>p</i> for odd <i>e</i>, and 0 for even <i>e</i>. On the right: 2 · 1 · log <i>p</i>, over the odd <i>e</i>.") + '</li><li>'
        + N("<i>p</i> = <i>d</i> (χ = 0): gewicht log <i>d</i> voor elke <i>e</i>. Rechts: 2 · ½ · log <i>d</i>, over alle <i>e</i>.", "<i>p</i> = <i>d</i> (χ = 0): weight log <i>d</i> for every <i>e</i>. On the right: 2 · ½ · log <i>d</i>, over all <i>e</i>.") + '</li></ol>'
        + P("In alle drie gevallen staat links en rechts hetzelfde. Probeer het met getallen; de drempel is hier voor de eenvoud één vast getal <i>w</i>.", "In all three cases left and right are the same. Try it with numbers; for simplicity the threshold here is one fixed number <i>w</i>.")
        + """<div class="figure"><div class="controls"><label>d <select id="ad" onchange="ask()"><option>7</option><option selected>23</option><option>31</option><option>47</option><option>71</option></select></label>
        <label>y <input id="ay" type="range" min="10" max="400" value="120" oninput="ask()"> <b id="ayv"></b></label>
        <label>w <input id="aw" type="range" min="0" max="40" value="10" oninput="ask()"> <b id="awv"></b></label></div>
        <div id="aout"></div><p class="caption">""" + N("Beide kanten worden apart uitgerekend. De onderste regel toont welke priemgetallen het meest vragen; splitsende priemgetallen ontbreken.", "Both sides are computed separately. The bottom row shows which primes ask the most; splitting primes are absent.") + "</p></div>"
        + src('<a href="' + GH + 'New/Columns/SizeEstimates.lean#L27-L31">SizeEstimates.lean, regels 27 tot 31</a> · letterlijk aangehaald; de drie gevallen heb ik met de hand nagerekend', '<a href="' + GH + 'New/Columns/SizeEstimates.lean#L27-L31">SizeEstimates.lean, lines 27 to 31</a> · quoted verbatim; I rechecked the three cases by hand'))
    b += subject(4, "Van één bouwsteen naar de hele keten", "From one building block to the whole chain",
        '<pre>def gain := D.m * (∑ τ ∈ D.tops, D.localAsk p D.a τ + D.k * D.forcedPart p)</pre>'
        + P("Tel de vragen bij <i>p</i> op over alle bouwstenen van één lift, en neem dat <i>m</i> keer voor de <i>m</i> liften in de keten. Dat is de ‘winst’ bij <i>p</i>: de deelbaarheid die de hele keten bij dat priemgetal hoort te hebben. Dit is het getal dat in les 7.4 de exponent van <i>p</i> in <i>q</i> bepaalt.",
            "Add up the asks at <i>p</i> over all building blocks of one lift, and take that <i>m</i> times for the <i>m</i> lifts in the chain. That is the ‘gain’ at <i>p</i>: the divisibility the whole chain is supposed to have at that prime. This is the number that in lesson 7.4 determines the exponent of <i>p</i> in <i>q</i>."))
    b += subject(5, "Waarom die deelbaarheid er zou zijn", "Why that divisibility is said to be there",
        P("Tot hier was het rekenen. De echte vraag is: <b>hebben de bouwstenen die deelbaarheid ook werkelijk?</b> Dat is het zware deel van stelling A. De kop van het bestand zegt erover:",
          "Up to here it was arithmetic. The real question is: <b>do the building blocks really have that divisibility?</b> That is the heavy part of theorem A. The file header says about it:")
        + '<pre>products along products of minors have valuation bounded below, since each derivative gains and\ncouplings with partner places take back, leaving about (a/p − w)₊ at inert p for order a against\npartner order w; this is the weight of the prime sum, and scaled jets are integral at every p. One-</pre>'
        + P("In mijn woorden: de bouwstenen zijn afgeleiden van thetareeksen in het punt 0. Bij een priemgetal dat niet splitst levert elke afgeleide deelbaarheid op, en een koppeling met een ‘partnerplaats’ neemt er weer wat van terug. Wat overblijft is ongeveer <i>a</i>/<i>p</i> min een drempel: de term uit sectie 2. Voor het eenvoudigste geval (één of twee variabelen) noemt de bron dit bekend, met werk van Katz uit 1981 en anderen; de versie die hier nodig is, voor matrices, bewijst de bron zelf.",
            "In my words: the building blocks are derivatives of theta series at the point 0. At a prime that does not split every derivative yields divisibility, and a coupling with a ‘partner place’ takes some of it back. What remains is about <i>a</i>/<i>p</i> minus a threshold: the term from section 2. For the simplest case (one or two variables) the source calls this known, with work of Katz from 1981 and others; the version needed here, for matrices, the source proves itself.")
        + P("Dit laatste heb ik <b>niet</b> gevolgd. Ik heb de uitspraak van het hoofdlemma (<code>norm_schurJet_le</code>) alleen gezien, niet gelezen, en zijn bewijs niet. Les 3.7 vertelt meer van de toelichting na.",
            "This last part I have <b>not</b> followed. I have only seen the statement of the main lemma (<code>norm_schurJet_le</code>), not read it, nor its proof. Lesson 3.7 retells more of the commentary.", "caption")
        + src('<a href="' + GH + 'New/Curve/JetDivisibility.lean#L4-L13">JetDivisibility.lean, de kop, regels 4 tot 13</a> · letterlijk aangehaald', '<a href="' + GH + 'New/Curve/JetDivisibility.lean#L4-L13">JetDivisibility.lean, the header, lines 4 to 13</a> · quoted verbatim'))
    b += subject(6, "De keten van stelling A, nu compleet", "The chain of theorem A, now complete",
        '<ol><li>' + N("de bouwstenen zijn deelbaar bij priemgetallen die niet splitsen (<b>niet gevolgd</b>);", "the building blocks are divisible at primes that do not split (<b>not followed</b>);") + '</li><li>'
        + N("per priemgetal is dat de ‘vraag’, en over de hele keten de ‘winst’ (deze les);", "per prime that is the ‘ask’, and over the whole chain the ‘gain’ (this lesson);") + '</li><li>'
        + N("alle vragen samen, maal 2 log <i>p</i>, zijn de priemsom (deze les, nagerekend);", "all asks together, times 2 log <i>p</i>, are the prime sum (this lesson, rechecked);") + '</li><li>'
        + N("één getal <i>q</i> deelt de winst weg en maakt de lift klein (les 7.4);", "one number <i>q</i> divides the gain out and makes the lift small (lesson 7.4);") + '</li><li>'
        + N("het niveau betaalt het overschot, en er blijft: hoofdgrootheid min <i>m</i> keer de restterm (les 7.4, gevolgd).", "the level pays the excess, and what remains is: main amount minus <i>m</i> times the remainder (lesson 7.4, followed).") + '</li></ol>')
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Hoeveel vraagt een priemgetal dat splitst?", "How much does a prime that splits ask?", "a",
         [("niets", "nothing"), ("y/p", "y/p"), ("log p", "log p")]),
        ("Wat is de priemsom, uitgesplitst?", "What is the prime sum, split up?", "c",
         [("het aantal priemgetallen tot y", "the number of primes up to y"), ("de som van alle log p", "the sum of all log p"), ("de som over alle priemgetallen van twee keer de vraag maal log p", "the sum over all primes of twice the ask times log p")]),
        ("Welk deel van de keten heeft deze cursus niet gevolgd?", "Which part of the chain has this course not followed?", "b",
         [("het uitsplitsen per priemgetal", "the splitting per prime"), ("dat de bouwstenen werkelijk zo deelbaar zijn", "that the building blocks really are that divisible"), ("het wegdelen met q", "the dividing out by q")])]))
    js = """function ask(){var d=parseInt(document.getElementById('ad').value,10),y=parseInt(document.getElementById('ay').value,10),w=parseInt(document.getElementById('aw').value,10)/10;
document.getElementById('ayv').textContent=y;document.getElementById('awv').textContent=w.toFixed(1);
function pw(b,e,m){var r=1;b%=m;while(e>0){if(e&1)r=r*b%m;b=b*b%m;e>>=1;}return r;}
function chi(n){var r=n%d;if(r===0)return 0;return pw(r,(d-1)/2,d)===1?1:-1;}
function pp(x){return Math.max(x,0);}
var ps=[],s=[],i,j;for(i=0;i<=y;i++)s.push(true);for(i=2;i<=y;i++){if(s[i]){ps.push(i);for(j=i*i;j<=y;j+=i)s[j]=false;}}
var lhs=0,rhs=0,top=[];
ps.forEach(function(p){var c=chi(p),e,q,askp=0;
for(e=1,q=p;q<=y;e++,q*=p){lhs+=Math.log(p)*(1-Math.pow(c,e))*pp(y/q-w);if(e%2===1||p===d)askp+=pp(y/q-w);}
askp*=(1-c)/2;rhs+=2*askp*Math.log(p);if(askp>0)top.push([p,askp]);});
top.sort(function(a,b){return b[1]-a[1];});
document.getElementById('aout').innerHTML='<table class="nice">'
+'<tr><td><span class="nl">priemsom (links)</span><span class="en">prime sum (left)</span></td><td>'+lhs.toFixed(4)+'</td></tr>'
+'<tr><td><span class="nl">som van 2 \\u00b7 vraag \\u00b7 log p (rechts)</span><span class="en">sum of 2 \\u00b7 ask \\u00b7 log p (right)</span></td><td>'+rhs.toFixed(4)+' '+(Math.abs(lhs-rhs)<1e-6?'\\u2713':'\\u2717')+'</td></tr>'
+'<tr><td><span class="nl">grootste vragers: p (vraag)</span><span class="en">largest asks: p (ask)</span></td><td>'+top.slice(0,6).map(function(t){return t[0]+' ('+t[1].toFixed(1)+')';}).join(', ')+'</td></tr></table>';}
document.addEventListener('DOMContentLoaded',ask);"""
    L["l7-6"] = page("7.6", "l7-5.html", None,
        ("Stelling A: de priemsom per priemgetal", "Theorem A: the prime sum per prime"),
        ("De priemsom uitgesplitst in wat elk priemgetal vraagt, en wat de bron zegt over waar die deelbaarheid vandaan komt.", "The prime sum split into what each prime asks, and what the source says about where that divisibility comes from."),
        b, js, end=("Einde van wat tot nu toe geschreven is", "End of what has been written so far"), status=status)
    return L
