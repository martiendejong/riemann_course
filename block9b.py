# -*- coding: utf-8 -*-
"""Block 9b: two lessons on how the proof's forms are built (theta lifts and the Weil representation).
9.3 The Siegel-Weil formula   9.4 The Rallis inner product and the tower.
Level C ("the idea only"). Source: the pinned compact edition (commit 72fead1), read by me as text; I compiled nothing and
did not follow the proofs of the Lean lemmas. Every Lean quotation is CUT from the pinned file by line range at build time and
asserted against an expected snippet (so a line shift breaks the build); tools/check_quotes.py checks it again.
What I computed myself (Python, exact integers/fractions, mpmath, cmath; the two widgets were also run in Node against Python):
 - the genus of discriminant -23: sum over the three classes of r_Q(n) = 2*sum_{d|n} chi(d) for all n <= 500 (exact), and
   (r_Q1 - r_Q2)/2 = coefficient of eta(z)eta(23z) for n <= 500;
 - the mass 1/|Aut(E8+E8)| + 1/|Aut(D16+)| = 691/277667181515243520000 against the Bernoulli product formula (exact);
 - partial sums of |cz+d|^(-k) over coprime pairs; Gauss sums mod p; S_3 orthogonality; the two-sided geometric sum;
   Pi(e) from L(1), L(2), L(3) of the character of discriminant -23; the number of 2-dimensional subspaces of F_2^4.
Names of Lean lemmas and identifiers quoted from their statements and docstrings; my readings of how they fit are marked as such.
The papers named in the file headers (Weil, Rallis, Kneser, ...) I have NOT read. Written by AI, read by no human."""
import html
import io
import os
import re
import cmath
import math

ROOT = os.environ.get("GRH_COMPACT", "F:/projects/gleaner-ext/src/grh-lean/grh-compact")


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    GC = GH[:-len("src/")]          # base url of grh-compact/
    esc = lambda s: html.escape(s, quote=False)

    # ------------------------------------------------------------------ source access (same mechanism as blockp5)
    def cut(rel, a, b=None, expect=None):
        b = b or a
        with io.open(os.path.join(ROOT, rel), encoding="utf-8") as f:
            lines = f.read().split("\n")
        t = "\n".join(x.rstrip("\r").rstrip() for x in lines[a - 1:b])
        assert "\u2014" not in t, ("em dash in quoted lines", rel, a, b)
        if expect:
            assert expect in t, ("line drift", rel, a, b, expect)
        return t

    def shown(rel):
        return rel[4:] if rel.startswith("src/") else rel

    def lnk(rel, a=None, b=None):
        u = GC + rel + ("#L%d-L%d" % (a, b) if b and b != a else ("#L%d" % a if a else ""))
        name = shown(rel)
        if not a:
            return '<a href="%s">%s</a>' % (u, name)
        if b and b != a:
            return '<a href="%s">%s</a>' % (u, N("%s, regels %d tot %d" % (name, a, b), "%s, lines %d to %d" % (name, a, b)))
        return '<a href="%s">%s</a>' % (u, N("%s, regel %d" % (name, a), "%s, line %d" % (name, a)))

    def pre(rel, a, b=None, expect=None, nl="", en=""):
        return ("<pre>" + esc(cut(rel, a, b, expect)) + "</pre>"
                + '<p class="src">%s · %s%s</p>' % (
                    lnk(rel, a, b), N("letterlijk aangehaald, met een script uit het bestand geknipt", "quoted verbatim, cut from the file by a script"),
                    N((" · " + nl) if nl else "", (" · " + en) if en else "")))

    def code(rel, a, snippet):
        """an inline piece of one source line, checked to occur in it"""
        t = cut(rel, a)
        assert snippet in t, ("inline snippet", rel, a, snippet)
        return "<code>" + esc(snippet) + "</code>"

    def status(nl, en):
        return '<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>' + P(nl, en) + '</div>'

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    def B(nl, en):
        return N(nl, en)

    F = "src/Lib/SiegelWeil/"
    SWF = F + "Formula/SiegelWeilFormula.lean"
    SSET = F + "Formula/SiegelSets.lean"
    ZTH = F + "Formula/ZeroTermHeight.lean"
    ERC = F + "StrongApproximation/EqualRankConstant.lean"
    SHARP = F + "RallisInner/SharpData.lean"
    CT = F + "Tower/ConstantTerm.lean"
    LCT = F + "Tower/LargeSideConstantTerm.lean"
    LGS = F + "Tower/LineGaussSum.lean"

    # ------------------------------------------------------------------ my own numbers (recomputed at build time, asserted)
    def chi23(d):                      # (d/23), 0 if 23 | d; equals the Kronecker symbol (-23/d)
        r = d % 23
        return 0 if r == 0 else (1 if pow(r, 11, 23) == 1 else -1)

    def reps(a, b, c, M):
        r = [0] * (M + 1)
        Bd = 2 * int(math.isqrt(M)) + 3
        for x in range(-Bd, Bd + 1):
            for y in range(-Bd, Bd + 1):
                v = a * x * x + b * x * y + c * y * y
                if v <= M:
                    r[v] += 1
        return r

    M = 500
    r1 = reps(1, 1, 6, M)
    r2 = reps(2, 1, 3, M)
    r3 = reps(2, -1, 3, M)
    assert r2 == r3
    eis = [None] + [2 * sum(chi23(d) for d in range(1, n + 1) if n % d == 0) for n in range(1, M + 1)]
    for n in range(1, M + 1):
        assert r1[n] + r2[n] + r3[n] == eis[n], n          # Siegel's statement for the genus of discriminant -23, n <= 500
    # eta(z) eta(23 z) = q prod (1-q^n)(1-q^(23n))
    poly = [0] * (M + 1)
    poly[0] = 1
    for n in range(1, M + 1):
        for step in ([n] + ([23 * n] if 23 * n <= M else [])):
            for i in range(M, step - 1, -1):
                poly[i] -= poly[i - step]
    etaeta = [0] + poly[:M]
    for n in range(1, M + 1):
        assert r1[n] - r2[n] == 2 * etaeta[n], n            # the cusp part of P4.6

    def table_disc23():
        head = "<tr><th><i>n</i></th>" + "".join("<td>%d</td>" % n for n in range(13)) + "</tr>"
        t1 = "<tr><th>θ<sub><i>Q</i><sub>1</sub></sub></th>" + "".join("<td>%d</td>" % r1[n] for n in range(13)) + "</tr>"
        t2 = "<tr><th>θ<sub><i>Q</i><sub>2</sub></sub> = θ<sub><i>Q</i><sub>3</sub></sub></th>" + "".join("<td>%d</td>" % r2[n] for n in range(13)) + "</tr>"
        t3 = "<tr><th>θ<sub><i>Q</i><sub>1</sub></sub> + θ<sub><i>Q</i><sub>2</sub></sub> + θ<sub><i>Q</i><sub>3</sub></sub></th>" + "".join(
            "<td>%d</td>" % (r1[n] + 2 * r2[n]) for n in range(13)) + "</tr>"
        t4 = "<tr><th>2 Σ<sub><i>d</i>|<i>n</i></sub> χ(<i>d</i>)</th><td>3</td>" + "".join("<td>%d</td>" % eis[n] for n in range(1, 13)) + "</tr>"
        return '<table class="nice">' + head + t1 + t2 + t3 + t4 + "</table>"

    # --- the mass of the even unimodular lattices of rank 16 (exact fractions)
    from fractions import Fraction as Fr
    from math import comb, factorial

    def bern(n):
        Bn = [Fr(0)] * (n + 1)
        Bn[0] = Fr(1)
        for m in range(1, n + 1):
            Bn[m] = -sum(comb(m + 1, k) * Bn[k] for k in range(m)) / (m + 1)
        return Bn[n]

    def mass(k):
        m = abs(bern(k)) / (2 * k)
        for j in range(1, k):
            m *= abs(bern(2 * j)) / (4 * j)
        return m

    W_E8 = 696729600
    aut_e8e8 = 2 * W_E8 ** 2
    aut_d16 = 2 ** 15 * factorial(16)
    msum = Fr(1, aut_e8e8) + Fr(1, aut_d16)
    assert msum == mass(8) == Fr(691, 277667181515243520000)
    assert mass(4) == Fr(1, W_E8)

    # --- coprime pairs: partial sums of |ci + d|^(-k)
    def cop(k, Nn):
        t = 0.0
        for c in range(0, Nn + 1):
            for d in range(-Nn, Nn + 1):
                if c == 0 and d <= 0:
                    continue
                if math.gcd(abs(c), abs(d)) != 1:
                    continue
                t += (c * c + d * d) ** (-k / 2.0)
        return t

    assert abs(cop(2, 10) - 6.52583) < 1e-5 and abs(cop(2, 100) - 10.8808) < 1e-4
    assert abs(cop(4, 10) - 2.77677) < 1e-5 and abs(cop(4, 100) - 2.78412) < 1e-5

    # --- Gauss sums
    def primroot(p):
        for g in range(2, p):
            if len({pow(g, k, p) for k in range(p - 1)}) == p - 1:
                return g

    def gauss(p, j):
        g = primroot(p)
        return sum(cmath.exp(2j * math.pi * j * k / (p - 1)) * cmath.exp(2j * math.pi * pow(g, k, p) / p) for k in range(p - 1))

    for p_, j_ in [(7, 1), (7, 3), (13, 1), (23, 11), (23, 1)]:
        assert abs(abs(gauss(p_, j_)) ** 2 - p_) < 1e-9
    assert abs(gauss(23, 11) - 1j * math.sqrt(23)) < 1e-9 and abs(gauss(7, 3) - 1j * math.sqrt(7)) < 1e-9
    assert abs(gauss(7, 0) + 1) < 1e-9

    # --- the two-sided geometric sum, q = 5, k = 2, a = (3+4i)/5
    qq, kk, aa = 5, 2, complex(3, 4) / 5
    xx, yy = aa / qq ** kk, aa.conjugate() / qq ** kk
    two_sided = sum(yy ** n for n in range(0, 200)) + sum(xx ** n for n in range(1, 200))
    closed = (1 - qq ** (-2 * kk)) / ((1 - xx) * (1 - yy))
    assert abs(two_sided - closed) < 1e-12 and abs(closed.imag) < 1e-12 and abs(closed.real - 1.046979865771812) < 1e-12

    # --- Pi(e) for the character of discriminant -23 with S empty: Pi(e) = prod_{z<=e} L(z)^2
    def Lval(s, T=200000):
        return sum(chi23(n) / float(n) ** s for n in range(1, T + 1))

    L1 = 3 * math.pi / math.sqrt(23)
    L2v, L3v = Lval(2), Lval(3)
    assert abs(L2v - 1.4032169) < 1e-4 and abs(L3v - 1.1732789) < 1e-5
    assert abs(math.sqrt(23) * L1 / (2 * math.pi) - 1.5) < 1e-12        # mass of the genus = 3/2

    # ================================================================== 9.3
    b = ""
    b += subject(1, "Het idee: middelen over een familie", "The idea: averaging over a family",
        P("Een thetareeks θ<sub><i>Q</i></sub> uit <a href=\"p4-1.html\">P4.1</a> en <a href=\"p4-6.html\">P4.6</a> is een modulaire vorm, maar meestal geen eigenvorm van de Hecke-operatoren (<a href=\"p4-2.html\">P4.2</a>). Siegel zag (klassiek, standaard) dat het <b>gewogen gemiddelde</b> van de thetareeksen van alle roosters in één <b>geslacht</b> wél iets bekends is: een <b>Eisenstein-reeks</b>, dezelfde soort reeks als <i>E</i><sub>4</sub> in P4.1. Een geslacht (<i>genus</i>) is een familie roosters die er overal lokaal hetzelfde uitzien (modulo elke macht van elk priemgetal en over de reële getallen), ook al zijn ze globaal verschillend. Het gewicht van een rooster is 1/|Aut|, één gedeeld door het aantal symmetrieën.",
          "A theta series θ<sub><i>Q</i></sub> from <a href=\"p4-1.html\">P4.1</a> and <a href=\"p4-6.html\">P4.6</a> is a modular form, but usually not an eigenform of the Hecke operators (<a href=\"p4-2.html\">P4.2</a>). Siegel saw (classical, standard) that the <b>weighted average</b> of the theta series of all lattices in one <b>genus</b> is something familiar: an <b>Eisenstein series</b>, the same kind of series as <i>E</i><sub>4</sub> in P4.1. A genus is a family of lattices that look the same everywhere locally (modulo every power of every prime and over the real numbers), even though they differ globally. The weight of a lattice is 1/|Aut|, one divided by its number of symmetries.")
        + P("Weil herschreef dit in de taal van groepen: het gemiddelde wordt een integraal over de ruimte [U(<i>T</i>)] van alle roosters van de familie, en de Eisenstein-reeks wordt een <b>som over Lagrangianen</b>. De kop van het Lean-bestand noemt zijn artikel uit 1965 als bron; ik heb dat artikel niet gelezen. Deze les legt alleen uit wat de stelling zegt, met één speelgoedgeslacht dat ik zelf heb nagerekend.",
            "Weil rewrote this in the language of groups: the average becomes an integral over the space [U(<i>T</i>)] of all lattices of the family, and the Eisenstein series becomes a <b>sum over Lagrangians</b>. The header of the Lean file names his 1965 paper as the source; I have not read that paper. This lesson only explains what the statement says, with one toy genus that I recomputed myself.")
        + P("<b>Waar dit in het bewijs zit.</b> De 'vormen' van <a href=\"l1-4.html\">les 1.4</a> (de pijlen van <a href=\"l6-6.html\">6.6</a>) zijn de rijen en kolommen van <a href=\"l3-5.html\">les 3.5</a>, en ze worden gemaakt met een keten van thetaliften (P4.6). Om met zulke liften te rekenen heb je gereedschap nodig: wat is het gemiddelde van een thetareeks, hoe groot is een lift, wat is zijn constante term? De map <code>Lib/SiegelWeil</code> is dat gereedschap. Een zoektocht op de namen laat zien dat bestanden onder <code>New/Exchange</code> (die in <a href=\"l3-8.html\">3.8</a> en <a href=\"l7-5.html\">7.5</a> voorkomen, de lessen over stelling C) de stellingen uit deze map aanroepen. Hoe precies de stellingen A, B en C (<a href=\"l3-3.html\">les 3.3</a>) ze gebruiken heb ik niet nagegaan; dat neem ik uit die lessen.",
            "<b>Where this sits in the proof.</b> The 'forms' of <a href=\"l1-4.html\">lesson 1.4</a> (the arrows of <a href=\"l6-6.html\">6.6</a>) are the rows and columns of <a href=\"l3-5.html\">lesson 3.5</a>, and they are made with a chain of theta lifts (P4.6). To compute with such lifts you need tools: what is the average of a theta series, how big is a lift, what is its constant term? The folder <code>Lib/SiegelWeil</code> is that toolbox. A search on the names shows that files under <code>New/Exchange</code> (which occur in <a href=\"l3-8.html\">3.8</a> and <a href=\"l7-5.html\">7.5</a>, the lessons on theorem C) call the theorems of this folder. How exactly theorems A, B and C (<a href=\"l3-3.html\">lesson 3.3</a>) use them I did not trace; I take that from those lessons."))
    b += subject(2, "Een speelgoedgeslacht: discriminant −23", "A toy genus: discriminant −23",
        P("De drie klassen <i>Q</i><sub>1</sub> = <i>x</i>² + <i>xy</i> + 6<i>y</i>², <i>Q</i><sub>2</sub> = 2<i>x</i>² + <i>xy</i> + 3<i>y</i>² en <i>Q</i><sub>3</sub> = 2<i>x</i>² − <i>xy</i> + 3<i>y</i>² van P4.6 vormen samen één geslacht (23 is priem, dus er is maar één geslacht; standaard). Elke klasse heeft precies de symmetrieën ±1, dus alle gewichten zijn gelijk en het gewogen gemiddelde is gewoon (θ<sub><i>Q</i><sub>1</sub></sub> + θ<sub><i>Q</i><sub>2</sub></sub> + θ<sub><i>Q</i><sub>3</sub></sub>) / 3. De uitspraak van Siegel is hier (standaard, het aantal voorstellingen door een volledig stel klassen) dat voor elke <i>n</i> ≥ 1",
          "The three classes <i>Q</i><sub>1</sub> = <i>x</i>² + <i>xy</i> + 6<i>y</i>², <i>Q</i><sub>2</sub> = 2<i>x</i>² + <i>xy</i> + 3<i>y</i>² and <i>Q</i><sub>3</sub> = 2<i>x</i>² − <i>xy</i> + 3<i>y</i>² of P4.6 together form one genus (23 is prime, so there is only one genus; standard). Each class has exactly the symmetries ±1, so all weights are equal and the weighted average is simply (θ<sub><i>Q</i><sub>1</sub></sub> + θ<sub><i>Q</i><sub>2</sub></sub> + θ<sub><i>Q</i><sub>3</sub></sub>) / 3. Siegel's statement here (standard, the number of representations by a full set of classes) is that for every <i>n</i> ≥ 1")
        + '<p style="text-align:center">' + N("<i>r</i><sub><i>Q</i><sub>1</sub></sub>(<i>n</i>) + <i>r</i><sub><i>Q</i><sub>2</sub></sub>(<i>n</i>) + <i>r</i><sub><i>Q</i><sub>3</sub></sub>(<i>n</i>) = 2 Σ<sub><i>d</i>|<i>n</i></sub> χ(<i>d</i>),", "<i>r</i><sub><i>Q</i><sub>1</sub></sub>(<i>n</i>) + <i>r</i><sub><i>Q</i><sub>2</sub></sub>(<i>n</i>) + <i>r</i><sub><i>Q</i><sub>3</sub></sub>(<i>n</i>) = 2 Σ<sub><i>d</i>|<i>n</i></sub> χ(<i>d</i>),") + "</p>"
        + P("met χ(<i>d</i>) = (<i>d</i>/23) het Legendre-symbool (0 als 23 het getal deelt) en <i>r</i><sub><i>Q</i></sub>(<i>n</i>) het aantal paren (<i>x</i>, <i>y</i>) met <i>Q</i>(<i>x</i>, <i>y</i>) = <i>n</i>. Het gemiddelde is dus 1 + (2/3) Σ (Σ<sub><i>d</i>|<i>n</i></sub> χ(<i>d</i>)) <i>q</i><sup><i>n</i></sup>, de Eisenstein-reeks van gewicht 1 bij χ (een standaardfeit dat ik gebruik zonder bewijs). Hieronder de eerste coëfficiënten, met tellen.",
            "with χ(<i>d</i>) = (<i>d</i>/23) the Legendre symbol (0 if 23 divides the number) and <i>r</i><sub><i>Q</i></sub>(<i>n</i>) the number of pairs (<i>x</i>, <i>y</i>) with <i>Q</i>(<i>x</i>, <i>y</i>) = <i>n</i>. So the average is 1 + (2/3) Σ (Σ<sub><i>d</i>|<i>n</i></sub> χ(<i>d</i>)) <i>q</i><sup><i>n</i></sup>, the weight 1 Eisenstein series for χ (a standard fact that I use without proof). Below are the first coefficients, by counting.")
        + table_disc23()
        + P("Ik heb de gelijkheid exact nagerekend voor alle <i>n</i> van 1 tot en met 500: geen enkele afwijking. Probeer zelf een grens:",
            "I checked the equality exactly for all <i>n</i> from 1 up to 500: no deviation at all. Try a limit yourself:")
        + """<div class="figure"><div class="controls"><label>""" + N("Grens", "Limit") + """ <i>n</i> ≤ <input id="sn" type="range" min="12" max="300" step="1" value="40" oninput="sw()"> <b id="snv">40</b></label></div>
<div id="sout"></div></div>"""
        + P("Dit past bij P4.6. Een functie op de drie klassen is een vector in een ruimte van dimensie 3. De <b>constante functie</b> geeft bij de lift het <i>gemiddelde</i>, en dat is een Eisenstein-reeks: dat is Siegel–Weil in het klein. Het <b>karakter</b> ψ van P4.6 (met waarden 1, ζ, ζ²) geeft het <i>verschil</i> (θ<sub><i>Q</i><sub>1</sub></sub> − θ<sub><i>Q</i><sub>2</sub></sub>)/2 = η(<i>z</i>)η(23<i>z</i>), een spitsvorm; ook dat heb ik nu voor alle <i>n</i> ≤ 500 nagerekend. Een thetalift splitst dus in een Eisenstein-deel (het gemiddelde) en een spits deel (de rest). In het grote bewijs zijn de vormen spitsvormen (les 3.5). Hoe het bewijs het Eisenstein-deel gebruikt of wegwerkt, heb ik niet nagegaan.",
            "This fits P4.6. A function on the three classes is a vector in a space of dimension 3. The <b>constant function</b> lifts to the <i>average</i>, and that is an Eisenstein series: that is Siegel–Weil in miniature. The <b>character</b> ψ of P4.6 (with values 1, ζ, ζ²) lifts to the <i>difference</i> (θ<sub><i>Q</i><sub>1</sub></sub> − θ<sub><i>Q</i><sub>2</sub></sub>)/2 = η(<i>z</i>)η(23<i>z</i>), a cusp form; I have now also checked that for all <i>n</i> ≤ 500. So a theta lift splits into an Eisenstein part (the average) and a cuspidal part (the rest). In the big proof the forms are cusp forms (lesson 3.5). How the proof uses or removes the Eisenstein part I did not trace.")
        + src("Zelf gedaan (Python, exact): de tabel, de gelijkheid voor <i>n</i> ≤ 500, het verschil met η(<i>z</i>)η(23<i>z</i>) voor <i>n</i> ≤ 500, en de widget (in Node tegen Python vergeleken). Standaard en niet bewezen: dat dit één geslacht is, de formule voor het aantal voorstellingen, en dat de reeks een Eisenstein-reeks van gewicht 1 is.",
              "Done by me (Python, exact): the table, the equality for <i>n</i> ≤ 500, the difference with η(<i>z</i>)η(23<i>z</i>) for <i>n</i> ≤ 500, and the widget (compared in Node against Python). Standard and not proved: that this is one genus, the formula for the number of representations, and that the series is a weight 1 Eisenstein series."))
    b += subject(3, "De gewichten en de massa", "The weights and the mass",
        P("Waarom 1/|Aut|? Een rooster met veel symmetrieën wordt in de ruimte van alle roosters 'minder vaak' geteld. De som van alle gewichten heet de <b>massa</b> van het geslacht. Bij discriminant −23 is de massa 3 · ½ = 3/2, en dat is, via de klassegetalformule (standaard), √23 · <i>L</i>(1, χ) / (2π) met <i>L</i>(1, χ) = 3π/√23 ≈ 1,96520. Controle: √23 · 1,96520 / (2π) = 1,5.",
          "Why 1/|Aut|? A lattice with many symmetries is counted 'less often' in the space of all lattices. The sum of all weights is called the <b>mass</b> of the genus. For discriminant −23 the mass is 3 · ½ = 3/2, and that is, through the class number formula (standard), √23 · <i>L</i>(1, χ) / (2π) with <i>L</i>(1, χ) = 3π/√23 ≈ 1.96520. Check: √23 · 1.96520 / (2π) = 1.5.")
        + P("Een groter voorbeeld, standaard maar door mij exact nagerekend: de even unimodulaire roosters van rang 16. Er zijn er twee, E<sub>8</sub> ⊕ E<sub>8</sub> met |Aut| = 2 · 696 729 600² = 970 864 271 032 320 000 en D<sub>16</sub><sup>+</sup> met |Aut| = 2<sup>15</sup> · 16! = 685 597 979 049 984 000. Hun twee thetareeksen zijn gelijk (beide <i>E</i><sub>8</sub> = <i>E</i><sub>4</sub>² = 1 + 480 Σ σ<sub>7</sub>(<i>n</i>) <i>q</i><sup><i>n</i></sup>, door de dimensie 1 uit P4.1), dus het gemiddelde is hier vanzelf die reeks. Maar de massa is 1/970 864 271 032 320 000 + 1/685 597 979 049 984 000 = <b>691 / 277 667 181 515 243 520 000</b>, en dat is precies wat de Bernoulli-formule voor de massa geeft, |<i>B</i><sub>8</sub>|/16 · Π<sub><i>j</i>=1..7</sub> |<i>B</i><sub>2<i>j</i></sub>|/(4<i>j</i>) (de formule uit mijn geheugen; dat de twee kanten exact gelijk zijn, is mijn controle van de formule én van de twee ordes). Het getal 691 komt van <i>B</i><sub>12</sub> = −691/2730, hetzelfde 691 als in de congruentie van P4.1.",
            "A bigger example, standard but recomputed exactly by me: the even unimodular lattices of rank 16. There are two, E<sub>8</sub> ⊕ E<sub>8</sub> with |Aut| = 2 · 696,729,600² = 970,864,271,032,320,000 and D<sub>16</sub><sup>+</sup> with |Aut| = 2<sup>15</sup> · 16! = 685,597,979,049,984,000. Their two theta series are equal (both <i>E</i><sub>8</sub> = <i>E</i><sub>4</sub>² = 1 + 480 Σ σ<sub>7</sub>(<i>n</i>) <i>q</i><sup><i>n</i></sup>, by the dimension 1 of P4.1), so the average is that series automatically. But the mass is 1/970,864,271,032,320,000 + 1/685,597,979,049,984,000 = <b>691 / 277,667,181,515,243,520,000</b>, and that is exactly what the Bernoulli formula for the mass gives, |<i>B</i><sub>8</sub>|/16 · Π<sub><i>j</i>=1..7</sub> |<i>B</i><sub>2<i>j</i></sub>|/(4<i>j</i>) (the formula is from my memory; that the two sides are exactly equal is my check of the formula and of the two orders). The number 691 comes from <i>B</i><sub>12</sub> = −691/2730, the same 691 as in the congruence of P4.1.")
        + src("Zelf gedaan: de breuken exact, <i>L</i>(1, χ) tot op 10<sup>−6</sup> met een partiële som, en de test dat dezelfde formule voor rang 8 precies 1/|W(E<sub>8</sub>)| = 1/696 729 600 geeft. De ordes van de groepen en de massaformule komen uit mijn geheugen; de exacte gelijkheid is de controle. In de Lean-bron staat een bestand <code>Mass/MassRatio.lean</code>; dat heb ik niet gelezen.",
              "Done by me: the fractions exactly, <i>L</i>(1, χ) to within 10<sup>−6</sup> by a partial sum, and the test that the same formula for rank 8 gives exactly 1/|W(E<sub>8</sub>)| = 1/696,729,600. The group orders and the mass formula are from my memory; the exact equality is the check. The Lean source has a file <code>Mass/MassRatio.lean</code>; I did not read it."))
    b += subject(4, "Eisenstein is een som over Lagrangianen", "Eisenstein is a sum over Lagrangians",
        P("Een <b>Lagrangiaan</b> van een ruimte <i>S</i> met een vorm is een deelruimte <i>L</i> die gelijk is aan haar eigen orthogonale complement (zo staat het in " + lnk(ZTH, 25, 27) + "). In het vlak met de vorm 2<i>xy</i> zijn dat de twee assen. Bij een hermitische vorm over een CM-lichaam zijn het er oneindig veel: voor <i>E</i> = ℚ(<i>i</i>) en de vorm <i>x̄</i><sub>1</sub><i>y</i><sub>2</sub> + <i>x̄</i><sub>2</sub><i>y</i><sub>1</sub> is elke lijn door (1, <i>ti</i>), met <i>t</i> rationaal, isotroop. De Eisenstein-reeks is een som met één term per Lagrangiaan.",
          "A <b>Lagrangian</b> of a space <i>S</i> with a form is a subspace <i>L</i> that equals its own orthogonal complement (that is how " + lnk(ZTH, 25, 27) + " defines it). In the plane with the form 2<i>xy</i> these are the two axes. For a hermitian form over a CM field there are infinitely many: for <i>E</i> = ℚ(<i>i</i>) and the form <i>x̄</i><sub>1</sub><i>y</i><sub>2</sub> + <i>x̄</i><sub>2</sub><i>y</i><sub>1</sub> every line through (1, <i>ti</i>), with <i>t</i> rational, is isotropic. The Eisenstein series is a sum with one term per Lagrangian.")
        + P("<b>Een vergelijking (geen stelling uit de bron).</b> In het symplectische vlak ℚ² is elke lijn een Lagrangiaan, en de lijnen zijn precies de coprieme paren (<i>c</i>, <i>d</i>) op teken na. De Eisenstein-reeks <i>E</i><sub>4</sub>(<i>z</i>) = ½ Σ (<i>cz</i> + <i>d</i>)<sup>−4</sup> van P4.1 is dus ook een 'som over Lagrangianen' van het kleinste soort. Zo'n som convergeert alleen als de exponent groot genoeg is. Partiële sommen van |<i>ci</i> + <i>d</i>|<sup>−<i>k</i></sup> over coprieme paren met |<i>c</i>|, |<i>d</i>| ≤ <i>N</i> (door mij uitgerekend):",
            "<b>An analogy (not a statement of the source).</b> In the symplectic plane ℚ² every line is a Lagrangian, and the lines are exactly the coprime pairs (<i>c</i>, <i>d</i>) up to sign. The Eisenstein series <i>E</i><sub>4</sub>(<i>z</i>) = ½ Σ (<i>cz</i> + <i>d</i>)<sup>−4</sup> of P4.1 is thus also a 'sum over Lagrangians' of the smallest kind. Such a sum converges only when the exponent is large enough. Partial sums of |<i>ci</i> + <i>d</i>|<sup>−<i>k</i></sup> over coprime pairs with |<i>c</i>|, |<i>d</i>| ≤ <i>N</i> (computed by me):")
        + '<table class="nice"><tr><th><i>N</i></th><td>10</td><td>100</td><td>1000</td></tr>'
          '<tr><th><i>k</i> = 2</th><td>' + N("6,526", "6.526") + '</td><td>' + N("10,881", "10.881") + '</td><td>' + N("15,278", "15.278") + '</td></tr>'
          '<tr><th><i>k</i> = 4</th><td>' + N("2,7768", "2.7768") + '</td><td>' + N("2,7841", "2.7841") + '</td><td>' + N("2,7842", "2.7842") + '</td></tr></table>'
        + P("Bij <i>k</i> = 2 groeit de som met ongeveer 4,4 per factor 10 in <i>N</i>, zoals (6/π) · ln 10 ≈ 4,40: logaritmisch, dus zonder grens. Bij <i>k</i> = 4 blijft hij hangen bij 2,7842. Dat is de vorm van de voorwaarde in het Lean-bestand: er staat <code>2 * card p &lt; card m</code>, de 'convergent range' (het convergente gebied) van de kop. Dat de grens daar precies 2<i>p</i> is en niet iets anders, volgt uit de stelling, niet uit deze vergelijking.",
            "At <i>k</i> = 2 the sum grows by about 4.4 for every factor 10 in <i>N</i>, as (6/π) · ln 10 ≈ 4.40: logarithmic, so without a limit. At <i>k</i> = 4 it stays at 2.7842. That is the shape of the condition in the Lean file: it says <code>2 * card p &lt; card m</code>, the 'convergent range' of the file header. That the limit is exactly 2<i>p</i> and not something else follows from the theorem, not from this analogy.")
        + P("Nu de stelling zelf, in de woorden van het bestand:", "Now the theorem itself, in the words of the file:")
        + pre(SWF, 15, 17, "for S split of rank 2p and rk T > 2p", nl="de beschrijving boven <code>siegel_weil</code>", en="the description above <code>siegel_weil</code>")
        + P("In gewone taal: <i>S</i> is 'gesplitst van rang 2<i>p</i>' (<i>p</i> hyperbolische vlakken, <code>CompleteSplitting</code>), en <i>T</i> is een hermitische ruimte van grotere rang. De <b>nulterm</b> ev<sub><i>L</i></sub> langs een Lagrangiaan <i>L</i> is volgens het bestand (" + lnk(ZTH, 73, 75) + ") de waarde in 0 in het Schrödinger-model van een gekozen splitsing met <i>k</i>E<sup><i>r</i></sup> = <i>L</i>; ik lees dat als de constante term langs <i>L</i>. De stelling zegt drie dingen: de normen van de nultermen zijn sommeerbaar over alle <i>L</i>, de functie <i>h</i> ↦ θ(ω(1, <i>h</i>)<i>f</i>) is integreerbaar over [U(<i>T</i>)], en haar gemiddelde is Σ<sub><i>L</i></sub> ev<sub><i>L</i></sub> <i>f</i>. Links een integraal over alle roosters, rechts een som over de Lagrangianen: net als in het speelgoed links een gemiddelde van thetareeksen en rechts een Eisenstein-reeks.",
            "In plain words: <i>S</i> is 'split of rank 2<i>p</i>' (<i>p</i> hyperbolic planes, <code>CompleteSplitting</code>), and <i>T</i> is a hermitian space of larger rank. The <b>zero term</b> ev<sub><i>L</i></sub> along a Lagrangian <i>L</i> is, according to the file (" + lnk(ZTH, 73, 75) + "), the value at 0 in the Schrödinger model of a chosen splitting with <i>k</i>E<sup><i>r</i></sup> = <i>L</i>; I read that as the constant term along <i>L</i>. The theorem says three things: the norms of the zero terms are summable over all <i>L</i>, the function <i>h</i> ↦ θ(ω(1, <i>h</i>)<i>f</i>) is integrable over [U(<i>T</i>)], and its mean is Σ<sub><i>L</i></sub> ev<sub><i>L</i></sub> <i>f</i>. On the left an integral over all lattices, on the right a sum over the Lagrangians: just as in the toy, on the left an average of theta series and on the right an Eisenstein series.")
        + src("Zelf gedaan: de tabel met partiële sommen (de waarden bij <i>N</i> = 10 en 100 worden bij het bouwen van deze pagina opnieuw uitgerekend; <i>N</i> = 1000 is eenmaal uitgerekend), en de controle dat de lijnen door (1, <i>ti</i>) isotroop zijn. Uit de bestandskop: de namen, het woord 'convergent range' en de verwijzing naar Weil (1965), Andrianov, Harris en Garrett; die heb ik niet gelezen.",
              "Done by me: the table of partial sums (the values at <i>N</i> = 10 and 100 are recomputed when this page is built; <i>N</i> = 1000 was computed once), and the check that the lines through (1, <i>ti</i>) are isotropic. From the file header: the names, the words 'convergent range' and the references to Weil (1965), Andrianov, Harris and Garrett; I have not read those."))
    b += subject(5, "Eén Hecke-operator op een gesplitste plaats", "One Hecke operator at a split place",
        P("Hoe bewijst het bestand de formule? De kop zegt het in één zin:", "How does the file prove the formula? The header says it in one sentence:")
        + pre(SWF, 6, 7, "uses one Hecke operator at a split place against the positive Eisenstein series", nl="de kop van <code>SiegelWeilFormula.lean</code>", en="the header of <code>SiegelWeilFormula.lean</code>")
        + P("En het hulpbestand zegt wat het doet:", "And the helper file says what it does:")
        + pre(SSET, 10, 11, "vanishes, by one Hecke", nl="de kop van <code>SiegelSets.lean</code>", en="the header of <code>SiegelSets.lean</code>")
        + P("Mijn lezing van de vorm van het argument, uit de uitspraak van de hulpstelling " + code(SSET, 19, "lemma eq_zero_of_le_tsum_zeroTerm") + " (regels 16 tot 18): het verschil ℓ tussen de integraal en de Eisenstein-som is een functionaal die invariant is onder de groep. Als |ℓ| hoogstens zo groot is als de Eisenstein-reeks zelf (boven begrensd, zegt de stelling), dan is ℓ = 0. Het bewijs doet dat met één Hecke-operator op één plaats <i>w</i>; in de bewijstekst komen de namen <code>hecke_transfer_of_equivariant</code>, <code>heckePolyOp_eq_sum</code>, <code>maximum_principle</code> en <code>q_binomial_submodule</code> voor. <b>Ik heb dat bewijs niet gevolgd</b>; ik zie alleen de namen en de uitspraken.",
            "My reading of the shape of the argument, from the statement of the helper lemma " + code(SSET, 19, "lemma eq_zero_of_le_tsum_zeroTerm") + " (lines 16 to 18): the difference ℓ between the integral and the Eisenstein sum is a functional that is invariant under the group. If |ℓ| is at most as large as the Eisenstein series itself (bounded above, says the lemma), then ℓ = 0. The proof does that with one Hecke operator at one place <i>w</i>; in the proof text the names <code>hecke_transfer_of_equivariant</code>, <code>heckePolyOp_eq_sum</code>, <code>maximum_principle</code> and <code>q_binomial_submodule</code> occur. <b>I did not follow that proof</b>; I see only the names and the statements.")
        + P("Waarom een <i>gesplitste</i> plaats? Standaard: op een plaats die in het CM-lichaam splitst, is de unitaire groep gelijk aan GL<sub><i>n</i></sub> over het lokale lichaam, en dan is de Hecke-operator de bekende operator van GL<sub><i>n</i></sub>: een som over deelroosters van index <i>q</i>, geteld door <i>q</i>-binomiaalcoëfficiënten. (Telling door mij: de <i>q</i>-binomiaal [4 boven 2]<sub>2</sub> = 35, en 35 is ook het aantal tweedimensionale deelruimten van 𝔽<sub>2</sub><sup>4</sup>, door alle mogelijkheden af te lopen.) Het is een lezing van de naam <code>q_binomial_submodule</code> dat dat hier gebeurt. Het tweede gebruik van de gesplitste plaats is <b>sterke benadering</b>, in het bestand " + lnk(ERC) + ": volgens de kop (mijn parafrase) dwingt invariantie onder de rationale punten, een gesplitste plaats, de compacte groep en de torus van een hyperbolisch vlak constantheid af. De kleine broer daarvan is de Chinese reststelling: geheel getallen halen elke combinatie van resten (een vergelijking, geen stelling uit de bron).",
            "Why a <i>split</i> place? Standard: at a place that splits in the CM field, the unitary group equals GL<sub><i>n</i></sub> over the local field, and then the Hecke operator is the familiar one of GL<sub><i>n</i></sub>: a sum over sublattices of index <i>q</i>, counted by <i>q</i>-binomial coefficients. (A count by me: the <i>q</i>-binomial [4 choose 2]<sub>2</sub> = 35, and 35 is also the number of two-dimensional subspaces of 𝔽<sub>2</sub><sup>4</sup>, by running through all possibilities.) That this is what happens here is a reading of the name <code>q_binomial_submodule</code>. The second use of the split place is <b>strong approximation</b>, in the file " + lnk(ERC) + ": according to the header (my paraphrase), invariance under rational points, a split place, the compact group and the torus of a hyperbolic plane forces constancy. Its little brother is the Chinese remainder theorem: whole numbers hit every combination of residues (an analogy, not a statement of the source).")
        + src("Zelf gedaan: alleen de telling van deelruimten van 𝔽<sub>2</sub><sup>4</sup>. De rest van deze sectie is een lezing van kopteksten, uitspraken en namen; wat het Hecke-argument werkelijk doet, heb ik niet begrepen. Wat de bestandskoppen als bron noemen (Weil, Andrianov, Harris, Garrett, Kneser, Shimura, Rapinchuk) heb ik niet gelezen.",
              "Done by me: only the count of subspaces of 𝔽<sub>2</sub><sup>4</sup>. The rest of this section is a reading of headers, statements and names; what the Hecke argument really does I did not understand. What the file headers name as sources (Weil, Andrianov, Harris, Garrett, Kneser, Shimura, Rapinchuk) I have not read."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat is het gemiddelde van de thetareeksen van de drie klassen van discriminant −23?", "What is the average of the theta series of the three classes of discriminant −23?", "a",
         [("een Eisenstein-reeks, 1 + (2/3) Σ (Σ χ(<i>d</i>)) <i>q</i><sup><i>n</i></sup>", "an Eisenstein series, 1 + (2/3) Σ (Σ χ(<i>d</i>)) <i>q</i><sup><i>n</i></sup>"), ("de spitsvorm η(<i>z</i>)η(23<i>z</i>)", "the cusp form η(<i>z</i>)η(23<i>z</i>)"), ("nul", "zero")]),
        ("Wat is een Lagrangiaan van een ruimte met een vorm?", "What is a Lagrangian of a space with a form?", "c",
         [("een rooster met veel symmetrieën", "a lattice with many symmetries"), ("een ruimte met kleinste rang", "a space of smallest rank"), ("een deelruimte die gelijk is aan haar eigen orthogonale complement", "a subspace that equals its own orthogonal complement")]),
        ("Waarom staat er in de stelling de voorwaarde 2<i>p</i> &lt; rang <i>T</i>?", "Why does the theorem have the condition 2<i>p</i> &lt; rank <i>T</i>?", "b",
         [("omdat Lean geen kleinere rang aankan", "because Lean cannot handle a smaller rank"), ("het is de 'convergent range' (het convergente gebied): daar convergeert de som over de Lagrangianen", "it is the 'convergent range': there the sum over the Lagrangians converges"), ("omdat de massa dan 1 is", "because the mass is then 1")])]))
    js = """function B(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
function chi23(d){var r=d%23;if(r===0)return 0;var x=1,i;for(i=0;i<11;i++)x=(x*r)%23;return x===1?1:-1;}
function reps(a,b,c,M){var r=[],i,x,y,v,Bd=2*Math.floor(Math.sqrt(M))+3;for(i=0;i<=M;i++)r.push(0);
for(x=-Bd;x<=Bd;x++){for(y=-Bd;y<=Bd;y++){v=a*x*x+b*x*y+c*y*y;if(v<=M)r[v]++;}}return r;}
function sw(){var N=parseInt(document.getElementById('sn').value,10);document.getElementById('snv').textContent=N;
var r1=reps(1,1,6,N),r2=reps(2,1,3,N),rows='',ok=0,bad=0,n,d,s,tot,cs1=0,cs2=0;
for(n=1;n<=N;n++){s=0;for(d=1;d<=n;d++){if(n%d===0)s+=chi23(d);}
tot=r1[n]+2*r2[n];cs1+=tot;cs2+=2*s;if(tot===2*s)ok++;else bad++;
if(n<=14)rows+='<tr><td>'+n+'</td><td>'+r1[n]+'</td><td>'+r2[n]+'</td><td>'+tot+'</td><td>'+(2*s)+'</td><td>'+(tot===2*s?'\\u2713':'\\u2717')+'</td></tr>';}
document.getElementById('sout').innerHTML='<table class="nice"><tr><th>n</th><th>r(Q\\u2081)</th><th>r(Q\\u2082) = r(Q\\u2083)</th><th>'+B('som over de drie klassen','sum over the three classes')+'</th><th>2 \\u03a3 \\u03c7(d)</th><th></th></tr>'+rows+'</table>'
+'<p class="caption">'+B('Gecontroleerd voor n = 1 tot '+N+': ','Checked for n = 1 to '+N+': ')+'<b>'+ok+'</b> '+B('gelijk, ','equal, ')+'<b>'+bad+'</b> '+B('afwijkingen.','deviations.')+' (\\u03a3 '+cs1+' / '+cs2+')</p>';}
document.addEventListener('DOMContentLoaded',sw);"""
    L["l9-3"] = page("9.3", "l9-2.html", "l9-4.html",
        ("De Siegel-Weil-formule", "The Siegel-Weil formula"),
        ("Het gemiddelde van thetareeksen over een hele familie roosters is een Eisenstein-reeks, en die reeks is een som over Lagrangianen.", "The average of theta series over a whole family of lattices is an Eisenstein series, and that series is a sum over Lagrangians."),
        b, js, end=("Volgende: het inproduct van Rallis", "Next: the Rallis inner product"),
        status=status("Dit is standaardwiskunde op niveau C (alleen het idee), geen bewijs, en niet door een mens nagekeken. Door AI geschreven; de getallen heb ik zelf nagerekend, de Lean-bron heb ik als tekst gelezen zonder de bewijzen te volgen, en de artikelen die de bestandskoppen noemen heb ik niet gelezen. Deze les beweert niet dat de Riemann-hypothese bewezen is: het bewijs waar de cursus over gaat is een door Lean gecontroleerd, niet door referenten beoordeeld bewijs.",
                      "This is standard mathematics at level C (the idea only), not a proof, and not checked by a human. Written by AI; I recomputed the numbers myself, I read the Lean source as text without following the proofs, and I have not read the papers named in the file headers. This lesson does not claim that the Riemann hypothesis is proved: the proof this course is about is a Lean-checked claimed proof that has not been refereed."))

    # ================================================================== 9.4
    b = ""
    b += subject(1, "Waarom de norm van een lift?", "Why the norm of a lift?",
        P("Een thetalift (P4.6) maakt uit een vorm <i>y</i> op de ene groep een vorm θ<sub><i>f</i></sub><i>y</i> op de andere. Voor de sandwich van <a href=\"l1-4.html\">les 1.4</a> moet je weten hoe <i>groot</i> zo'n lift is, en of hij niet nul is (een nulvorm vult niets). Dat is een vraag over de <b>norm</b>, het inproduct van de lift met zichzelf. Rallis' antwoord is de <b>inproduct-formule</b>. Standaard (en in het algemeen): de norm van de lift is het kwadraat van de norm van <i>y</i> maal L-waarden en lokale factoren. Voor de lift vanaf U(1) zegt de kop van het volgende bestand dat het kwadraat van de norm een expliciete constante maal een L-waarde is. De bestandskop noemt Rallis (LNM 1245, 1987), J.-S. Li, Y. Liu en Eischen-Harris-Li-Skinner als bron; ik heb die niet gelezen.",
          "A theta lift (P4.6) makes from a form <i>y</i> on one group a form θ<sub><i>f</i></sub><i>y</i> on the other. For the sandwich of <a href=\"l1-4.html\">lesson 1.4</a> you need to know how <i>big</i> such a lift is, and that it is not zero (a zero form fills nothing). That is a question about the <b>norm</b>, the inner product of the lift with itself. Rallis' answer is the <b>inner product formula</b>. Standard (and in general): the norm of the lift is the square of the norm of <i>y</i> times L-values and local factors. For the lift from U(1) the header of the file below says that the squared norm is an explicit constant times an L-value. The file header names Rallis (LNM 1245, 1987), J.-S. Li, Y. Liu and Eischen-Harris-Li-Skinner as the source; I have not read them.")
        + P("<b>Waar dit in het bewijs zit.</b> De 'keten van liften' en de zaagschommel van <a href=\"l3-5.html\">les 3.5</a> en P4.6, en de stelling-C-lessen <a href=\"l3-8.html\">3.8</a> en <a href=\"l7-5.html\">7.5</a>, hebben, in mijn lezing, normen en constante termen van liften nodig. De koppeling die ik zeker weet, komt uit een zoektocht op de namen; die vindt als aanroepers: <code>New/Exchange/CharacterLiftNorm.lean</code> roept <code>inner_product_formula</code> en <code>exists_hasSum_vacuumCoeff_at_place</code> aan, en <code>New/Exchange/EqualRankValue.lean</code> en <code>LowRankIdentity.lean</code> roepen <code>exists_constant_term_thetaLarge</code> aan. De kop van " + lnk("src/New/Exchange/CharacterLiftNorm.lean", 1, 17) + " zegt dat de norm van een lift 'a non-zero twist-free constant times an explicit count ... times a sum of Hecke operators' is, en dat het kwadraat van de norm van de lift vanaf U(1) een Hecke-L-waarde is. Waarom een twist-vrije constante belangrijk is voor de sandwich, heb ik niet nagegaan. Eerst 9.3 (de formule van Siegel-Weil) lezen helpt: de inproduct-formule gebruikt hem.",
            "<b>Where this sits in the proof.</b> The 'chain of lifts' and the seesaw of <a href=\"l3-5.html\">lesson 3.5</a> and P4.6, and the theorem C lessons <a href=\"l3-8.html\">3.8</a> and <a href=\"l7-5.html\">7.5</a>, need, in my reading, norms and constant terms of lifts. The link I am sure of comes from a search on the names, which finds as callers: <code>New/Exchange/CharacterLiftNorm.lean</code> calls <code>inner_product_formula</code> and <code>exists_hasSum_vacuumCoeff_at_place</code>, and <code>New/Exchange/EqualRankValue.lean</code> and <code>LowRankIdentity.lean</code> call <code>exists_constant_term_thetaLarge</code>. The header of " + lnk("src/New/Exchange/CharacterLiftNorm.lean", 1, 17) + " says that the norm of a lift is 'a non-zero twist-free constant times an explicit count ... times a sum of Hecke operators', and that the squared norm of the lift from U(1) is a Hecke L-value. Why a twist-free constant matters for the sandwich I did not trace. Reading 9.3 (the Siegel-Weil formula) first helps: the inner product formula uses it."))
    b += subject(2, "Verdubbelen: twee kopieën naast elkaar", "Doubling: two copies side by side",
        P("De norm is een integraal over [U(<i>T</i>)] van een product van twee liften, en elke lift is zelf een integraal over [U(<i>S</i>)]: samen een <b>dubbele</b> integraal over twee kopieën van [U(<i>S</i>)]. De truc van Rallis is om de twee kopieën van de groep in één grotere groep te zetten: de ruimte <i>S</i> ⊕ <i>S</i><sup>−</sup> (<i>S</i> met haar eigen vorm én met de vorm met omgekeerd teken). Die dubbele ruimte is gesplitst, dus 9.3 is erop van toepassing, en de som over Lagrangianen wordt een som over <b>grafieken</b> van isometrieën δ van <i>S</i>. In het Lean-bestand is dat <code>graphSplitting</code>, de volledige splitsing van <i>S</i> ⊕ <i>S</i><sup>−</sup> waarvan de Lagrangiaan de grafiek {(δ<i>u</i>, −<i>u</i>)} is (" + lnk(SHARP, 63, 64) + "), en de hulpstelling <code>exists_graph_eq_of_zeroTerm_ne_zero</code> zegt: als de nulterm langs een Lagrangiaan <i>L</i> niet nul is, dan is <i>L</i> een grafiek. Een som over de grafieken ontvouwt de integraal over [U(<i>S</i>)] tot een integraal over de hele adelische groep U(<i>S</i>)(𝔸). Dat is de stelling:",
          "The norm is an integral over [U(<i>T</i>)] of a product of two lifts, and each lift is itself an integral over [U(<i>S</i>)]: together a <b>double</b> integral over two copies of [U(<i>S</i>)]. Rallis' trick is to put the two copies of the group into one larger group: the space <i>S</i> ⊕ <i>S</i><sup>−</sup> (<i>S</i> with its own form <i>and</i> with the form of opposite sign). That doubled space is split, so 9.3 applies to it, and the sum over Lagrangians becomes a sum over <b>graphs</b> of isometries δ of <i>S</i>. In the Lean file that is <code>graphSplitting</code>, " + code(SHARP, 63, "the complete splitting of S ⊕ S⁻ whose Lagrangian kE^n is") + " " + code(SHARP, 64, "{(δu, −u)}") + " (" + lnk(SHARP, 63, 64) + "), and the helper lemma <code>exists_graph_eq_of_zeroTerm_ne_zero</code> says: if the zero term along a Lagrangian <i>L</i> is not zero, then <i>L</i> is a graph. A sum over the graphs unfolds the integral over [U(<i>S</i>)] into an integral over the whole adelic group U(<i>S</i>)(𝔸). That is the theorem:")
        + pre(SHARP, 145, 147, "Rallis inner product formula, doubling form", nl="de beschrijving boven <code>inner_product_formula</code>", en="the description above <code>inner_product_formula</code>")
        + P("In de bewijstekst van deze stelling staat op regel 166 <code>siegel_weil T (graphSplitting S 1) h</code>: de formule van 9.3, toegepast op de dubbele ruimte met de grafiek van de identiteit. Dat is de enige plek waar ik de koppeling met 9.3 zelf zie; hoe de rest van het bewijs verloopt heb ik niet gevolgd.",
            "In the proof text of this theorem, line 166 reads <code>siegel_weil T (graphSplitting S 1) h</code>: the formula of 9.3, applied to the doubled space with the graph of the identity. That is the only place where I see the link with 9.3 myself; how the rest of the proof goes I did not follow.")
        + P("<b>Een eindig model van 'het product van twee matrixcoëfficiënten integreren'.</b> Neem de groep <i>G</i> = <i>S</i><sub>3</sub> met zijn tweedimensionale representatie ρ (draaiingen over 120° en een spiegeling). Schur (standaard): (1/|<i>G</i>|) Σ<sub><i>g</i></sub> ⟨<i>a</i>, ρ(<i>g</i>)<i>b</i>⟩ ⟨<i>c</i>, ρ(<i>g</i>)<i>e</i>⟩ = ⟨<i>a</i>, <i>c</i>⟩ ⟨<i>e</i>, <i>b</i>⟩ / 2 voor reële vectoren. Voorbeeld met <i>a</i> = (1, 2), <i>b</i> = (3, −1), <i>c</i> = (2, 1), <i>e</i> = (−1, 4): beide kanten zijn −14, door de zes matrices uit te schrijven. Het patroon: een integraal over de groep van een product van twee coëfficiënten wordt een product van twee inproducten, en daarom is de norm van een lift een constante maal de norm van de vorm waar hij van komt. Het is een model van de <i>vorm</i> van de formule, niet van het bewijs.",
            "<b>A finite model of 'integrating the product of two matrix coefficients'.</b> Take the group <i>G</i> = <i>S</i><sub>3</sub> with its two-dimensional representation ρ (rotations by 120° and a reflection). Schur (standard): (1/|<i>G</i>|) Σ<sub><i>g</i></sub> ⟨<i>a</i>, ρ(<i>g</i>)<i>b</i>⟩ ⟨<i>c</i>, ρ(<i>g</i>)<i>e</i>⟩ = ⟨<i>a</i>, <i>c</i>⟩ ⟨<i>e</i>, <i>b</i>⟩ / 2 for real vectors. Example with <i>a</i> = (1, 2), <i>b</i> = (3, −1), <i>c</i> = (2, 1), <i>e</i> = (−1, 4): both sides are −14, by writing out the six matrices. The pattern: an integral over the group of a product of two coefficients becomes a product of two inner products, which is why the norm of a lift is a constant times the norm of the form it comes from. It is a model of the <i>shape</i> of the formula, not of the proof.")
        + src("Zelf gedaan: de zes matrices en beide kanten van de gelijkheid (Python, −14 = −14). De formule van Schur is standaard. Alles over <code>graphSplitting</code>, de grafieken en de plek van <code>siegel_weil</code> staat in de uitspraken en in regel 166 van het bestand; het bewijs heb ik niet gevolgd.",
              "Done by me: the six matrices and both sides of the equality (Python, −14 = −14). Schur's formula is standard. Everything about <code>graphSplitting</code>, the graphs and the place of <code>siegel_weil</code> is in the statements and in line 166 of the file; I did not follow the proof."))
    b += subject(3, "Scherpe gegevens en een Euler-factor", "Sharp data and an Euler factor",
        P("Om de integraal over de adelische groep uit te rekenen kiest men de gegevens <i>f</i> zo dat de matrixcoëfficiënt ⟨<i>f</i>, ω(<i>g</i>)<i>f</i>⟩ zo eenvoudig mogelijk is. De structuur <code>IsSharp</code> eist dat hij op de elementen die buiten een eindige verzameling gehéél zijn, gelijk is aan de constante ⟨<i>f</i>, <i>f</i>⟩ op een ondergroep en nul daarbuiten (regels 84 tot 93: de coëfficiënt is " + code(SHARP, 91, "if g ∈ J ⊓ Kf E n then dataInner _ F F else 0") + "). Dan is de integraal een <b>telling van nevenklassen</b>. De kop noemt dat: " + code(SHARP, 8, "the unramified integrals are left as a convergent sum over cosets") + ".",
          "To compute the integral over the adelic group one chooses the data <i>f</i> so that the matrix coefficient ⟨<i>f</i>, ω(<i>g</i>)<i>f</i>⟩ is as simple as possible. The structure <code>IsSharp</code> demands that on the elements that are integral outside a finite set it equals the constant ⟨<i>f</i>, <i>f</i>⟩ on a subgroup and zero outside it (lines 84 to 93: the coefficient is " + code(SHARP, 91, "if g ∈ J ⊓ Kf E n then dataInner _ F F else 0") + "). Then the integral is a <b>count of cosets</b>. The header says so: " + code(SHARP, 8, "the unramified integrals are left as a convergent sum over cosets") + ".")
        + P("Op één plaats <i>w</i> geeft die som een <b>Euler-factor</b>. De stelling <code>exists_hasSum_vacuumCoeff_at_place</code> (regels 481 tot 484, de bewijstekst gebruikt geometrische reeksen: <code>hasSum_geometric_of_norm_lt_one</code>, regel 501) zegt dat de som van de coëfficiënten over de nevenklassen gelijk is aan Π<sub><i>u</i>∈{<i>w</i>, <i>w̄</i>}</sub> (1 − ε<sub><i>u</i></sub> <i>q</i><sub><i>u</i></sub><sup>−<i>k</i></sup>) / (1 − <i>ν̃</i>(ϖ<sub><i>u</i></sub>)<sup>−1</sup> <i>q</i><sub><i>u</i></sub><sup>−<i>k</i></sup>), met ε = ±1 en ε<sub><i>w</i></sub> ε<sub><i>w̄</i></sub> = −1 (<code>realZetaCoeff</code>). Omdat (1 − <i>x</i>)(1 + <i>x</i>) = 1 − <i>x</i>² is de teller 1 − <i>q</i><sup>−2<i>k</i></sup>: dat is de inverse Euler-factor van ζ(2<i>k</i>), en de noemer is de Euler-factor van de L-functie van ν in <i>k</i>. Zo komen de L-waarden in de norm.",
            "At one place <i>w</i> that sum gives an <b>Euler factor</b>. The theorem <code>exists_hasSum_vacuumCoeff_at_place</code> (lines 481 to 484; the proof text uses geometric series: <code>hasSum_geometric_of_norm_lt_one</code>, line 501) says that the sum of the coefficients over the cosets equals Π<sub><i>u</i>∈{<i>w</i>, <i>w̄</i>}</sub> (1 − ε<sub><i>u</i></sub> <i>q</i><sub><i>u</i></sub><sup>−<i>k</i></sup>) / (1 − <i>ν̃</i>(ϖ<sub><i>u</i></sub>)<sup>−1</sup> <i>q</i><sub><i>u</i></sub><sup>−<i>k</i></sup>), with ε = ±1 and ε<sub><i>w</i></sub> ε<sub><i>w̄</i></sub> = −1 (<code>realZetaCoeff</code>). Because (1 − <i>x</i>)(1 + <i>x</i>) = 1 − <i>x</i>², the numerator is 1 − <i>q</i><sup>−2<i>k</i></sup>: that is the inverse Euler factor of ζ(2<i>k</i>), and the denominator is the Euler factor of the L-function of ν at <i>k</i>. That is how L-values enter the norm.")
        + P("<b>Een rekenproef met mijn lezing van de vorm.</b> Neem <i>q</i> = 5, <i>k</i> = 2 en <i>a</i> = (3 + 4<i>i</i>)/5 (lengte 1) met <i>x</i> = <i>a</i>/<i>q</i><sup><i>k</i></sup> en <i>y</i> = <i>ā</i>/<i>q</i><sup><i>k</i></sup>. Een tweezijdige geometrische som Σ<sub><i>n</i>≥0</sub> <i>y</i><sup><i>n</i></sup> + Σ<sub><i>n</i>≥1</sub> <i>x</i><sup><i>n</i></sup> (met 200 termen per kant) is 1,046979865771812; de gesloten vorm (1 − <i>q</i><sup>−4</sup>) / ((1 − <i>x</i>)(1 − <i>y</i>)) is 1,046979865771812, en het verschil is kleiner dan 10<sup>−12</sup>. Dat laat alleen zien dat de algebra van de gesloten vorm klopt; of de som in het bestand precies deze tweezijdige reeks is, volgt uit mijn lezing van de bewijstekst, niet uit een controle.",
            "<b>A numerical test of my reading of the shape.</b> Take <i>q</i> = 5, <i>k</i> = 2 and <i>a</i> = (3 + 4<i>i</i>)/5 (length 1) with <i>x</i> = <i>a</i>/<i>q</i><sup><i>k</i></sup> and <i>y</i> = <i>ā</i>/<i>q</i><sup><i>k</i></sup>. A two-sided geometric sum Σ<sub><i>n</i>≥0</sub> <i>y</i><sup><i>n</i></sup> + Σ<sub><i>n</i>≥1</sub> <i>x</i><sup><i>n</i></sup> (with 200 terms on each side) is 1.046979865771812; the closed form (1 − <i>q</i><sup>−4</sup>) / ((1 − <i>x</i>)(1 − <i>y</i>)) is 1.046979865771812, and the difference is smaller than 10<sup>−12</sup>. That shows only that the algebra of the closed form is right; whether the sum in the file is exactly this two-sided series follows from my reading of the proof text, not from a check.")
        + src("Zelf gedaan: de tweezijdige som en de gesloten vorm (Python, complexe getallen). Uit het bestand: de definities en uitspraken van <code>IsSharp</code>, <code>vacuumCoeff</code>, <code>realZetaCoeff</code> en <code>exists_hasSum_vacuumCoeff_at_place</code>, en de namen in de bewijstekst; ik heb het bewijs niet gevolgd.",
              "Done by me: the two-sided sum and the closed form (Python, complex numbers). From the file: the definitions and statements of <code>IsSharp</code>, <code>vacuumCoeff</code>, <code>realZetaCoeff</code> and <code>exists_hasSum_vacuumCoeff_at_place</code>, and the names in the proof text; I did not follow the proof."))
    b += subject(4, "De toren: de constante term van een lift", "The tower: the constant term of a lift",
        P("Een <b>toren</b> is een rij paren (<i>W</i>, <i>V</i>), (<i>W</i>′, <i>V</i>′), …, waarin elke stap aan beide ruimten een hyperbolisch vlak toevoegt (zo lees ik de splitsingen <i>A</i> en <i>X</i> in de stelling). De <b>constante term</b> van een lift langs een isotrope lijn is, zoals de 0-de coëfficiënt <i>a</i><sub>0</sub> van een <i>q</i>-reeks (P4.1: een spitsvorm heeft <i>a</i><sub>0</sub> = 0), wat de lift op de rand 'ziet'. De torenstelling zegt dat die constante term bij een lift met één vlak extra weer een lift is, een trede lager. Het bestand zegt het zo:",
          "A <b>tower</b> is a sequence of pairs (<i>W</i>, <i>V</i>), (<i>W</i>′, <i>V</i>′), …, where each step adds a hyperbolic plane to both spaces (that is how I read the splittings <i>A</i> and <i>X</i> in the theorem). The <b>constant term</b> of a lift along an isotropic line is, like the 0th coefficient <i>a</i><sub>0</sub> of a <i>q</i>-series (P4.1: a cusp form has <i>a</i><sub>0</sub> = 0), what the lift 'sees' at the boundary. The tower theorem says that this constant term, for a lift with one extra plane, is again a lift, one step lower. The file says it like this:")
        + pre(LCT, 5, 7, "so the constant term is the smaller lift times a factor whose", nl="de kop van <code>LargeSideConstantTerm.lean</code>", en="the header of <code>LargeSideConstantTerm.lean</code>")
        + P("De stelling zelf (" + lnk(LCT, 58, 68) + ", <code>exists_constant_term_thetaLarge</code>): voor standaardgegevens is de constante term langs de lijn van <i>A</i> van de thetaintegraal voor (<i>W</i>′, <i>V</i>′) gelijk aan γ maal die voor (<i>W</i>, <i>V</i>), met |γ|²Π(<i>e</i>) = <i>C</i>Π(<i>e</i> + 1), waarbij <i>e</i> = rang <i>V</i> − rang <i>W</i>/2 en <i>C</i> niet van het karakter 𝔠 afhangt. Het bestand definieert Π zo (regels 24 en 25; in de stelling staat <code>lValueProdInt</code>, volgens " + lnk(LCT, 27, 29) + " gelijk aan deze Π(<i>e</i>) voor <i>e</i> ≥ 0 en aan de inverse van Π(−<i>e</i>) voor <i>e</i> &lt; 0):",
            "The theorem itself (" + lnk(LCT, 58, 68) + ", <code>exists_constant_term_thetaLarge</code>): for standard data the constant term along the line of <i>A</i> of the theta integral for (<i>W</i>′, <i>V</i>′) equals γ times that for (<i>W</i>, <i>V</i>), with |γ|²Π(<i>e</i>) = <i>C</i>Π(<i>e</i> + 1), where <i>e</i> = rank <i>V</i> − rank <i>W</i>/2 and <i>C</i> does not depend on the character 𝔠. The file defines Π like this (lines 24 and 25; the theorem has <code>lValueProdInt</code>, which according to " + lnk(LCT, 27, 29) + " equals this Π(<i>e</i>) for <i>e</i> ≥ 0 and the inverse of Π(−<i>e</i>) for <i>e</i> &lt; 0):")
        + pre(LCT, 24, 25, "∏ z ∈ .Icc 1 e, ‖ν.L S z‖ ^ 2", nl="<code>lValueProd</code>", en="<code>lValueProd</code>")
        + P("Uit die definitie volgt (mijn rekenwerk, voor <i>e</i> ≥ 0) Π(<i>e</i> + 1) / Π(<i>e</i>) = (Π<sub><i>w</i>∈<i>S</i></sub> <i>N<sub>w</sub></i>)<sup>2<i>e</i>+1</sup> · |<i>L</i><sup><i>S</i></sup>(<i>e</i> + 1, ν)|²: de verhouding is <b>één enkele L-waarde, in het kwadraat</b>, op het volgende gehele getal. Dus |γ|² = <i>C</i> · (Π <i>N<sub>w</sub></i>)<sup>2<i>e</i>+1</sup> · |<i>L</i><sup><i>S</i></sup>(<i>e</i> + 1, ν)|²: de grootte van γ is, tot op een vaste factor, een L-waarde. Dat is 'a factor whose size is a ratio of Hecke L-values' uit de kop. Het gaat om het kwadraat van de grootte van γ; γ zelf (een complex getal) volgt uit het bewijs.",
            "From that definition follows (my own algebra, for <i>e</i> ≥ 0) Π(<i>e</i> + 1) / Π(<i>e</i>) = (Π<sub><i>w</i>∈<i>S</i></sub> <i>N<sub>w</sub></i>)<sup>2<i>e</i>+1</sup> · |<i>L</i><sup><i>S</i></sup>(<i>e</i> + 1, ν)|²: the ratio is <b>a single L-value, squared</b>, at the next integer. So |γ|² = <i>C</i> · (Π <i>N<sub>w</sub></i>)<sup>2<i>e</i>+1</sup> · |<i>L</i><sup><i>S</i></sup>(<i>e</i> + 1, ν)|²: the size of γ is, up to a fixed factor, an L-value. That is 'a factor whose size is a ratio of Hecke L-values' from the header. It is the square of the size of γ that is given; γ itself (a complex number) comes from the proof.")
        + P("<b>Een rekenvoorbeeld in het klein</b> (geen Hecke-karakter van een CM-lichaam maar het Dirichlet-karakter χ van discriminant −23, en <i>S</i> leeg, zodat het eerste product 1 is): <i>L</i>(1, χ) = 3π/√23 ≈ 1,96520, <i>L</i>(2, χ) ≈ 1,40322, <i>L</i>(3, χ) ≈ 1,17328. Dan is Π(0) = 1, Π(1) = <i>L</i>(1)² ≈ 3,86202, Π(2) = Π(1)<i>L</i>(2)² ≈ 7,60438 en Π(3) ≈ 10,4681, en de verhoudingen Π(1)/Π(0), Π(2)/Π(1), Π(3)/Π(2) zijn 3,86202, 1,96902 en 1,37658, de kwadraten van <i>L</i>(1), <i>L</i>(2) en <i>L</i>(3). Dat is rekenen met de definitie, geen controle van de stelling.",
            "<b>A small worked example</b> (not a Hecke character of a CM field but the Dirichlet character χ of discriminant −23, and <i>S</i> empty, so the first product is 1): <i>L</i>(1, χ) = 3π/√23 ≈ 1.96520, <i>L</i>(2, χ) ≈ 1.40322, <i>L</i>(3, χ) ≈ 1.17328. Then Π(0) = 1, Π(1) = <i>L</i>(1)² ≈ 3.86202, Π(2) = Π(1)<i>L</i>(2)² ≈ 7.60438 and Π(3) ≈ 10.4681, and the ratios Π(1)/Π(0), Π(2)/Π(1), Π(3)/Π(2) are 3.86202, 1.96902 and 1.37658, the squares of <i>L</i>(1), <i>L</i>(2) and <i>L</i>(3). That is computing with the definition, not a check of the theorem.")
        + src("Zelf gedaan: de algebra van Π(<i>e</i> + 1)/Π(<i>e</i>) uit de definitie, en de getallen voor χ van discriminant −23 (<i>L</i>(2) en <i>L</i>(3) bij het bouwen opnieuw met een partiële som van 200 000 termen; <i>L</i>(1) uit de klassegetalformule en met een partiële som gecontroleerd). Uit het bestand: de kop, de uitspraak en de definitie. Het bewijs van de torenstelling (regels 69 en verder, met ontvouwing in <code>ConstantTerm.lean</code>) heb ik niet gevolgd. De bronnen die de kop noemt (Rallis 1984, Wu 2013) heb ik niet gelezen.",
              "Done by me: the algebra of Π(<i>e</i> + 1)/Π(<i>e</i>) from the definition, and the numbers for χ of discriminant −23 (<i>L</i>(2) and <i>L</i>(3) recomputed at build time by a partial sum of 200,000 terms; <i>L</i>(1) from the class number formula and checked by a partial sum). From the file: the header, the statement and the definition. The proof of the tower theorem (line 69 onwards, with the unfolding in <code>ConstantTerm.lean</code>) I did not follow. The sources the header names (Rallis 1984, Wu 2013) I have not read."))
    b += subject(5, "Gausssommen op de rand", "Gauss sums at the boundary",
        P("Het bestand <code>LineGaussSum.lean</code> zegt van zichzelf: " + code(LGS, 6, "Finite part of isotropic-line term for standard ramified data is a Gauss sum") + ". In de stelling " + code(LGS, 20, "exists_lineTerm_localDatum") + " staat een getal γ met " + code(LGS, 22, "‖γ‖ ^ 2 = (Nat.card h.ResidueRing : ℝ)⁻¹") + ": het kwadraat van de lengte van γ is één gedeeld door het aantal elementen van de residuring (in de uitspraak: |γ|² = vol(ϖ𝒪)). Dat is precies het gedrag van een genormaliseerde <b>Gausssom</b>. Voor een karakter χ modulo een priemgetal <i>p</i> is <i>g</i>(χ) = Σ<sub><i>a</i></sub> χ(<i>a</i>) e<sup>2π<i>ia</i>/<i>p</i></sup> (standaard) van lengte √<i>p</i> als χ niet triviaal is, dus |<i>g</i>/<i>p</i>|² = 1/<i>p</i>. Dit is mijn lezing van waarom het hier een Gausssom heet; het bewijs heb ik niet gevolgd.",
          "The file <code>LineGaussSum.lean</code> says of itself: " + code(LGS, 6, "Finite part of isotropic-line term for standard ramified data is a Gauss sum") + ". In the theorem " + code(LGS, 20, "exists_lineTerm_localDatum") + " there is a number γ with " + code(LGS, 22, "‖γ‖ ^ 2 = (Nat.card h.ResidueRing : ℝ)⁻¹") + ": the square of the length of γ is one divided by the number of elements of the residue ring (in the statement: |γ|² = vol(ϖ𝒪)). That is exactly the behaviour of a normalised <b>Gauss sum</b>. For a character χ modulo a prime <i>p</i>, <i>g</i>(χ) = Σ<sub><i>a</i></sub> χ(<i>a</i>) e<sup>2π<i>ia</i>/<i>p</i></sup> (standard) has length √<i>p</i> if χ is not trivial, so |<i>g</i>/<i>p</i>|² = 1/<i>p</i>. This is my reading of why it is called a Gauss sum here; I did not follow the proof.")
        + P("Rekenvoorbeelden (door mij uitgerekend, afgerond op 4 decimalen): <i>p</i> = 7, χ van orde 6 (<i>j</i> = 1): <i>g</i> ≈ −2,4401 + 1,0226<i>i</i>, |<i>g</i>|² = 7. <i>p</i> = 7, χ kwadratisch (<i>j</i> = 3): <i>g</i> = <i>i</i>√7 ≈ 2,6458<i>i</i>. <i>p</i> = 23, χ kwadratisch (<i>j</i> = 11): <i>g</i> = <i>i</i>√23 ≈ 4,7958<i>i</i>, en dat is het Legendre-symbool dat in 9.3 het geslacht van discriminant −23 beschreef. Het triviale karakter (<i>j</i> = 0) geeft −1, lengte 1: geen √<i>p</i>. Of het triviale karakter in de Lean-definitie van 'tame' valt, weet ik niet; dit voorbeeld laat zien waarom dat geval anders is. Probeer zelf:",
            "Worked examples (computed by me, rounded to 4 decimals): <i>p</i> = 7, χ of order 6 (<i>j</i> = 1): <i>g</i> ≈ −2.4401 + 1.0226<i>i</i>, |<i>g</i>|² = 7. <i>p</i> = 7, χ quadratic (<i>j</i> = 3): <i>g</i> = <i>i</i>√7 ≈ 2.6458<i>i</i>. <i>p</i> = 23, χ quadratic (<i>j</i> = 11): <i>g</i> = <i>i</i>√23 ≈ 4.7958<i>i</i>, and that is the Legendre symbol that described the genus of discriminant −23 in 9.3. The trivial character (<i>j</i> = 0) gives −1, length 1: no √<i>p</i>. Whether the trivial character falls under 'tame' in the Lean definition I do not know; this example shows why that case is different. Try for yourself:")
        + """<div class="figure"><div class="controls"><label><i>p</i> <select id="gp" onchange="gs()"><option>5</option><option selected>7</option><option>11</option><option>13</option><option>17</option><option>19</option><option>23</option><option>29</option><option>31</option></select></label>
<label><i>j</i> <input id="gj" type="number" value="1" min="0" max="29" style="width:5em" oninput="gs()"></label></div>
<div id="gout"></div></div>"""
        + P("Hier is <i>j</i> de index van het karakter: χ<sub><i>j</i></sub>(<i>g</i><sup><i>k</i></sup>) = e<sup>2π<i>ijk</i>/(<i>p</i>−1)</sup> voor een primitieve wortel <i>g</i> modulo <i>p</i> (de widget kiest de kleinste). Met <i>j</i> = (<i>p</i> − 1)/2 is het karakter kwadratisch.",
            "Here <i>j</i> is the index of the character: χ<sub><i>j</i></sub>(<i>g</i><sup><i>k</i></sup>) = e<sup>2π<i>ijk</i>/(<i>p</i>−1)</sup> for a primitive root <i>g</i> modulo <i>p</i> (the widget takes the smallest). With <i>j</i> = (<i>p</i> − 1)/2 the character is quadratic.")
        + src("Zelf gedaan: alle Gausssommen en de widget (in Node tegen Python vergeleken). Uit het bestand: de kop, de uitspraak, de gelijkheid voor |γ|². Standaard en niet bewezen: |<i>g</i>(χ)|² = <i>p</i> voor niet-triviale χ.",
              "Done by me: all Gauss sums and the widget (compared in Node against Python). From the file: the header, the statement, the equality for |γ|². Standard and not proved: |<i>g</i>(χ)|² = <i>p</i> for non-trivial χ."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat doet de truc van Rallis (verdubbeling)?", "What does Rallis' trick (doubling) do?", "b",
         [("hij verdubbelt de rang van de lift", "it doubles the rank of the lift"), ("hij zet twee kopieën van de ruimte in <i>S</i> ⊕ <i>S</i><sup>−</sup>, waar de formule van 9.3 op past, en de som wordt een som over grafieken", "it puts two copies of the space into <i>S</i> ⊕ <i>S</i><sup>−</sup>, where the formula of 9.3 applies, and the sum becomes a sum over graphs"), ("hij maakt de lift nul", "it makes the lift zero")]),
        ("Wat zegt |γ|² Π(<i>e</i>) = <i>C</i> Π(<i>e</i> + 1) over de grootte van γ?", "What does |γ|² Π(<i>e</i>) = <i>C</i> Π(<i>e</i> + 1) say about the size of γ?", "c",
         [("niets, want <i>C</i> is onbekend", "nothing, because <i>C</i> is unknown"), ("dat γ gelijk is aan 1", "that γ equals 1"), ("dat |γ|² tot op de vaste factor <i>C</i> een kwadraat van één L-waarde is (met een macht van de normen erbij)", "that |γ|² is, up to the fixed factor <i>C</i>, the square of a single L-value (with a power of the norms)")]),
        ("Wat is |<i>g</i>(χ)|² voor een niet-triviaal karakter χ modulo een priemgetal <i>p</i>?", "What is |<i>g</i>(χ)|² for a non-trivial character χ modulo a prime <i>p</i>?", "a",
         [("<i>p</i>", "<i>p</i>"), ("1", "1"), ("<i>p</i>²", "<i>p</i>²")])]))
    js = """function B(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
function primroot(p){var g,k,x,seen,ok;for(g=2;g<p;g++){x=1;seen={};ok=true;for(k=0;k<p-1;k++){if(seen[x]){ok=false;break;}seen[x]=1;x=(x*g)%p;}if(ok)return g;}return 1;}
function gauss(p,j){var g=primroot(p),re=0,im=0,k,a=1,t,u;for(k=0;k<p-1;k++){t=2*Math.PI*j*k/(p-1);u=2*Math.PI*a/p;
re+=Math.cos(t)*Math.cos(u)-Math.sin(t)*Math.sin(u);im+=Math.cos(t)*Math.sin(u)+Math.sin(t)*Math.cos(u);a=(a*g)%p;}return [re,im];}
function f4(x){var t=x.toFixed(4);return t==='-0.0000'?'0.0000':t;}
function gs(){var p=parseInt(document.getElementById('gp').value,10),j=parseInt(document.getElementById('gj').value,10);
if(isNaN(j)||j<0)j=0;if(j>p-2)j=p-2;var z=gauss(p,j),n2=z[0]*z[0]+z[1]*z[1],q=(p-1)%2===0&&j===(p-1)/2;
document.getElementById('gout').innerHTML='<table class="nice">'
+'<tr><td>g(\\u03c7)</td><td>'+f4(z[0])+' '+(z[1]<-0.00005?'\\u2212 ':'+ ')+Math.abs(z[1]).toFixed(4)+' i</td></tr>'
+'<tr><td>|g|\\u00b2</td><td>'+n2.toFixed(4)+'</td></tr>'
+'<tr><td>p</td><td>'+p+'</td></tr>'
+'<tr><td>|g/p|\\u00b2 \\u00b7 p</td><td>'+(n2/p).toFixed(4)+'</td></tr></table>'
+'<p class="caption">'+(j===0?B('Triviaal karakter: g = \\u22121, lengte 1, niet \\u221ap.','Trivial character: g = \\u22121, length 1, not \\u221ap.'):(q?B('Kwadratisch karakter: g\\u00b2 = \\u00b1p.','Quadratic character: g\\u00b2 = \\u00b1p.'):B('Niet-triviaal karakter: |g|\\u00b2 = p.','Non-trivial character: |g|\\u00b2 = p.')))+'</p>';}
document.addEventListener('DOMContentLoaded',gs);"""
    L["l9-4"] = page("9.4", "l9-3.html", "l9-5.html",
        ("Het inproduct van Rallis en de toren", "The Rallis inner product and the tower"),
        ("Het kwadraat van de norm van een thetalift komt uit L-waarden, en de constante term van een lift is de kleinere lift maal een verhouding van L-waarden.", "The squared norm of a theta lift comes out of L-values, and the constant term of a lift is the smaller lift times a ratio of L-values."),
        b, js, end=("Volgende: les 9.5", "Next: lesson 9.5"),
        status=status("Dit is standaardwiskunde op niveau C (alleen het idee), geen bewijs, en niet door een mens nagekeken. Door AI geschreven; de getallen heb ik zelf nagerekend, de Lean-bron heb ik als tekst gelezen zonder de bewijzen te volgen, en de artikelen die de bestandskoppen noemen (Rallis, Li, Liu, Wu, ...) heb ik niet gelezen. Deze les beweert niet dat de Riemann-hypothese bewezen is: het bewijs waar de cursus over gaat is een door Lean gecontroleerd, niet door referenten beoordeeld bewijs.",
                      "This is standard mathematics at level C (the idea only), not a proof, and not checked by a human. Written by AI; I recomputed the numbers myself, I read the Lean source as text without following the proofs, and I have not read the papers named in the file headers (Rallis, Li, Liu, Wu, ...). This lesson does not claim that the Riemann hypothesis is proved: the proof this course is about is a Lean-checked claimed proof that has not been refereed."))
    return L
