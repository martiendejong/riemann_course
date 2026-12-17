# -*- coding: utf-8 -*-
"""Lesson 8.2: from the inequality (*) to the one-sided bound for the prime error, followed line by line.
Source (pinned commit 72fead1, read by me as text): New/Main.lean lines 117-121 (star_inequality, statement only) and
147-167 (eventually_primeError_le_rpow, the proof followed line by line); New/Data/DataExist.lean 47-51 (exists_data,
statement); New/Endgame/PrimeError.lean 23-39, 50-52, 58-61, 66-69 (definitions and statements); Lib/Analytic/Landau/PolarLandau.lean
31-33 (IsPolar docstring); New/Endgame/OneSidedCriterion.lean 69-75 and two comment lines of its proof (window lemma);
New/Endgame/ShortAndEnough.lean 42, 84-112 (remainder, remainder_eq and its proof structure); New/Data/AdmissibleData.lean
(Data.scale, budget, primeSum); New/Data/Magnitudes.lean (HasLogBound). The proofs of exists_data, isPolar_primeError, the
window lemma and of star_inequality are NOT followed here; the simp/grind/bound calls are not unravelled. The two widgets
are my own recomputations (an algebraic identity, and the exponent bookkeeping of the comment at Main.lean line 166).
Nothing was built."""
import html


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    def pre(s):
        return '<pre>' + html.escape(s.strip("\n"), quote=False) + '</pre>'

    def lk(path, a, b, label=None):
        lab = label or ("%s, %d-%d" % (path.split("/")[-1], a, b))
        return '<a href="%s%s#L%d-L%d">%s</a>' % (GH, path, a, b, lab)

    status = ('<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>'
              + P("Dit is geen bewijs van de Riemann-hypothese. De les is door AI geschreven en door geen wiskundige of Lean-kenner gelezen. Ik heb de gepinde bron (lsernau/grh-lean, commit <code>72fead1</code>) als tekst gelezen; er is niets gebouwd of gecompileerd. De aangehaalde Lean-regels staan letterlijk in de bron, de uitleg is mijn lezing. Waar ik een stap niet heb gevolgd, staat dat er ronduit bij (&lsquo;Dit heb ik niet gevolgd&rsquo;).",
                  "This is not a proof of the Riemann hypothesis. The lesson was written by AI and has not been read by any mathematician or Lean expert. I read the pinned source (lsernau/grh-lean, commit <code>72fead1</code>) as text; nothing was built or compiled. The quoted Lean lines stand verbatim in the source, the explanation is my reading. Where I did not follow a step, it says so plainly (&lsquo;I did not follow this&rsquo;).")
              + '</div>')
    MAIN = "New/Main.lean"
    PE = "New/Endgame/PrimeError.lean"
    SE = "New/Endgame/ShortAndEnough.lean"

    b = ""

    # ------------------------------------------------------------ 1
    b += subject(1, "Waar we zijn, en wat deze les doet", "Where we are, and what this lesson does",
        P("<a href=\"l3-9.html\">Les 3.9</a> vertelde deze stap na aan de hand van de uitspraken en de toelichting. Deze les doet het andere: ze loopt het <b>bewijs</b> van het lemma door, regel voor regel, in de volgorde waarin het in de bron staat. Het lemma is de brug tussen de hoofdongelijkheid (⋆) (<a href=\"l3-2.html\">les 3.2</a>, bewezen in <a href=\"l3-10.html\">les 3.10</a>) en het criterium van <a href=\"l1-3.html\">les 1.3</a>, dat een bovengrens voor de priemfout nodig heeft.",
          "<a href=\"l3-9.html\">Lesson 3.9</a> retold this step from the statements and the commentary. This lesson does the other thing: it walks through the <b>proof</b> of the lemma, line by line, in the order in which it stands in the source. The lemma is the bridge between the main inequality (⋆) (<a href=\"l3-2.html\">lesson 3.2</a>, proved in <a href=\"l3-10.html\">lesson 3.10</a>) and the criterion of <a href=\"l1-3.html\">lesson 1.3</a>, which needs an upper bound for the prime error.")
        + pre("""
/-- One-sided bound: for parameters N₀, d as in `Parameters` and 0 < ε < 1/100, the remainder
R_{N₀}(x) (`primeError`) is at most x^{8ε − 1/2} for all large x. -/
lemma eventually_primeError_le_rpow (P : Parameters) {ε : ℝ} (h : 0 < ε / 6 ∧ ε < 1 / 100) :
    ∀ᶠ x in atTop, primeError P.d P.N₀ x ≤ x ^ (8 * ε + 2⁻¹ - 1) := by
""")
        + P("In woorden: kies een kleine <i>ε</i> (positief, onder 1/100). Dan is voor alle voldoende grote <i>x</i> de priemfout <i>R</i><sub><i>N</i>₀</sub>(<i>x</i>) hoogstens <i>x</i><sup>8<i>ε</i> − ½</sup>. Dat is precies de grens <i>x</i><sup><i>β</i>−1</sup> uit het criterium, met <i>β</i> = 8<i>ε</i> + ½ (zo gebruikt <a href=\"l3-11.html\">les 3.11</a> hem).",
            "In words: pick a small <i>ε</i> (positive, below 1/100). Then for all sufficiently large <i>x</i> the prime error <i>R</i><sub><i>N</i>₀</sub>(<i>x</i>) is at most <i>x</i><sup>8<i>ε</i> − ½</sup>. That is exactly the bound <i>x</i><sup><i>β</i>−1</sup> from the criterion, with <i>β</i> = 8<i>ε</i> + ½ (this is how <a href=\"l3-11.html\">lesson 3.11</a> uses it).")
        + P("Het bewijs is zeventien regels (Main.lean 151 tot 167) en bestaat uit vier bewegingen. (i) Haal twee dingen uit de gereedschapskist: gegevens <i>D</i> bij elke grote <i>x</i>, en een goed punt <i>u</i> in een venster. (ii) Verschuif de tweede schaal <i>x</i>₁ naar dat punt: een nieuw pakket <i>D′</i>. (iii) Schrijf de gewenste priemfout als een stuk dat (⋆) begrenst plus een storend stuk. (iv) Begrens beide en vergelijk de groottes. De secties hieronder volgen die vier bewegingen.",
            "The proof is seventeen lines (Main.lean 151 to 167) and consists of four moves. (i) Take two things from the toolbox: data <i>D</i> at every large <i>x</i>, and a good point <i>u</i> in a window. (ii) Move the second scale <i>x</i>₁ to that point: a new package <i>D′</i>. (iii) Write the wanted prime error as a piece that (⋆) bounds plus a disturbing piece. (iv) Bound both and compare sizes. The sections below follow those four moves.")
        + src(lk(MAIN, 147, 167, "New/Main.lean, regels 147 tot 167") + " · letterlijk aangehaald, zelf gelezen",
              lk(MAIN, 147, 167, "New/Main.lean, lines 147 to 167") + " · quoted verbatim, read by me"))

    # ------------------------------------------------------------ 2
    b += subject(2, "Wat er binnenkomt: (⋆), als zwarte doos", "What comes in: (⋆), as a black box",
        P("Het lemma gebruikt (⋆) in één regel (stap 164 hieronder). Daarom eerst de uitspraak, en wat de woorden erin zijn:",
          "The lemma uses (⋆) in one line (step 164 below). So first the statement, and what its words are:")
        + pre("""
/-- The main inequality for admissible data D: m·rem ≤ (log b)²·𝓑, where rem is the remainder
`Data.remainder` and 𝓑 = f·a·(log b)³ is `Data.budget`.

The inequality (⋆): upper bound for weighted non-split primes. -/
lemma star_inequality {P} {D : Data P} : D.m * D.remainder ≤ D.logB ^ 2 * D.budget :=
""")
        + pre("""
noncomputable def Data.remainder := ∑ τ ∈ D.tops, (D.primeSum D.a τ - D.mainAsk)
""")
        + pre("""
abbrev budget := D.f * D.a * D.logB ^ 3
""")
        + '<ul><li>' + N("<code>D : Data P</code> is een pakket toelaatbare gegevens (<a href=\"l3-1.html\">les 3.1</a>): schalen <i>x</i>, <i>x</i>₁, <i>b</i>, een aantal liften <i>m</i> (ongeveer √<i>x</i>), een orde <i>a</i>, en twee verzamelingen plaatsen, de <b>toppen</b> (<code>D.tops</code>) en de <b>dikke plaatsen</b> (<code>D.thick</code>).",
                       "<code>D : Data P</code> is a package of admissible data (<a href=\"l3-1.html\">lesson 3.1</a>): scales <i>x</i>, <i>x</i>₁, <i>b</i>, a number of lifts <i>m</i> (about √<i>x</i>), an order <i>a</i>, and two sets of places, the <b>tops</b> (<code>D.tops</code>) and the <b>thick places</b> (<code>D.thick</code>).") + '</li><li>'
        + N("<code>D.remainder</code> is de som, over de toppen <i>τ</i>, van (de priemsom <code>primeSum a τ</code> min zijn verwachte waarde <code>mainAsk</code>). Het is dus een <b>afwijking van de verwachting</b>, zoals een priemfout.",
            "<code>D.remainder</code> is the sum, over the tops <i>τ</i>, of (the prime sum <code>primeSum a τ</code> minus its expected value <code>mainAsk</code>). So it is a <b>deviation from expectation</b>, like a prime error.") + '</li><li>'
        + N("<code>D.budget</code> is <i>f</i> · <i>a</i> · (log <i>b</i>)³, met <i>f</i> het aantal oneindige plaatsen van het getallenlichaam <i>E</i>.",
            "<code>D.budget</code> is <i>f</i> · <i>a</i> · (log <i>b</i>)³, with <i>f</i> the number of infinite places of the number field <i>E</i>.") + '</li></ul>'
        + P("Hoe (⋆) zelf uit de stellingen A, B en C volgt, heb ik in <a href=\"l3-10.html\">les 3.10</a> regel voor regel gevolgd, met A, B en C als zwarte dozen (lessen <a href=\"l7-3.html\">7.3</a> tot <a href=\"l7-6.html\">7.6</a> en <a href=\"l7-1.html\">7.1</a>, <a href=\"l7-2.html\">7.2</a>). Hier gebruik ik alleen de uitspraak. <b>Dit heb ik hier niet opnieuw gevolgd.</b>",
            "How (⋆) itself follows from theorems A, B and C I followed line by line in <a href=\"l3-10.html\">lesson 3.10</a>, with A, B and C as black boxes (lessons <a href=\"l7-3.html\">7.3</a> to <a href=\"l7-6.html\">7.6</a> and <a href=\"l7-1.html\">7.1</a>, <a href=\"l7-2.html\">7.2</a>). Here I only use the statement. <b>I did not follow it again here.</b>", "caption")
        + src(lk(MAIN, 117, 121) + " · " + lk(SE, 42, 42) + " · " + lk("New/Data/AdmissibleData.lean", 141, 143) + " · letterlijk aangehaald",
              lk(MAIN, 117, 121) + " · " + lk(SE, 42, 42) + " · " + lk("New/Data/AdmissibleData.lean", 141, 143) + " · quoted verbatim"))

    # ------------------------------------------------------------ 3
    b += subject(3, "Wat de priemfout is", "What the prime error is",
        P("Het doel van het lemma is een grens voor <code>primeError</code>. Zo is die in de bron gedefinieerd:",
          "The goal of the lemma is a bound for <code>primeError</code>. This is how the source defines it:")
        + pre("""
def lambdaClass ν := @residueClass M 1 ν * (1 - chiK d ν)
""")
        + pre("""
def lambdaSum r y := (∑ k ∈ Icc 1 ⌊y⌋₊, lambdaClass d M k / k * k ^ r) / y ^ r
""")
        + pre("""
def primeError [NeZero M]
    x := lambdaSum d M 0 x - lambdaSum d M 1 x - x.log / φ M - (logDerivMean d M 1).re
""")
        + P("Lees het van boven naar beneden. <code>lambdaClass</code> geeft elk getal <i>ν</i> een gewicht λ(<i>ν</i>) = Λ(<i>ν</i>)(1 − (<i>ν</i>/<i>d</i>)), alleen voor <i>ν</i> ≡ 1 modulo <i>M</i> (en 0 voor de rest). Dat is het gewicht uit <a href=\"l1-3.html\">les 1.3</a>: splitsende priemgetallen krijgen 0. <code>lambdaSum</code> met <i>r</i> = 0 is de som van λ(<i>ν</i>)/<i>ν</i> tot <i>y</i>, met <i>r</i> = 1 is het (1/<i>y</i>) maal de som van λ(<i>ν</i>) (zo staat het in de docstring, regels 27 en 28). Dus de priemfout is, in de docstring van regel 36 en 37:",
            "Read it from top to bottom. <code>lambdaClass</code> gives every number <i>ν</i> a weight λ(<i>ν</i>) = Λ(<i>ν</i>)(1 − (<i>ν</i>/<i>d</i>)), only for <i>ν</i> ≡ 1 modulo <i>M</i> (and 0 for the rest). That is the weight from <a href=\"l1-3.html\">lesson 1.3</a>: splitting primes get 0. <code>lambdaSum</code> with <i>r</i> = 0 is the sum of λ(<i>ν</i>)/<i>ν</i> up to <i>y</i>, with <i>r</i> = 1 it is (1/<i>y</i>) times the sum of λ(<i>ν</i>) (so it says in the docstring, lines 27 and 28). So the prime error is, in the docstring of lines 36 and 37:")
        + '<p style="text-align:center"><i>R</i><sub><i>M</i></sub>(<i>x</i>) = ∑<sub><i>ν</i>≤<i>x</i></sub> λ(<i>ν</i>)(1/<i>ν</i> − 1/<i>x</i>) − log <i>x</i> / φ(<i>M</i>) − Re <code>logDerivMean</code>(1)</p>'
        + P("De som is wat er is, de laatste twee termen zijn wat je verwacht (een logaritme en een constante uit de logaritmische afgeleide van L-functies). De fout is het verschil. Twee waarden van <i>M</i> komen in het bewijs voor: <i>M</i> = <i>N</i>₀ (alleen <i>ν</i> ≡ 1 mod <i>N</i>₀ telt) en <i>M</i> = 1 (alles telt). De constante <code>logDerivMean</code> heb ik niet nagelopen.",
            "The sum is what is there, the last two terms are what you expect (a logarithm and a constant from the logarithmic derivative of L-functions). The error is the difference. Two values of <i>M</i> occur in the proof: <i>M</i> = <i>N</i>₀ (only <i>ν</i> ≡ 1 mod <i>N</i>₀ counts) and <i>M</i> = 1 (everything counts). The constant <code>logDerivMean</code> I have not followed.")
        + src(lk(PE, 23, 39) + " · letterlijk aangehaald; de docstrings staan op regel 27 tot 28 en 36 tot 37", lk(PE, 23, 39) + " · quoted verbatim; the docstrings are at lines 27 to 28 and 36 to 37"))

    # ------------------------------------------------------------ 4
    b += subject(4, "Regels 151 tot 154: twee uitspraken voor grote x", "Lines 151 to 154: two statements for large x",
        pre("""
  filter_upwards [h.elim (exists_data P), tendsto_log_atTop.const_mul_atTop (r := 1e6) (by bound)
    ((isPolar_primeError PrimeSevenModEight.mod_eight (P.coprime_N₁_d
    0).coprime_mul_right).exists_window_sub_mul_le (isPolar_primeError PrimeSevenModEight.mod_eight
    P.d.coprime_one_left))] with x ⟨D, _, _, l, e, H'⟩ W
""")
        + P("De uitspraak van het lemma is &lsquo;voor alle grote <i>x</i>&rsquo; (<code>∀ᶠ x in atTop</code>). <code>filter_upwards</code> werkt zo: je geeft een lijst uitspraken die elk voor alle grote <i>x</i> gelden; Lean zoekt een grens waarachter ze <b>allemaal</b> gelden, en het bewijs gaat verder voor zulke <i>x</i>, met de losse feiten uit de uitspraken. Hier zijn het er twee, in de lijst tussen de vierkante haken. De namen na <code>with</code> (<code>x</code>, <code>D</code>, <code>l</code>, <code>e</code>, <code>H'</code>, <code>W</code>) zijn de feiten die daaruit komen.",
            "The statement of the lemma is &lsquo;for all large <i>x</i>&rsquo; (<code>∀ᶠ x in atTop</code>). <code>filter_upwards</code> works like this: you give a list of statements that each hold for all large <i>x</i>; Lean finds a bound beyond which they <b>all</b> hold, and the proof continues for such <i>x</i>, with the loose facts from the statements. Here there are two, in the list between the square brackets. The names after <code>with</code> (<code>x</code>, <code>D</code>, <code>l</code>, <code>e</code>, <code>H'</code>, <code>W</code>) are the facts that come out of them.")
        + '<h3>' + N("Eerste uitspraak: <code>h.elim (exists_data P)</code>", "First statement: <code>h.elim (exists_data P)</code>") + '</h3>'
        + P("<code>h</code> is de aanname <code>0 &lt; ε / 6 ∧ ε &lt; 1 / 100</code>; <code>h.elim</code> geeft de twee delen door aan <code>exists_data</code>, dat precies die twee eisen heeft. Dit is de uitspraak:",
            "<code>h</code> is the assumption <code>0 &lt; ε / 6 ∧ ε &lt; 1 / 100</code>; <code>h.elim</code> passes the two parts to <code>exists_data</code>, which has exactly those two requirements. This is the statement:")
        + pre("""
/-- Let 0 < ε < 1/100. For all large x there are admissible data with scale x, log x₁ = x^{ε/6}
≥ (10⁶ log x)², log log b = ε log x, and at least 3^c 2^s / log b thick places. -/
lemma exists_data P {ε : ℝ} (e0 : 0 < ε / 6) (e1 : ε < 1 / 100) : ∀ᶠ x in atTop, ∃ D : Data P,
    D.x = x ∧ log D.x₁ = x ^ (ε / 6) ∧ (1e6 * log x) ^ 2 ≤ log D.x₁ ∧
    log (log D.b) = ε * log x ∧ towerDeg D.s / log D.b ≤ #D.thick := by
""")
        + P("Het patroon <code>⟨D, _, _, l, e, H'⟩</code> pakt dat uit: <code>D</code> is het pakket; de eerste twee <code>_</code> zijn <code>D.x = x</code> en <code>log D.x₁ = x^(ε/6)</code> (daarna niet meer nodig); <code>l</code> is <code>(1e6 log x)² ≤ log D.x₁</code>; <code>e</code> is <code>log log D.b = ε log x</code>, dus log <i>b</i> = <i>x</i><sup><i>ε</i></sup>; en <code>H'</code> is <code>towerDeg D.s / log D.b ≤ #D.thick</code>: er zijn minstens (aantal toppen) / log <i>b</i> dikke plaatsen (het aantal toppen is <code>towerDeg D.s</code>, zie sectie 6).",
            "The pattern <code>⟨D, _, _, l, e, H'⟩</code> unpacks it: <code>D</code> is the package; the first two <code>_</code> are <code>D.x = x</code> and <code>log D.x₁ = x^(ε/6)</code> (not needed afterwards); <code>l</code> is <code>(1e6 log x)² ≤ log D.x₁</code>; <code>e</code> is <code>log log D.b = ε log x</code>, so log <i>b</i> = <i>x</i><sup><i>ε</i></sup>; and <code>H'</code> is <code>towerDeg D.s / log D.b ≤ #D.thick</code>: there are at least (number of tops) / log <i>b</i> thick places (the number of tops is <code>towerDeg D.s</code>, see section 6).")
        + P("<b>Zwarte doos.</b> Het bewijs van <code>exists_data</code> (DataExist.lean, regels 52 tot 108) heb ik niet gevolgd. Ik zie dat het bestand een Behrend-constructie bevat (<code>exists_three_term_free</code>) en een duiventilprincipe in een klassengroep (<code>exists_mul_principal</code>), en dat de kop van het bestand ze &lsquo;inputs&rsquo; noemt. Dit lemma is de enige plek waar het bestaan van de gegevens wordt aangetoond; alles hieronder neemt het aan.",
            "<b>Black box.</b> The proof of <code>exists_data</code> (DataExist.lean, lines 52 to 108) I did not follow. I see that the file contains a Behrend construction (<code>exists_three_term_free</code>) and a pigeonhole principle in a class group (<code>exists_mul_principal</code>), and that the file header calls them &lsquo;inputs&rsquo;. This lemma is the only place where the existence of the data is shown; everything below assumes it.")
        + '<h3>' + N("Tweede uitspraak: het venster", "Second statement: the window") + '</h3>'
        + P("Het tweede element van de lijst is een samenstel van drie stukken. Eerst het lemma dat het venster geeft:",
            "The second element of the list is a composition of three pieces. First the lemma that gives the window:")
        + pre("""
/-- If E and E' are polar (`IsPolar`), then for all large t and every X in [0, e^t] there is u in
[t, t²] with E(u) − X E'(u) ≤ e^{−t}.

A good second scale in every long window. -/
lemma IsPolar.exists_window_sub_mul_le {E r E' r'} (h : IsPolar E r) (h' :
  IsPolar E' r') : ∀ᶠ t in atTop, ∀ X ∈ Icc 0
  t.exp, ∃ u ∈ Icc t (t ^ 2), E u - X * E' u ≤ (-t).exp := (h.eventually_moment_le.and
""")
        + P("Het zegt: als twee functies <i>E</i> en <i>E′</i> &lsquo;polair&rsquo; zijn, dan is er bij elke grote <i>t</i> en elke <i>X</i> tussen 0 en e<sup><i>t</i></sup> een punt <i>u</i> in [<i>t</i>, <i>t</i>²] waar <i>E</i>(<i>u</i>) − <i>X</i> · <i>E′</i>(<i>u</i>) hoogstens e<sup>−<i>t</i></sup> is. Polair betekent (docstring van <code>IsPolar</code>, PolarLandau.lean 31 tot 33): <i>E</i> is meetbaar, hoogstens van de orde e<sup><i>v</i></sup>, en zijn Laplace-transformatie ∫ <i>E</i>(<i>v</i>) e<sup>(1−<i>s</i>)<i>v</i></sup> d<i>v</i> zet zich voort tot een meromorfe functie die rechts van Re <i>s</i> = 1 geen pool heeft en daarbuiten hoogstens enkelvoudige polen.",
            "It says: if two functions <i>E</i> and <i>E′</i> are &lsquo;polar&rsquo;, then for every large <i>t</i> and every <i>X</i> between 0 and e<sup><i>t</i></sup> there is a point <i>u</i> in [<i>t</i>, <i>t</i>²] where <i>E</i>(<i>u</i>) − <i>X</i> · <i>E′</i>(<i>u</i>) is at most e<sup>−<i>t</i></sup>. Polar means (docstring of <code>IsPolar</code>, PolarLandau.lean 31 to 33): <i>E</i> is measurable, at most of order e<sup><i>v</i></sup>, and its Laplace transform ∫ <i>E</i>(<i>v</i>) e<sup>(1−<i>s</i>)<i>v</i></sup> d<i>v</i> continues to a meromorphic function with no pole at or right of Re <i>s</i> = 1 and at most simple poles elsewhere.")
        + P("Dan de bewering dat onze twee priemfouten polair zijn:",
            "Then the claim that our two prime errors are polar:")
        + pre("""
lemma isPolar_primeError (hd : d % 8 = 7) (h : M.Coprime d) : IsPolar (primeError d M ·.exp) fun s ↦
""")
        + P("Dat is <i>v</i> ↦ <i>R</i><sub><i>M</i></sub>(e<sup><i>v</i></sup>), voor een priemgetal <i>d</i> ≡ 7 mod 8 dat deelt met <i>M</i> niets gemeen heeft. De docstring (PrimeError.lean 66 tot 68) zegt dat de residu&#235;n in <i>s</i> de ordes van nulpunten van de L-functies zijn (gedeeld door φ(<i>M</i>) s(1 − s)). Hier komen de <b>nulpunten</b> het bewijs binnen: een nulpunt van een L-functie is een pool van de transformatie van de priemfout. De hypothese <code>hd</code> wordt geleverd door <code>PrimeSevenModEight.mod_eight</code> (<code>d % 8 = 7</code>, QuadField.lean regel 40). <code>P.coprime_N₁_d 0</code> zegt dat <i>N</i>₁ en <i>d</i> deelvreemd zijn; <code>.coprime_mul_right</code> haalt daar, mijn lezing, de deelvreemdheid van <i>N</i>₀ en <i>d</i> uit, want <i>N</i>₁ = <i>N</i>₀ · <code>towerDeg</code> (Different.lean regel 44). Voor <i>M</i> = 1 is <code>P.d.coprime_one_left</code> genoeg.",
            "That is <i>v</i> ↦ <i>R</i><sub><i>M</i></sub>(e<sup><i>v</i></sup>), for a prime <i>d</i> ≡ 7 mod 8 that shares nothing with <i>M</i>. The docstring (PrimeError.lean 66 to 68) says the residues at <i>s</i> are the orders of zeros of the L-functions (divided by φ(<i>M</i>) s(1 − s)). This is where the <b>zeros</b> enter the proof: a zero of an L-function is a pole of the transform of the prime error. The hypothesis <code>hd</code> is supplied by <code>PrimeSevenModEight.mod_eight</code> (<code>d % 8 = 7</code>, QuadField.lean line 40). <code>P.coprime_N₁_d 0</code> says <i>N</i>₁ and <i>d</i> are coprime; <code>.coprime_mul_right</code> extracts from it, my reading, the coprimality of <i>N</i>₀ and <i>d</i>, since <i>N</i>₁ = <i>N</i>₀ · <code>towerDeg</code> (Different.lean line 44). For <i>M</i> = 1, <code>P.d.coprime_one_left</code> is enough.")
        + P("Zo wordt <i>E</i> = <i>v</i> ↦ <i>R</i><sub><i>N</i>₀</sub>(e<sup><i>v</i></sup>) en <i>E′</i> = <i>v</i> ↦ <i>R</i><sub>1</sub>(e<sup><i>v</i></sup>). Het laatste stuk, <code>tendsto_log_atTop.const_mul_atTop (r := 1e6) (by bound)</code>, zet &lsquo;voor grote <i>t</i>&rsquo; om in &lsquo;voor grote <i>x</i>&rsquo;: <i>t</i> = 10⁶ · log <i>x</i> gaat naar oneindig als <i>x</i> dat doet (<code>by bound</code> toont 0 &lt; 10⁶). Dat verklaart de 10⁶ die hieronder terugkomt.",
            "So <i>E</i> = <i>v</i> ↦ <i>R</i><sub><i>N</i>₀</sub>(e<sup><i>v</i></sup>) and <i>E′</i> = <i>v</i> ↦ <i>R</i><sub>1</sub>(e<sup><i>v</i></sup>). The last piece, <code>tendsto_log_atTop.const_mul_atTop (r := 1e6) (by bound)</code>, turns &lsquo;for large <i>t</i>&rsquo; into &lsquo;for large <i>x</i>&rsquo;: <i>t</i> = 10⁶ · log <i>x</i> goes to infinity when <i>x</i> does (<code>by bound</code> shows 0 &lt; 10⁶). That explains the 10⁶ that comes back below.")
        + P("<b>Zwarte dozen.</b> (a) <code>isPolar_primeError</code>: bewijs (PrimeError.lean 72 tot 111) niet gevolgd; het is een lange analytische rekening met Laplace-transformaties. (b) <code>exists_window_sub_mul_le</code>: bewijs (OneSidedCriterion.lean 75 tot 99) niet gevolgd. Ik heb alleen de twee commentaarregels erin gelezen, die het idee geven: <code>-- `E - X E' - e^{-t}` plus two exponentials, which dominate outside the window, is `≥ 0`</code> en <code>-- but in the mean with `k ≈ t²/9` three terms are each at most a third of the negative one</code>. Mijn lezing daarvan: als er geen punt in het venster was, zou een gewogen gemiddelde met de macht <i>v</i><sup><i>k</i></sup> tegelijk niet-negatief en negatief moeten zijn. Dat is een vermoeden over het idee, niet iets wat ik heb nagerekend. Het hulplemma <code>IsPolar.eventually_moment_le</code> (regels 41 tot 67) heb ik evenmin gevolgd.",
            "<b>Black boxes.</b> (a) <code>isPolar_primeError</code>: proof (PrimeError.lean 72 to 111) not followed; it is a long analytic calculation with Laplace transforms. (b) <code>exists_window_sub_mul_le</code>: proof (OneSidedCriterion.lean 75 to 99) not followed. I only read the two comment lines in it, which give the idea: <code>-- `E - X E' - e^{-t}` plus two exponentials, which dominate outside the window, is `≥ 0`</code> and <code>-- but in the mean with `k ≈ t²/9` three terms are each at most a third of the negative one</code>. My reading of those: if there were no point in the window, a weighted average with the power <i>v</i><sup><i>k</i></sup> would have to be non-negative and negative at once. That is a guess about the idea, not something I checked. The helper lemma <code>IsPolar.eventually_moment_le</code> (lines 41 to 67) I did not follow either.")
        + src(lk(MAIN, 151, 154) + " · " + lk("New/Data/DataExist.lean", 47, 51) + " · " + lk("New/Endgame/OneSidedCriterion.lean", 69, 75) + " · " + lk("Lib/Analytic/Landau/PolarLandau.lean", 31, 36) + " · " + lk(PE, 66, 69) + " · letterlijk aangehaald, zelf gelezen",
              lk(MAIN, 151, 154) + " · " + lk("New/Data/DataExist.lean", 47, 51) + " · " + lk("New/Endgame/OneSidedCriterion.lean", 69, 75) + " · " + lk("Lib/Analytic/Landau/PolarLandau.lean", 31, 36) + " · " + lk(PE, 66, 69) + " · quoted verbatim, read by me"))

    # ------------------------------------------------------------ 5
    b += subject(5, "Regels 155 en 156: opruimen en afschermen", "Lines 155 and 156: tidying up and bookkeeping",
        pre("""
  subst x; simp only [log_exp, Set.mem_preimage, ← exp_mul] at *
  obtain := D.hasLogLower_of_le H', D.scale
""")
        + P("Regel 155 is huishouden. <code>subst x</code> vervangt <i>x</i> overal door <code>D.x</code>, met het (naamloze) feit <code>D.x = x</code> uit sectie 4. <code>simp only [log_exp, Set.mem_preimage, ← exp_mul] at *</code> herschrijft alle feiten: log (e<sup><i>a</i></sup>) wordt <i>a</i>, de &lsquo;voor grote <i>x</i>&rsquo;-vorm van het venster <code>W</code> wordt uitgepakt tot een gewone uitspraak over <i>t</i> = 10⁶ · log <i>x</i>, en machten van e<sup><i>a</i></sup> worden e<sup><i>a</i>·<i>b</i></sup>. Wat Lean er precies van maakt heb ik niet nagelopen; het is bedoeld om de volgende regels leesbaar te houden.",
            "Line 155 is housekeeping. <code>subst x</code> replaces <i>x</i> everywhere by <code>D.x</code>, using the (nameless) fact <code>D.x = x</code> from section 4. <code>simp only [log_exp, Set.mem_preimage, ← exp_mul] at *</code> rewrites all facts: log (e<sup><i>a</i></sup>) becomes <i>a</i>, the &lsquo;for large <i>x</i>&rsquo; form of the window <code>W</code> is unpacked to an ordinary statement about <i>t</i> = 10⁶ · log <i>x</i>, and powers of e<sup><i>a</i></sup> become e<sup><i>a</i>·<i>b</i></sup>. What exactly Lean makes of it I did not trace; it is meant to keep the next lines readable.")
        + P("Regel 156 legt twee feiten klaar voor later. Het tweede is <code>D.scale</code>, de vijf groottevoorwaarden van het pakket:",
            "Line 156 lays out two facts for later. The second is <code>D.scale</code>, the five size conditions of the package:")
        + pre("""
  scale : 1e12 * P.c ≤ log logB ∧ 100 * log logB ≤ logX ∧ 1e6 * logX ≤ logX₁ ∧ 1e6 * logX₁ ≤ logB ∧
    6 * log logX₁ ≤ log logB
""")
        + P("Samen zeggen ze, met het commentaar van Main.lean regel 90, dat <i>b</i> reusachtig is ten opzichte van <i>x</i>₁, en <i>x</i>₁ reusachtig ten opzichte van <i>x</i>: <code>log b ≪ x ≪ x₁ ≪ b</code>. Het eerste feit is <code>D.hasLogLower_of_le H'</code>. Daarvoor is een klein stukje gereedschap nodig, de <b>logaritmische groottecalculus</b>:",
            "Together they say, with the comment at Main.lean line 90, that <i>b</i> is gigantic compared with <i>x</i>₁, and <i>x</i>₁ gigantic compared with <i>x</i>: <code>log b ≪ x ≪ x₁ ≪ b</code>. The first fact is <code>D.hasLogLower_of_le H'</code>. That needs a small piece of tooling, the <b>logarithmic size calculus</b>:")
        + pre("""
/-- A bound on the size of the real F on a logarithmic scale: |F| ≤ exp(l) if u is true, and
exp(l) ≤ F if u is false. -/
class HasLogBound (D : Data P) (u : Bool) F (l :
  outParam ℝ) where out : ite u (|F| ≤ exp l) (exp l ≤ F)
""")
        + P("Een <code>HasLogBound</code> is een opgeslagen groottebewering: &lsquo;|<i>F</i>| ≤ e<sup><i>l</i></sup>&rsquo; (boven) of &lsquo;e<sup><i>l</i></sup> ≤ <i>F</i>&rsquo; (onder). Lean zoekt zulke beweringen voor sommen, producten en machten zelf op (Magnitudes.lean 61 tot 88) en vergelijkt dan twee grootheden met <code>le_of_hasLogBound</code> (regel 119 tot 121). Mijn lezing van regel 156: <code>H'</code> wordt omgezet in de bewering &lsquo;<code>#D.thick</code> is minstens ongeveer e<sup><i>l′</i></sup>&rsquo;, zodat het latere stappen als gegeven kunnen gebruiken (onder meer dat <code>#D.thick</code> niet nul is). <b>Dit heb ik niet in detail gevolgd</b>: de instantiezoektocht, de exponenten <i>l</i> en <i>l′</i>, en de bijpassende regels van de calculus.",
            "A <code>HasLogBound</code> is a stored size claim: &lsquo;|<i>F</i>| ≤ e<sup><i>l</i></sup>&rsquo; (upper) or &lsquo;e<sup><i>l</i></sup> ≤ <i>F</i>&rsquo; (lower). Lean searches for such claims for sums, products and powers itself (Magnitudes.lean 61 to 88) and then compares two quantities with <code>le_of_hasLogBound</code> (lines 119 to 121). My reading of line 156: <code>H'</code> is turned into the claim &lsquo;<code>#D.thick</code> is at least about e<sup><i>l′</i></sup>&rsquo;, so that later steps can use it as given (among other things that <code>#D.thick</code> is not zero). <b>I did not follow this in detail</b>: the instance search, the exponents <i>l</i> and <i>l′</i>, and the matching rules of the calculus.")
        + src(lk(MAIN, 155, 156) + " · " + lk("New/Data/AdmissibleData.lean", 29, 30) + " · " + lk("New/Data/Magnitudes.lean", 16, 19) + " · letterlijk aangehaald, zelf gelezen",
              lk(MAIN, 155, 156) + " · " + lk("New/Data/AdmissibleData.lean", 29, 30) + " · " + lk("New/Data/Magnitudes.lean", 16, 19) + " · quoted verbatim, read by me"))

    # ------------------------------------------------------------ 6
    b += subject(6, "Regel 157 en 158: het goede punt in het venster", "Lines 157 and 158: the good point in the window",
        pre("""
  -- move `log x₁` to a point `u` of the window where `R_{N₀} - (#tops / #thick) R₁ ≤ x ^ (-10⁶)`
  obtain ⟨u, ⟨a, b⟩, w⟩ := W (towerDeg D.s / #D.thick) ⟨by bound, D.le_of_hasLogBound⟩
""")
        + P("Hier wordt het venster <code>W</code> uit sectie 4 gebruikt, voor <i>X</i> = <code>towerDeg D.s / #D.thick</code>. Dat is het aantal toppen gedeeld door het aantal dikke plaatsen, want het aantal toppen is <code>towerDeg s</code>:",
            "Here the window <code>W</code> from section 4 is used, for <i>X</i> = <code>towerDeg D.s / #D.thick</code>. That is the number of tops divided by the number of thick places, because the number of tops is <code>towerDeg s</code>:")
        + pre("""
/-- Exactly N₁/N₀ = 3^c 2^s = `towerDeg` s infinite places of E, read as elements of (ℤ/N₁)^×,
are congruent to 1 modulo N₀. -/
lemma Parameters.card_placeClass_eq d : #{v | @placeClass P s P.N₀ d v = 1} = towerDeg
""")
        + P("<code>W</code> vraagt twee bewijzen dat <i>X</i> ∈ [0, e<sup><i>t</i></sup>]. De ondergrens 0 ≤ <i>X</i> is <code>by bound</code> (een quotient van niet-negatieve getallen). De bovengrens <i>X</i> ≤ e<sup><i>t</i></sup> is <code>D.le_of_hasLogBound</code>, dus de groottecalculus van sectie 5. Mijn schatting van waarom dat klopt: <i>X</i> ≤ <code>towerDeg</code> (er is minstens één dikke plaats), en Main.lean regel 97 zegt dat <code>towerDeg</code> ongeveer <i>x</i><sup>11</sup> (log <i>b</i>)<sup>1/5</sup> is, ver onder e<sup><i>t</i></sup> = <i>x</i><sup>10⁶</sup>. Het bewijs zelf heb ik niet gevolgd.",
            "<code>W</code> asks for two proofs that <i>X</i> ∈ [0, e<sup><i>t</i></sup>]. The lower bound 0 ≤ <i>X</i> is <code>by bound</code> (a quotient of non-negative numbers). The upper bound <i>X</i> ≤ e<sup><i>t</i></sup> is <code>D.le_of_hasLogBound</code>, so the size calculus of section 5. My estimate of why that holds: <i>X</i> ≤ <code>towerDeg</code> (there is at least one thick place), and Main.lean line 97 says <code>towerDeg</code> is about <i>x</i><sup>11</sup> (log <i>b</i>)<sup>1/5</sup>, far below e<sup><i>t</i></sup> = <i>x</i><sup>10⁶</sup>. The proof itself I did not follow.")
        + P("Wat <code>W</code> teruggeeft is een punt <i>u</i> met drie feiten: <code>a : t ≤ u</code>, <code>b : u ≤ t²</code> (het punt ligt in het venster) en <code>w</code>: <i>R</i><sub><i>N</i>₀</sub>(e<sup><i>u</i></sup>) − <i>X</i> · <i>R</i><sub>1</sub>(e<sup><i>u</i></sup>) ≤ e<sup>−<i>t</i></sup>, met <i>t</i> = 10⁶ · log <i>x</i>. Het commentaar noemt dit: <i>R</i><sub><i>N</i>₀</sub> − (#tops / #thick) <i>R</i>₁ ≤ <i>x</i><sup>−10⁶</sup>. Dit is de &lsquo;storende combinatie&rsquo; uit <a href=\"l3-9.html\">les 3.9</a>, stap 3, die hierdoor verdwijnt.",
            "What <code>W</code> returns is a point <i>u</i> with three facts: <code>a : t ≤ u</code>, <code>b : u ≤ t²</code> (the point lies in the window) and <code>w</code>: <i>R</i><sub><i>N</i>₀</sub>(e<sup><i>u</i></sup>) − <i>X</i> · <i>R</i><sub>1</sub>(e<sup><i>u</i></sup>) ≤ e<sup>−<i>t</i></sup>, with <i>t</i> = 10⁶ · log <i>x</i>. The comment calls this: <i>R</i><sub><i>N</i>₀</sub> − (#tops / #thick) <i>R</i>₁ ≤ <i>x</i><sup>−10⁶</sup>. This is the &lsquo;disturbing combination&rsquo; of <a href=\"l3-9.html\">lesson 3.9</a>, step 3, which disappears this way.")
        + src(lk(MAIN, 157, 158) + " · " + lk("New/Data/Different.lean", 173, 175) + " · letterlijk aangehaald, zelf gelezen", lk(MAIN, 157, 158) + " · " + lk("New/Data/Different.lean", 173, 175) + " · quoted verbatim, read by me"))

    # ------------------------------------------------------------ 7
    b += subject(7, "Regels 159 en 160: een nieuw pakket", "Lines 159 and 160: a new package",
        pre("""
  let D' := {D with logX₁ := u, scale := by grw [b, l] <;> grind}
  have := D'.hasLogLower_of_le H'
""")
        + P("<code>{D with logX₁ := u, ...}</code> maakt een nieuw pakket <i>D′</i>: alle velden zijn die van <i>D</i> (de dikke plaatsen, de priemgetallen <i>g</i>, <i>m</i>, <i>a</i>, <i>b</i> en zo voort), behalve de tweede schaal, die nu log <i>x</i>₁ = <i>u</i> is. Dit is het hart van de truc: de tweede schaal wordt <b>verschoven</b> naar het punt waar de storende combinatie klein is.",
            "<code>{D with logX₁ := u, ...}</code> makes a new package <i>D′</i>: all fields are those of <i>D</i> (the thick places, the primes <i>g</i>, <i>m</i>, <i>a</i>, <i>b</i> and so on), except the second scale, which is now log <i>x</i>₁ = <i>u</i>. This is the heart of the trick: the second scale is <b>moved</b> to the point where the disturbing combination is small.")
        + P("Alleen het veld <code>scale</code> noemt <i>x</i>₁, dus alleen dat moet opnieuw worden bewezen, en dat doet <code>by grw [b, l] &lt;;&gt; grind</code>. Mijn lezing: <code>b</code> (<i>u</i> ≤ <i>t</i>²) en <code>l</code> (<i>t</i>² ≤ log <i>x</i>₁ van het oude pakket) zeggen samen dat de nieuwe <i>x</i>₁ <b>kleiner</b> is dan de oude. De voorwaarden die <i>x</i>₁ van boven begrenzen (1e6 · logX₁ ≤ logB en 6 · log logX₁ ≤ log logB) volgen dan uit dezelfde voorwaarden voor het oude pakket, die sinds regel 156 in de context staan. De ondergrens 1e6 · logX ≤ <i>u</i> is feit <code>a</code> (<i>t</i> ≤ <i>u</i>). Dit verklaart ook waarom <code>exists_data</code> de ongelijkheid (10⁶ log <i>x</i>)² ≤ log <i>x</i>₁ eiste: het oude punt moet minstens zo groot zijn als het hele venster. <b>De aanroepen van <code>grw</code> en <code>grind</code> heb ik niet nagelopen</b>; de redenering is mijn reconstructie.",
            "Only the field <code>scale</code> mentions <i>x</i>₁, so only that has to be proved again, and <code>by grw [b, l] &lt;;&gt; grind</code> does it. My reading: <code>b</code> (<i>u</i> ≤ <i>t</i>²) and <code>l</code> (<i>t</i>² ≤ log <i>x</i>₁ of the old package) together say the new <i>x</i>₁ is <b>smaller</b> than the old one. The conditions that bound <i>x</i>₁ from above (1e6 · logX₁ ≤ logB and 6 · log logX₁ ≤ log logB) then follow from the same conditions for the old package, which have been in the context since line 156. The lower bound 1e6 · logX ≤ <i>u</i> is fact <code>a</code> (<i>t</i> ≤ <i>u</i>). That also explains why <code>exists_data</code> demanded the inequality (10⁶ log <i>x</i>)² ≤ log <i>x</i>₁: the old point must be at least as large as the whole window. <b>I did not trace the calls of <code>grw</code> and <code>grind</code></b>; the reasoning is my reconstruction.")
        + P("Regel 160 herhaalt regel 156, nu voor <i>D′</i>: de groottecalculus hangt aan het pakket, dus de bewering over <code>#D.thick</code> moet ook voor <i>D′</i> klaarliggen. De schaal <i>x</i>, de dikke plaatsen, de toppen, <i>m</i>, <i>a</i> en <i>b</i> zijn niet veranderd, alleen <i>x</i>₁.",
            "Line 160 repeats line 156, now for <i>D′</i>: the size calculus hangs on the package, so the claim about <code>#D.thick</code> must also be ready for <i>D′</i>. The scale <i>x</i>, the thick places, the tops, <i>m</i>, <i>a</i> and <i>b</i> have not changed, only <i>x</i>₁.")
        + src(lk(MAIN, 159, 160) + " · letterlijk aangehaald, zelf gelezen", lk(MAIN, 159, 160) + " · quoted verbatim, read by me"))

    # ------------------------------------------------------------ 8
    b += subject(8, "Regels 161 tot 163: de gewenste fout als twee stukken", "Lines 161 to 163: the wanted error as two pieces",
        pre("""
  calc primeError P.d P.N₀ D.x = D'.m * D'.remainder / D'.m / D'.a / #D.thick + (primeError P.d P.N₀
      D'.x₁ - towerDeg D.s / #D.thick * primeError P.d 1 D'.x₁) := by simp [remainder_eq, tops,
      card_placeClass_eq, field, HasLogBound.pos D', ne_of_gt]
""")
        + P("Dit is de eerste regel van de rekenreeks <code>calc</code>: een <b>gelijkheid</b>. Links staat wat we willen begrenzen, <i>R</i><sub><i>N</i>₀</sub>(<i>x</i>). Rechts staan twee stukken:",
            "This is the first line of the <code>calc</code> chain: an <b>equality</b>. On the left is what we want to bound, <i>R</i><sub><i>N</i>₀</sub>(<i>x</i>). On the right are two pieces:")
        + '<ol><li>' + N("<code>D'.m * D'.remainder / D'.m / D'.a / #D.thick</code>: de restterm van (⋆), gedeeld door <i>m</i>, <i>a</i> en het aantal dikke plaatsen. Hierop kan (⋆) worden losgelaten.",
                         "<code>D'.m * D'.remainder / D'.m / D'.a / #D.thick</code>: the remainder of (⋆), divided by <i>m</i>, <i>a</i> and the number of thick places. (⋆) can be applied to this.") + '</li><li>'
        + N("<code>(primeError … D'.x₁ - towerDeg D.s / #D.thick * primeError P.d 1 D'.x₁)</code>: de storende combinatie bij <i>x</i>₁, nu bij het punt <i>u</i>. Hierop kan het venster <code>w</code> worden losgelaten.",
            "<code>(primeError … D'.x₁ - towerDeg D.s / #D.thick * primeError P.d 1 D'.x₁)</code>: the disturbing combination at <i>x</i>₁, now at the point <i>u</i>. The window fact <code>w</code> can be applied to this.") + '</li></ol>'
        + P("Het bewijs is <code>simp [remainder_eq, tops, card_placeClass_eq, field, HasLogBound.pos D', ne_of_gt]</code>. De sleutel is <code>remainder_eq</code>, dat de restterm uitdrukt in priemfouten. Daarna is het algebra: de noemers <i>m</i>, <i>a</i> en <code>#D.thick</code> mogen niet nul zijn (dat geven <code>HasLogBound.pos D'</code> en <code>ne_of_gt</code>, uit de groottecalculus), en <code>card_placeClass_eq</code> vervangt het aantal toppen door <code>towerDeg D.s</code>. Probeer die algebra met getallen:",
            "The proof is <code>simp [remainder_eq, tops, card_placeClass_eq, field, HasLogBound.pos D', ne_of_gt]</code>. The key is <code>remainder_eq</code>, which expresses the remainder in prime errors. After that it is algebra: the denominators <i>m</i>, <i>a</i> and <code>#D.thick</code> must not be zero (that is given by <code>HasLogBound.pos D'</code> and <code>ne_of_gt</code>, from the size calculus), and <code>card_placeClass_eq</code> replaces the number of tops by <code>towerDeg D.s</code>. Try that algebra with numbers:")
        + """<div class="figure"><div class="controls">
        <label>R(x) <input id="g1" type="number" step="any" value="0.037" style="width:6em" oninput="idn()"></label>
        <label>R(x₁) <input id="g2" type="number" step="any" value="-0.012" style="width:6em" oninput="idn()"></label>
        <label>R₁(x₁) <input id="g3" type="number" step="any" value="0.5" style="width:6em" oninput="idn()"></label>
        <label>#thick <input id="g4" type="number" min="1" value="40" style="width:5em" oninput="idn()"></label>
        <label>#tops <input id="g5" type="number" min="1" value="1000" style="width:5em" oninput="idn()"></label>
        <label>a <input id="g6" type="number" min="1" value="250000" style="width:7em" oninput="idn()"></label>
        <label>m <input id="g7" type="number" min="1" value="300" style="width:5em" oninput="idn()"></label></div>
        <div id="gout"></div><p class="caption">""" + N("Eerst de restterm uit <code>remainder_eq</code>, dan beide stukken van de rechterkant. Elke keuze klopt, want het is algebra: de <i>R</i>(<i>x</i>₁)-termen heffen elkaar op en #tops/#thick valt weg. Dit toont alleen dat de rekenregel op papier klopt, niet de Lean-simp zelf.", "First the remainder from <code>remainder_eq</code>, then both pieces of the right-hand side. Every choice works, because it is algebra: the <i>R</i>(<i>x</i>₁) terms cancel and #tops/#thick drops out. This only shows that the calculation is right on paper, not the Lean simp itself.") + "</p></div>"
        + src(lk(MAIN, 161, 163) + " · letterlijk aangehaald; de rekenproef met getallen is van mij", lk(MAIN, 161, 163) + " · quoted verbatim; the numerical check is mine"))

    # ------------------------------------------------------------ 9
    b += subject(9, "Omweg: waarom <code>remainder_eq</code> klopt", "Detour: why <code>remainder_eq</code> holds",
        P("Dit lemma is de schakel tussen (⋆) en de priemfout, dus ik volg zijn bewijs apart. Eerst de uitspraak:",
          "This lemma is the link between (⋆) and the prime error, so I follow its proof separately. First the statement:")
        + pre("""
/-- The remainder in terms of prime sums: rem = a·(#thick·(R_{N₀}(x) − R_{N₀}(x₁)) +
#tops·R₁(x₁)), where R_M = `primeError` and #thick, #tops count the thick places and the tops. -/
lemma Data.remainder_eq : D.remainder = D.a * (#D.thick *
  (primeError P.d P.N₀ D.x - primeError P.d P.N₀ D.x₁) + #D.tops * primeError P.d 1 D.x₁) := by
""")
        + P("De restterm is dus <i>a</i> maal (aantal dikke plaatsen maal het <b>verschil</b> van twee priemfouten, bij <i>x</i> en bij <i>x</i>₁, plus aantal toppen maal een priemfout voor modulus 1 bij <i>x</i>₁). Het bewijs heeft drie stappen en een slot.",
            "So the remainder is <i>a</i> times (number of thick places times the <b>difference</b> of two prime errors, at <i>x</i> and at <i>x</i>₁, plus number of tops times a prime error for modulus 1 at <i>x</i>₁). The proof has three steps and a finish.")
        + '<h3>' + N("Stap A: tellen", "Step A: counting") + '</h3>'
        + pre("""
  -- as `τ` runs over the tops, `-ν τ` meets every thick place if `ν ≡ 1 mod N₀`, and none otherwise
  have A (ν : ℕ) b : #{τ ∈ D.tops | D.placeOfInt (-ν) * τ ∈ D.thick} * (lambdaClass P.d 1 ν * b) =
      #D.thick * (lambdaClass P.d P.N₀ ν * b) := by
""")
        + P("Het gewicht voor modulus 1 telt elk <i>ν</i>, dat voor modulus <i>N</i>₀ alleen <i>ν</i> ≡ 1. Dit lemma zegt hoe die twee samenhangen als je over de toppen sommeert. Mijn lezing van het commentaar: vermenigvuldigen met de plaats van −<i>ν</i> is een omkeerbare afbeelding van de plaatsen (in het bewijs: <code>Equiv.divRight</code>). Alle dikke plaatsen liggen in klasse −1 modulo <i>N</i>₀ (<code>placeClass_of_thick</code>, Magnitudes.lean regel 34), en de toppen in klasse 1. Een top <i>τ</i> komt dus op een dikke plaats terecht alleen als de klasse van −<i>ν</i> gelijk is aan −1, dus <i>ν</i> ≡ 1; en dan wordt elke dikke plaats precies één keer geraakt. Het aantal zulke toppen is dan het aantal dikke plaatsen, anders nul. Daarmee wordt een som over de toppen met modulus 1 een som met modulus <i>N</i>₀, met factor #thick. De <code>simp</code>-aanroep die dit afmaakt heb ik niet gevolgd.",
            "The weight for modulus 1 counts every <i>ν</i>, the one for modulus <i>N</i>₀ only <i>ν</i> ≡ 1. This lemma says how the two are related when you sum over the tops. My reading of the comment: multiplying by the place of −<i>ν</i> is an invertible map of the places (in the proof: <code>Equiv.divRight</code>). All thick places lie in class −1 modulo <i>N</i>₀ (<code>placeClass_of_thick</code>, Magnitudes.lean line 34), and the tops in class 1. So a top <i>τ</i> lands on a thick place only if the class of −<i>ν</i> equals −1, so <i>ν</i> ≡ 1; and then every thick place is hit exactly once. The number of such tops is then the number of thick places, otherwise zero. That turns a sum over the tops with modulus 1 into a sum with modulus <i>N</i>₀, with factor #thick. The <code>simp</code> call that finishes this I did not follow.")
        + '<h3>' + N("Stap <code>asks</code>: priemsommen zijn fouten plus hoofdtermen", "Step <code>asks</code>: prime sums are errors plus main terms") + '</h3>'
        + pre("""
  -- the prime sums are remainders plus main terms (`primeError_eq_sum`; the constant for modulus
  -- `1` is `-1 - chowlaSelbergConst` by `re_logDerivMean_one`, the one for `N₀` drops out of the
  -- difference)
""")
        + P("De bewering <code>asks</code> (regels 97 tot 99) zegt dat de som van de priemsommen over de toppen gelijk is aan <i>a</i> maal (de priemfouten van het lemma <b>plus</b> hoofdtermen: #thick · (log <i>x</i> − log <i>x</i>₁)/φ(<i>N</i>₀) + #tops · (log <i>x</i>₁ − 1 − ℓ)), met ℓ = <code>chowlaSelbergConst</code>. De ingrediënten zijn twee lemma's over de priemfout:",
            "The claim <code>asks</code> (lines 97 to 99) says the sum of the prime sums over the tops equals <i>a</i> times (the prime errors of the lemma <b>plus</b> main terms: #thick · (log <i>x</i> − log <i>x</i>₁)/φ(<i>N</i>₀) + #tops · (log <i>x</i>₁ − 1 − ℓ)), with ℓ = <code>chowlaSelbergConst</code>. The ingredients are two lemmas about the prime error:")
        + pre("""
/-- For 0 < z ≤ A, `primeError d M z` in terms of the sum ∑_{ν ≤ A} λ(ν)(A/ν − A/z)⁺, where λ is
`lambdaClass d M`. -/
lemma primeError_eq_sum (A : ℕ) {z : ℝ} (u : 0 < z) (h : z ≤ A) : primeError d M z = ∑ ν ∈ Icc 1 A,
  lambdaClass d M ν * (A / ν - A / z)⁺ / A - z.log / φ M - re (logDerivMean d M 1) := by
""")
        + pre("""
/-- For a prime d, the real part of `logDerivMean` for modulus M = 1 at s = 1 is −1 − ℓ, where ℓ =
`chowlaSelbergConst` d = γ − Re L′/L(1, (·/d)) and γ is Euler's constant. -/
lemma re_logDerivMean_one : (logDerivMean d 1 1).re = -1 - chowlaSelbergConst d := by
""")
        + P("<code>primeError_eq_sum</code> zegt: de priemfout is een eindige som (met de afgekapte vorm (<i>A</i>/<i>ν</i> − <i>A</i>/<i>z</i>)⁺ die ook in <code>primeSum</code> staat) min <i>dezelfde</i> verwachtingstermen. Daarmee wordt de priemsom <code>primeSum a τ</code> van (⋆) een priemfout plus hoofdterm. Voor modulus 1 is de constante bekend (<code>re_logDerivMean_one</code>), voor modulus <i>N</i>₀ valt zij uit het verschil weg, zegt het commentaar: de constante staat bij <i>x</i> en bij <i>x</i>₁ en heft op. Het bewijs van <code>asks</code> (<code>simp</code>, <code>field</code>) heb ik niet gevolgd, en die van de twee lemma's ook niet.",
            "<code>primeError_eq_sum</code> says: the prime error is a finite sum (with the truncated form (<i>A</i>/<i>ν</i> − <i>A</i>/<i>z</i>)⁺ that also appears in <code>primeSum</code>) minus <i>the same</i> expectation terms. That turns the prime sum <code>primeSum a τ</code> of (⋆) into a prime error plus a main term. For modulus 1 the constant is known (<code>re_logDerivMean_one</code>), for modulus <i>N</i>₀ it drops out of the difference, says the comment: the constant occurs at <i>x</i> and at <i>x</i>₁ and cancels. The proof of <code>asks</code> (<code>simp</code>, <code>field</code>) I did not follow, nor those of the two lemmas.")
        + '<h3>' + N("Stap <code>main</code>: <code>mainAsk</code> is hetzelfde gemiddelde", "Step <code>main</code>: <code>mainAsk</code> is the same mean") + '</h3>'
        + pre("""
  -- `mainAsk` is the mean of the same main terms, as `f = #tops φ(N₀)`
""")
        + P("De bewering <code>main</code> (regels 106 tot 107) zegt dat <code>#D.tops * D.mainAsk</code> precies de hoofdtermen van <code>asks</code> zijn. De reden uit het commentaar: <i>f</i> = #tops · φ(<i>N</i>₀) (en <code>card_placeClass_eq</code>), zodat het gemiddelde in <code>mainAsk</code> over alle <i>f</i> plaatsen dezelfde twee termen geeft. Opnieuw: <code>simp</code> en <code>field</code> heb ik niet gevolgd.",
            "The claim <code>main</code> (lines 106 to 107) says <code>#D.tops * D.mainAsk</code> is exactly the main terms of <code>asks</code>. The reason from the comment: <i>f</i> = #tops · φ(<i>N</i>₀) (and <code>card_placeClass_eq</code>), so that the mean in <code>mainAsk</code> over all <i>f</i> places gives the same two terms. Again: <code>simp</code> and <code>field</code> I did not follow.")
        + '<h3>' + N("Het slot", "The finish") + '</h3>'
        + pre("""
  simp [*, remainder]
  ring
""")
        + P("Dit combineert. <code>remainder</code> is de som over de toppen van (<code>primeSum</code> min <code>mainAsk</code>), dus gelijk aan <code>asks</code>, min #tops · <code>mainAsk</code>, dat is <code>main</code>. De hoofdtermen heffen op en er blijft <i>a</i> · (#thick · (<i>R</i>(<i>x</i>) − <i>R</i>(<i>x</i>₁)) + #tops · <i>R</i>₁(<i>x</i>₁)). Dat is de uitspraak. Deze laatste stap heb ik zelf nagerekend zoals hier staat; de bron laat Lean het doen.",
            "This combines. <code>remainder</code> is the sum over the tops of (<code>primeSum</code> minus <code>mainAsk</code>), so equal to <code>asks</code>, minus #tops · <code>mainAsk</code>, which is <code>main</code>. The main terms cancel and what is left is <i>a</i> · (#thick · (<i>R</i>(<i>x</i>) − <i>R</i>(<i>x</i>₁)) + #tops · <i>R</i>₁(<i>x</i>₁)). That is the statement. This last step I recomputed by hand as written here; the source lets Lean do it.")
        + src(lk(SE, 84, 112, "ShortAndEnough.lean, regels 84 tot 112") + " · " + lk(PE, 50, 52) + " · " + lk(PE, 58, 61) + " · letterlijk aangehaald; de lezing van de drie stappen is van mij", lk(SE, 84, 112, "ShortAndEnough.lean, lines 84 to 112") + " · " + lk(PE, 50, 52) + " · " + lk(PE, 58, 61) + " · quoted verbatim; the reading of the three steps is mine"))

    # ------------------------------------------------------------ 10
    b += subject(10, "Regels 164 en 165: (⋆) en het venster loslaten", "Lines 164 and 165: applying (⋆) and the window",
        pre("""
    _ ≤ D'.logB ^ 2 * D'.budget / D'.m / D'.a / #D.thick + exp
      (-(1e6 * D.logX)) := by grw [star_inequality, w]
""")
        + P("De tweede regel van de rekenreeks is een <b>ongelijkheid</b>, en <code>grw</code> (&lsquo;generalized rewriting&rsquo;) gebruikt twee ongelijkheden om de rechterkant van de vorige regel te vergroten. Eerst <code>star_inequality</code> (sectie 2), op het pakket <i>D′</i>: <i>m</i> · rem ≤ (log <i>b</i>)² · budget, onder de deelstreep, die positief is (sectie 5 en 7). Dan <code>w</code> (sectie 6): de storende combinatie bij <i>u</i> is hoogstens e<sup>−10⁶ log <i>x</i></sup>. Dit is de plek waar (⋆) wordt <b>gebruikt</b>. Het is één regel, en de zwaarte zit in (⋆) zelf.",
            "The second line of the calculation is an <b>inequality</b>, and <code>grw</code> (&lsquo;generalized rewriting&rsquo;) uses two inequalities to enlarge the right-hand side of the previous line. First <code>star_inequality</code> (section 2), on the package <i>D′</i>: <i>m</i> · rem ≤ (log <i>b</i>)² · budget, under the fraction bar, which is positive (sections 5 and 7). Then <code>w</code> (section 6): the disturbing combination at <i>u</i> is at most e<sup>−10⁶ log <i>x</i></sup>. This is the place where (⋆) is <b>used</b>. It is one line, and the weight is in (⋆) itself.")
        + P("Dat <code>grw</code> hier de ongelijkheden in de juiste richting gebruikt, onder een deling door positieve getallen, heb ik niet nagelopen. Het bewijs eist dat <i>m</i>, <i>a</i> en <code>#D.thick</code> positief zijn, en dat is de reden van regel 160.",
            "That <code>grw</code> uses the inequalities in the right direction here, under a division by positive numbers, I did not check. The proof requires <i>m</i>, <i>a</i> and <code>#D.thick</code> to be positive, and that is the reason for line 160.", "caption")
        + src(lk(MAIN, 164, 165) + " · letterlijk aangehaald, zelf gelezen", lk(MAIN, 164, 165) + " · quoted verbatim, read by me"))

    # ------------------------------------------------------------ 11
    b += subject(11, "Regels 166 en 167: van de ene grootte naar de andere", "Lines 166 and 167: from one size to the other",
        pre("""
    -- the first term is `f log⁵ b / (m #thick) ≤ φ(N₀) log⁶ b / √x`, and `log b = x ^ ε`
    _ ≤ _ := D'.le_of_hasLogBound (by grind)
""")
        + P("De laatste stap vergelijkt twee groottes: wat er nu staat, met wat het lemma beweert, <i>x</i><sup>8<i>ε</i> + ½ − 1</sup>. Het commentaar geeft de rekening voor de eerste term. Ik reken die na:",
            "The last step compares two sizes: what stands there now, with what the lemma claims, <i>x</i><sup>8<i>ε</i> + ½ − 1</sup>. The comment gives the calculation for the first term. I recompute it:")
        + '<ol><li>' + N("Na deling door <i>a</i> in (⋆) blijft <i>f</i> (log <i>b</i>)<sup>5</sup> / (<i>m</i> · #thick): de factor (log <i>b</i>)² · <i>f</i> · <i>a</i> · (log <i>b</i>)³ wordt gedeeld door <i>m</i>, <i>a</i> en #thick.",
                         "After dividing by <i>a</i> in (⋆), <i>f</i> (log <i>b</i>)<sup>5</sup> / (<i>m</i> · #thick) remains: the factor (log <i>b</i>)² · <i>f</i> · <i>a</i> · (log <i>b</i>)³ is divided by <i>m</i>, <i>a</i> and #thick.") + '</li><li>'
        + N("<i>f</i> = #tops · φ(<i>N</i>₀) (ShortAndEnough.lean, commentaar bij regel 105, en Main.lean regel 97) en #thick ≥ #tops / log <i>b</i> (<code>H'</code>). Dus <i>f</i> / #thick ≤ φ(<i>N</i>₀) · log <i>b</i>.",
            "<i>f</i> = #tops · φ(<i>N</i>₀) (ShortAndEnough.lean, comment at line 105, and Main.lean line 97) and #thick ≥ #tops / log <i>b</i> (<code>H'</code>). So <i>f</i> / #thick ≤ φ(<i>N</i>₀) · log <i>b</i>.") + '</li><li>'
        + N("<i>m</i> ≥ e<sup>log <i>x</i> / 2</sup> = √<i>x</i> (<code>m_mem</code>, AdmissibleData.lean regel 31; het getal <i>m</i> is het aantal liften, <a href=\"l1-4.html\">les 1.4</a>). Dit is waar de wortel vandaan komt.",
            "<i>m</i> ≥ e<sup>log <i>x</i> / 2</sup> = √<i>x</i> (<code>m_mem</code>, AdmissibleData.lean line 31; the number <i>m</i> is the number of lifts, <a href=\"l1-4.html\">lesson 1.4</a>). This is where the square root comes from.") + '</li><li>'
        + N("Samen: de eerste term is hoogstens φ(<i>N</i>₀) (log <i>b</i>)<sup>6</sup> / √<i>x</i>, en omdat log <i>b</i> = <i>x</i><sup><i>ε</i></sup> (feit <code>e</code>) is dat φ(<i>N</i>₀) · <i>x</i><sup>6<i>ε</i> − ½</sup>. De tweede term is <i>x</i><sup>−10⁶</sup>, veel kleiner.",
            "Together: the first term is at most φ(<i>N</i>₀) (log <i>b</i>)<sup>6</sup> / √<i>x</i>, and because log <i>b</i> = <i>x</i><sup><i>ε</i></sup> (fact <code>e</code>) that is φ(<i>N</i>₀) · <i>x</i><sup>6<i>ε</i> − ½</sup>. The second term is <i>x</i><sup>−10⁶</sup>, much smaller.") + '</li></ol>'
        + P("Er staat dus eigenlijk <i>x</i><sup>6<i>ε</i> − ½</sup> maal een constante, terwijl het lemma 8<i>ε</i> − ½ belooft. Het verschil is ruimte voor die constante: φ(<i>N</i>₀) · <i>x</i><sup>6<i>ε</i> − ½</sup> ≤ <i>x</i><sup>8<i>ε</i> − ½</sup> betekent φ(<i>N</i>₀) ≤ <i>x</i><sup>2<i>ε</i></sup>, en dat geldt voor alle grote <i>x</i>. Dat is ook waarom het lemma &lsquo;voor alle grote <i>x</i>&rsquo; zegt en niet &lsquo;voor alle <i>x</i>&rsquo;.",
            "So what stands there is really <i>x</i><sup>6<i>ε</i> − ½</sup> times a constant, while the lemma promises 8<i>ε</i> − ½. The difference is room for that constant: φ(<i>N</i>₀) · <i>x</i><sup>6<i>ε</i> − ½</sup> ≤ <i>x</i><sup>8<i>ε</i> − ½</sup> means φ(<i>N</i>₀) ≤ <i>x</i><sup>2<i>ε</i></sup>, and that holds for all large <i>x</i>. That is also why the lemma says &lsquo;for all large <i>x</i>&rsquo; and not &lsquo;for all <i>x</i>&rsquo;.")
        + """<div class="figure"><div class="controls"><label>ε = <input id="h1" type="range" min="1" max="99" value="50" oninput="thr()"> <b id="h1v"></b></label>
        <label>φ(N₀) = <input id="h2" type="number" min="1" value="3840" style="width:7em" oninput="thr()"></label></div>
        <div id="hout"></div><p class="caption">""" + N("φ(18480) = 8 · 2 · 4 · 6 · 10 = 3840, de kleinste modulus die de bron toelaat (<code>Parameters</code>, Different.lean regel 21 tot 22). Dit is mijn vereenvoudigde lezing van het commentaar, met alleen de constante φ(<i>N</i>₀); Lean rekent met zijn eigen boekhouding (de groottecalculus voegt overal wat speling toe), en daarvan heb ik de constanten niet gevolgd. Een echte drempel is dus onbekend.", "φ(18480) = 8 · 2 · 4 · 6 · 10 = 3840, for the smallest modulus the source allows (<code>Parameters</code>, Different.lean lines 21 to 22). This is my simplified reading of the comment, with only the constant φ(<i>N</i>₀); Lean uses its own bookkeeping (the size calculus adds some slack everywhere), whose constants I did not follow. So a real threshold is unknown.") + "</p></div>"
        + P("De regel zelf is <code>D'.le_of_hasLogBound (by grind)</code>. <code>le_of_hasLogBound</code> (Magnitudes.lean 119 tot 121) zegt: als |<i>F</i>| ≤ e<sup><i>l</i></sup> en e<sup><i>l′</i></sup> ≤ <i>G</i> en <i>l</i> &lt; <i>l′</i>, dan <i>F</i> ≤ <i>G</i>. Lean zoekt <i>l</i> voor de linkerkant (een som, quotiënten en machten van <i>b</i>) en <i>l′</i> voor <i>x</i><sup>8<i>ε</i> − ½</sup> zelf op; de ongelijkheid <i>l</i> &lt; <i>l′</i> wordt hier met <code>grind</code> bewezen, uit de feiten <code>e</code> en <code>D.scale</code> en de grootte van <i>m</i> (Magnitudes.lean regel 131). <b>Dit heb ik niet gevolgd</b>: de gevonden exponenten en het slot van <code>grind</code> staan niet in de tekst, en mijn rekening hierboven is een controle op het idee, niet op de Lean-stap.",
            "The line itself is <code>D'.le_of_hasLogBound (by grind)</code>. <code>le_of_hasLogBound</code> (Magnitudes.lean 119 to 121) says: if |<i>F</i>| ≤ e<sup><i>l</i></sup> and e<sup><i>l′</i></sup> ≤ <i>G</i> and <i>l</i> &lt; <i>l′</i>, then <i>F</i> ≤ <i>G</i>. Lean finds <i>l</i> for the left side (a sum, quotients and powers of <i>b</i>) and <i>l′</i> for <i>x</i><sup>8<i>ε</i> − ½</sup> itself; the inequality <i>l</i> &lt; <i>l′</i> is proved here with <code>grind</code>, from the facts <code>e</code> and <code>D.scale</code> and the size of <i>m</i> (Magnitudes.lean line 131). <b>I did not follow this</b>: the exponents found and the closing of <code>grind</code> are not in the text, and my calculation above is a check of the idea, not of the Lean step.")
        + src(lk(MAIN, 166, 167) + " · " + lk("New/Data/Magnitudes.lean", 119, 121) + " · letterlijk aangehaald; de rekening en de widget zijn van mij", lk(MAIN, 166, 167) + " · " + lk("New/Data/Magnitudes.lean", 119, 121) + " · quoted verbatim; the calculation and the widget are mine"))

    # ------------------------------------------------------------ 12
    b += subject(12, "Wat gevolgd is en wat een zwarte doos blijft", "What was followed and what stays a black box",
        '<table class="nice"><tr><th>' + N("Onderdeel", "Part") + '</th><th>' + N("Stand in deze les", "Status in this lesson") + '</th></tr>'
        + '<tr><td>' + N("Het lemma, regels 147 tot 167", "The lemma, lines 147 to 167") + '</td><td>' + N("regel voor regel gevolgd; de aanroepen <code>simp</code>, <code>grw</code>, <code>grind</code>, <code>bound</code> niet uitgepakt", "followed line by line; the calls <code>simp</code>, <code>grw</code>, <code>grind</code>, <code>bound</code> not unpacked") + '</td></tr>'
        + '<tr><td><code>remainder_eq</code></td><td>' + N("structuur gevolgd (drie stappen en slot); de <code>simp</code>-bewijzen niet", "structure followed (three steps and finish); the <code>simp</code> proofs not") + '</td></tr>'
        + '<tr><td><code>primeError_eq_sum</code>, <code>re_logDerivMean_one</code></td><td>' + N("alleen de uitspraak", "statement only") + '</td></tr>'
        + '<tr><td><code>star_inequality</code> (⋆)</td><td>' + N("alleen de uitspraak hier; bewijs in <a href=\"l3-10.html\">les 3.10</a>, met A, B en C als zwarte dozen", "statement only here; proof in <a href=\"l3-10.html\">lesson 3.10</a>, with A, B and C as black boxes") + '</td></tr>'
        + '<tr><td><code>exists_data</code></td><td>' + N("zwarte doos: uitspraak gelezen, bewijs (Behrend, duiventil in een klassengroep) niet gevolgd", "black box: statement read, proof (Behrend, pigeonhole in a class group) not followed") + '</td></tr>'
        + '<tr><td><code>isPolar_primeError</code></td><td>' + N("zwarte doos: uitspraak gelezen, bewijs niet gevolgd", "black box: statement read, proof not followed") + '</td></tr>'
        + '<tr><td><code>IsPolar.exists_window_sub_mul_le</code></td><td>' + N("zwarte doos: uitspraak en twee commentaarregels gelezen, bewijs niet gevolgd", "black box: statement and two comment lines read, proof not followed") + '</td></tr>'
        + '<tr><td>' + N("De groottecalculus (<code>HasLogBound</code>)", "The size calculus (<code>HasLogBound</code>)") + '</td><td>' + N("de definitie en de rol gelezen; de instanties en de exponenten niet gevolgd", "definition and role read; the instances and exponents not followed") + '</td></tr></table>'
        + P("Waarom zwarte dozen en geen regel voor regel? Dat zijn lange bewijzen: <code>exists_data</code> is 57 regels dichte tactiek, <code>isPolar_primeError</code> 40, het venster-lemma 25 (met een hulplemma van 27), en elk steunt op eigen hulplemma's of op de hele Mathlib-bibliotheek. Ze zijn bovendien van een andere soort dan de rest: bestaan van getallen, en analyse van Laplace-transformaties, geen boekhouding. Wat deze les wel laat zien is hoe ze in elkaar grijpen: het bestaan van <i>D</i> en <i>u</i> leveren elk precies wat nodig is, en (⋆) levert de rest.",
            "Why black boxes and not line by line? These are long proofs: <code>exists_data</code> is 57 lines of dense tactic, <code>isPolar_primeError</code> 40, the window lemma 25 (with a helper lemma of 27), and each leans on its own helper lemmas or on the whole Mathlib library. They are also of a different kind from the rest: existence of numbers, and analysis of Laplace transforms, not bookkeeping. What this lesson does show is how they fit together: the existence of <i>D</i> and <i>u</i> each supply exactly what is needed, and (⋆) supplies the rest.")
        + P("Het resultaat wordt in <a href=\"l3-11.html\">les 3.11</a> gebruikt (<code>New.grh</code>), en het criterium dat het gebruikt in <a href=\"l1-3.html\">les 1.3</a> en <a href=\"l2-5.html\">2.5</a>; het lemma van Landau erachter staat in <a href=\"l3-13.html\">les 3.13</a>.",
            "The result is used in <a href=\"l3-11.html\">lesson 3.11</a> (<code>New.grh</code>), and the criterion that uses it in <a href=\"l1-3.html\">lesson 1.3</a> and <a href=\"l2-5.html\">2.5</a>; the Landau lemma behind it is in <a href=\"l3-13.html\">lesson 3.13</a>.")
        + src("Regelaantallen: DataExist.lean 52 tot 108, PrimeError.lean 72 tot 111, OneSidedCriterion.lean 75 tot 99 en 41 tot 67; geteld door mij uit de gepinde bron", "Line counts: DataExist.lean 52 to 108, PrimeError.lean 72 to 111, OneSidedCriterion.lean 75 to 99 and 41 to 67; counted by me from the pinned source"))

    # ------------------------------------------------------------ quiz
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Waarom verschuift het bewijs de tweede schaal <i>x</i>₁ naar een punt <i>u</i>?", "Why does the proof move the second scale <i>x</i>₁ to a point <i>u</i>?", "b",
         [("om (⋆) sterker te maken", "to make (⋆) stronger"),
          ("omdat in <i>u</i> de storende combinatie R(x₁) − (#tops/#thick) R₁(x₁) hoogstens e<sup>−t</sup> is", "because at <i>u</i> the disturbing combination R(x₁) − (#tops/#thick) R₁(x₁) is at most e<sup>−t</sup>"),
          ("omdat <i>x</i>₁ anders niet bestaat", "because otherwise <i>x</i>₁ does not exist")]),
        ("Wat doet <code>remainder_eq</code> in het bewijs?", "What does <code>remainder_eq</code> do in the proof?", "c",
         [("het bewijst (⋆)", "it proves (⋆)"),
          ("het kiest het punt <i>u</i>", "it chooses the point <i>u</i>"),
          ("het schrijft de restterm van (⋆) als <i>a</i> maal een mengsel van priemfouten bij <i>x</i> en <i>x</i>₁", "it writes the remainder of (⋆) as <i>a</i> times a mixture of prime errors at <i>x</i> and <i>x</i>₁")]),
        ("Waar komt de factor 1/√<i>x</i> in de grens vandaan?", "Where does the factor 1/√<i>x</i> in the bound come from?", "a",
         [("uit het delen door het aantal liften <i>m</i> ≥ √<i>x</i>", "from dividing by the number of lifts <i>m</i> ≥ √<i>x</i>"),
          ("uit het venster [<i>t</i>, <i>t</i>²]", "from the window [<i>t</i>, <i>t</i>²]"),
          ("uit de constante φ(<i>N</i>₀)", "from the constant φ(<i>N</i>₀)")]),
        ("Het commentaar rekent <i>x</i><sup>6<i>ε</i> − ½</sup> uit, het lemma zegt 8<i>ε</i> − ½. Waarom is dat geen tegenspraak?", "The comment computes <i>x</i><sup>6<i>ε</i> − ½</sup>, the lemma says 8<i>ε</i> − ½. Why is that not a contradiction?", "c",
         [("omdat 8 kleiner is dan 6", "because 8 is smaller than 6"),
          ("omdat het lemma dan voor alle <i>x</i> geldt", "because the lemma then holds for all <i>x</i>"),
          ("omdat een constante als φ(<i>N</i>₀) voor grote <i>x</i> door <i>x</i><sup>2<i>ε</i></sup> wordt opgeslokt", "because a constant like φ(<i>N</i>₀) is swallowed by <i>x</i><sup>2<i>ε</i></sup> for large <i>x</i>")]),
        ("Welke van deze delen is in deze les <b>niet</b> gevolgd?", "Which of these parts was <b>not</b> followed in this lesson?", "b",
         [("de keuze van <i>X</i> en het punt <i>u</i> (regel 158)", "the choice of <i>X</i> and the point <i>u</i> (line 158)"),
          ("het bewijs van <code>exists_data</code> en dat de priemfout polair is", "the proof of <code>exists_data</code> and that the prime error is polar"),
          ("de herschikking van <code>calc</code> in regel 161 tot 163", "the rearrangement of <code>calc</code> in lines 161 to 163")]),
    ]))

    js = """function idn(){function v(i){return parseFloat(document.getElementById(i).value);}
var Rx=v('g1'),Rx1=v('g2'),R1=v('g3'),th=v('g4'),tp=v('g5'),a=v('g6'),m=v('g7'),o=document.getElementById('gout');
if([Rx,Rx1,R1,th,tp,a,m].some(function(z){return isNaN(z);})||th<=0||a<=0||m<=0){o.textContent='';return;}
var rem=a*(th*(Rx-Rx1)+tp*R1),p1=m*rem/m/a/th,p2=Rx1-tp/th*R1,sum=p1+p2;
o.innerHTML='<table class="nice"><tr><td><span class="nl">rem = a·(#thick·(R(x) − R(x₁)) + #tops·R₁(x₁))</span><span class="en">rem = a·(#thick·(R(x) − R(x₁)) + #tops·R₁(x₁))</span></td><td>'+rem.toPrecision(8)+'</td></tr>'
+'<tr><td><span class="nl">stuk 1: m·rem/m/a/#thick</span><span class="en">piece 1: m·rem/m/a/#thick</span></td><td>'+p1.toPrecision(8)+'</td></tr>'
+'<tr><td><span class="nl">stuk 2: R(x₁) − (#tops/#thick)·R₁(x₁)</span><span class="en">piece 2: R(x₁) − (#tops/#thick)·R₁(x₁)</span></td><td>'+p2.toPrecision(8)+'</td></tr>'
+'<tr><td><span class="nl">stuk 1 + stuk 2</span><span class="en">piece 1 + piece 2</span></td><td><b>'+sum.toPrecision(8)+'</b> '+(Math.abs(sum-Rx)<=1e-9*Math.max(1,Math.abs(Rx))?'= R(x) ✓':'≠ R(x) ✗')+'</td></tr></table>';}
function thr(){var e=parseInt(document.getElementById('h1').value,10)/10000,ph=parseFloat(document.getElementById('h2').value),o=document.getElementById('hout');
document.getElementById('h1v').textContent=e.toFixed(4);
if(isNaN(ph)||ph<1){o.textContent='';return;}
var dig=Math.log10(ph)/(2*e);
o.innerHTML='<table class="nice"><tr><td><span class="nl">uit het commentaar: φ(N₀)·x^(6ε − ½), exponent</span><span class="en">from the comment: φ(N₀)·x^(6ε − ½), exponent</span></td><td>'+(6*e-0.5).toFixed(4)+'</td></tr>'
+'<tr><td><span class="nl">in het lemma: x^(8ε − ½), exponent</span><span class="en">in the lemma: x^(8ε − ½), exponent</span></td><td>'+(8*e-0.5).toFixed(4)+'</td></tr>'
+'<tr><td><span class="nl">φ(N₀) ≤ x^(2ε) vanaf x ≥ 10^…</span><span class="en">φ(N₀) ≤ x^(2ε) from x ≥ 10^…</span></td><td>'+dig.toFixed(1)+'</td></tr></table>';}
document.addEventListener('DOMContentLoaded',function(){idn();thr();});"""

    L["l8-2"] = page("8.2", "l8-1.html", "l8-3.html",
        ("Van (⋆) naar de priemfout, regel voor regel", "From (⋆) to the prime error, line by line"),
        ("Het bewijs van het lemma dat (⋆) omzet in een bovengrens voor de priemfout: gegevens, een venster, een verschoven schaal en een rekenreeks.", "The proof of the lemma that turns (⋆) into an upper bound for the prime error: data, a window, a shifted scale and a calculation chain."),
        b, js, status=status)
    return L
