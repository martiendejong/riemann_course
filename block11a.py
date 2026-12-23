# -*- coding: utf-8 -*-
"""Block 11, lessons 11.1 and 11.2: the p-adic side (src/Lib/PadicHodge, 37 files, 5867 lines), at level C (the idea only).
11.1  Periods, weights and Frobenius: the objects.  Source files read as text (pinned commit 72fead1): headers of all 37 files of
      Lib/PadicHodge, and the definitions in Crystalline/Defs.lean, PeriodRings/BdR.lean, Crystalline/HodgeTateFrame.lean,
      TateSen/NearOne.lean (statements only, no proof followed).
11.2  What the folder proves, and where theorem C uses it.  Source files read as text: BlochKato/BlochKato.lean,
      Characters/LocalCharacters.lean, Crystalline/PairingDefs.lean, Limit/LocalLimit.lean, Comparison/CrystallineLimit.lean,
      WachKisin/PeriodMatrixFrame.lean, New/Selmer/CrystallineRank.lean, New/Lift/ExponentTheorems.lean (headers and statements only).
Own computations (all redone at every build, with asserts, in the body of build()): the file and line counts of the folder and its
import graph (longest chain inside the folder, which files outside import it), the numbers of points of the elliptic curve
y^2 + y = x^3 - x^2 - 10 x - 20 over F_p (brute force) for all primes up to 200, checked against the coefficients of the product
eta(z)^2 eta(11z)^2, the Newton slopes of Frobenius, the supersingular primes, Hasse's bound, the quadratic twists (second model
d Y^2 = 4x^3 - 4x^2 - 40x - 79, brute force) and the rank formula applied to the Hodge-Tate jumps of the twists. The two widgets
were tested with Node against the same quantities in Python. Nothing in the Lean source was built or compiled; no proof in it was
followed."""
import html
import io
import math
import os
import re

ROOT = os.environ.get("GRH_COMPACT", "F:/projects/gleaner-ext/src/grh-lean/grh-compact")


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    GC = GH[:-len("src/")]          # base url of grh-compact/
    esc = lambda s: html.escape(s, quote=False)

    # ------------------------------------------------------------------ source access (as in block9a.py)
    def cut(rel, a, b=None, expect=None):
        b = b or a
        with io.open(os.path.join(ROOT, rel), encoding="utf-8") as f:
            lines = f.read().split("\n")
        t = "\n".join(x.rstrip("\r").rstrip() for x in lines[a - 1:b])
        assert "\u2014" not in t, ("em dash in quoted lines", rel, a, b)
        if expect:
            assert expect in t, ("line drift", rel, a, b, expect)
        return t

    def lnk(rel, a=None, b=None):
        u = GC + rel + ("#L%d-L%d" % (a, b) if b and b != a else ("#L%d" % a if a else ""))
        name = rel[4:] if rel.startswith("src/") else rel
        if not a:
            return '<a href="%s">%s</a>' % (u, name)
        if b and b != a:
            return '<a href="%s">%s</a>' % (u, N("%s, regels %d tot %d" % (name, a, b), "%s, lines %d to %d" % (name, a, b)))
        return '<a href="%s">%s</a>' % (u, N("%s, regel %d" % (name, a), "%s, line %d" % (name, a)))

    def srcline(rel, a, b=None, nl="", en=""):
        return '<p class="src">%s · %s%s</p>' % (
            lnk(rel, a, b), N("letterlijk aangehaald, met een script uit het bestand geknipt", "quoted verbatim, cut from the file by a script"),
            N((" · " + nl) if nl else "", (" · " + en) if en else ""))

    def pre(rel, a, b=None, expect=None, nl="", en=""):
        return "<pre>" + esc(cut(rel, a, b, expect)) + "</pre>" + srcline(rel, a, b, nl, en)

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    def status(nl, en):
        return '<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>' + P(nl, en) + '</div>'

    def tab(head, rows):
        h = "".join("<th>%s</th>" % c for c in head)
        r = "".join("<tr>" + "".join("<td>%s</td>" % c for c in row) + "</tr>" for row in rows)
        return '<table class="nice"><tr>%s</tr>%s</table>' % (h, r)

    def header_block(rel):
        """the first /-! ... -/ comment of a file, as one string"""
        with io.open(os.path.join(ROOT, rel), encoding="utf-8") as f:
            t = f.read()
        i = t.index("/-!")
        j = t.index("-/", i)
        return t[i:j + 2]

    def mn(n):
        return ("\u2212%d" % -n) if n < 0 else str(n)

    # ------------------------------------------------------------------ own computations, redone at every build
    # (a) the folder: files, lines, import graph
    PH = "src/Lib/PadicHodge"
    files = {}
    for d, _, fs in os.walk(os.path.join(ROOT, PH)):
        for f in fs:
            if f.endswith(".lean"):
                p = os.path.join(d, f).replace("\\", "/")
                rel = p[len(ROOT.replace("\\", "/")) + 1:]
                files[rel] = io.open(p, encoding="utf-8").read()
    assert len(files) == 37
    per = {}
    for rel, t in files.items():
        sub = rel.split("/")[3]
        c = per.setdefault(sub, [0, 0])
        c[0] += 1
        c[1] += t.count("\n")
    assert {k: tuple(v) for k, v in per.items()} == {
        "BlochKato": (2, 218), "Characters": (2, 273), "Comparison": (1, 336), "Crystalline": (7, 968), "Herr": (1, 97),
        "Limit": (3, 303), "PeriodRings": (7, 1321), "TateSen": (2, 200), "WachGamma": (3, 524), "WachKisin": (9, 1627)}, per
    total_lines = sum(v[1] for v in per.values())
    assert total_lines == 5867
    modname = lambda rel: rel[4:-5].replace("/", ".")
    inside = {modname(r): [m for m in re.findall(r"^import (\S+)", t, re.M)] for r, t in files.items()}
    depth = {}

    def dd(m):
        if m not in depth:
            ins = [x for x in inside[m] if x in inside]
            depth[m] = 0 if not ins else 1 + max(dd(x) for x in ins)
        return depth[m]
    for m in inside:
        dd(m)
    assert max(depth.values()) == 22 and depth["Lib.PadicHodge.WachGamma.GaloisOnFrames"] == 22 and sum(1 for v in depth.values() if v == 22) == 1
    dsel = {k: depth["Lib.PadicHodge." + k] for k in ["PeriodRings.Ainf", "PeriodRings.BdR", "Crystalline.Defs", "TateSen.NearOne",
            "Crystalline.HodgeTateFrame", "Crystalline.RegularityFrobenius", "Comparison.CrystallineLimit", "Limit.LocalLimit",
            "Crystalline.GoodCriterion", "BlochKato.BlochKato", "Characters.LocalCharacters"]}
    assert dsel == {"PeriodRings.Ainf": 1, "PeriodRings.BdR": 5, "Crystalline.Defs": 6, "TateSen.NearOne": 7,
                    "Crystalline.HodgeTateFrame": 10, "Crystalline.RegularityFrobenius": 14, "Comparison.CrystallineLimit": 16,
                    "Limit.LocalLimit": 18, "Crystalline.GoodCriterion": 19, "BlochKato.BlochKato": 21,
                    "Characters.LocalCharacters": 21}, dsel
    outside = {}
    nsrc = 0
    for d, _, fs in os.walk(os.path.join(ROOT, "src")):
        for f in fs:
            if not f.endswith(".lean"):
                continue
            nsrc += 1
            p = os.path.join(d, f).replace("\\", "/")
            rel = p[len(ROOT.replace("\\", "/")) + 1:]
            if rel.startswith(PH + "/"):
                continue
            t = io.open(p, encoding="utf-8").read()
            ims = re.findall(r"^import Lib\.PadicHodge\.(\S+)", t, re.M)
            if ims:
                outside[rel] = ims
    assert nsrc == 794 and len(outside) == 18, (nsrc, len(outside))
    n_new = sum(1 for r in outside if r.startswith("src/New/"))
    assert n_new == 4
    used = {}
    for r, ims in outside.items():
        for m in ims:
            used.setdefault(m.split(".")[0], set()).add(r)
    used_n = {k: len(v) for k, v in used.items()}
    assert used_n == {"Crystalline": 6, "BlochKato": 2, "PeriodRings": 5, "Characters": 2, "Comparison": 1, "WachGamma": 1,
                      "WachKisin": 1}, used_n
    # how many headers start with "Known result:"
    kr = sorted(r for r in files if header_block(r).lstrip("/-! \n").startswith("Known result:"))
    assert [modname(r).replace("Lib.PadicHodge.", "") for r in kr] == [
        "BlochKato.BlochKato", "Characters.LocalCharacters", "Crystalline.RegularityFrobenius", "PeriodRings.BdR",
        "TateSen.NearOne", "WachGamma.KisinModuleDefs", "WachKisin.PeriodMatrixFrame"], kr

    # (b) the elliptic curve of conductor 11:  y^2 + y = x^3 - x^2 - 10 x - 20
    def primes(n):
        return [p for p in range(2, n + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
    PR = primes(200)
    assert len(PR) == 46
    f_ = lambda x: x ** 3 - x * x - 10 * x - 20
    g_ = lambda x: 4 * x ** 3 - 4 * x * x - 40 * x - 79      # (2y+1)^2 = g(x)
    for x in range(-5, 6):
        assert (2 * 0 + 1) ** 2 == 1 and 4 * f_(x) + 1 == g_(x)
    nE, ap = {}, {}
    sqy = {}
    for p in PR:
        cy = [0] * p
        for y in range(p):
            cy[(y * y + y) % p] += 1
        n = 1 + sum(cy[f_(x) % p] for x in range(p))        # affine points by brute force over y, plus the point at infinity
        # independent count by double loop for small p
        if p <= 31:
            n2 = 1 + sum(1 for x in range(p) for y in range(p) if (y * y + y - f_(x)) % p == 0)
            assert n == n2
        nE[p] = n
        ap[p] = p + 1 - n
    M = 200
    Pp = [0] * (M + 1)
    Pp[0] = 1
    for n in range(1, M + 1):
        for step in (n, n, 11 * n, 11 * n):                  # prod (1 - q^n)^2 (1 - q^(11 n))^2
            if step <= M:
                for i in range(M, step - 1, -1):
                    Pp[i] -= Pp[i - step]
    eta11 = [0] + Pp[:M]                                     # q * prod ...
    assert eta11[:12] == [0, 1, -2, -1, 2, 1, 2, -2, 0, -2, -2, 1]
    for p in PR:
        assert eta11[p] == ap[p], p
    assert [ap[p] for p in primes(23)] == [-2, -1, 1, -2, 1, 4, -2, 0, -1]
    assert all(ap[p] ** 2 <= 4 * p for p in PR)              # Hasse's bound
    good = [p for p in PR if p != 11]
    ss = [p for p in good if ap[p] % p == 0]
    assert ss == [2, 19, 29, 199] and len(good) == 45

    def val(a, p):
        if a == 0:
            return None
        v = 0
        a = abs(a)
        while a % p == 0:
            a //= p
            v += 1
        return v

    def slopes(p):
        v = val(ap[p], p)
        return ("1/2", "1/2") if (v is None or v >= 1) else ("0", "1")
    for p in good:
        # Newton polygon of X^2 - a X + p at the prime p: points (0, 1), (1, v(a)), (2, 0)
        v = val(ap[p], p)
        if v is None or v >= 1:
            assert (ap[p] % p == 0) and slopes(p) == ("1/2", "1/2")
        else:
            assert slopes(p) == ("0", "1")
        assert ap[p] ** 2 - 4 * p < 0                        # the roots are a pair of complex conjugates of absolute value sqrt(p)
    for p in (2, 19, 29, 199):
        assert slopes(p) == ("1/2", "1/2")
    assert sum(1 for p in good if slopes(p) == ("0", "1")) == 41
    # x = 2 is supersingular because 2 | a_2 = -2: the roots -1 +- i have valuation 1/2 (norm 2, and (1+i)(1-i) = 2)
    assert ap[2] == -2 and (-1) ** 2 + 1 ** 2 == 2
    # (c) quadratic twists d Y^2 = g(x): a_p(E^d) = (d/p) a_p(E) for odd p not dividing 11 d
    leg = lambda d, p: 0 if d % p == 0 else (1 if pow(d % p, (p - 1) // 2, p) == 1 else -1)
    tw = {}
    for d in (-1, 5, -3, 13):
        for p in PR:
            if p == 2 or p == 11 or d % p == 0:
                continue
            sq = [0] * p
            for Y in range(p):
                sq[(d * Y * Y) % p] += 1                      # number of Y with d Y^2 = r
            Nd = sum(sq[g_(x) % p] for x in range(p))
            ad = p - Nd                                       # #E^d(F_p) = Nd + 1
            assert ad == leg(d, p) * ap[p], (d, p, ad)
            tw[(d, p)] = ad
    assert tw[(-1, 3)] == 1 and tw[(5, 3)] == 1 and tw[(5, 7)] == 2 and tw[(-1, 7)] == 2 and tw[(-1, 13)] == 4 and tw[(5, 13)] == -4
    # (d) Hodge-Tate jumps of V_p(E)(c) in the convention of the source (chi has jump -1): {-c, -c-1}; rank of Z_f = 2 + #negative
    def jumps(c):
        return sorted([-c, -c - 1])
    rk = {c: 2 + sum(1 for u in jumps(c) if u < 0) for c in range(-4, 5)}
    assert rk == {-4: 2, -3: 2, -2: 2, -1: 2, 0: 3, 1: 4, 2: 4, 3: 4, 4: 4}, rk
    dual = lambda J: sorted(-u - 1 for u in J)
    for c in range(-4, 5):
        assert dual(jumps(c)) == jumps(-c)                   # V(c)^dual(1) has the jumps of V(-c): V is self-dual up to the Weil pairing
    assert jumps(0) == [-1, 0] and dual(jumps(0)) == [-1, 0]

    # ================================================================== 11.1
    b = ""
    sub_nl = {"PeriodRings": "de periodenringen: C<sub>p</sub>, A<sub>inf</sub>, B<sub>dR</sub>, B<sub>max</sub>, de periode <i>t</i>",
              "TateSen": "Ax–Sen–Tate en Tate: invarianten van C<sub>p</sub>(<i>i</i>)",
              "Crystalline": "(potentieel) kristallijn, Hodge–Tate-gewichten, Frobenius, dualiteit",
              "WachGamma": "Kisin-modulen; Artin–Schreier–Witt boven de tilt",
              "WachKisin": "het Kisin-rooster van een kristallijn rooster; Kummer-kaarten",
              "Limit": "limieten van kristallijne representaties met begrensde gewichten",
              "Comparison": "Dwork&rsquo;s truc, een integrale kristallijne vergelijking",
              "Characters": "karakters met eindig beeld op traagheid",
              "BlochKato": "de rangformule voor de Bloch–Kato-conditie",
              "Herr": "Galois-roosters (de structuur <code>GalLattice</code>)"}
    sub_en = {"PeriodRings": "the period rings: C<sub>p</sub>, A<sub>inf</sub>, B<sub>dR</sub>, B<sub>max</sub>, the period <i>t</i>",
              "TateSen": "Ax–Sen–Tate and Tate: invariants of C<sub>p</sub>(<i>i</i>)",
              "Crystalline": "(potentially) crystalline, Hodge–Tate weights, Frobenius, duality",
              "WachGamma": "Kisin modules; Artin–Schreier–Witt over the tilt",
              "WachKisin": "the Kisin lattice of a crystalline lattice; Kummer charts",
              "Limit": "limits of crystalline representations with bounded weights",
              "Comparison": "Dwork&rsquo;s trick, an integral crystalline comparison",
              "Characters": "characters with finite image on inertia",
              "BlochKato": "the rank formula for the Bloch–Kato condition",
              "Herr": "Galois lattices (the structure <code>GalLattice</code>)"}
    order = ["PeriodRings", "TateSen", "Crystalline", "WachGamma", "WachKisin", "Limit", "Comparison", "Characters", "BlochKato", "Herr"]
    rows = [[lnk(PH + "/" + s), str(per[s][0]), str(per[s][1]), N(sub_nl[s], sub_en[s])] for s in order]
    rows.append([N("<b>samen</b>", "<b>total</b>"), "<b>37</b>", "<b>%d</b>" % total_lines, ""])
    b += subject(1, "Waarom een p-adische kant, en wat er in de map staat", "Why a p-adic side, and what is in the folder",
        P("De thetalift van <a href=\"l9-1.html\">les 9.1</a> werkt met complexe getallen en met een priemgetal <i>p</i> tegelijk. Voor elk priemgetal ℓ hoort bij een vorm een <b>Galois-representatie</b> (<a href=\"p4-5.html\">P4.5</a>, <a href=\"l4-4.html\">les 4.4</a>): een manier waarop de Galoisgroep van de rationale getallen werkt op een ℓ-adische ruimte. Om te bewijzen dat er weinig noemers zijn (<a href=\"l4-1.html\">les 4.1</a>: de Selmer-groepen van de twists moeten kort zijn) moet men weten wat zo&rsquo;n representatie doet <i>boven</i> het priemgetal ℓ zelf, waar ℓ-adische getallen en de Galoisgroep van ℚ<sub>ℓ</sub> in het spel zijn. Dat is het terrein van de <b>p-adische Hodge-theorie</b> (in de bron heet het priemgetal daar <i>p</i>, in de Selmer-bestanden ℓ; de kop van <code>ExponentTheorems.lean</code> zegt zelf: &lsquo;The prime ℓ of this comment is p in the code&rsquo;). Dit is de p-adische kant van het bewijs; <a href=\"l4-2.html\">les 4.2</a> beschreef al wat die bestanden in <code>New/</code> eraan hebben.",
          "The theta lift of <a href=\"l9-1.html\">lesson 9.1</a> works with complex numbers and with a prime <i>p</i> at the same time. For every prime ℓ a form comes with a <b>Galois representation</b> (<a href=\"p4-5.html\">P4.5</a>, <a href=\"l4-4.html\">lesson 4.4</a>): a way the Galois group of the rational numbers acts on an ℓ-adic space. To prove that there are few denominators (<a href=\"l4-1.html\">lesson 4.1</a>: the Selmer groups of the twists must be short) one has to know what such a representation does <i>above</i> the prime ℓ itself, where ℓ-adic numbers and the Galois group of ℚ<sub>ℓ</sub> come into play. That is the territory of <b>p-adic Hodge theory</b> (in the source the prime is called <i>p</i> there, in the Selmer files ℓ; the header of <code>ExponentTheorems.lean</code> says itself: &lsquo;The prime ℓ of this comment is p in the code&rsquo;). This is the p-adic side of the proof; <a href=\"l4-2.html\">lesson 4.2</a> already described what the files in <code>New/</code> use it for.")
        + P("De map <code>src/Lib/PadicHodge/</code> heeft 10 submappen, 37 bestanden en %d regels (geteld bij het bouwen van deze les):" % total_lines,
            "The folder <code>src/Lib/PadicHodge/</code> has 10 subfolders, 37 files and %d lines (counted when this lesson is built):" % total_lines)
        + tab([N("submap", "subfolder"), N("bestanden", "files"), N("regels", "lines"), N("waar de koppen over gaan (mijn samenvatting)", "what the headers are about (my summary)")], rows)
        + P("Het opvallende aan de koppen: <b>zeven</b> van de 37 bestanden openen met &lsquo;Known result:&rsquo;, de rest zegt &lsquo;Part of: &hellip; (known result; see &hellip;)&rsquo;. Deze hele map is dus, volgens de bron zelf, <i>bekende</i> theorie die in Lean opnieuw is opgezet in precies de vorm die het bewijs nodig heeft; de bronnen in de koppen zijn Fontaine, Colmez, Kisin, Liu, Berger, Bloch–Kato, Tate, Ax en andere namen. Of dat klopt kan ik niet beoordelen; ik vermeld alleen wat er staat.",
            "What stands out in the headers: <b>seven</b> of the 37 files open with &lsquo;Known result:&rsquo;, the rest say &lsquo;Part of: &hellip; (known result; see &hellip;)&rsquo;. So the whole folder is, according to the source itself, <i>known</i> theory set up again in Lean in just the form the proof needs; the sources named in the headers are Fontaine, Colmez, Kisin, Liu, Berger, Bloch–Kato, Tate, Ax and others. Whether that is right I cannot judge; I only report what it says.")
        + P("<b>Wie gebruikt dit buiten de map?</b> Door de importregels in alle %d bestanden onder <code>src/</code> na te lopen: %d bestanden buiten de map importeren iets uit <code>Lib.PadicHodge</code>, waarvan %d in <code>New/</code> (het eigen werk van dit bewijs): <code>New/Lift/CupProductBound</code>, <code>ExponentLattices</code>, <code>ExponentTheorems</code> en <code>New/Selmer/DeterminantBound</code>. Per submap: Crystalline %d bestanden, PeriodRings %d, BlochKato %d, Characters %d, Comparison %d, WachGamma %d, WachKisin %d (een bestand kan meer dan één submap importeren). De langste importketen <i>binnen</i> de map is %d stappen lang; onderaan staan de periodenringen (<code>Ainf</code> op diepte 1, <code>BdR</code> op 5, <code>Crystalline/Defs</code> op 6), ver erboven <code>BlochKato</code> en <code>Characters/LocalCharacters</code> (beide op 21; de bovenste laag, 22, is <code>WachGamma/GaloisOnFrames</code>). Een importketen is een volgorde van bestanden en geen ideeënboom; ik lees er alleen uit dat de rangformule en de karakterstelling ver boven de periodenringen staan.".replace("%d", "%s") % (nsrc, len(outside), n_new, used_n["Crystalline"], used_n["PeriodRings"], used_n["BlochKato"], used_n["Characters"], used_n["Comparison"], used_n["WachGamma"], used_n["WachKisin"], max(depth.values())),
            "<b>Who uses it outside the folder?</b> By going through the import lines of all %s files under <code>src/</code>: %s files outside the folder import something from <code>Lib.PadicHodge</code>, of which %s are in <code>New/</code> (this proof&rsquo;s own work): <code>New/Lift/CupProductBound</code>, <code>ExponentLattices</code>, <code>ExponentTheorems</code> and <code>New/Selmer/DeterminantBound</code>. Per subfolder: Crystalline %s files, PeriodRings %s, BlochKato %s, Characters %s, Comparison %s, WachGamma %s, WachKisin %s (a file can import more than one subfolder). The longest import chain <i>inside</i> the folder is %s steps long; at the bottom are the period rings (<code>Ainf</code> at depth 1, <code>BdR</code> at 5, <code>Crystalline/Defs</code> at 6), far above them <code>BlochKato</code> and <code>Characters/LocalCharacters</code> (both at 21; the top layer, 22, is <code>WachGamma/GaloisOnFrames</code>). An import chain is an order of files and not a tree of ideas; all I read from it is that the rank formula and the character theorem sit far above the period rings." % (nsrc, len(outside), n_new, used_n["Crystalline"], used_n["PeriodRings"], used_n["BlochKato"], used_n["Characters"], used_n["Comparison"], used_n["WachGamma"], used_n["WachKisin"], max(depth.values())))
        + src("Bestanden en regels, de importketen en de lijst van bestanden buiten de map heb ik met een script geteld (elke keer als de les gebouwd wordt, met controles). De derde kolom van de tabel is mijn samenvatting van de koppen (open elke submap voor het origineel). Welk bestand buiten de map precies welk onderdeel gebruikt, heb ik alleen op het niveau van de importregel bekeken.",
              "I counted files and lines, the import chain and the list of files outside the folder with a script (each time the lesson is built, with checks). The third column of the table is my summary of the headers (open each subfolder for the original). Which file outside the folder uses which part exactly I only looked at at the level of the import line."))
    b += subject(2, "Periodenringen: een venster op de Galoiswerking", "Period rings: a window onto the Galois action",
        P("Het probleem in één beeld. De Galoisgroep <i>G</i><sub><i>p</i></sub> van ℚ<sub><i>p</i></sub> werkt op een ruimte <i>T</i> (de representatie), en de werking is in het algemeen een wirwar van matrices. In de p-adische Hodge-theorie vergelijkt men <i>T</i> met een grotere ruimte <i>B</i> ⊗ <i>T</i>, waar <i>B</i> een <b>periodenring</b> is: een ring met eigen werking van <i>G</i><sub><i>p</i></sub>, gekozen zodat de vaste vectoren van <i>B</i> ⊗ <i>T</i> de ruimte opspannen als <i>T</i> &lsquo;van geometrische oorsprong&rsquo; is. Dan kan men over <i>T</i> praten met de taal van lineaire algebra over ℚ<sub><i>p</i></sub> (gewichten, een Frobenius), in plaats van met matrices van een Galoisgroep. De ringen zijn de brug; een analogie (en alleen dat): zoals de Weil-representatie in <a href=\"l9-2.html\">les 9.2</a> in drie &lsquo;vensters&rsquo; werd opgeschreven, zijn de periodenringen vensters waarin <i>T</i> opnieuw wordt opgeschreven.",
          "The problem in one picture. The Galois group <i>G</i><sub><i>p</i></sub> of ℚ<sub><i>p</i></sub> acts on a space <i>T</i> (the representation), and in general the action is a tangle of matrices. In p-adic Hodge theory one compares <i>T</i> with a bigger space <i>B</i> ⊗ <i>T</i>, where <i>B</i> is a <b>period ring</b>: a ring with its own action of <i>G</i><sub><i>p</i></sub>, chosen so that the fixed vectors of <i>B</i> ⊗ <i>T</i> span the space if <i>T</i> is &lsquo;of geometric origin&rsquo;. Then one can talk about <i>T</i> in the language of linear algebra over ℚ<sub><i>p</i></sub> (weights, a Frobenius), instead of matrices of a Galois group. The rings are the bridge; an analogy (and only that): as the Weil representation in <a href=\"l9-2.html\">lesson 9.2</a> was written down in three &lsquo;windows&rsquo;, the period rings are windows in which <i>T</i> is written down again.")
        + P("In de map <code>PeriodRings/</code> staan zeven bestanden (1321 regels) die deze ringen bouwen. De kop van het hoofdbestand zegt wat er gebeurt, en wat de bron anders doet dan het leerboek:",
            "The folder <code>PeriodRings/</code> has seven files (1321 lines) that build these rings. The header of the main file says what happens, and what the source does differently from the textbook:")
        + pre(PH + "/PeriodRings/BdR.lean", 4, 9, "stands in place of B_cris", nl="de kop van <code>BdR.lean</code>", en="the header of <code>BdR.lean</code>")
        + P("Lees: Colmez&rsquo;s ring <i>B</i><sub>max</sub> staat <b>in plaats van</b> de gebruikelijke <i>B</i><sub>cris</sub>, en de periode <i>t</i> wordt gebouwd <b>zonder logaritmen</b>. In de rest van de bron heet die ring <code>Bcris</code> (zie <code>Defs.lean</code>); de naam is dus <i>B</i><sub>cris</sub>, de inhoud <i>B</i><sub>max</sub>. De periode <i>t</i> is het getal dat de volgende stelling beschrijft:",
            "Read: Colmez&rsquo;s ring <i>B</i><sub>max</sub> stands <b>in place of</b> the usual <i>B</i><sub>cris</sub>, and the period <i>t</i> is built <b>without logarithms</b>. In the rest of the source that ring is called <code>Bcris</code> (see <code>Defs.lean</code>); so the name is <i>B</i><sub>cris</sub>, the content <i>B</i><sub>max</sub>. The period <i>t</i> is the element that the following statement describes:")
        + pre(PH + "/PeriodRings/BdR.lean", 94, 95, "φ(t) = pt", nl="de docstring van <code>exists_tPeriod</code>", en="the docstring of <code>exists_tPeriod</code>")
        + P("In woorden: <i>t</i> is een element waarop de Frobenius φ werkt als vermenigvuldigen met <i>p</i>, en waarop elk element <i>g</i> van de Galoisgroep werkt als vermenigvuldigen met de cyclotomische karakter-waarde χ(<i>g</i>). Een <b>analogie</b> (en niet meer): <i>t</i> speelt de rol die 2π<i>i</i> speelt voor e<sup>2π<i>ix</i></sup>, het getal waarmee de exponentiële afbeelding de eenheidswortels uit de optelling haalt; dat <i>g</i> hem met χ(<i>g</i>) vermenigvuldigt is het p-adische beeld van &lsquo;de Galoisgroep laat de eenheidswortels <i>p</i><sup><i>n</i></sup>-de machten nemen&rsquo;. Het bewijs dat zo&rsquo;n <i>t</i> bestaat is een paar tientallen regels tactieken die ik niet heb gevolgd.",
            "In words: <i>t</i> is an element on which the Frobenius φ acts as multiplication by <i>p</i>, and on which every element <i>g</i> of the Galois group acts as multiplication by the value χ(<i>g</i>) of the cyclotomic character. An <b>analogy</b> (and no more): <i>t</i> plays the role that 2π<i>i</i> plays for e<sup>2π<i>ix</i></sup>, the number with which the exponential map takes the roots of unity out of the addition; that <i>g</i> multiplies it by χ(<i>g</i>) is the p-adic picture of &lsquo;the Galois group lets the roots of unity take <i>p</i><sup><i>n</i></sup>-th powers&rsquo;. The proof that such a <i>t</i> exists is a few tens of lines of tactics that I did not follow.")
        + P("De overige zes bestanden van de map bouwen de ringen zelf: <i>C</i><sub><i>p</i></sub> met zijn gehelen (<code>CpIntegers</code>), de ring <i>A</i><sub>inf</sub> met zijn kern θ (<code>Ainf</code>, <code>ThetaKernel</code>), Colmez&rsquo;s <i>A</i><sub>max</sub> (<code>AmaxStructure</code>), <i>B</i><sub>dR</sub><sup>+</sup> (<code>BdRPlus</code>) en de kern van de fundamentele exacte rij (<code>FundamentalKernel</code>). Dat dit &lsquo;de gebruikelijke gereedschapskist&rsquo; is, zeggen de koppen (&lsquo;Fontaine&rsquo;s period rings and the fundamental exact sequence&rsquo;); de inhoud heb ik niet gelezen.",
            "The other six files of the folder build the rings themselves: <i>C</i><sub><i>p</i></sub> with its integers (<code>CpIntegers</code>), the ring <i>A</i><sub>inf</sub> with its kernel θ (<code>Ainf</code>, <code>ThetaKernel</code>), Colmez&rsquo;s <i>A</i><sub>max</sub> (<code>AmaxStructure</code>), <i>B</i><sub>dR</sub><sup>+</sup> (<code>BdRPlus</code>) and the kernel of the fundamental exact sequence (<code>FundamentalKernel</code>). That this is &lsquo;the usual toolbox&rsquo; is what the headers say (&lsquo;Fontaine&rsquo;s period rings and the fundamental exact sequence&rsquo;); I did not read the content.")
        + src("Gelezen als tekst: " + lnk(PH + "/PeriodRings/BdR.lean", 4, 9) + " en " + lnk(PH + "/PeriodRings/BdR.lean", 94, 95) + "; de koppen van de andere zes bestanden in " + lnk(PH + "/PeriodRings") + ". De vergelijking met 2π<i>i</i> is een standaardgedachte uit de leerboeken (Fontaine) en staat niet in de Lean-tekst. De bron noemt voor deze ringen Colmez (1998), Fontaine (1994) en Caruso (2019); ik heb geen van die drie gelezen.",
              "Read as text: " + lnk(PH + "/PeriodRings/BdR.lean", 4, 9) + " and " + lnk(PH + "/PeriodRings/BdR.lean", 94, 95) + "; the headers of the other six files in " + lnk(PH + "/PeriodRings") + ". The comparison with 2π<i>i</i> is a standard idea from the textbooks (Fontaine) and is not in the Lean text. For these rings the source names Colmez (1998), Fontaine (1994) and Caruso (2019); I read none of the three."))
    b += subject(3, "Kristallijn: de vaste vectoren spannen op", "Crystalline: the fixed vectors span",
        P("Nu de definities waar de rest van de map aan hangt. Neem een representatie <i>ρ</i> van een groep Γ op een eindig vrije ℤ<sub><i>p</i></sub>-module <i>T</i>, met een homomorfisme <i>j</i> van Γ naar <i>G</i><sub><i>p</i></sub> met open beeld (in de bron is Γ meestal <i>G</i><sub><i>p</i></sub> zelf of een open deel ervan). Dit zijn de definities, letterlijk:",
          "Now the definitions that the rest of the folder hangs on. Take a representation <i>ρ</i> of a group Γ on a finite free ℤ<sub><i>p</i></sub>-module <i>T</i>, with a homomorphism <i>j</i> from Γ to <i>G</i><sub><i>p</i></sub> with open image (in the source Γ is usually <i>G</i><sub><i>p</i></sub> itself or an open part of it). These are the definitions, verbatim:")
        + pre(PH + "/Crystalline/Defs.lean", 44, 49, "IsCrystalline := IsAdmissible ρ ⊤", nl="<code>IsAdmissible</code> en <code>IsCrystalline</code>", en="<code>IsAdmissible</code> and <code>IsCrystalline</code>")
        + pre(PH + "/Crystalline/Defs.lean", 79, 81, "IsPotCrys", nl="<code>IsPotCrys</code>", en="<code>IsPotCrys</code>")
        + P("Dus: <i>T</i> is <b>kristallijn</b> als de elementen van <i>B</i> ⊗ <i>T</i> die door heel Γ worden vastgehouden, <i>B</i> ⊗ <i>T</i> opspannen (hier is <i>B</i> de ring <code>Bcris</code>). <b>Potentieel kristallijn</b> is hetzelfde met alleen de <i>g</i> met <i>j</i>(<i>g</i>) dicht bij 1 (&lsquo;nearOne&rsquo;), dus na het verkleinen van de groep tot een open ondergroep. Een kristallijne representatie is potentieel kristallijn; de omgekeerde richting heeft een eigen stelling in <code>GoodCriterion.lean</code>: potentieel kristallijn met traagheid die triviaal werkt op <code>D_pcris</code> is kristallijn (de koppen zeggen het zo). Mijn losse omschrijving van &lsquo;kristallijn&rsquo; in <i>één</i> zin (geen definitie uit de bron): <b>geometrische oorsprong van het goede soort</b>. Voor elliptische krommen met <b>goede reductie</b> in <i>p</i> is de representatie kristallijn (standaard, Fontaine–Messing en Faltings; niet in de bron); bij een kromme met multiplicatieve reductie, zoals de kromme van geleider 11 in <i>p</i> = 11, is de representatie <i>semi-stabiel</i> maar niet kristallijn, en daarvoor is dit hele hoofdstuk niet bedoeld.",
            "So: <i>T</i> is <b>crystalline</b> if the elements of <i>B</i> ⊗ <i>T</i> held fixed by all of Γ span <i>B</i> ⊗ <i>T</i> (here <i>B</i> is the ring <code>Bcris</code>). <b>Potentially crystalline</b> is the same with only the <i>g</i> with <i>j</i>(<i>g</i>) near 1 (&lsquo;nearOne&rsquo;), so after shrinking the group to an open subgroup. A crystalline representation is potentially crystalline; the other direction has its own theorem in <code>GoodCriterion.lean</code>: potentially crystalline with inertia acting trivially on <code>D_pcris</code> is crystalline (the headers put it that way). My loose description of &lsquo;crystalline&rsquo; in <i>one</i> sentence (not a definition from the source): <b>geometric origin of the good kind</b>. For elliptic curves with <b>good reduction</b> at <i>p</i> the representation is crystalline (standard, Fontaine–Messing and Faltings; not in the source); for a curve with multiplicative reduction, like the curve of conductor 11 at <i>p</i> = 11, the representation is <i>semistable</i> but not crystalline, and this whole chapter is not meant for that case.")
        + P("Wat ik hier <b>niet</b> beweer: dat deze definitie dezelfde is als de leerboekdefinitie (<i>D</i><sub>cris</sub>(<i>V</i>) heeft dimensie dim <i>V</i>). De kop van <code>RegularityFrobenius.lean</code> zegt dat de bron &lsquo;crystalline&rsquo; definieert &lsquo;by the condition that the invariants span&rsquo;, met Colmez&rsquo;s <i>B</i><sub>max</sub> als periodenring, op abstracte modulen over een p-adische coëfficiëntenring; de verwantschap met het leerboek is een zaak van de bron en haar referenties (Fontaine, Brinon–Conrad).",
            "What I do <b>not</b> claim: that this definition is the same as the textbook definition (<i>D</i><sub>cris</sub>(<i>V</i>) has dimension dim <i>V</i>). The header of <code>RegularityFrobenius.lean</code> says that the source defines &lsquo;crystalline&rsquo; &lsquo;by the condition that the invariants span&rsquo;, with Colmez&rsquo;s <i>B</i><sub>max</sub> as period ring, on abstract modules over a p-adic coefficient ring; the relation with the textbook is a matter for the source and its references (Fontaine, Brinon–Conrad).")
        + src("Gelezen als tekst: " + lnk(PH + "/Crystalline/Defs.lean", 44, 49) + ", " + lnk(PH + "/Crystalline/Defs.lean", 79, 81) + ", de koppen van " + lnk(PH + "/Crystalline/RegularityFrobenius.lean", 3, 12) + " en " + lnk(PH + "/Crystalline/GoodCriterion.lean", 3, 7) + ". De uitspraken over goede reductie en semi-stabiele reductie zijn standaardfeiten die ik niet uit de bron heb en niet heb nagecontroleerd.",
              "Read as text: " + lnk(PH + "/Crystalline/Defs.lean", 44, 49) + ", " + lnk(PH + "/Crystalline/Defs.lean", 79, 81) + ", the headers of " + lnk(PH + "/Crystalline/RegularityFrobenius.lean", 3, 12) + " and " + lnk(PH + "/Crystalline/GoodCriterion.lean", 3, 7) + ". The statements about good and semistable reduction are standard facts that I do not have from the source and did not check."))
    b += subject(4, "Hodge–Tate-gewichten: sprongen", "Hodge–Tate weights: jumps",
        P("Het tweede soort getal dat bij zo&rsquo;n representatie hoort zijn de <b>gewichten</b>, in de bron <b>sprongen</b> (&lsquo;jumps&rsquo;) genoemd. Dit is de definitie van een vector met gewicht <i>u</i>, en van het aantal keer dat <i>u</i> voorkomt:",
          "The second kind of number belonging to such a representation are the <b>weights</b>, called <b>jumps</b> in the source. This is the definition of a vector of weight <i>u</i>, and of the number of times <i>u</i> occurs:")
        + pre(PH + "/Crystalline/Defs.lean", 83, 86, "(cyclotomicGp (toGp g) ^ (-u)).1 • y", nl="<code>HasHodgeTateWeight</code>", en="<code>HasHodgeTateWeight</code>")
        + pre(PH + "/Crystalline/Defs.lean", 95, 101, "def HasJumps", nl="<code>jump</code> en <code>HasJumps</code>", en="<code>jump</code> and <code>HasJumps</code>")
        + P("<b>Let op het teken.</b> Een vector heeft gewicht <i>u</i> als de groep hem vermenigvuldigt met χ<sup>−<i>u</i></sup>. Het cyclotomische karakter χ zelf werkt als χ<sup>1</sup> = χ<sup>−<i>u</i></sup> met <i>u</i> = −1: <b>χ heeft sprong −1</b>. Dat stemt met <code>InClass.of_cyclotomic_pow</code> (<code>PairingDefs.lean</code>, regels 19 tot 21): een representatie waarop <i>g</i> werkt als χ<sup><i>c</i></sup> heeft de sprong {−<i>c</i>}. In veel leerboeken heeft het cyclotomische karakter gewicht +1; de bron kiest dus het tegenovergestelde teken, en alle getallen van mij hieronder volgen de bron.",
            "<b>Watch the sign.</b> A vector has weight <i>u</i> if the group multiplies it by χ<sup>−<i>u</i></sup>. The cyclotomic character χ itself acts as χ<sup>1</sup> = χ<sup>−<i>u</i></sup> with <i>u</i> = −1: <b>χ has jump −1</b>. This agrees with <code>InClass.of_cyclotomic_pow</code> (<code>PairingDefs.lean</code>, lines 19 to 21): a representation on which <i>g</i> acts as χ<sup><i>c</i></sup> has the jump {−<i>c</i>}. In many textbooks the cyclotomic character has weight +1; so the source picks the opposite sign, and all my numbers below follow the source.")
        + P("De eerste stelling over deze gewichten is dat er precies zoveel zijn als de rang:",
            "The first theorem about these weights is that there are exactly as many as the rank:")
        + pre(PH + "/Crystalline/HodgeTateFrame.lean", 172, 177, "cardinality the rank of T", nl="<code>IsPotCrys.exists_hasJumps</code>, de docstring", en="<code>IsPotCrys.exists_hasJumps</code>, the docstring")
        + P("Dus een potentieel kristallijne <i>T</i> van rang <i>r</i> heeft, bij elke inbedding γ, een multiverzameling van <i>r</i> gehele sprongen. Mijn lezing: dat de sprongen goed gedefinieerd zijn rust op het feit dat twee verschillende gewichten elkaar niet kunnen verstoren; dat is wat Tate&rsquo;s stelling in <code>NearOne.lean</code> zegt:",
            "So a potentially crystalline <i>T</i> of rank <i>r</i> has, at each embedding γ, a multiset of <i>r</i> integer jumps. My reading: that the jumps are well defined rests on the fact that two different weights cannot disturb each other; that is what Tate&rsquo;s theorem in <code>NearOne.lean</code> says:")
        + pre(PH + "/TateSen/NearOne.lean", 53, 56, "then x = 0", nl="Tate&rsquo;s stelling, docstring", en="Tate&rsquo;s theorem, docstring")
        + P("Voor het speelgoed hierna heb ik één standaardfeit nodig (niet uit de bron): voor een elliptische kromme <i>E</i> met goede reductie in <i>p</i> is <i>V</i><sub><i>p</i></sub>(<i>E</i>) ⊗ <i>C</i><sub><i>p</i></sub> ≅ <i>C</i><sub><i>p</i></sub> ⊕ <i>C</i><sub><i>p</i></sub>(1) (Tate). In het teken van de bron: de sprongen zijn <b>{0, −1}</b>, de ene eigenwaarde-lijn heeft gewicht 0 en de andere gedraagt zich als χ.",
            "For the toy below I need one standard fact (not from the source): for an elliptic curve <i>E</i> with good reduction at <i>p</i>, <i>V</i><sub><i>p</i></sub>(<i>E</i>) ⊗ <i>C</i><sub><i>p</i></sub> ≅ <i>C</i><sub><i>p</i></sub> ⊕ <i>C</i><sub><i>p</i></sub>(1) (Tate). In the source&rsquo;s sign: the jumps are <b>{0, −1}</b>, one line has weight 0 and the other behaves like χ.")
        + src("Bron: " + lnk(PH + "/Crystalline/Defs.lean", 83, 86) + ", " + lnk(PH + "/Crystalline/Defs.lean", 95, 101) + ", " + lnk(PH + "/Crystalline/PairingDefs.lean", 19, 21) + ", " + lnk(PH + "/Crystalline/HodgeTateFrame.lean", 172, 177) + " en " + lnk(PH + "/TateSen/NearOne.lean", 53, 56) + ". Alleen de uitspraken zijn gelezen, geen bewijs. De titels van de bestanden zeggen dat hier ook &lsquo;de Rham impliceert Hodge–Tate&rsquo; wordt bewezen (kop van <code>HodgeFrame.lean</code>); dat heb ik niet verder bekeken.",
              "Source: " + lnk(PH + "/Crystalline/Defs.lean", 83, 86) + ", " + lnk(PH + "/Crystalline/Defs.lean", 95, 101) + ", " + lnk(PH + "/Crystalline/PairingDefs.lean", 19, 21) + ", " + lnk(PH + "/Crystalline/HodgeTateFrame.lean", 172, 177) + " and " + lnk(PH + "/TateSen/NearOne.lean", 53, 56) + ". Only the statements were read, no proof. The headers say that &lsquo;de Rham implies Hodge–Tate&rsquo; is also proved here (header of <code>HodgeFrame.lean</code>); I did not look further."))
    trows = []
    for p in [q for q in PR if q <= 47]:
        if p == 11:
            trows.append([str(p), str(nE[p]), mn(ap[p]), N("slechte prime (multiplicatief)", "bad prime (multiplicative)"), "–", "–"])
        else:
            v = val(ap[p], p)
            kind = N("supersingulier", "supersingular") if slopes(p) == ("1/2", "1/2") else N("ordinair", "ordinary")
            sl = "1/2, 1/2" if slopes(p) == ("1/2", "1/2") else "0, 1"
            tr = "X² %s %s X + %d" % ("−" if ap[p] > 0 else "+", abs(ap[p]), p) if ap[p] != 0 else "X² + %d" % p
            trows.append([str(p), str(nE[p]), mn(ap[p]), kind, tr, sl])
    b += subject(5, "Frobenius, killing-veeltermen en een klein voorbeeld", "Frobenius, killing polynomials and a small example",
        P("Het derde stuk gegevens is de <b>Frobenius</b>. Op de vaste vectoren van <i>B</i> ⊗ <i>T</i> werkt, behalve de Galoisgroep, ook de Frobenius φ van de ring <i>B</i>. In de leerboeken verpakt men dit in een Weil–Deligne-representatie. De bron doet iets nuchterders; dit is de kop van <code>RegularityFrobenius.lean</code>:",
          "The third piece of data is the <b>Frobenius</b>. On the fixed vectors of <i>B</i> ⊗ <i>T</i>, besides the Galois group, the Frobenius φ of the ring <i>B</i> also acts. In the textbooks one packs this into a Weil–Deligne representation. The source does something more down to earth; this is the header of <code>RegularityFrobenius.lean</code>:")
        + pre(PH + "/Crystalline/RegularityFrobenius.lean", 3, 9, "replace the Weil–Deligne representation", nl="de kop", en="the header")
        + P("<b>Veeltermen die de Frobenius doden</b> vervangen dus de Weil–Deligne-representatie. De definitie:",
            "So <b>polynomials that kill the Frobenius</b> replace the Weil–Deligne representation. The definition:")
        + pre(PH + "/Crystalline/Defs.lean", 111, 113, "IsKilledBy P", nl="<code>IsKilledBy</code>", en="<code>IsKilledBy</code>")
        + P("In woorden: een veelterm <i>P</i> <b>doodt</b> (<i>s</i>, <i>m</i>) als <i>T</i> potentieel kristallijn is en <i>P</i> toegepast op de lineaire Frobenius β<sub><i>s</i>,<i>m</i></sub> nul is. Het gegeven van de Frobenius is dus niet zijn matrix maar een veelterm die hem opheft, in de geest van een karakteristieke veelterm. Die vorm komt terug in de limietstelling die in <a href=\"l11-2.html\">les 11.2</a> in de tabel staat (&lsquo;killing polynomials of bounded degree pass to r&rsquo;).",
            "In words: a polynomial <i>P</i> <b>kills</b> (<i>s</i>, <i>m</i>) if <i>T</i> is potentially crystalline and <i>P</i> applied to the linear Frobenius β<sub><i>s</i>,<i>m</i></sub> is zero. So the datum of the Frobenius is not its matrix but a polynomial that annihilates it, in the spirit of a characteristic polynomial. That form returns in the limit theorem that is in the table of <a href=\"l11-2.html\">lesson 11.2</a> (&lsquo;killing polynomials of bounded degree pass to r&rsquo;).")
        + P("<b>Het speelgoed: de kromme van geleider 11.</b> Neem de elliptische kromme <i>E</i>: <i>y</i>² + <i>y</i> = <i>x</i>³ − <i>x</i>² − 10<i>x</i> − 20. Voor elk priemgetal <i>p</i> telt men de punten over <i>F</i><sub><i>p</i></sub> door alle <i>x</i> en <i>y</i> te proberen (plus het punt in het oneindige): #<i>E</i>(<i>F</i><sub><i>p</i></sub>) en <i>a</i><sub><i>p</i></sub> = <i>p</i> + 1 − #<i>E</i>(<i>F</i><sub><i>p</i></sub>). Voor alle 46 priemgetallen tot 200 heb ik gecontroleerd dat <i>a</i><sub><i>p</i></sub> gelijk is aan de coëfficiënt van <i>q</i><sup><i>p</i></sup> in <i>q</i>∏(1 − <i>q</i><sup><i>n</i></sup>)²(1 − <i>q</i><sup>11<i>n</i></sup>)² = η(<i>z</i>)²η(11<i>z</i>)², de modulaire vorm van gewicht 2 en niveau 11 (<a href=\"p4-1.html\">P4.1</a>, <a href=\"p4-2.html\">P4.2</a>). Dat de twee overeenkomen is de bekende modulariteit van deze kromme; ik heb dat getal voor getal gezien tot 200 en niet bewezen.",
            "<b>The toy: the curve of conductor 11.</b> Take the elliptic curve <i>E</i>: <i>y</i>² + <i>y</i> = <i>x</i>³ − <i>x</i>² − 10<i>x</i> − 20. For each prime <i>p</i> one counts the points over <i>F</i><sub><i>p</i></sub> by trying all <i>x</i> and <i>y</i> (plus the point at infinity): #<i>E</i>(<i>F</i><sub><i>p</i></sub>) and <i>a</i><sub><i>p</i></sub> = <i>p</i> + 1 − #<i>E</i>(<i>F</i><sub><i>p</i></sub>). For all 46 primes up to 200 I checked that <i>a</i><sub><i>p</i></sub> equals the coefficient of <i>q</i><sup><i>p</i></sup> in <i>q</i>∏(1 − <i>q</i><sup><i>n</i></sup>)²(1 − <i>q</i><sup>11<i>n</i></sup>)² = η(<i>z</i>)²η(11<i>z</i>)², the modular form of weight 2 and level 11 (<a href=\"p4-1.html\">P4.1</a>, <a href=\"p4-2.html\">P4.2</a>). That the two agree is the well-known modularity of this curve; I saw it number by number up to 200 and did not prove it.")
        + P("Wat de Frobenius op <i>D</i><sub>cris</sub> doet, is voor zo&rsquo;n kromme een standaardfeit (Katz–Messing, niet uit de bron): zijn karakteristieke veelterm is <i>X</i>² − <i>a</i><sub><i>p</i></sub><i>X</i> + <i>p</i>. Die veelterm is dus in de zin van <code>IsKilledBy</code> een veelterm die de Frobenius doodt, bij elk goed priemgetal <i>p</i> ≠ 11. De Hodge-sprongen zijn 0 en 1 (in het gewone teken; −1 en 0 in dat van de bron, zie sectie 4). De <b>Newton-veelhoek</b> van de wortels (de <i>p</i>-adische waarderingen van de twee wortels α, β met αβ = <i>p</i>): is <i>p</i> niet een deler van <i>a</i><sub><i>p</i></sub>, dan zijn de waarderingen 0 en 1 (&lsquo;ordinair&rsquo;, gelijk aan de Hodge-hellingen); deelt <i>p</i> het getal <i>a</i><sub><i>p</i></sub>, dan zijn ze allebei 1/2 (&lsquo;supersingulier&rsquo;). Onder de 45 goede priemgetallen tot 200 zijn de supersingulieren precies <b>2, 19, 29 en 199</b>; de andere 41 zijn ordinair. Voor <i>p</i> ≥ 5 betekent supersingulier <i>a</i><sub><i>p</i></sub> = 0 (door de grens van Hasse hieronder); voor <i>p</i> = 2 is <i>a</i><sub>2</sub> = −2 en de wortels zijn −1 ± <i>i</i>, met waardering 1/2 want (1 + <i>i</i>)(1 − <i>i</i>) = 2.",
            "What the Frobenius does on <i>D</i><sub>cris</sub> is, for such a curve, a standard fact (Katz–Messing, not from the source): its characteristic polynomial is <i>X</i>² − <i>a</i><sub><i>p</i></sub><i>X</i> + <i>p</i>. In the sense of <code>IsKilledBy</code> that polynomial therefore kills the Frobenius, at each good prime <i>p</i> ≠ 11. The Hodge jumps are 0 and 1 (in the usual sign; −1 and 0 in the source&rsquo;s, see section 4). The <b>Newton polygon</b> of the roots (the <i>p</i>-adic valuations of the two roots α, β with αβ = <i>p</i>): if <i>p</i> does not divide <i>a</i><sub><i>p</i></sub>, the valuations are 0 and 1 (&lsquo;ordinary&rsquo;, equal to the Hodge slopes); if <i>p</i> divides <i>a</i><sub><i>p</i></sub>, both are 1/2 (&lsquo;supersingular&rsquo;). Among the 45 good primes up to 200 the supersingular ones are exactly <b>2, 19, 29 and 199</b>; the other 41 are ordinary. For <i>p</i> ≥ 5 supersingular means <i>a</i><sub><i>p</i></sub> = 0 (by Hasse&rsquo;s bound below); for <i>p</i> = 2 we have <i>a</i><sub>2</sub> = −2 and the roots are −1 ± <i>i</i>, with valuation 1/2 because (1 + <i>i</i>)(1 − <i>i</i>) = 2.")
        + tab([N("priemgetal <i>p</i>", "prime <i>p</i>"), "#<i>E</i>(<i>F</i><sub><i>p</i></sub>)", "<i>a</i><sub><i>p</i></sub>", N("type", "type"), N("veelterm die Frobenius doodt", "polynomial killing Frobenius"), N("hellingen van de wortels", "slopes of the roots")], trows)
        + P("Twee dingen om te onthouden. (1) De Newton-hellingen liggen, na sommeren, op of boven de Hodge-hellingen en hebben dezelfde som 1 = <i>v</i><sub><i>p</i></sub>(<i>p</i>): het eerste is hier triviaal omdat de wortels gehele algebraïsche getallen zijn, de gelijke som volgt uit αβ = <i>p</i>. (Mazur&rsquo;s ongelijkheid en zwakke toelaatbaarheid zijn de algemene vormen; die staan niet in deze les.) (2) Voor alle 45 goede priemgetallen tot 200 geldt de grens van Hasse, <i>a</i><sub><i>p</i></sub>² ≤ 4<i>p</i>: de twee wortels zijn dan een paar complex geconjugeerde getallen met absolute waarde √<i>p</i>. Dat is het kleine broertje van het onderwerp van de cursus: een &lsquo;Riemann-hypothese voor krommen over een eindig lichaam&rsquo; (standaard, Hasse 1933 voor deze krommen); een vergelijking, geen onderdeel van het bewijs.",
            "Two things to remember. (1) The Newton slopes lie, after adding up, on or above the Hodge slopes and have the same sum 1 = <i>v</i><sub><i>p</i></sub>(<i>p</i>): the first is trivial here because the roots are algebraic integers, the equal sum follows from αβ = <i>p</i>. (Mazur&rsquo;s inequality and weak admissibility are the general forms; they are not in this lesson.) (2) For all 45 good primes up to 200 Hasse&rsquo;s bound holds, <i>a</i><sub><i>p</i></sub>² ≤ 4<i>p</i>: the two roots are then a pair of complex conjugates of absolute value √<i>p</i>. That is the little sibling of the subject of the course: a &lsquo;Riemann hypothesis for curves over a finite field&rsquo; (standard, Hasse 1933 for these curves); a comparison, not part of the proof.")
        + P("Kies hieronder een priemgetal en lees alles af (de telling gebeurt in je browser):",
            "Pick a prime below and read everything off (the count is done in your browser):")
        + """<div class="figure"><div class="controls">
<label>p <select id="w1p" onchange="w1()">""" + "".join('<option%s>%d</option>' % (" selected" if p == 19 else "", p) for p in PR) + """</select></label></div>
<div id="w1out"></div></div>"""
        + P("Dit is het alleen-de-vorm-beeld van wat de map regelt: voor elke goede <i>p</i> een gewichtspaar (de Hodge-sprongen) en een Frobenius-veelterm (de Newton-hellingen), samen met de eis dat ze bij elkaar passen. Hoe de bron die eis formeel maakt, en wat precies de &lsquo;eigenwaarden van de Frobenius&rsquo; zijn in zijn eigen taal (een lineaire afbeelding β op <i>B</i> ⊗ <i>T</i>), heb ik niet gevolgd.",
            "This is the shape-only picture of what the folder regulates: for each good <i>p</i> a pair of weights (the Hodge jumps) and a Frobenius polynomial (the Newton slopes), together with the requirement that they fit. How the source makes that requirement formal, and what exactly the &lsquo;eigenvalues of Frobenius&rsquo; are in its own language (a linear map β on <i>B</i> ⊗ <i>T</i>), I did not follow.")
        + src("Gelezen als tekst: " + lnk(PH + "/Crystalline/RegularityFrobenius.lean", 3, 9) + " en " + lnk(PH + "/Crystalline/Defs.lean", 103, 113) + ". De puntentellingen (alle priemgetallen tot 200, in Python met twee methoden voor <i>p</i> ≤ 31 en met de vergelijking met het η-product voor alle 46), de Newton-hellingen, de lijst 2, 19, 29, 199 en de grens van Hasse heb ik zelf nagerekend; de widget ook met Node, op dezelfde waarden. De karakteristieke veelterm van de Frobenius op <i>D</i><sub>cris</sub> en de sprongen {0, 1} zijn standaardfeiten, niet uit de bron en niet door mij bewezen.",
              "Read as text: " + lnk(PH + "/Crystalline/RegularityFrobenius.lean", 3, 9) + " and " + lnk(PH + "/Crystalline/Defs.lean", 103, 113) + ". The point counts (all primes up to 200, in Python with two methods for <i>p</i> ≤ 31 and with the comparison to the η product for all 46), the Newton slopes, the list 2, 19, 29, 199 and Hasse&rsquo;s bound I recomputed myself; the widget also with Node, against the same values. The characteristic polynomial of Frobenius on <i>D</i><sub>cris</sub> and the jumps {0, 1} are standard facts, not from the source and not proved by me."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Welk gewicht (sprong) heeft het cyclotomische karakter χ in de conventie van de bron?", "Which weight (jump) does the cyclotomic character χ have in the source&rsquo;s convention?", "b",
         [("+1", "+1"), ("−1", "−1"), ("0", "0")]),
        ("Bij p = 19 is a<sub>19</sub> = 0 voor de kromme van geleider 11. Wat zijn de Newton-hellingen van de Frobenius?", "At p = 19 we have a<sub>19</sub> = 0 for the curve of conductor 11. What are the Newton slopes of the Frobenius?", "c",
         [("0 en 1", "0 and 1"), ("1 en 1", "1 and 1"), ("1/2 en 1/2", "1/2 and 1/2")]),
        ("Wat gebruikt de bron in plaats van een Weil–Deligne-representatie?", "What does the source use instead of a Weil–Deligne representation?", "a",
         [("veeltermen die een lineaire Frobenius doden", "polynomials that kill a linear Frobenius"), ("de matrix van de Frobenius in een vaste basis", "the matrix of the Frobenius in a fixed basis"), ("een Lie-algebra", "a Lie algebra")])]))
    js1 = r"""function w1Cnt(p){var n=1,x,y,f;for(x=0;x<p;x++){f=((x*x*x-x*x-10*x-20)%p+p)%p;for(y=0;y<p;y++){if(((y*y+y-f)%p+p)%p===0)n++;}}return n;}
function w1Val(a,p){if(a===0)return -1;var v=0;a=Math.abs(a);while(a%p===0){a=a/p;v++;}return v;}
function w1Primes(n){var r=[],p,d,ok;for(p=2;p<=n;p++){ok=true;for(d=2;d*d<=p;d++)if(p%d===0){ok=false;break;}if(ok)r.push(p);}return r;}
function w1Mn(n){return n<0?'\u2212'+(-n):''+n;}
function w1Poly(a,p){var s='X\u00b2';if(a>0)s+=' \u2212 '+a+' X';else if(a<0)s+=' + '+(-a)+' X';return s+' + '+p;}
function w1Info(p){var n=w1Cnt(p),a=p+1-n,v=w1Val(a,p),bad=(p===11),ss=(!bad&&(a===0||v>=1));
return {p:p,n:n,a:a,bad:bad,ss:ss,disc:a*a-4*p,sl:bad?null:(ss?['1/2','1/2']:['0','1'])};}
function w1(){var p=parseInt(document.getElementById('w1p').value,10);
function B(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
var r=w1Info(p),h='<table class="nice"><tr><th>p</th><th>#E(F<sub>p</sub>)</th><th>a<sub>p</sub> = p + 1 \u2212 #E</th><th>'+B('veelterm','polynomial')+'</th><th>'+B('hellingen','slopes')+'</th><th>'+B('type','type')+'</th></tr>';
if(r.bad){h+='<tr><td>'+r.p+'</td><td>'+r.n+'</td><td>'+w1Mn(r.a)+'</td><td>\u2013</td><td>\u2013</td><td>'+B('slechte prime: multiplicatieve reductie, niet kristallijn','bad prime: multiplicative reduction, not crystalline')+'</td></tr></table>';}
else{h+='<tr><td>'+r.p+'</td><td>'+r.n+'</td><td>'+w1Mn(r.a)+'</td><td>'+w1Poly(r.a,r.p)+'</td><td>'+r.sl[0]+', '+r.sl[1]+'</td><td>'+(r.ss?B('supersingulier','supersingular'):B('ordinair','ordinary'))+'</td></tr></table>';
h+='<p class="caption">'+B('Discriminant a\u00b2 \u2212 4p = '+r.disc+(r.disc<0?' < 0: de twee wortels zijn complex geconjugeerd, elk met absolute waarde \u221ap (grens van Hasse).':' (niet negatief).'),'Discriminant a\u00b2 \u2212 4p = '+r.disc+(r.disc<0?' < 0: the two roots are complex conjugates, each of absolute value \u221ap (Hasse bound).':' (not negative).'))+'</p>';
h+='<p class="caption">'+B('Hodge-hellingen (gewone teken): 0 en 1. Newton-hellingen: '+r.sl[0]+' en '+r.sl[1]+'. Som = 1 = v(p) in beide gevallen.','Hodge slopes (usual sign): 0 and 1. Newton slopes: '+r.sl[0]+' and '+r.sl[1]+'. Sum = 1 = v(p) in both cases.')+'</p>';}
var ps=w1Primes(199),ssl=[],i,t;for(i=0;i<ps.length;i++){if(ps[i]===11)continue;t=w1Info(ps[i]);if(t.ss)ssl.push(ps[i]);}
h+='<p class="caption">'+B('Supersingulier onder de goede priemgetallen tot 199: ','Supersingular among the good primes up to 199: ')+'<b>'+ssl.join(', ')+'</b></p>';
document.getElementById('w1out').innerHTML=h;}
document.addEventListener('DOMContentLoaded',w1);"""
    L["l11-1"] = page("11.1", "l10-6.html", "l11-2.html",
        ("Perioden, gewichten en Frobenius: de p-adische kant", "Periods, weights and Frobenius: the p-adic side"),
        ("Wat p-adische Hodge-theorie in dit bewijs is: een map van 37 bestanden die vertelt wat een Galois-representatie doet boven het priemgetal, met een klein voorbeeld dat je zelf kunt narekenen.",
         "What p-adic Hodge theory is in this proof: a folder of 37 files that says what a Galois representation does above the prime, with a small example you can recompute yourself."),
        b, js1,
        status=status("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Het bewijs waar dit bij hoort is een door Lean gecontroleerd beweerd bewijs, niet door referenten beoordeeld. Deze les is door AI geschreven op niveau C: alleen het idee. Ik heb de koppen en de definities gelezen en geen enkel bewijs in de map gevolgd; de bronnen die de koppen noemen (Fontaine, Colmez, Kisin, Liu en anderen) heb ik niet gelezen, en niets is gebouwd. De tellingen, de punten op de kromme en de Newton-hellingen heb ik zelf nagerekend; de standaardfeiten die ik daarbij gebruik (de karakteristieke veelterm van Frobenius, de sprongen {0, 1}) staan niet in de bron en heb ik niet bewezen.",
                      "Not a proof of the Riemann hypothesis, and not checked by a human. The proof this belongs to is a Lean-checked claimed proof, not refereed. This lesson was written by AI at level C: the idea only. I read the headers and the definitions and followed no proof in the folder; I did not read the sources the headers name (Fontaine, Colmez, Kisin, Liu and others), and nothing was built. I recomputed the counts, the points on the curve and the Newton slopes myself; the standard facts I use for that (the characteristic polynomial of Frobenius, the jumps {0, 1}) are not in the source and I did not prove them."))

    # ================================================================== 11.2
    b = ""
    res = [(PH + "/BlochKato/BlochKato.lean", "rang van de lokale Bloch–Kato-cocycles", "rank of the local Bloch–Kato cocycles", "Bloch–Kato"),
           (PH + "/Characters/LocalCharacters.lean", "karakters met eindig beeld op traagheid zijn potentieel kristallijn van gewicht 0", "characters with finite image on inertia are potentially crystalline of weight 0", "Conrad"),
           (PH + "/Limit/LocalLimit.lean", "limieten van kristallijne representaties met begrensde gewichten zijn kristallijn", "limits of crystalline representations with bounded weights are crystalline", "Liu"),
           (PH + "/Comparison/CrystallineLimit.lean", "Dwork&rsquo;s truc: een integrale kristallijne vergelijking met een uniforme noemer", "Dwork&rsquo;s trick: an integral crystalline comparison with a uniform denominator", "Kisin"),
           (PH + "/WachKisin/PeriodMatrixFrame.lean", "het Kisin-rooster van een kristallijn rooster bestaat", "the Kisin lattice of a crystalline lattice exists", "Kisin"),
           (PH + "/Crystalline/RegularityFrobenius.lean", "potentieel kristallijn: Hodge–Tate-sprongen en Frobenius-veeltermen (de rang-veel-sprongen-stelling staat in <code>HodgeTateFrame</code>)", "potentially crystalline: Hodge–Tate jumps and Frobenius polynomials (the rank-many-jumps theorem is in <code>HodgeTateFrame</code>)", "Fontaine"),
           (PH + "/TateSen/NearOne.lean", "Ax–Sen–Tate en Tate: de invarianten van C<sub>p</sub>(<i>i</i>) verdwijnen", "Ax–Sen–Tate and Tate: the invariants of C<sub>p</sub>(<i>i</i>) vanish", "Tate")]
    srcnames = {}
    for rel, _, _, who in res:
        t = io.open(os.path.join(ROOT, rel), encoding="utf-8").read()
        assert who in t[:3000], (rel, who)           # the author named in the table is named in the header or first 3000 chars
        srcnames[rel] = who
    rows = [[lnk(rel), N(nl, en), who] for rel, nl, en, who in res]
    b += subject(1, "Zeven bekende resultaten, één vorm", "Seven known results, one shape",
        P("Les 11.1 gaf de woorden. Deze les zegt wat de map <i>bewijst</i> en hoe de rest van het bewijs ervan gebruikmaakt. De hoofdlijn is dat dit geen nieuwe theorie is: de koppen noemen bij elk resultaat de oorspronkelijke bron. Ik heb zeven bestanden gekozen waarvan de kop of docstring een resultaat uitspreekt (de volledige lijst staat in <a href=\"l11-1.html\">11.1</a>):",
          "Lesson 11.1 gave the words. This lesson says what the folder <i>proves</i> and how the rest of the proof uses it. The main line is that this is not new theory: the headers name the original source for each result. I picked seven files whose header or docstring states a result (the full list is in <a href=\"l11-1.html\">11.1</a>):")
        + tab([N("bestand", "file"), N("wat het resultaat zegt (mijn samenvatting)", "what the result says (my summary)"), N("een naam uit de kop of docstring", "a name from the header or docstring")], rows)
        + P("Alle zeven hebben dezelfde vorm als in 11.1: een stelling over potentieel kristallijne <i>T</i> met een multiverzameling sprongen, een Frobenius-veelterm, of een rang. De rest van de les neemt er <b>vier</b> en laat zien waar ze in het bewijs zitten: de rangformule (sectie 2), de twist-stelling (3), de dualiteit (4) en wat er van de andere resultaten gebruikt wordt (5). De limietstelling en het Kisin-rooster heb ik alleen op koppen en docstrings gelezen.",
            "All seven have the same shape as in 11.1: a statement about potentially crystalline <i>T</i> with a multiset of jumps, a Frobenius polynomial, or a rank. The rest of the lesson takes <b>four</b> of them and shows where they sit in the proof: the rank formula (section 2), the twist theorem (3), the duality (4) and what is used of the other results (5). The limit theorem and the Kisin lattice I read only through headers and docstrings.")
        + src("De naam in de derde kolom komt letterlijk voor in het kopcommentaar of de docstring van het bestand (gecontroleerd met een script); de samenvatting in de tweede kolom is van mij. De lijst bronnen in de koppen is langer (bijvoorbeeld Bellaïche 2009, Berger 2004, Bhatt–Scholze 2023, Cais–Liu 2016); die artikelen heb ik niet gelezen.",
              "The name in the third column occurs literally in the header comment or docstring of the file (checked by a script); the summary in the second column is mine. The list of sources in the headers is longer (for instance Bellaïche 2009, Berger 2004, Bhatt–Scholze 2023, Cais–Liu 2016); I did not read those papers."))
    rtab = [[str(c), "{%s, %s}" % tuple(mn(u) for u in jumps(c)), str(sum(1 for u in jumps(c) if u < 0)), "<b>%d</b>" % rk[c]] for c in range(-3, 4)]
    b += subject(2, "De rangformule van Bloch–Kato", "The Bloch–Kato rank formula",
        P("Het eerste resultaat telt iets. <b>Z</b><sub><i>f</i></sub>(<i>T</i>) is de module van <i>kristallijne cocycles</i>: afbeeldingen <i>c</i>: Γ → <i>T</i> die van de vorm <i>g</i>(<i>y</i>) − <i>y</i> zijn voor een <i>y</i> in <i>B</i> ⊗ <i>T</i> (de definitie staat bij <code>crysCocycles</code>, <code>Defs.lean</code> regels 51 tot 54). Dat is de lokale Bloch–Kato-voorwaarde op cocycles; modulo de coboundaries geeft het de &lsquo;eindige&rsquo; cohomologie <i>H</i><sup>1</sup><sub><i>f</i></sub> (standaard; de kop van <code>DeterminantBound.lean</code> spreekt van &lsquo;Bloch–Kato finite condition at places above ℓ&rsquo; in de Selmer-groepen van <a href=\"l4-1.html\">les 4.1</a>). De kop en de formule:",
          "The first result counts something. <b>Z</b><sub><i>f</i></sub>(<i>T</i>) is the module of <i>crystalline cocycles</i>: maps <i>c</i>: Γ → <i>T</i> of the form <i>g</i>(<i>y</i>) − <i>y</i> for some <i>y</i> in <i>B</i> ⊗ <i>T</i> (the definition is <code>crysCocycles</code>, <code>Defs.lean</code> lines 51 to 54). That is the local Bloch–Kato condition on cocycles; modulo coboundaries it gives the &lsquo;finite&rsquo; cohomology <i>H</i><sup>1</sup><sub><i>f</i></sub> (standard; the header of <code>DeterminantBound.lean</code> speaks of &lsquo;Bloch–Kato finite condition at places above ℓ&rsquo; in the Selmer groups of <a href=\"l4-1.html\">lesson 4.1</a>). The header and the formula:")
        + pre(PH + "/BlochKato/BlochKato.lean", 3, 6, "Bloch–Kato finite local condition", nl="de kop van <code>BlochKato.lean</code>", en="the header of <code>BlochKato.lean</code>")
        + pre(PH + "/BlochKato/BlochKato.lean", 32, 36, "#{negative jumps in J}", nl="<code>crysCocycles.finrank_eq</code>, de docstring", en="<code>crysCocycles.finrank_eq</code>, the docstring")
        + P("In woorden: <b>de rang van Z<sub><i>f</i></sub>(<i>T</i>) is rk <i>T</i> plus [<i>G</i><sub><i>p</i></sub> : <i>j</i>(Γ)] maal het aantal <i>negatieve</i> sprongen</b>. De negatieve sprongen tellen wat in de leerboeken dim <i>D</i><sub>dR</sub>/Fil<sup>0</sup> heet (standaard, niet uit de bron). In het speelgoed (Γ = <i>G</i><sub><i>p</i></sub> en dus index 1, <i>T</i> = <i>T</i><sub><i>p</i></sub>(<i>E</i>) bij een goed priemgetal <i>p</i>, rang 2, sprongen {−1, 0} volgens sectie 4 van 11.1) komt er <b>2 + 1 = 3</b> uit. Dat is het toepassen van de formule op de sprongen, geen herberekening van de rang uit de definitie. Bij een twist met χ<sup><i>c</i></sup> verschuiven de sprongen naar {−<i>c</i>, −<i>c</i> − 1} (omdat χ<sup><i>c</i></sup> sprong −<i>c</i> heeft), en de rang wordt:",
            "In words: <b>the rank of Z<sub><i>f</i></sub>(<i>T</i>) is rk <i>T</i> plus [<i>G</i><sub><i>p</i></sub> : <i>j</i>(Γ)] times the number of <i>negative</i> jumps</b>. The negative jumps count what the textbooks call dim <i>D</i><sub>dR</sub>/Fil<sup>0</sup> (standard, not from the source). In the toy (Γ = <i>G</i><sub><i>p</i></sub> so index 1, <i>T</i> = <i>T</i><sub><i>p</i></sub>(<i>E</i>) at a good prime <i>p</i>, rank 2, jumps {−1, 0} by section 4 of 11.1) this gives <b>2 + 1 = 3</b>. That is applying the formula to the jumps, not recomputing the rank from the definition. For a twist by χ<sup><i>c</i></sup> the jumps shift to {−<i>c</i>, −<i>c</i> − 1} (because χ<sup><i>c</i></sup> has jump −<i>c</i>), and the rank becomes:")
        + tab([N("twist χ<sup><i>c</i></sup>, <i>c</i> =", "twist χ<sup><i>c</i></sup>, <i>c</i> ="), N("sprongen", "jumps"), N("negatieve sprongen", "negative jumps"), N("rang Z<sub><i>f</i></sub> = 2 + #negatief", "rank Z<sub><i>f</i></sub> = 2 + #negative")], rtab)
        + P("Een controle die ik zelf kan doen: voor <i>c</i> ≤ −1 zijn alle sprongen ≥ 0 en is de rang 2, even groot als de rang van de coboundaries (als <i>T</i> geen invariante vectoren heeft; dat heb ik niet nagegaan). Dat past bij de volgende stelling in hetzelfde bestand, <code>IsPotCrys.exists_coboundary_eq_smul</code> (regels 98 tot 101 van <code>BlochKato.lean</code>, alleen de uitspraak gelezen): als alle van-nul-verschillende sprongen positief zijn, is voor elke kristallijne cocycle <i>c</i> een veelvoud <i>t</i>·<i>c</i> met <i>t</i> ≠ 0 een coboundary, dus de kristallijne klassen zijn torsie.",
            "A check I can do myself: for <i>c</i> ≤ −1 all jumps are ≥ 0 and the rank is 2, as large as the rank of the coboundaries (if <i>T</i> has no invariant vectors; I did not check that). That fits the next statement in the same file, <code>IsPotCrys.exists_coboundary_eq_smul</code> (lines 98 to 101 of <code>BlochKato.lean</code>, only the statement read): if all jumps different from zero are positive, then for every crystalline cocycle <i>c</i> some multiple <i>t</i>·<i>c</i> with <i>t</i> ≠ 0 is a coboundary, so the crystalline classes are torsion.")
        + src("Gelezen als tekst: " + lnk(PH + "/BlochKato/BlochKato.lean", 3, 6) + ", " + lnk(PH + "/BlochKato/BlochKato.lean", 32, 36) + ", " + lnk(PH + "/Crystalline/Defs.lean", 51, 54) + ". De tabel is de formule toegepast op {−<i>c</i>, −<i>c</i> − 1} (mijn rekenwerk, gecontroleerd met een script); dat deze sprongen kloppen volgt uit het standaardfeit van 11.1 en de tekenregel van de bron. Het bewijs van de formule (ongeveer 55 regels tactieken, via de fundamentele exacte rij) heb ik niet gevolgd.",
              "Read as text: " + lnk(PH + "/BlochKato/BlochKato.lean", 3, 6) + ", " + lnk(PH + "/BlochKato/BlochKato.lean", 32, 36) + ", " + lnk(PH + "/Crystalline/Defs.lean", 51, 54) + ". The table is the formula applied to {−<i>c</i>, −<i>c</i> − 1} (my own calculation, checked by a script); that these jumps are right follows from the standard fact of 11.1 and the source&rsquo;s sign rule. I did not follow the proof of the formula (about 55 lines of tactics, via the fundamental exact sequence)."))
    ttab = []
    for p in (3, 7, 13, 17, 19, 23, 29):
        ttab.append([str(p), mn(ap[p]), mn(leg(-1, p)), mn(tw[(-1, p)]), mn(leg(5, p)), mn(tw[(5, p)])])
    b += subject(3, "Twists met een karakter van eindige orde", "Twists by a character of finite order",
        P("Het bewijs gebruikt twists (<a href=\"l4-1.html\">les 4.1</a>): een representatie wordt vermenigvuldigd met een karakter van eindige orde. De volgende stelling zegt wat dat doet aan de gewichten:",
          "The proof uses twists (<a href=\"l4-1.html\">lesson 4.1</a>): a representation is multiplied by a character of finite order. The next theorem says what that does to the weights:")
        + pre(PH + "/Characters/LocalCharacters.lean", 25, 28, "has the single jump 0", nl="<code>isFiniteTypeAt_char</code>, de docstring", en="<code>isFiniteTypeAt_char</code>, the docstring")
        + P("Dus een ℓ-adisch karakter μ met <b>eindig beeld op traagheid</b> is potentieel kristallijn, heeft de enkele sprong 0, en <i>X</i> − μ(<i>s</i>) doodt elke <i>s</i>. De kop van het bestand zegt dat alleen het geval &lsquo;potentieel onvertakt&rsquo; wordt behandeld en dat er geen Lubin–Tate-theorie wordt gebruikt (bron genoemd: Conrad, Serre). Het gevolg voor een tensorproduct staat in <code>Jumps.lean</code>: de kop zegt dat daar &lsquo;Hodge–Tate weights under base change, twists, duals&hellip;&rsquo; behandeld worden. Mijn lezing: een twist met een karakter van eindige orde verandert de sprongen van <i>T</i> niet (een karakter met sprong 0 verschuift niets) en verandert alleen de Frobenius-eigenwaarden met de waarde van het karakter in <i>s</i>. Een twist met χ<sup><i>c</i></sup> daarentegen verschuift de sprongen (sectie 2).",
            "So an ℓ-adic character μ with <b>finite image on inertia</b> is potentially crystalline, has the single jump 0, and <i>X</i> − μ(<i>s</i>) kills every <i>s</i>. The header of the file says that only the &lsquo;potentially unramified&rsquo; case is treated and that no Lubin–Tate theory is used (sources named: Conrad, Serre). The consequence for a tensor product is in <code>Jumps.lean</code>: the header says that &lsquo;Hodge–Tate weights under base change, twists, duals&hellip;&rsquo; are treated there. My reading: a twist by a character of finite order does not change the jumps of <i>T</i> (a character with jump 0 shifts nothing) and only changes the Frobenius eigenvalues by the value of the character at <i>s</i>. A twist by χ<sup><i>c</i></sup>, in contrast, shifts the jumps (section 2).")
        + P("<b>Het speelgoed: kwadratische twists.</b> Een kwadratisch karakter (<i>d</i>/·) heeft eindig beeld, dus (volgens de stelling hierboven) sprong 0. Neem de twist <i>E</i><sup><i>d</i></sup> van onze kromme: <i>dY</i>² = 4<i>x</i>³ − 4<i>x</i>² − 40<i>x</i> − 79, waar <i>Y</i> = 2<i>y</i> + 1 de kromme <i>E</i> zelf geeft voor <i>d</i> = 1 (want (2<i>y</i> + 1)² = 4(<i>x</i>³ − <i>x</i>² − 10<i>x</i> − 20) + 1). Over elk priemgetal <i>p</i> dat <i>d</i>, 2 en 11 niet deelt telt men de punten opnieuw, door alle (<i>x</i>, <i>Y</i>) te proberen. De uitkomst, voor alle zulke priemgetallen tot 200 en voor <i>d</i> = −1, 5, −3, 13: <b><i>a</i><sub><i>p</i></sub>(<i>E</i><sup><i>d</i></sup>) = (<i>d</i>/<i>p</i>) · <i>a</i><sub><i>p</i></sub>(<i>E</i>)</b>. De Frobenius-veelterm wordt dus <i>X</i>² − (<i>d</i>/<i>p</i>)<i>a</i><sub><i>p</i></sub><i>X</i> + <i>p</i>: de eigenwaarden worden met ±1 vermenigvuldigd, de hellingen veranderen niet, en de Hodge-sprongen veranderen niet. Dat is het bijzondere aan karakters van eindige orde: ze raken de &lsquo;p-adische grootte&rsquo; niet.",
            "<b>The toy: quadratic twists.</b> A quadratic character (<i>d</i>/·) has finite image, so (by the theorem above) jump 0. Take the twist <i>E</i><sup><i>d</i></sup> of our curve: <i>dY</i>² = 4<i>x</i>³ − 4<i>x</i>² − 40<i>x</i> − 79, where <i>Y</i> = 2<i>y</i> + 1 gives the curve <i>E</i> itself for <i>d</i> = 1 (because (2<i>y</i> + 1)² = 4(<i>x</i>³ − <i>x</i>² − 10<i>x</i> − 20) + 1). Over every prime <i>p</i> that divides none of <i>d</i>, 2 and 11 one counts the points again, by trying all (<i>x</i>, <i>Y</i>). The outcome, for all such primes up to 200 and for <i>d</i> = −1, 5, −3, 13: <b><i>a</i><sub><i>p</i></sub>(<i>E</i><sup><i>d</i></sup>) = (<i>d</i>/<i>p</i>) · <i>a</i><sub><i>p</i></sub>(<i>E</i>)</b>. So the Frobenius polynomial becomes <i>X</i>² − (<i>d</i>/<i>p</i>)<i>a</i><sub><i>p</i></sub><i>X</i> + <i>p</i>: the eigenvalues are multiplied by ±1, the slopes do not change, and the Hodge jumps do not change. That is what is special about characters of finite order: they do not touch the &lsquo;p-adic size&rsquo;.")
        + tab([N("priemgetal <i>p</i>", "prime <i>p</i>"), "<i>a</i><sub><i>p</i></sub>(<i>E</i>)", "(−1/<i>p</i>)", "<i>a</i><sub><i>p</i></sub>(<i>E</i><sup>−1</sup>), " + N("geteld", "counted"), "(5/<i>p</i>)", "<i>a</i><sub><i>p</i></sub>(<i>E</i><sup>5</sup>), " + N("geteld", "counted")], ttab)
        + P("Voor priemgetallen die <i>d</i> delen (bijvoorbeeld <i>p</i> = 5 bij <i>d</i> = 5) is het karakter vertakt, en de twist heeft slechte reductie terwijl <i>E</i> goede reductie heeft: de twist is dan <i>potentieel</i> kristallijn en niet kristallijn. Dat is precies het geval dat de stelling hierboven behandelt (&lsquo;eindig beeld op traagheid&rsquo;, niet &lsquo;triviaal&rsquo;), en waarvoor het woord &lsquo;potentieel&rsquo; in <code>IsPotCrys</code> is bedoeld. Dat de twist daar slechte reductie heeft, is een standaardfeit dat ik niet heb nagerekend; de formule hierboven geldt daar niet.",
            "For primes that divide <i>d</i> (for example <i>p</i> = 5 for <i>d</i> = 5) the character is ramified, and the twist has bad reduction while <i>E</i> has good reduction: the twist is then <i>potentially</i> crystalline and not crystalline. That is exactly the case the theorem above treats (&lsquo;finite image on inertia&rsquo;, not &lsquo;trivial&rsquo;), and what the word &lsquo;potentially&rsquo; in <code>IsPotCrys</code> is for. That the twist has bad reduction there is a standard fact that I did not recompute; the formula above does not hold there.")
        + P("Speel zelf: kies een twist χ<sup><i>c</i></sup>, een kwadratische twist <i>d</i> en een priemgetal, en lees sprongen, rang van Z<sub><i>f</i></sub>, het duale sprongen-paar (sectie 4) en <i>a</i><sub><i>p</i></sub> van de twist af.",
            "Play: pick a twist χ<sup><i>c</i></sup>, a quadratic twist <i>d</i> and a prime, and read off the jumps, the rank of Z<sub><i>f</i></sub>, the dual pair of jumps (section 4) and <i>a</i><sub><i>p</i></sub> of the twist.")
        + """<div class="figure"><div class="controls">
<label>c <select id="w2c" onchange="w2()">""" + "".join('<option%s>%d</option>' % (" selected" if c == 0 else "", c) for c in range(-4, 5)) + """</select></label>
<label>d <select id="w2d" onchange="w2()"><option selected>1</option><option>-1</option><option>5</option><option>-3</option><option>13</option></select></label>
<label>p <select id="w2p" onchange="w2()">""" + "".join('<option%s>%d</option>' % (" selected" if p == 13 else "", p) for p in PR if p not in (2, 11)) + """</select></label></div>
<div id="w2out"></div></div>"""
        + src("Gelezen als tekst: " + lnk(PH + "/Characters/LocalCharacters.lean", 3, 11) + ", " + lnk(PH + "/Characters/LocalCharacters.lean", 25, 28) + ", " + lnk(PH + "/Crystalline/Jumps.lean", 3, 8) + ". De puntentellingen op de getwiste krommen (alle priemgetallen tot 200 die 2, 11 en <i>d</i> niet delen, vier waarden van <i>d</i>) en de gelijkheid met (<i>d</i>/<i>p</i>)·<i>a</i><sub><i>p</i></sub> zijn mijn eigen controle; de widget is met Node getest op dezelfde waarden. De Frobenius-eigenwaarden van de getwiste representatie zijn die van de kromme: standaard, niet uit de bron. Dat de stelling van de bron precies deze twist beschrijft heb ik niet gevolgd: ze gaat over ℓ-adische karakters van een getallenlichaam, niet over krommen.",
              "Read as text: " + lnk(PH + "/Characters/LocalCharacters.lean", 3, 11) + ", " + lnk(PH + "/Characters/LocalCharacters.lean", 25, 28) + ", " + lnk(PH + "/Crystalline/Jumps.lean", 3, 8) + ". The point counts on the twisted curves (all primes up to 200 that divide none of 2, 11 and <i>d</i>, four values of <i>d</i>) and the equality with (<i>d</i>/<i>p</i>)·<i>a</i><sub><i>p</i></sub> are my own check; the widget was tested with Node against the same values. The Frobenius eigenvalues of the twisted representation are those of the curve: standard, not from the source. That the source&rsquo;s theorem describes exactly this twist I did not follow: it is about ℓ-adic characters of a number field, not about curves."))
    b += subject(4, "Dualiteit: de sprong u gaat naar −u − 1", "Duality: the jump u goes to −u − 1",
        P("Het derde resultaat is een spiegel. De Tate-duaal <i>L</i><sup>∨</sup>(1) van een rooster <i>L</i> is zijn duale ruimte, getwist met χ. Dit is wat de bron over de sprongen zegt:",
          "The third result is a mirror. The Tate dual <i>L</i><sup>∨</sup>(1) of a lattice <i>L</i> is its dual space, twisted by χ. This is what the source says about the jumps:")
        + pre(PH + "/Crystalline/PairingDefs.lean", 23, 26, "−u − 1", nl="<code>jump_tateDual</code>", en="<code>jump_tateDual</code>")
        + P("Dus: <b>de sprong <i>u</i> van <i>L</i><sup>∨</sup>(1) komt even vaak voor als de sprong −<i>u</i> − 1 van <i>L</i></b>. De afbeelding <i>u</i> ↦ −<i>u</i> − 1 spiegelt de gehele getallen rond −1/2. Gewoon na te tellen met het speelgoed: <i>L</i> = <i>T</i><sub><i>p</i></sub>(<i>E</i>)(<i>c</i>) heeft de sprongen {−<i>c</i>, −<i>c</i> − 1}; hun beelden onder de spiegel zijn {<i>c</i> − 1, <i>c</i>}, en dat zijn precies de sprongen van <i>T</i><sub><i>p</i></sub>(<i>E</i>)(−<i>c</i>). Dat klopt met het standaardfeit dat de Weil-paring <i>T</i><sub><i>p</i></sub>(<i>E</i>) zelfduaal maakt, <i>T</i><sup>∨</sup>(1) ≅ <i>T</i>. Voor <i>c</i> = 0: {−1, 0} gaat naar {−1, 0}, zichzelf. Ik heb de gelijkheid voor <i>c</i> = −4 tot 4 nagerekend; dat is een telling met de definitie van de spiegel, niet een bewijs van de stelling.",
            "So: <b>the jump <i>u</i> of <i>L</i><sup>∨</sup>(1) occurs as often as the jump −<i>u</i> − 1 of <i>L</i></b>. The map <i>u</i> ↦ −<i>u</i> − 1 mirrors the integers around −1/2. Easy to check with the toy: <i>L</i> = <i>T</i><sub><i>p</i></sub>(<i>E</i>)(<i>c</i>) has jumps {−<i>c</i>, −<i>c</i> − 1}; their images under the mirror are {<i>c</i> − 1, <i>c</i>}, and these are exactly the jumps of <i>T</i><sub><i>p</i></sub>(<i>E</i>)(−<i>c</i>). That agrees with the standard fact that the Weil pairing makes <i>T</i><sub><i>p</i></sub>(<i>E</i>) self-dual, <i>T</i><sup>∨</sup>(1) ≅ <i>T</i>. For <i>c</i> = 0: {−1, 0} goes to {−1, 0}, itself. I checked the equality for <i>c</i> = −4 to 4; that is a count with the definition of the mirror, not a proof of the theorem.")
        + P("<b>Waarom dit in het bewijs telt.</b> Het bestand <code>CrystallineDuality.lean</code> in <code>ClassField/LocalDuality/</code> (het importeert <code>BlochKato</code>) zegt in zijn kop: &lsquo;Dual crystalline lattices have complementary cocycle counts&rsquo;. Dat is de lokale Tate-dualiteit als bovengrens voor orthogonale groepen van cocycles: de rang van de kristallijne cocycles van <i>L</i> en die van de duale <i>L</i><sup>∨</sup>(1) vullen elkaar aan. De sprongen-spiegel is wat die telling mogelijk maakt, want de rangformule telt negatieve sprongen, en de spiegel ruilt negatieve in voor niet-positieve sprongen. In de kop staat dat alleen de ongelijkheid is bewezen, geen perfectheid en geen Euler-karakteristiek-formule.",
            "<b>Why this counts in the proof.</b> The file <code>CrystallineDuality.lean</code> in <code>ClassField/LocalDuality/</code> (it imports <code>BlochKato</code>) says in its header: &lsquo;Dual crystalline lattices have complementary cocycle counts&rsquo;. That is local Tate duality as an upper bound for orthogonal groups of cocycles: the rank of the crystalline cocycles of <i>L</i> and that of the dual <i>L</i><sup>∨</sup>(1) complement each other. The mirror of the jumps is what makes that count possible, because the rank formula counts negative jumps, and the mirror exchanges negative for non-positive jumps. The header says that only the inequality is proved, not perfectness and not the Euler characteristic formula.")
        + src("Gelezen als tekst: " + lnk(PH + "/Crystalline/PairingDefs.lean", 23, 26) + ", " + lnk("src/Lib/ClassField/LocalDuality/CrystallineDuality.lean", 5, 13) + ". Hoe de sprongen-spiegel precies in <code>CrystallineDuality.lean</code> wordt ingezet, heb ik niet gevolgd; de zin over &lsquo;negatief tegen niet-positief&rsquo; is mijn lezing van de twee formules, niet van het bestand.",
              "Read as text: " + lnk(PH + "/Crystalline/PairingDefs.lean", 23, 26) + ", " + lnk("src/Lib/ClassField/LocalDuality/CrystallineDuality.lean", 5, 13) + ". How exactly the mirror of the jumps is put to use in <code>CrystallineDuality.lean</code> I did not follow; the sentence about &lsquo;negative against non-positive&rsquo; is my reading of the two formulas, not of the file."))
    # verify the usage claims against the source text
    t_rank = io.open(os.path.join(ROOT, "src/New/Selmer/CrystallineRank.lean"), encoding="utf-8").read()
    assert "finrank_eq h" in t_rank and "lemma normLength_defect_le" in t_rank
    assert "normLength_defect_le" in io.open(os.path.join(ROOT, "src/New/Selmer/CrystallineBound.lean"), encoding="utf-8").read()
    assert "normLength_defect_le" in io.open(os.path.join(ROOT, "src/New/Selmer/OnePlaceDefect.lean"), encoding="utf-8").read()
    assert "finrank_crysCocycles_eq_add_neg_jumps" in io.open(os.path.join(ROOT, "src/New/Selmer/RowBalanced.lean"), encoding="utf-8").read()
    assert "import New.Selmer.CrystallineBound" in io.open(os.path.join(ROOT, "src/New/Selmer/OnePlaceDefect.lean"), encoding="utf-8").read()
    t_rib = io.open(os.path.join(ROOT, "src/New/Selmer/RibetElement.lean"), encoding="utf-8").read()
    assert "import New.Selmer.OnePlaceDefect" in t_rib and "import New.Selmer.RowBalanced" in t_rib
    assert "import New.Selmer.RowBalanced" in io.open(os.path.join(ROOT, "src/New/Selmer/TwistForRows.lean"), encoding="utf-8").read()
    assert "normLength_defect_le" in cut("src/New/Selmer/CrystallineBound.lean", 45) and "normLength_defect_le" in cut("src/New/Selmer/OnePlaceDefect.lean", 41)
    assert "finrank_crysCocycles_eq_add_neg_jumps" in cut("src/New/Selmer/RowBalanced.lean", 164)
    assert "exists_coboundary_eq_smul" in cut(PH + "/BlochKato/BlochKato.lean", 101) and "jumps over Z_p" in cut(PH + "/BlochKato/BlochKato.lean", 98, 100)
    b += subject(5, "Waar het in het bewijs zit", "Where it sits in the proof",
        P("Nu de vraag van <a href=\"l4-2.html\">les 4.2</a> in bronnen: waar komt dit terecht? Door de importregels en de aanroepen te volgen (mijn eigen zoekwerk, met een script gecontroleerd): de rangformule <code>crysCocycles.finrank_eq</code> wordt in <code>New/Selmer/CrystallineRank.lean</code> gebruikt voor twee lemma&rsquo;s. Het eerste, <code>finrank_crysCocycles_eq_add_neg_jumps</code>, zegt dat de rang van Z<sub><i>f</i></sub>(<i>L</i>) gelijk is aan rk <i>L</i> plus het aantal negatieve sprongen, opgeteld over de inbeddingen:",
          "Now the question of <a href=\"l4-2.html\">lesson 4.2</a> in terms of sources: where does this end up? By following the import lines and the calls (my own search, checked with a script): the rank formula <code>crysCocycles.finrank_eq</code> is used in <code>New/Selmer/CrystallineRank.lean</code> for two lemmas. The first, <code>finrank_crysCocycles_eq_add_neg_jumps</code>, says that the rank of Z<sub><i>f</i></sub>(<i>L</i>) equals rk <i>L</i> plus the number of negative jumps, summed over the embeddings:")
        + pre("src/New/Selmer/CrystallineRank.lean", 25, 27, "number of negative jumps", nl="de docstring van <code>finrank_crysCocycles_eq_add_neg_jumps</code>", en="the docstring of <code>finrank_crysCocycles_eq_add_neg_jumps</code>")
        + P("Het tweede, <code>normLength_defect_le</code>, maakt er een lengtegrens van: als ℓ<sup><i>k</i></sup>Z<sub><i>f</i></sub>(<i>L</i>) in een deelmodule <i>S</i> ligt, dan is de lengte van Z<sub><i>f</i></sub>(<i>L</i>) modulo <i>S</i> hoogstens de index maal <i>y</i>, voor 2<i>k</i>·rk <i>L</i> ≤ <i>y</i>. Het wordt aangeroepen in <code>New/Selmer/CrystallineBound.lean</code> (regel 45) en <code>New/Selmer/OnePlaceDefect.lean</code> (regel 41), en het eerste lemma in <code>New/Selmer/RowBalanced.lean</code> (regel 164). Al die drie bestanden dragen in hun kop &lsquo;Part of: Crystalline losses above ℓ are affordable (see New.Selmer.RibetElement)&rsquo;; <code>RibetElement.lean</code> importeert <code>OnePlaceDefect</code> en <code>RowBalanced</code>, en <code>RowBalanced</code> zegt daarbovenop &lsquo;Part of: One anticyclotomic twist makes all Selmer groups short (see New.Selmer.TwistForRows)&rsquo;, de twist-stelling van <a href=\"l4-1.html\">les 4.1</a>. Zo loopt de keten: <b>rangformule → lengtegrens → verlies boven ℓ is betaalbaar → de Selmer-groepen van de twist zijn kort</b>, en dat is volgens les 4.1 wat stelling C van <a href=\"l3-8.html\">les 3.8</a> voor haar noemers nodig heeft.",
            "The second, <code>normLength_defect_le</code>, turns it into a length bound: if ℓ<sup><i>k</i></sup>Z<sub><i>f</i></sub>(<i>L</i>) lies in a submodule <i>S</i>, then the length of Z<sub><i>f</i></sub>(<i>L</i>) modulo <i>S</i> is at most the index times <i>y</i>, for 2<i>k</i>·rk <i>L</i> ≤ <i>y</i>. It is called in <code>New/Selmer/CrystallineBound.lean</code> (line 45) and <code>New/Selmer/OnePlaceDefect.lean</code> (line 41), and the first lemma in <code>New/Selmer/RowBalanced.lean</code> (line 164). All three of those files carry in their header &lsquo;Part of: Crystalline losses above ℓ are affordable (see New.Selmer.RibetElement)&rsquo;; <code>RibetElement.lean</code> imports <code>OnePlaceDefect</code> and <code>RowBalanced</code>, and <code>RowBalanced</code> says on top of that &lsquo;Part of: One anticyclotomic twist makes all Selmer groups short (see New.Selmer.TwistForRows)&rsquo;, the twist theorem of <a href=\"l4-1.html\">lesson 4.1</a>. So the chain runs: <b>rank formula → length bound → loss above ℓ is affordable → the Selmer groups of the twist are short</b>, and by lesson 4.1 that is what theorem C of <a href=\"l3-8.html\">lesson 3.8</a> needs for its denominators.")
        + P("De karakterstelling uit sectie 3 wordt buiten de map geïmporteerd door <code>Lib/GaloisRep/Division/MultiplicityFreeSum.lean</code> en <code>Lib/GaloisRep/Main/AttachedDeterminant.lean</code>; beide horen volgens hun koppen bij &lsquo;Galois representations attached to forms on definite unitary groups&rsquo;, en de eerste gebruikt precies de woorden van deze les: Het gebruik van de limietstelling is anders: <code>GoodCriterion.lean</code> (in de map zelf) bouwt erop, en <code>New/Lift/ExponentTheorems.lean</code>, dat het &lsquo;verlies boven ℓ&rsquo; begrenst (&lsquo;this bounds the loss above ℓ in the Selmer bound&rsquo;), importeert <code>GoodCriterion</code>. Dwork&rsquo;s truc (<code>Comparison/CrystallineLimit.lean</code>) wordt buiten de map alleen geïmporteerd in <code>Lib/Shimura/Eigenspace/EigenQuotient.lean</code>. Het Kisin-rooster (<code>PeriodMatrixFrame</code>) komt in <code>New/Lift/ExponentLattices.lean</code> terug als &lsquo;known result&rsquo; waar de koppen van les 4.2 naar verwijzen. Wat die bestanden met de resultaten doen heb ik niet gelezen.",
            "The character theorem of section 3 is imported outside the folder by <code>Lib/GaloisRep/Division/MultiplicityFreeSum.lean</code> and <code>Lib/GaloisRep/Main/AttachedDeterminant.lean</code>; according to their headers both belong to &lsquo;Galois representations attached to forms on definite unitary groups&rsquo;, and the first uses exactly the words of this lesson: The use of the limit theorem is different: <code>GoodCriterion.lean</code> (in the folder itself) builds on it, and <code>New/Lift/ExponentTheorems.lean</code>, which bounds the &lsquo;loss above ℓ&rsquo; (&lsquo;this bounds the loss above ℓ in the Selmer bound&rsquo;), imports <code>GoodCriterion</code>. Dwork&rsquo;s trick (<code>Comparison/CrystallineLimit.lean</code>) is imported outside the folder only in <code>Lib/Shimura/Eigenspace/EigenQuotient.lean</code>. The Kisin lattice (<code>PeriodMatrixFrame</code>) returns in <code>New/Lift/ExponentLattices.lean</code> as the &lsquo;known result&rsquo; that the headers of lesson 4.2 refer to. What those files do with the results I did not read.")
        + pre("src/Lib/GaloisRep/Division/MultiplicityFreeSum.lean", 18, 21, "killing polynomials", nl="de kop van <code>MultiplicityFreeSum.lean</code>, laatste alinea", en="the header of <code>MultiplicityFreeSum.lean</code>, last paragraph")
        + pre("src/New/Lift/ExponentTheorems.lean", 15, 19, "bounds the loss above ℓ in", nl="de kop van <code>ExponentTheorems.lean</code>, tweede alinea", en="the header of <code>ExponentTheorems.lean</code>, second paragraph")
        + P("Dat is de p-adische kant: <i>kennis</i> die in de bronnen bekend is, in Lean opnieuw opgezet; wat nieuw is aan dit bewijs is volgens <a href=\"l4-2.html\">les 4.2</a> hoe de exponenten zonder rang en zonder vertakking worden gehouden, en dat zit in <code>New/</code>. De volgende les van dit blok gaat verder met de bestanden die dit nodig hebben.",
            "That is the p-adic side: <i>knowledge</i> that is known in the literature, set up again in Lean; what is new about this proof is, according to <a href=\"l4-2.html\">lesson 4.2</a>, how the exponents are kept free of rank and ramification, and that sits in <code>New/</code>. The next lesson of this block continues with the files that need this.")
        + src("Aanroepen en importregels: " + lnk("src/New/Selmer/CrystallineRank.lean", 25, 27) + ", " + lnk("src/New/Selmer/CrystallineBound.lean", 4, 7) + ", " + lnk("src/New/Selmer/RowBalanced.lean", 6, 14) + ", " + lnk("src/New/Selmer/RibetElement.lean", 2, 3) + ", " + lnk("src/New/Lift/ExponentTheorems.lean", 15, 19) + ", " + lnk("src/Lib/GaloisRep/Division/MultiplicityFreeSum.lean", 18, 21) + ". De controles zijn tekstzoekacties in de bronbestanden (ik heb geen Lean-grafiek gebouwd). Dat de keten van de rangformule tot stelling C sluitend is, volgt de beschrijving van de lessen 4.1 en 4.2, niet een eigen afleiding.",
              "Calls and import lines: " + lnk("src/New/Selmer/CrystallineRank.lean", 25, 27) + ", " + lnk("src/New/Selmer/CrystallineBound.lean", 4, 7) + ", " + lnk("src/New/Selmer/RowBalanced.lean", 6, 14) + ", " + lnk("src/New/Selmer/RibetElement.lean", 2, 3) + ", " + lnk("src/New/Lift/ExponentTheorems.lean", 15, 19) + ", " + lnk("src/Lib/GaloisRep/Division/MultiplicityFreeSum.lean", 18, 21) + ". The checks are text searches in the source files (I built no Lean graph). That the chain from the rank formula to theorem C is tight follows the description of lessons 4.1 and 4.2, not a derivation of mine."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Voor <i>T</i> = <i>T</i><sub><i>p</i></sub>(<i>E</i>) getwist met χ<sup>−1</sup> zijn de sprongen {1, 0}. Wat is de rang van Z<sub><i>f</i></sub> volgens de rangformule (index 1)?", "For <i>T</i> = <i>T</i><sub><i>p</i></sub>(<i>E</i>) twisted by χ<sup>−1</sup> the jumps are {1, 0}. What is the rank of Z<sub><i>f</i></sub> by the rank formula (index 1)?", "a",
         [("2 (rang + 0 negatieve sprongen)", "2 (rank + 0 negative jumps)"), ("3", "3"), ("4", "4")]),
        ("Wat doet een twist met een karakter van eindige orde, zoals (<i>d</i>/·), met de Hodge–Tate-sprongen?", "What does a twist by a character of finite order, like (<i>d</i>/·), do to the Hodge–Tate jumps?", "c",
         [("ze verschuiven met 1", "they shift by 1"), ("ze worden onbepaald", "they become undefined"), ("ze veranderen niet (het karakter heeft de enkele sprong 0)", "they do not change (the character has the single jump 0)")]),
        ("Wat zegt <code>jump_tateDual</code>?", "What does <code>jump_tateDual</code> say?", "b",
         [("de duale heeft altijd rang 0", "the dual always has rank 0"), ("de sprong <i>u</i> van <i>L</i><sup>∨</sup>(1) komt even vaak voor als de sprong −<i>u</i> − 1 van <i>L</i>", "the jump <i>u</i> of <i>L</i><sup>∨</sup>(1) occurs as often as the jump −<i>u</i> − 1 of <i>L</i>"), ("de sprongen worden opgeteld", "the jumps are added")])]))
    js2 = r"""function w2Cnt(p,d){var N=0,x,Y,g;for(x=0;x<p;x++){g=(((4*x*x*x-4*x*x-40*x-79)%p)+p)%p;for(Y=0;Y<p;Y++){if((((d*Y*Y-g)%p)+p)%p===0)N++;}}return N;}
function w2CntE(p){var n=1,x,y,f;for(x=0;x<p;x++){f=((x*x*x-x*x-10*x-20)%p+p)%p;for(y=0;y<p;y++){if(((y*y+y-f)%p+p)%p===0)n++;}}return n;}
function w2Pow(b,e,m){var r=1;b=((b%m)+m)%m;while(e>0){if(e&1)r=(r*b)%m;b=(b*b)%m;e>>=1;}return r;}
function w2Leg(d,p){if(((d%p)+p)%p===0)return 0;return w2Pow(d,(p-1)/2,p)===1?1:-1;}
function w2Mn(n){return n<0?'\u2212'+(-n):''+n;}
function w2Set(J){var s=[],i;for(i=0;i<J.length;i++)s.push(w2Mn(J[i]));return '{'+s.join(', ')+'}';}
function w2Jumps(c){var a=-c,b=-c-1;return a<b?[a,b]:[b,a];}
function w2Dual(J){var r=[],i;for(i=0;i<J.length;i++)r.push(-J[i]-1);r.sort(function(x,y){return x-y;});return r;}
function w2Info(c,d,p){var J=w2Jumps(c),neg=0,i;for(i=0;i<J.length;i++)if(J[i]<0)neg++;
var D=w2Dual(J),Jm=w2Jumps(-c),same=(D[0]===Jm[0]&&D[1]===Jm[1]);
var aE=p+1-w2CntE(p),ok=!(p===2||p===11||((d%p)+p)%p===0),ad=null,pred=null;
if(ok){ad=p-w2Cnt(p,d);pred=w2Leg(d,p)*aE;}
return {J:J,neg:neg,rank:2+neg,D:D,same:same,aE:aE,ok:ok,ad:ad,pred:pred,leg:ok?w2Leg(d,p):0};}
function w2(){var c=parseInt(document.getElementById('w2c').value,10),d=parseInt(document.getElementById('w2d').value,10),p=parseInt(document.getElementById('w2p').value,10);
function B(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
var r=w2Info(c,d,p),h='<table class="nice"><tr><th>'+B('grootheid','quantity')+'</th><th>'+B('waarde','value')+'</th></tr>';
h+='<tr><td>'+B('sprongen van T<sub>p</sub>(E)(c), c = '+c,'jumps of T<sub>p</sub>(E)(c), c = '+c)+'</td><td>'+w2Set(r.J)+'</td></tr>';
h+='<tr><td>'+B('aantal negatieve sprongen','number of negative jumps')+'</td><td>'+r.neg+'</td></tr>';
h+='<tr><td>'+B('rang Z<sub>f</sub> = 2 + #negatief (index 1)','rank Z<sub>f</sub> = 2 + #negative (index 1)')+'</td><td><b>'+r.rank+'</b></td></tr>';
h+='<tr><td>'+B('sprongen van de Tate-duaal, u \u2192 \u2212u \u2212 1','jumps of the Tate dual, u \u2192 \u2212u \u2212 1')+'</td><td>'+w2Set(r.D)+'</td></tr>';
h+='<tr><td>'+B('zijn dat de sprongen van c \u2192 \u2212c?','are these the jumps of c \u2192 \u2212c?')+'</td><td>'+(r.same?B('ja','yes'):B('nee','no'))+'</td></tr>';
h+='<tr><td>a<sub>'+p+'</sub>(E)</td><td>'+w2Mn(r.aE)+'</td></tr>';
if(r.ok){h+='<tr><td>a<sub>'+p+'</sub>(E<sup>'+d+'</sup>), '+B('geteld op dY\u00b2 = 4x\u00b3 \u2212 4x\u00b2 \u2212 40x \u2212 79','counted on dY\u00b2 = 4x\u00b3 \u2212 4x\u00b2 \u2212 40x \u2212 79')+'</td><td>'+w2Mn(r.ad)+'</td></tr>';
h+='<tr><td>('+d+'/'+p+') \u00b7 a<sub>'+p+'</sub>(E)</td><td>'+w2Mn(r.pred)+(r.ad===r.pred?' \u2713':' !')+'</td></tr></table>';}
else{h+='</table><p class="caption">'+B('Voor dit priemgetal deelt p het getal 2d of 11: de kwadratische twist heeft hier geen goede reductie en de formule hoort er niet te gelden.','For this prime p divides 2d or 11: the quadratic twist does not have good reduction here and the formula is not supposed to hold.')+'</p>';}
h+='<p class="caption">'+B('Het karakter (d/\u00b7) heeft de enkele sprong 0 (stelling in LocalCharacters); de sprongen hierboven hangen dus alleen van c af.','The character (d/\u00b7) has the single jump 0 (theorem in LocalCharacters); the jumps above therefore depend only on c.')+'</p>';
document.getElementById('w2out').innerHTML=h;}
document.addEventListener('DOMContentLoaded',w2);"""
    L["l11-2"] = page("11.2", "l11-1.html", "l11-3.html",
        ("Wat de map bewijst, en waar stelling C het gebruikt", "What the folder proves, and where theorem C uses it"),
        ("De rangformule van Bloch–Kato, de twist-stelling en de dualiteit van de sprongen, met een klein voorbeeld dat je zelf kunt narekenen, en de keten van daar tot de Selmer-grens van les 4.2.",
         "The Bloch–Kato rank formula, the twist theorem and the duality of the jumps, with a small example you can recompute yourself, and the chain from there to the Selmer bound of lesson 4.2."),
        b, js2,
        status=status("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Het bewijs waar dit bij hoort is een door Lean gecontroleerd beweerd bewijs, niet door referenten beoordeeld. Deze les is door AI geschreven op niveau C: alleen het idee. Ik heb de uitspraken en koppen gelezen en geen bewijs gevolgd, de bronartikelen niet gelezen en niets gebouwd. Mijn eigen rekenwerk (de twists van de kromme van geleider 11, de rangtabel) is gecontroleerd, maar het toepassen van de rangformule op de sprongen {−<i>c</i>, −<i>c</i> − 1} steunt op het standaardfeit over de sprongen van <i>T</i><sub><i>p</i></sub>(<i>E</i>) dat niet in de bron staat. De keten naar stelling C volgt de lessen 4.1 en 4.2; ik heb alleen de importregels en aanroepen nagelopen.",
                      "Not a proof of the Riemann hypothesis, and not checked by a human. The proof this belongs to is a Lean-checked claimed proof, not refereed. This lesson was written by AI at level C: the idea only. I read the statements and headers and followed no proof, I did not read the source papers, and nothing was built. My own calculations (the twists of the curve of conductor 11, the rank table) are checked, but applying the rank formula to the jumps {−<i>c</i>, −<i>c</i> − 1} rests on the standard fact about the jumps of <i>T</i><sub><i>p</i></sub>(<i>E</i>) that is not in the source. The chain to theorem C follows lessons 4.1 and 4.2; I only followed the import lines and calls."))
    return L
