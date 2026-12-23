# -*- coding: utf-8 -*-
"""Block 11, lessons 11.5 and 11.6: the folders Lib/Cyclotomic and Lib/CM of the pinned source (commit 72fead1), level C (the idea only).
11.5  Lib/Cyclotomic (5 files, 875 lines): Gauss sums and Stickelberger, Voronoi's congruence, the odd twisted components with
      Kolyvagin-Rubin detection, the bound for the odd Sha group. Source files read as text (headers, statements, docstrings); no proof followed.
11.6  Lib/CM (11 files, 1,868 lines): complex multiplication for the imaginary quadratic fields of prime discriminant d = 7 mod 8: sigma and
      theta functions, local heights and integrality, formal groups, Kronecker's limit formula, the conjugate curves. Read as text, no proof followed.
Own computations (all redone at every build, with asserts, in the body of build()): the import graph of the 794 source files (regex on
'import' lines), reachability from ShortAndEnough.lean and LongForms.lean and the shortest chains; Frobenius in Gal(Q(zeta_n)/Q) with the
factorisation of the cyclotomic polynomial mod p by distinct degree factorisation; the twist cyc^e psi at Frobenius and at complex
conjugation; generalised Bernoulli numbers with exact fractions; Voronoi's congruence by brute force; p-adic valuations of Gauss sums
(Teichmueller characters mod p^6); the curve y^2 + xy = x^3 - x^2 - 2x - 1 (j = -3375 from the a-invariants and from the q-series of
j((1+sqrt(-7))/2)), a_p by point counting for three CM curves, class numbers by counting reduced forms, the Hilbert class polynomial of
discriminant -23 from three numerical j-values, ideal counts against divisor sums. The two widgets were tested with Node against the same
quantities in Python. Nothing in the Lean source was built or compiled; no proof in it was followed."""
import html
import io
import math
import cmath
import os
import re
import collections
from fractions import Fraction
from math import comb, gcd, isqrt

ROOT = os.environ.get("GRH_COMPACT", "F:/projects/gleaner-ext/src/grh-lean/grh-compact")
HERE = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------------------------------------- pure helpers (also mirrored in JS)
def is_prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def poly_trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def poly_divmod(a, b, p):
    a = poly_trim([x % p for x in a])
    b = poly_trim([x % p for x in b])
    inv = pow(b[-1], p - 2, p)
    q = [0] * max(0, len(a) - len(b) + 1)
    while len(a) >= len(b) and a:
        k = len(a) - len(b)
        c = (a[-1] * inv) % p
        q[k] = c
        for i in range(len(b)):
            a[k + i] = (a[k + i] - c * b[i]) % p
        a = poly_trim(a)
    return poly_trim(q), a


def poly_mulmod(a, b, F, p):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % p
    return poly_divmod(r, F, p)[1]


def poly_powmod(a, e, F, p):
    r = [1]
    a = poly_divmod(a, F, p)[1]
    while e > 0:
        if e & 1:
            r = poly_mulmod(r, a, F, p)
        a = poly_mulmod(a, a, F, p)
        e >>= 1
    return r


def poly_sub(a, b, p):
    n = max(len(a), len(b))
    return poly_trim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)])


def poly_gcd(a, b, p):
    a = poly_trim([x % p for x in a])
    b = poly_trim([x % p for x in b])
    while b:
        a, b = b, poly_divmod(a, b, p)[1]
    inv = pow(a[-1], p - 2, p)
    return [(x * inv) % p for x in a]


def ddf(F, p):
    """distinct degree factorisation of a squarefree polynomial F mod p: list of (degree, number of factors)"""
    F = poly_trim([x % p for x in F])
    h = [0, 1]
    x = [0, 1]
    res = []
    d = 1
    while len(F) - 1 >= 2 * d:
        h = poly_powmod(h, p, F, p)
        g = poly_gcd(F, poly_sub(h, x, p), p)
        if len(g) - 1 > 0:
            res.append((d, (len(g) - 1) // d))
            F = poly_divmod(F, g, p)[0]
            h = poly_divmod(h, F, p)[1]
        d += 1
    if len(F) - 1 > 0:
        res.append((len(F) - 1, 1))
    return res


_cyc_cache = {}


def cyclo(n):
    """cyclotomic polynomial over Z, coefficients low to high"""
    if n in _cyc_cache:
        return _cyc_cache[n]
    a = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            b = cyclo(d)
            q = [0] * (len(a) - len(b) + 1)
            a = list(a)
            for k in range(len(a) - len(b), -1, -1):
                c = a[k + len(b) - 1]
                q[k] = c
                for i in range(len(b)):
                    a[k + i] -= c * b[i]
            assert all(x == 0 for x in a), (n, d)
            a = q
    _cyc_cache[n] = a
    return a


def phi_of(n):
    return sum(1 for a in range(1, n + 1) if gcd(a, n) == 1)


def cy_data(n, p):
    """Frobenius at p in Gal(Q(zeta_n)/Q) = (Z/n)^x : order f, number of primes g, cosets, and Phi_n mod p by DDF"""
    units = [a for a in range(1, n + 1) if gcd(a, n) == 1] if n > 1 else [1]
    ph = len(units)
    f = 1
    x = p % n
    while x != 1 % n:
        x = (x * p) % n
        f += 1
    H = sorted({pow(p, k, n) for k in range(f)})
    seen = set()
    cosets = []
    for u in units:
        if u in seen:
            continue
        c = sorted({(u * h) % n for h in H})
        seen.update(c)
        cosets.append(c)
    return {"phi": ph, "f": f, "g": ph // f, "H": H, "cosets": cosets, "ddf": ddf(cyclo(n), p)}


def reduced_forms(D):
    """primitive reduced positive definite forms (a, b, c) of discriminant D < 0"""
    out = []
    a = 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a) == 0:
                c = (b * b - D) // (4 * a)
                if c >= a and not (c == a and b < 0) and gcd(gcd(a, abs(b)), c) == 1:
                    out.append((a, b, c))
        a += 1
    return out


def bernoulli_list(n):
    B = [Fraction(0)] * (n + 1)
    B[0] = Fraction(1)
    for m in range(1, n + 1):
        B[m] = -sum(comb(m + 1, k) * B[k] for k in range(m)) / (m + 1)
    return B


def count_points(a, p):
    a1, a2, a3, a4, a6 = a
    n = 1
    for x in range(p):
        for y in range(p):
            if (y * y + a1 * x * y + a3 * y - (x ** 3 + a2 * x * x + a4 * x + a6)) % p == 0:
                n += 1
    return n


def kron(D, p):
    if p == 2:
        return 1 if D % 8 == 1 else (-1 if D % 8 == 5 else 0)
    r = D % p
    if r == 0:
        return 0
    return 1 if pow(r, (p - 1) // 2, p) == 1 else -1


CM_CURVES = [((0, 0, 0, -1, 0), -4, (2,)), ((0, 0, 0, 0, 1), -3, (2, 3)), ((1, -1, 0, -2, -1), -7, (7,))]


def cm_data(ci, p):
    a, D, bad = CM_CURVES[ci]
    np_ = count_points(a, p)
    ap = p + 1 - np_
    k = kron(D, p)
    kind = "bad" if p in bad else ("split" if k == 1 else ("inert" if k == -1 else "ram"))
    b = None
    if kind == "split":
        t = ap * ap - 4 * p
        assert t % D == 0
        q = t // D
        b = isqrt(q) if isqrt(q) ** 2 == q else None
    return {"np": np_, "ap": ap, "kind": kind, "b": b}


def gauss_valuation(p, a, K=6):
    """pi-adic valuation (pi = zeta_p - 1, v(p) = p - 1) of the Gauss sum of the character omega^(-a), omega the Teichmueller character,
    computed in Z/p^K [zeta_p]"""
    mod = p ** K
    vec = [0] * p
    for x in range(1, p):
        om = pow(x, p ** (K - 1), mod)
        vec[x] = (vec[x] + (pow(om, -a, mod) if a else 1)) % mod
    top = vec[p - 1]
    v = [(vec[i] - top) % mod for i in range(p - 1)]
    cj = [0] * (p - 1)
    for i, vi in enumerate(v):
        for j in range(i + 1):
            cj[j] = (cj[j] + vi * comb(i, j)) % mod

    def vp(x):
        if x % mod == 0:
            return 10 ** 6
        k = 0
        while x % p == 0:
            x //= p
            k += 1
        return k
    return min(vp(cj[j]) * (p - 1) + j for j in range(p - 1))


def jinv(tau, N=60):
    def sig(k, n):
        return sum(d ** k for d in range(1, n + 1) if n % d == 0)
    q = cmath.exp(2j * math.pi * tau)
    E4 = 1 + 240 * sum(sig(3, n) * q ** n for n in range(1, N))
    E6 = 1 - 504 * sum(sig(5, n) * q ** n for n in range(1, N))
    return 1728 * E4 ** 3 / (E4 ** 3 - E6 ** 2)


_graph = {}


def import_graph():
    if _graph:
        return _graph
    R = os.path.join(ROOT, "src")
    for d, _, fs in os.walk(R):
        for f in fs:
            if f.endswith(".lean"):
                p = os.path.join(d, f)
                m = os.path.relpath(p, R)[:-5].replace("\\", "/").replace("/", ".")
                with io.open(p, encoding="utf-8") as fh:
                    t = fh.read()
                _graph[m] = re.findall(r"^import\s+(\S+)", t, re.M)
    return _graph


def reach(g, s):
    seen = {s}
    st = [s]
    while st:
        x = st.pop()
        for y in g.get(x, []):
            if y in g and y not in seen:
                seen.add(y)
                st.append(y)
    return seen


def chain(g, a, b):
    prev = {a: None}
    q = collections.deque([a])
    while q:
        x = q.popleft()
        if x == b:
            break
        for y in g.get(x, []):
            if y in g and y not in prev:
                prev[y] = x
                q.append(y)
    if b not in prev:
        return None
    out = []
    x = b
    while x:
        out.append(x)
        x = prev[x]
    return out[::-1]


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

    def nlines(rel):
        with io.open(os.path.join(ROOT, rel), encoding="utf-8") as f:
            return f.read().count("\n")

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

    def X(s):
        """[[l4-1|text]] -> link to a lesson of this course; the target must exist"""
        def r(m):
            assert os.path.exists(os.path.join(HERE, m.group(1) + ".html")), ("no such lesson", m.group(1))
            return '<a href="%s.html">%s</a>' % (m.group(1), m.group(2))
        return re.sub(r"\[\[([a-z0-9\-]+)\|([^\]]*)\]\]", r, s)

    def PP(nl, en, cls=""):
        return P(X(nl), X(en), cls)

    def ul(items_nl, items_en):
        return ('<ul class="nl">' + "".join("<li>%s</li>" % X(i) for i in items_nl) + '</ul><ul class="en">'
                + "".join("<li>%s</li>" % X(i) for i in items_en) + '</ul>')

    def tab(head, rows):
        h = "".join("<th>%s</th>" % c for c in head)
        r = "".join("<tr>" + "".join("<td>%s</td>" % c for c in row) + "</tr>" for row in rows)
        return '<table class="nice"><tr>%s</tr>%s</table>' % (h, r)

    def fr(x):
        t = str(x.numerator) if x.denominator == 1 else "%d/%d" % (x.numerator, x.denominator)
        return t.replace("-", "−")

    def jtxt(z):
        re_ = "%.4f" % abs(z.real)
        sgn = "−" if z.real < 0 else ""
        if abs(z.imag) < 1e-6:
            return N(sgn + re_.replace(".", ","), sgn + re_)
        im = "%.4f" % abs(z.imag)
        op = "+" if z.imag > 0 else "−"
        return N("%s%s %s %s <i>i</i>" % (sgn, re_.replace(".", ","), op, im.replace(".", ",")), "%s%s %s %s <i>i</i>" % (sgn, re_, op, im))

    def sg(n):
        return ("−" + str(-n)) if n < 0 else str(n)

    CY = "src/Lib/Cyclotomic/"
    CMP = "src/Lib/CM/"

    # ------------------------------------------------------------------ the import graph (a regex over 'import' lines, not a Lean analysis)
    g = import_graph()
    assert len(g) == 794
    rL = reach(g, "New.Endgame.LongForms")
    rS = reach(g, "New.Endgame.ShortAndEnough")
    cyc_mods = sorted(m for m in g if m.startswith("Lib.Cyclotomic."))
    cm_mods = sorted(m for m in g if m.startswith("Lib.CM."))
    assert len(cyc_mods) == 5 and len(cm_mods) == 11

    def importers(mods):
        d = {m: sorted(k for k, v in g.items() if m in v and k not in mods) for m in mods}
        return d

    def fshort(m):
        return m.replace(".", "/") + ".lean"

    def modfile(m):
        return "src/" + m.replace(".", "/") + ".lean"

    # ================================================================== 11.5
    cyc_lines = {m: nlines(modfile(m)) for m in cyc_mods}
    assert sum(cyc_lines.values()) == 875
    assert cyc_lines == {"Lib.Cyclotomic.Kolyvagin.ComponentBound": 452, "Lib.Cyclotomic.Kolyvagin.Components": 34,
                         "Lib.Cyclotomic.OddSha.OddShaBound": 134, "Lib.Cyclotomic.Stickelberger.GaussSums": 138,
                         "Lib.Cyclotomic.Voronoi.StickelbergerInteger": 117}
    imp_cyc = importers(cyc_mods)
    assert all(m in rL for m in cyc_mods) and not any(m in rS for m in cyc_mods)
    ch_sha = chain(g, "New.Endgame.LongForms", "Lib.Cyclotomic.OddSha.OddShaBound")
    assert ch_sha == ["New.Endgame.LongForms", "New.Selmer.FitTwistsExist", "New.Selmer.DenominatorBound", "New.Selmer.RibetElement",
                      "Lib.Cyclotomic.OddSha.OddShaBound"]
    assert imp_cyc["Lib.Cyclotomic.OddSha.OddShaBound"] == ["New.Selmer.ReciprocityLaw", "New.Selmer.RibetElement"]
    assert imp_cyc["Lib.Cyclotomic.Kolyvagin.ComponentBound"] == []
    assert imp_cyc["Lib.Cyclotomic.Stickelberger.GaussSums"] == ["Lib.ClassField.GreenbergWiles.SelmerMembership"]
    assert imp_cyc["Lib.Cyclotomic.Voronoi.StickelbergerInteger"] == ["Lib.ClassField.Places.LocalBasics"]
    assert imp_cyc["Lib.Cyclotomic.Kolyvagin.Components"] == ["Lib.ClassField.Places.LocalBasics"]
    ch_gs = chain(g, "New.Endgame.LongForms", "Lib.Cyclotomic.Stickelberger.GaussSums")
    assert ch_gs[1] == "New.Selmer.FitTwistsExist" and ch_gs[-1] == "Lib.Cyclotomic.Stickelberger.GaussSums" and len(ch_gs) == 9
    # inside the folder: OddShaBound imports ComponentBound
    assert "Lib.Cyclotomic.Kolyvagin.ComponentBound" in g["Lib.Cyclotomic.OddSha.OddShaBound"]

    # Galois group of Q(zeta_n), Frobenius, Phi_n mod p (distinct degree factorisation)
    cy_pairs = [(5, 11), (7, 2), (7, 3), (8, 3), (12, 5), (13, 3), (15, 2)]
    cy_expect = {(5, 11): (4, 1, 4), (7, 2): (6, 3, 2), (7, 3): (6, 6, 1), (8, 3): (4, 2, 2), (12, 5): (4, 2, 2),
                 (13, 3): (12, 3, 4), (15, 2): (8, 4, 2)}
    cy_rows = []
    for (n, p) in cy_pairs:
        d = cy_data(n, p)
        assert (d["phi"], d["f"], d["g"]) == cy_expect[(n, p)], (n, p, d)
        assert d["ddf"] == [(d["f"], d["g"])], (n, p, d["ddf"])
        assert len(d["cosets"]) == d["g"] and all(len(c) == d["f"] for c in d["cosets"])
        cy_rows.append((n, p, d))
    assert cyclo(7) == [1] * 7 and cyclo(12) == [1, 0, -1, 0, 1]
    # complex conjugation is the class of -1 (order 2 for n > 2)
    for n in (5, 7, 8, 12, 13, 15):
        assert pow(n - 1, 2, n) == 1 and (n - 1) % n != 1
    # whole sweep for the widget (same numbers are compared in Node)
    for n in range(2, 41):
        for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
            if n % p:
                d = cy_data(n, p)
                assert d["ddf"] == [(d["f"], d["g"])], (n, p)

    # the twist cyc^e psi for l = 5, N = 7, psi = Legendre symbol mod 7 (a Dirichlet character with values +-1)
    leg7 = lambda a: 0 if a % 7 == 0 else (1 if pow(a, 3, 7) == 1 else -1)
    assert [leg7(a) for a in range(1, 7)] == [1, 1, -1, 1, -1, -1] and leg7(-1) == -1
    ups = {}
    for e in range(4):
        for p in (2, 3, 11, 13, 17, 19):
            ups[(e, p)] = (pow(p, e, 25) * leg7(p)) % 25
    assert [ups[(2, p)] for p in (2, 3, 11, 13, 17, 19)] == [4, 16, 21, 6, 11, 14]
    assert [ups[(0, p)] for p in (2, 3, 11, 13, 17, 19)] == [1, 24, 1, 24, 24, 24]
    conj = {e: (-1) ** e * leg7(-1) for e in range(6)}
    assert conj == {0: -1, 1: 1, 2: -1, 3: 1, 4: -1, 5: 1}
    # generalised Bernoulli numbers, exact
    Bn = bernoulli_list(8)
    bpoly = lambda n, x: sum(comb(n, k) * Bn[k] * x ** (n - k) for k in range(n + 1))
    Bchi = lambda n, chi, f: Fraction(f) ** (n - 1) * sum(chi(a) * bpoly(n, Fraction(a, f)) for a in range(1, f + 1))
    Bpsi = [Bchi(n, leg7, 7) for n in range(1, 7)]
    assert Bpsi == [Fraction(-1), Fraction(0), Fraction(48, 7), Fraction(0), Fraction(-160), Fraction(0)]
    Lneg = [-Bpsi[e] / (e + 1) for e in range(6)]
    assert Lneg == [Fraction(1), Fraction(0), Fraction(-16, 7), Fraction(0), Fraction(32), Fraction(0)]
    for e in range(6):                       # nonzero exactly when psi(-1) = -(-1)^e, i.e. when cyc^e psi is odd
        assert (Lneg[e] != 0) == (leg7(-1) == -((-1) ** e)) == (conj[e] == -1)
    # class number formula at e = 0: L(psi, 0) = 2h/w, h(-7) = 1, w = 2
    assert len(reduced_forms(-7)) == 1 and Lneg[0] == Fraction(2 * 1, 2)

    # Voronoi's congruence, brute force
    def voronoi_ok(chi, Nn, e, m, c):
        f = Nn * m
        lhs = (c ** (e + 1) - 1) * sum(chi(t) * t ** (e + 1) for t in range(f))
        rhs = (e + 1) * c ** e * f * sum((c * t // f) * t ** e * chi(t) for t in range(f))
        return (lhs - rhs) % (f * f) == 0
    leg5 = lambda a: 0 if a % 5 == 0 else (1 if pow(a, 2, 5) == 1 else -1)
    cases7 = 0
    for e in range(0, 5):
        for m in range(1, 13):
            for c in (8, 15, 22, 29, 36, 43):
                if gcd(m, c) == 1:
                    assert voronoi_ok(leg7, 7, e, m, c), (e, m, c)
                    cases7 += 1
    cases5 = 0
    for e in range(0, 4):
        for m in range(1, 9):
            for c in (6, 11, 16, 21):
                if gcd(m, c) == 1:
                    assert voronoi_ok(leg5, 5, e, m, c)
                    cases5 += 1
    assert cases7 == 225 and cases5 == 80, (cases7, cases5)
    # a failing control: c not = 1 mod N (c = 9 mod 7 = 2), e = 2, m = 1: the congruence is NOT expected
    bad_cases = sum(1 for c in (9, 10, 11, 12) for e in (1, 2, 3) if not voronoi_ok(leg7, 7, e, 1, c))
    assert bad_cases >= 1
    # worked example: N = 7, e = 2, m = 1, c = 8
    wf, wc, we = 7, 8, 2
    w_sum1 = sum(leg7(t) * t ** (we + 1) for t in range(wf))
    w_sum2 = sum((wc * t // wf) * t ** we * leg7(t) for t in range(wf))
    w_lhs = (wc ** (we + 1) - 1) * w_sum1
    w_rhs = (we + 1) * wc ** we * wf * w_sum2
    assert (w_sum1, w_sum2, w_lhs, w_rhs) == (-295, -295, -150745, -396480)
    assert (w_lhs - w_rhs) == 245735 and 245735 == 49 * 5015
    # size of the bound 2^((N+e+3)^6) for N = 7, e = 2
    bexp = (7 + 2 + 3) ** 6
    assert bexp == 2985984
    bdigits = int(bexp * math.log10(2)) + 1
    assert 898000 < bdigits < 899000, bdigits
    bdigits_k = round(bdigits / 1000)
    assert bdigits_k == 899

    # Gauss sums: pi-adic valuations of g(omega^(-a)) (Stickelberger), p = 3, 5, 7, 11, 13
    gv = {}
    for p in (3, 5, 7, 11, 13):
        gv[p] = [gauss_valuation(p, a) for a in range(p - 1)]
        assert gv[p] == list(range(p - 1)), (p, gv[p])

    b = ""
    # ---- subject 1
    rows = []
    desc = {
        "Lib.Cyclotomic.Stickelberger.GaussSums": ("Gausssommen over priemlichamen: hun valuaties (Stickelberger) en een verdelingsrelatie tot op eenheidswortels", "Gauss sums over prime fields: their valuations (Stickelberger) and a distribution relation up to roots of unity"),
        "Lib.Cyclotomic.Voronoi.StickelbergerInteger": ("Voronoi-congruentie met een karakter, triviale nulpunten van L-functies, en één begrensd geheel getal X", "Voronoi's congruence with a character, trivial zeros of L-functions, and one bounded integer X"),
        "Lib.Cyclotomic.Kolyvagin.Components": ("definities: het karakter cyc<sup>e</sup>ψ, cocykels die op een verzameling nul zijn, de oneven component", "definitions: the character cyc<sup>e</sup>ψ, cocycles that vanish on a set, the odd component"),
        "Lib.Cyclotomic.Kolyvagin.ComponentBound": ("Stickelberger maakt de oneven component dood (4X²), Kolyvagin-Rubin: v<sub>ℓ</sub>(X)+1 Galois-elementen zien alle klassen", "Stickelberger kills the odd component (4X²), Kolyvagin-Rubin: v<sub>ℓ</sub>(X)+1 Galois elements see all classes"),
        "Lib.Cyclotomic.OddSha.OddShaBound": ("een grens voor de lengte van de oneven getwiste Sha-groep van een abels CM-lichaam", "a bound for the length of the odd twisted Sha group of an abelian CM field"),
    }
    order = ["Lib.Cyclotomic.Stickelberger.GaussSums", "Lib.Cyclotomic.Voronoi.StickelbergerInteger", "Lib.Cyclotomic.Kolyvagin.Components",
             "Lib.Cyclotomic.Kolyvagin.ComponentBound", "Lib.Cyclotomic.OddSha.OddShaBound"]
    for m in order:
        ims = imp_cyc[m]
        nm = {"Lib.Cyclotomic.Stickelberger.GaussSums": "GaussSums", "Lib.Cyclotomic.Voronoi.StickelbergerInteger": "StickelbergerInteger",
              "Lib.Cyclotomic.Kolyvagin.Components": "Components", "Lib.Cyclotomic.Kolyvagin.ComponentBound": "ComponentBound",
              "Lib.Cyclotomic.OddSha.OddShaBound": "OddShaBound"}[m]
        who = ", ".join("<code>%s</code>" % x.split(".")[-1] for x in ims) if ims else N("alleen binnen de map (door <code>OddShaBound</code>)", "only inside the folder (by <code>OddShaBound</code>)")
        rows.append(["<code>%s</code>" % nm, str(cyc_lines[m]), N(*desc[m]), who])
    b += subject(1, "Wat in de map staat, en wie hem gebruikt", "What is in the folder, and who uses it",
        PP("De map heet <code>Lib/Cyclotomic</code>, maar wat erin staat is meer dan cyclotomische lichamen: het is de klassieke getaltheorie rond <b>Gausssommen</b>, <b>Stickelberger</b> en <b>Kolyvagin</b>, en daarmee een <b>bovengrens voor een Sha-groep</b> (een Selmer-achtige groep, <a href=\"l4-1.html\">les 4.1</a>). Vijf bestanden, samen 875 regels. Elk begint met een kop die zegt dat het een <i>bekend resultaat</i> is, met een verwijzing naar een boek of artikel. Ik heb die artikelen niet gelezen en geen bewijs gevolgd; deze les leest koppen en uitspraken en rekent kleine voorbeelden na.",
           "The folder is called <code>Lib/Cyclotomic</code>, but what is in it is more than cyclotomic fields: it is the classical number theory around <b>Gauss sums</b>, <b>Stickelberger</b> and <b>Kolyvagin</b>, and with that an <b>upper bound for a Sha group</b> (a Selmer-like group, <a href=\"l4-1.html\">lesson 4.1</a>). Five files, 875 lines in all. Each starts with a header that says it is a <i>known result</i>, with a reference to a book or paper. I have not read those papers and followed no proof; this lesson reads headers and statements and recomputes small examples.")
        + tab([N("bestand", "file"), N("regels", "lines"), N("wat de kop zegt (mijn samenvatting)", "what the header says (my summary)"), N("rechtstreeks geïmporteerd door", "imported directly by")], rows)
        + PP("Zo zegt de kop van het onderste bestand het (het is ook het bestand dat de rest van de map naar buiten brengt):",
             "This is how the header of the bottom file puts it (it is also the file that carries the rest of the folder to the outside):")
        + pre(CY + "OddSha/OddShaBound.lean", 3, 8, "bounds the lengths at all primes including 2", nl="de kop van <code>OddShaBound.lean</code>", en="the header of <code>OddShaBound.lean</code>")
        + PP("<b>Waar de map in het bewijs zit.</b> Ik heb de importgraaf van de 794 bestanden onder <code>src/</code> uitgerekend (een zoekopdracht op <code>import</code>-regels, geen Lean-analyse). Uitkomst: alle vijf bestanden zijn via imports bereikbaar vanuit <code>New/Endgame/LongForms.lean</code>, het bestand waar <a href=\"l1-4.html\">les 1.4</a> stelling C (de vloer) bij zet, en <b>geen enkel</b> vanuit <code>New/Endgame/ShortAndEnough.lean</code> (stelling A en B). De kortste keten naar het onderste bestand: <code>LongForms</code> › <code>New/Selmer/FitTwistsExist</code> › <code>New/Selmer/DenominatorBound</code> › <code>New/Selmer/RibetElement</code> › <code>OddShaBound</code> (vier stappen). Rechtstreeks gebruiken alleen <code>New/Selmer/RibetElement</code> en <code>New/Selmer/ReciprocityLaw</code> het bestand <code>OddShaBound</code>; de andere vier bestanden hangen aan <code>Lib/ClassField</code> (<code>LocalBasics</code>, <code>SelmerMembership</code>). Dit is dus het gereedschap van de kant van stelling C die over twists en Selmer-groepen gaat (<a href=\"l4-1.html\">4.1</a>, <a href=\"l4-2.html\">4.2</a>, <a href=\"l4-3.html\">4.3</a>, <a href=\"l7-5.html\">7.5</a>). Een importketen zegt dat een bestand bereikbaar is, niet dat een lemma erin echt gebruikt wordt (zie ook <a href=\"l9-6.html\">les 9.6</a>); wat <code>RibetElement</code> er precies mee doet, heb ik niet gevolgd.",
           "<b>Where the folder sits in the proof.</b> I computed the import graph of the 794 files under <code>src/</code> (a search on <code>import</code> lines, not a Lean analysis). Result: all five files are reachable by imports from <code>New/Endgame/LongForms.lean</code>, the file that <a href=\"l1-4.html\">lesson 1.4</a> ties to theorem C (the floor), and <b>none</b> from <code>New/Endgame/ShortAndEnough.lean</code> (theorems A and B). The shortest chain to the bottom file: <code>LongForms</code> › <code>New/Selmer/FitTwistsExist</code> › <code>New/Selmer/DenominatorBound</code> › <code>New/Selmer/RibetElement</code> › <code>OddShaBound</code> (four steps). Only <code>New/Selmer/RibetElement</code> and <code>New/Selmer/ReciprocityLaw</code> import <code>OddShaBound</code> directly; the other four files hang on <code>Lib/ClassField</code> (<code>LocalBasics</code>, <code>SelmerMembership</code>). So this is the tool of the side of theorem C that is about twists and Selmer groups (<a href=\"l4-1.html\">4.1</a>, <a href=\"l4-2.html\">4.2</a>, <a href=\"l4-3.html\">4.3</a>, <a href=\"l7-5.html\">7.5</a>). An import chain says that a file is reachable, not that a lemma in it is actually used (see also <a href=\"l9-6.html\">lesson 9.6</a>); what <code>RibetElement</code> does with it, I did not follow.")
        + src("Zelf gedaan: de importgraaf, de bereikbaarheid vanuit de twee bestanden en de kortste keten (met controles in de code van deze les), de regeltellingen (452 + 34 + 134 + 138 + 117 = 875). De beschrijvingen in de tabel zijn mijn samenvatting van de koppen: " + lnk(CY + "Stickelberger/GaussSums.lean", 3, 10) + ", " + lnk(CY + "Voronoi/StickelbergerInteger.lean", 3, 11) + ", " + lnk(CY + "Kolyvagin/Components.lean", 3, 10) + ", " + lnk(CY + "Kolyvagin/ComponentBound.lean", 4, 21) + ".",
              "Done by me: the import graph, the reachability from the two files and the shortest chain (with checks in the code of this lesson), the line counts (452 + 34 + 134 + 138 + 117 = 875). The descriptions in the table are my summary of the headers: " + lnk(CY + "Stickelberger/GaussSums.lean", 3, 10) + ", " + lnk(CY + "Voronoi/StickelbergerInteger.lean", 3, 11) + ", " + lnk(CY + "Kolyvagin/Components.lean", 3, 10) + ", " + lnk(CY + "Kolyvagin/ComponentBound.lean", 4, 21) + "."))

    # ---- subject 2
    b += subject(2, "Speelgoed 1: de Galoisgroep van Q(ζ<sub>n</sub>) en Frobenius", "Toy 1: the Galois group of Q(ζ<sub>n</sub>) and Frobenius",
        PP("Het gewone beginpunt (<a href=\"p3-4.html\">P3.4</a>, <a href=\"p3-5.html\">P3.5</a>): laat ζ = e<sup>2π<i>i</i>/<i>n</i></sup>. Elke Galois-afbeelding σ van ℚ(ζ) stuurt ζ naar een andere primitieve <i>n</i>-de eenheidswortel ζ<sup><i>a</i></sup>, met <i>a</i> een eenheid modulo <i>n</i>. Zo is de Galoisgroep gelijk aan (ℤ/<i>n</i>)<sup>×</sup>, een groep met φ(<i>n</i>) elementen. De afbeelding σ ↦ <i>a</i> is de <b>cyclotomische karakter modulo <i>n</i></b> (in de bron <code>cycCharMod Ω N</code>). Voor een priemgetal <i>p</i> dat <i>n</i> niet deelt is de <b>Frobenius</b> bij <i>p</i> het element <i>a</i> = <i>p</i>: ζ ↦ ζ<sup><i>p</i></sup>. De complexe conjugatie is <i>a</i> = −1.",
           "The usual starting point (<a href=\"p3-4.html\">P3.4</a>, <a href=\"p3-5.html\">P3.5</a>): let ζ = e<sup>2π<i>i</i>/<i>n</i></sup>. Every Galois map σ of ℚ(ζ) sends ζ to another primitive <i>n</i>-th root of unity ζ<sup><i>a</i></sup>, with <i>a</i> a unit modulo <i>n</i>. So the Galois group equals (ℤ/<i>n</i>)<sup>×</sup>, a group with φ(<i>n</i>) elements. The map σ ↦ <i>a</i> is the <b>cyclotomic character modulo <i>n</i></b> (in the source <code>cycCharMod Ω N</code>). For a prime <i>p</i> that does not divide <i>n</i> the <b>Frobenius</b> at <i>p</i> is the element <i>a</i> = <i>p</i>: ζ ↦ ζ<sup><i>p</i></sup>. Complex conjugation is <i>a</i> = −1.")
        + PP("Wat er te zien is: de orde <i>f</i> van <i>p</i> in (ℤ/<i>n</i>)<sup>×</sup> is de <i>traagheidsgraad</i>; de groep wordt door de machten van <i>p</i> in <i>g</i> = φ(<i>n</i>)/<i>f</i> nevenklassen verdeeld, en dat zijn de <i>g</i> priemidealen boven <i>p</i>. Of dat echt zo is, controleer ik niet met die theorie maar met een tweede weg: ik ontbind het cyclotomische polynoom Φ<sub><i>n</i></sub> modulo <i>p</i> (afzonderlijke-graden-ontbinding, eigen code). Het aantal factoren en hun graad moeten dan <i>g</i> en <i>f</i> zijn.",
             "What there is to see: the order <i>f</i> of <i>p</i> in (ℤ/<i>n</i>)<sup>×</sup> is the <i>inertia degree</i>; the powers of <i>p</i> cut the group into <i>g</i> = φ(<i>n</i>)/<i>f</i> cosets, and those are the <i>g</i> prime ideals above <i>p</i>. Whether that is really so I do not check with that theory but by a second road: I factor the cyclotomic polynomial Φ<sub><i>n</i></sub> modulo <i>p</i> (distinct-degree factorisation, my own code). The number of factors and their degree must then be <i>g</i> and <i>f</i>.")
        + tab(["<i>n</i>", "<i>p</i>", "φ(<i>n</i>)", N("orde <i>f</i> van <i>p</i>", "order <i>f</i> of <i>p</i>"), N("aantal nevenklassen <i>g</i>", "number of cosets <i>g</i>"), N("Φ<sub><i>n</i></sub> mod <i>p</i>: factoren van graad <i>f</i>", "Φ<sub><i>n</i></sub> mod <i>p</i>: factors of degree <i>f</i>")],
              [[str(n), str(p), str(d["phi"]), str(d["f"]), str(d["g"]), N("%d factoren van graad %d" % (d["g"], d["f"]), "%d factors of degree %d" % (d["g"], d["f"]))] for (n, p, d) in cy_rows])
        + PP("Kies zelf een <i>n</i> en een priemgetal <i>p</i>. De widget rekent dezelfde dingen uit in de browser: de machten van <i>p</i> (de ontbindingsgroep), de nevenklassen, en de ontbinding van Φ<sub><i>n</i></sub> modulo <i>p</i>.",
             "Pick an <i>n</i> and a prime <i>p</i> yourself. The widget computes the same things in the browser: the powers of <i>p</i> (the decomposition group), the cosets, and the factorisation of Φ<sub><i>n</i></sub> modulo <i>p</i>.")
        + """<div class="figure"><div class="controls">
<label>n <input id="cyN" type="number" value="15" min="2" max="60" style="width:4.5em" oninput="cy()"></label>
<label>p <input id="cyP" type="number" value="2" min="2" max="97" style="width:4.5em" oninput="cy()"></label>
<button onclick="cySet(7,2)">(7, 2)</button> <button onclick="cySet(7,3)">(7, 3)</button> <button onclick="cySet(13,3)">(13, 3)</button> <button onclick="cySet(15,2)">(15, 2)</button></div>
<div id="cyout"></div></div>"""
        + PP("De waarde van <i>p</i> modulo <i>n</i> bepaalt dus alles: voor <i>p</i> ≡ 1 modulo <i>n</i> (zoals <i>n</i> = 5, <i>p</i> = 11) splitst <i>p</i> volledig, als <i>p</i> een primitieve wortel is (<i>n</i> = 7, <i>p</i> = 3) blijft het priem. Ik heb dit voor alle <i>n</i> van 2 tot 40 en alle priemgetallen <i>p</i> ≤ 31 die <i>n</i> niet delen nagegaan, en de ontbinding en de groepsberekening komen overeen. Dat is gewone, bekende theorie (<a href=\"p3-5.html\">P3.5</a>); de bron gebruikt de Frobenius op plaatsen van ℚ̄ en zegt in een docstring van <code>ReciprocityLaw.lean</code> (regels 22 en 23) ‘geometric Frobenius’. Ik gebruik hier de rekenkundige (ζ ↦ ζ<sup><i>p</i></sup>); de geometrische is het omgekeerde, en welke de bron in een gegeven lemma gebruikt, heb ik niet nagegaan.",
             "So the value of <i>p</i> modulo <i>n</i> decides everything: for <i>p</i> ≡ 1 modulo <i>n</i> (such as <i>n</i> = 5, <i>p</i> = 11) <i>p</i> splits completely, if <i>p</i> is a primitive root (<i>n</i> = 7, <i>p</i> = 3) it stays prime. I checked this for all <i>n</i> from 2 to 40 and all primes <i>p</i> ≤ 31 that do not divide <i>n</i>, and the factorisation and the group computation agree. That is ordinary, well-known theory (<a href=\"p3-5.html\">P3.5</a>); the source uses Frobenius at places of ℚ̄ and says ‘geometric Frobenius’ in a docstring of <code>ReciprocityLaw.lean</code> (lines 22 and 23). Here I use the arithmetic one (ζ ↦ ζ<sup><i>p</i></sup>); the geometric one is its inverse, and which one the source uses in a given lemma I did not check.")
        + src("Alle getallen in de tabel en in de widget komen uit eigen code: de graad en het aantal factoren van Φ<sub><i>n</i></sub> modulo <i>p</i> uit een afzonderlijke-graden-ontbinding (Python, en dezelfde code in JavaScript, met Node vergeleken voor alle <i>n</i> ≤ 40 en alle priemgetallen ≤ 31), de orde van <i>p</i> en de nevenklassen uit de groep. Niets hiervan staat in de Lean-bron; het is de bekende theorie waar <code>cycCharMod</code> over gaat (gebruikt in " + lnk(CY + "Kolyvagin/Components.lean", 15, 18) + ").",
              "All numbers in the table and in the widget come from my own code: the degree and number of factors of Φ<sub><i>n</i></sub> modulo <i>p</i> from a distinct-degree factorisation (Python, and the same code in JavaScript, compared with Node for all <i>n</i> ≤ 40 and all primes ≤ 31), the order of <i>p</i> and the cosets from the group. None of this is in the Lean source; it is the well-known theory that <code>cycCharMod</code> is about (used in " + lnk(CY + "Kolyvagin/Components.lean", 15, 18) + ")."))

    # ---- subject 3
    b += subject(3, "De twist cyc<sup>e</sup>ψ en wat ‘oneven’ betekent", "The twist cyc<sup>e</sup>ψ and what ‘odd’ means",
        PP("Voor een priemgetal ℓ is er ook de <b>ℓ-adische cyclotomische karakter</b> cyc: de Galoisgroep werkt op alle ℓ<sup><i>k</i></sup>-de eenheidswortels tegelijk, en de uitkomst is een eenheid in ℤ<sub>ℓ</sub>. In het kleine voorbeeld is de waarde bij de Frobenius van <i>p</i> (met <i>p</i> ≠ ℓ) gewoon <i>p</i>, en bij complexe conjugatie −1. De bron plakt hier een Dirichlet-karakter ψ modulo <i>N</i> aan, dat via cycCharMod werkt, en een macht <i>e</i>:",
           "For a prime ℓ there is also the <b>ℓ-adic cyclotomic character</b> cyc: the Galois group acts on all ℓ<sup><i>k</i></sup>-th roots of unity at once, and the outcome is a unit in ℤ<sub>ℓ</sub>. In the small example the value at the Frobenius of <i>p</i> (with <i>p</i> ≠ ℓ) is simply <i>p</i>, and at complex conjugation −1. The source attaches to this a Dirichlet character ψ modulo <i>N</i>, acting through cycCharMod, and a power <i>e</i>:")
        + pre(CY + "Kolyvagin/Components.lean", 15, 18, "cycCharMod Ω N", nl="de twist <code>cycPowDirichlet</code>", en="the twist <code>cycPowDirichlet</code>")
        + PP("Dit is de <b>twist</b> Υ = cyc<sup><i>e</i></sup>·ψ van <a href=\"l4-1.html\">les 4.1</a> (daar heette de twist ϑ, een ander karakter; de naam is hier die van het bestand). Zijn waarde bij de Frobenius van <i>p</i> is <i>p</i><sup><i>e</i></sup>·ψ(<i>p</i>), bij complexe conjugatie (−1)<sup><i>e</i></sup>·ψ(−1). Ik neem ℓ = 5, <i>N</i> = 7 en ψ het Legendre-symbool modulo 7 (waarden ±1, ψ(−1) = −1) en reken de waarden uit in ℤ/25:",
             "This is the <b>twist</b> Υ = cyc<sup><i>e</i></sup>·ψ of <a href=\"l4-1.html\">lesson 4.1</a> (there the twist was called ϑ, a different character; the name here is the file's). Its value at the Frobenius of <i>p</i> is <i>p</i><sup><i>e</i></sup>·ψ(<i>p</i>), at complex conjugation (−1)<sup><i>e</i></sup>·ψ(−1). I take ℓ = 5, <i>N</i> = 7 and ψ the Legendre symbol modulo 7 (values ±1, ψ(−1) = −1) and compute the values in ℤ/25:")
        + tab(["<i>e</i>"] + ["Υ(Frob<sub>%d</sub>)" % p for p in (2, 3, 11, 13, 17, 19)] + [N("Υ(complexe conjugatie)", "Υ(complex conjugation)"), N("oneven?", "odd?")],
              [[str(e)] + [str(ups[(e, p)]) for p in (2, 3, 11, 13, 17, 19)] + [sg(conj[e]), N("ja", "yes") if conj[e] == -1 else N("nee", "no")] for e in range(4)])
        + PP("De bron werkt met de <b>oneven</b> gevallen: de voorwaarde in de stellingen is (cyc<sup><i>e</i></sup>ψ)(<i>c</i>) = −1 voor de complexe conjugatie <i>c</i>, dus ψ(−1) = −(−1)<sup><i>e</i></sup>. In het voorbeeld is dat <i>e</i> even. Waarom juist die? Een aanwijzing staat in het bestand zelf, als een stelling over L-functies:",
             "The source works with the <b>odd</b> cases: the condition in the theorems is (cyc<sup><i>e</i></sup>ψ)(<i>c</i>) = −1 for complex conjugation <i>c</i>, so ψ(−1) = −(−1)<sup><i>e</i></sup>. In the example that is <i>e</i> even. Why those? A hint is in the file itself, as a statement about L-functions:")
        + pre(CY + "Voronoi/StickelbergerInteger.lean", 38, 44, "χ.LFunction (-e) = 0 ↔ χ (-1) = (-1) ^ e", nl="<code>LFunction_neg_nat_eq_zero_iff</code>, ‘triviale nulpunten’", en="<code>LFunction_neg_nat_eq_zero_iff</code>, ‘trivial zeros’")
        + PP("De L-functie van ψ in het punt −<i>e</i> is dus <b>niet</b> nul precies als ψ(−1) = −(−1)<sup><i>e</i></sup>, dat wil zeggen als cyc<sup><i>e</i></sup>ψ oneven is. Ik heb dit met exacte breuken nagerekend, via L(ψ, −<i>e</i>) = −<i>B</i><sub><i>e</i>+1,ψ</sub>/(<i>e</i>+1) met de gegeneraliseerde Bernoulli-getallen <i>B</i><sub><i>n</i>,ψ</sub> = 7<sup><i>n</i>−1</sup> Σ<sub><i>a</i>=1</sub><sup>7</sup> ψ(<i>a</i>) <i>B</i><sub><i>n</i></sub>(<i>a</i>/7):",
             "So the L-function of ψ at the point −<i>e</i> is <b>not</b> zero exactly when ψ(−1) = −(−1)<sup><i>e</i></sup>, that is, when cyc<sup><i>e</i></sup>ψ is odd. I checked this with exact fractions, through L(ψ, −<i>e</i>) = −<i>B</i><sub><i>e</i>+1,ψ</sub>/(<i>e</i>+1) with the generalised Bernoulli numbers <i>B</i><sub><i>n</i>,ψ</sub> = 7<sup><i>n</i>−1</sup> Σ<sub><i>a</i>=1</sub><sup>7</sup> ψ(<i>a</i>) <i>B</i><sub><i>n</i></sub>(<i>a</i>/7):")
        + tab(["<i>e</i>", "<i>B</i><sub><i>e</i>+1,ψ</sub>", "L(ψ, −<i>e</i>)", N("cyc<sup><i>e</i></sup>ψ oneven?", "cyc<sup><i>e</i></sup>ψ odd?")],
              [[str(e), fr(Bpsi[e]), fr(Lneg[e]), N("ja", "yes") if conj[e] == -1 else N("nee", "no")] for e in range(6)])
        + PP("Voor <i>e</i> = 0 klopt dit met de klassegetalformule: L(ψ, 0) = 2<i>h</i>/<i>w</i> = 1, met <i>h</i> = 1 het klassegetal van ℚ(√−7) (ik heb de gereduceerde vormen van discriminant −7 geteld: één) en <i>w</i> = 2 het aantal eenheidswortels. Mijn lezing van waarom het bestand zich tot de oneven gevallen beperkt: alleen daar draagt de L-waarde (en dus het Stickelberger-getal van de volgende sectie) informatie. Dat is mijn lezing, geen zin uit de bron. De bron heeft ook de voorwaarde ‘<i>e</i> ≥ 1’ in de stelling hierboven; het geval <i>e</i> = 0 is hier alleen ter controle.",
             "For <i>e</i> = 0 this agrees with the class number formula: L(ψ, 0) = 2<i>h</i>/<i>w</i> = 1, with <i>h</i> = 1 the class number of ℚ(√−7) (I counted the reduced forms of discriminant −7: one) and <i>w</i> = 2 the number of roots of unity. My reading of why the file restricts itself to the odd cases: only there does the L-value (and so the Stickelberger number of the next section) carry information. That is my reading, not a sentence from the source. The source also has the condition ‘<i>e</i> ≥ 1’ in the statement above; the case <i>e</i> = 0 is here only as a check.")
        + src("Zelf uitgerekend (Python, exacte breuken): de tabel van Υ in ℤ/25 en de Bernoulli-getallen <i>B</i><sub>1,ψ</sub>, …, <i>B</i><sub>6,ψ</sub> = −1, 0, 48/7, 0, −160, 0. Welke Frobenius (rekenkundig of meetkundig) in de bron bedoeld is, staat hierboven. Wat een ‘component’ van cocykels is, heb ik niet uitgewerkt; de definitie staat in " + lnk(CY + "Kolyvagin/Components.lean", 20, 34) + ".",
              "Computed by me (Python, exact fractions): the table of Υ in ℤ/25 and the Bernoulli numbers <i>B</i><sub>1,ψ</sub>, …, <i>B</i><sub>6,ψ</sub> = −1, 0, 48/7, 0, −160, 0. Which Frobenius (arithmetic or geometric) the source means is stated above. What a ‘component’ of cocycles is I did not work out; the definition is in " + lnk(CY + "Kolyvagin/Components.lean", 20, 34) + "."))

    # ---- subject 4
    b += subject(4, "Voronoi, en het getal X dat alles doodt", "Voronoi, and the number X that kills everything",
        PP("Nu de rekenkundige kern van de map. Voor een Dirichlet-karakter χ modulo <i>N</i> zegt de <b>Voronoi-congruentie</b> dat twee sommen van dezelfde vorm modulo een kwadraat met elkaar overeenkomen: een som van χ(<i>t</i>)<i>t</i><sup><i>e</i>+1</sup> en een som met een <i>entier</i> ⌊<i>ct</i>/<i>f</i>⌋ erin. Zo staat het in de bron:",
           "Now the arithmetic core of the folder. For a Dirichlet character χ modulo <i>N</i>, <b>Voronoi's congruence</b> says that two sums of the same kind agree modulo a square: a sum of χ(<i>t</i>)<i>t</i><sup><i>e</i>+1</sup> and a sum with a <i>floor</i> ⌊<i>ct</i>/<i>f</i>⌋ in it. This is how the source states it:")
        + pre(CY + "Voronoi/StickelbergerInteger.lean", 52, 54, "mod f²", nl="de docstring van <code>voronoi_congruence</code>", en="the docstring of <code>voronoi_congruence</code>")
        + PP("Een getal erbij (mijn eigen, met ψ = Legendre modulo 7, <i>N</i> = 7, <i>m</i> = 1 dus <i>f</i> = 7, <i>c</i> = 8, <i>e</i> = 2): Σψ(<i>t</i>)<i>t</i><sup>3</sup> = −295, en omdat ⌊8<i>t</i>/7⌋ = <i>t</i> voor <i>t</i> = 1, …, 6 is ook de tweede som Σ⌊8<i>t</i>/7⌋<i>t</i>²ψ(<i>t</i>) = −295. Links staat (8³ − 1)·(−295) = −150745, rechts 3·8²·7·(−295) = −396480; het verschil is 245735 = 49 · 5015, deelbaar door <i>f</i>² = 49. Daarna heb ik de congruentie met brute kracht nagegaan voor ψ modulo 7 met <i>e</i> = 0, …, 4, <i>m</i> = 1, …, 12 en <i>c</i> ∈ {8, 15, 22, 29, 36, 43} met gcd(<i>m</i>, <i>c</i>) = 1: %d gevallen, allemaal goed. Ook voor het Legendre-symbool modulo 5 (<i>e</i> = 0, …, 3, <i>m</i> = 1, …, 8, <i>c</i> ∈ {6, 11, 16, 21}): %d gevallen, allemaal goed. Als controle dat de voorwaarde <i>c</i> ≡ 1 modulo <i>N</i> ertoe doet: voor <i>c</i> = 9, 10, 11, 12 faalt de congruentie bij <i>m</i> = 1 in %d van de 12 gevallen (<i>e</i> = 1, 2, 3)." % (cases7, cases5, bad_cases),
             "A number with it (my own, with ψ = Legendre modulo 7, <i>N</i> = 7, <i>m</i> = 1 so <i>f</i> = 7, <i>c</i> = 8, <i>e</i> = 2): Σψ(<i>t</i>)<i>t</i><sup>3</sup> = −295, and because ⌊8<i>t</i>/7⌋ = <i>t</i> for <i>t</i> = 1, …, 6 the second sum Σ⌊8<i>t</i>/7⌋<i>t</i>²ψ(<i>t</i>) is also −295. On the left is (8³ − 1)·(−295) = −150745, on the right 3·8²·7·(−295) = −396480; the difference is 245735 = 49 · 5015, divisible by <i>f</i>² = 49. Then I checked the congruence by brute force for ψ modulo 7 with <i>e</i> = 0, …, 4, <i>m</i> = 1, …, 12 and <i>c</i> ∈ {8, 15, 22, 29, 36, 43} with gcd(<i>m</i>, <i>c</i>) = 1: %d cases, all correct. Also for the Legendre symbol modulo 5 (<i>e</i> = 0, …, 3, <i>m</i> = 1, …, 8, <i>c</i> ∈ {6, 11, 16, 21}): %d cases, all correct. As a control that the condition <i>c</i> ≡ 1 modulo <i>N</i> matters: for <i>c</i> = 9, 10, 11, 12 the congruence fails at <i>m</i> = 1 in %d of the 12 cases (<i>e</i> = 1, 2, 3)." % (cases7, cases5, bad_cases))
        + PP("Wat de bron daarmee doet: uit de Voronoi-congruentie volgt een geheel getal <i>X</i> met een eigenschap die <code>IsStickelbergerBound</code> heet (de congruentie tussen <i>X</i> en de floor-som, voor één vast <i>w</i>, voor alle <i>m</i>):",
             "What the source does with it: from Voronoi's congruence follows an integer <i>X</i> with a property called <code>IsStickelbergerBound</code> (the congruence between <i>X</i> and the floor sum, for one fixed <i>w</i>, for all <i>m</i>):")
        + pre(CY + "Voronoi/StickelbergerInteger.lean", 28, 30, "2w∑", nl="de docstring van <code>IsStickelbergerBound</code>", en="the docstring of <code>IsStickelbergerBound</code>")
        + pre(CY + "Voronoi/StickelbergerInteger.lean", 68, 69, "IsStickelbergerBound", nl="<code>exists_isStickelbergerBound</code>: er is zo&rsquo;n <i>X</i>, met een expliciete bovengrens", en="<code>exists_isStickelbergerBound</code>: such an <i>X</i> exists, with an explicit upper bound")
        + PP("Dat is het getal dat in de rest van de map alles <b>doodt</b>. De volgende twee uitspraken, uit <code>ComponentBound.lean</code>, zeggen: dit <i>X</i> heeft twee gevolgen voor de oneven component (de cocykels uit de vorige sectie, met waarden in ℤ<sub>ℓ</sub>-modulen).",
             "That is the number that <b>kills</b> everything in the rest of the folder. The next two statements, from <code>ComponentBound.lean</code>, say: this <i>X</i> has two consequences for the odd component (the cocycles of the previous section, with values in ℤ<sub>ℓ</sub>-modules).")
        + pre(CY + "Kolyvagin/ComponentBound.lean", 362, 364, "kills every cocycle", nl="<code>nsmul_component_eq_zero</code>: <i>4X²</i> maakt elke klasse nul", en="<code>nsmul_component_eq_zero</code>: <i>4X²</i> kills every class")
        + pre(CY + "Kolyvagin/ComponentBound.lean", 382, 384, "v_l(X) + 1 Galois", nl="<code>exists_detecting_points_component</code>: weinig punten zien alle klassen", en="<code>exists_detecting_points_component</code>: few points see all classes")
        + PP("In gewone woorden (mijn lezing): de groep van klassen is door een vast getal (4<i>X</i>²) gedood, dus eindig, en bij elk priemgetal ℓ groter dan <i>N</i> + <i>e</i> + 3 is hij zo klein dat <i>v</i><sub>ℓ</sub>(<i>X</i>) + 1 Galois-elementen (punten) elke niet-nul klasse kunnen zien. Dat past bij wat <a href=\"l4-1.html\">les 4.1</a> zegt over Selmer-groepen kort maken: hoe minder punten nodig zijn, hoe korter de groep. De grens voor <i>X</i> is expliciet maar enorm: voor <i>N</i> = 7 en <i>e</i> = 2 is 2<sup>(<i>N</i>+<i>e</i>+3)<sup>6</sup></sup> = 2<sup>2 985 984</sup>, een getal van ongeveer %d duizend cijfers. De bewijzen hiervan heb ik niet gevolgd, en hoe een bovengrens van deze soort in het grote bewijs terechtkomt, ook niet." % bdigits_k,
             "In plain words (my reading): the group of classes is killed by a fixed number (4<i>X</i>²), so it is finite, and at every prime ℓ larger than <i>N</i> + <i>e</i> + 3 it is so small that <i>v</i><sub>ℓ</sub>(<i>X</i>) + 1 Galois elements (points) can see every non-zero class. That fits what <a href=\"l4-1.html\">lesson 4.1</a> says about making Selmer groups short: the fewer points are needed, the shorter the group. The bound for <i>X</i> is explicit but huge: for <i>N</i> = 7 and <i>e</i> = 2, 2<sup>(<i>N</i>+<i>e</i>+3)<sup>6</sup></sup> = 2<sup>2,985,984</sup>, a number of about %d thousand digits. I did not follow the proofs of these, nor how an upper bound of this kind ends up in the big proof." % bdigits_k)
        + src("Zelf gedaan: het getalvoorbeeld en de brute-krachtcontrole van de congruentie (exacte gehele getallen), de controle dat ze zonder <i>c</i> ≡ 1 faalt, en het aantal cijfers van 2<sup>2 985 984</sup> (met logaritmen, ongeveer 899 duizend). Letterlijk uit de bron: de aangehaalde regels. Ik heb de koppen niet nagelezen in Ireland-Rosen, Coates-Sinnott of Rubin.",
              "Done by me: the numeric example and the brute-force check of the congruence (exact integers), the control that it fails without <i>c</i> ≡ 1, and the number of digits of 2<sup>2,985,984</sup> (with logarithms, about 899 thousand). Verbatim from the source: the quoted lines. I did not look up the references in Ireland-Rosen, Coates-Sinnott or Rubin."))

    # ---- subject 5
    b += subject(5, "Gausssommen, Stickelberger, en de grens voor de Sha-groep", "Gauss sums, Stickelberger, and the bound for the Sha group",
        PP("Het derde onderdeel: <b>Gausssommen</b> over een priemlichaam 𝔽<sub><i>p</i></sub>, <i>g</i>(χ) = Σ<sub><i>x</i></sub> χ(<i>x</i>) ζ<sub><i>p</i></sub><sup><i>x</i></sup>, met χ een karakter van 𝔽<sub><i>p</i></sub><sup>×</sup>. De stelling van Stickelberger zegt <i>hoe deelbaar</i> zo&rsquo;n som is door een priemideaal boven <i>p</i>. In de bron is het de ‘zwakke vorm’:",
           "The third part: <b>Gauss sums</b> over a prime field 𝔽<sub><i>p</i></sub>, <i>g</i>(χ) = Σ<sub><i>x</i></sub> χ(<i>x</i>) ζ<sub><i>p</i></sub><sup><i>x</i></sup>, with χ a character of 𝔽<sub><i>p</i></sub><sup>×</sup>. Stickelberger's theorem says <i>how divisible</i> such a sum is by a prime ideal above <i>p</i>. In the source it is the ‘weak form’:")
        + pre(CY + "Stickelberger/GaussSums.lean", 65, 67, "injective homomorphism", nl="de docstring van <code>stickelberger</code>", en="the docstring of <code>stickelberger</code>")
        + PP("Controle in het kleinste geval, dat de kop ‘karakters genoemd naar de valuatie van hun Gausssom’ noemt: χ = ω<sup>−<i>a</i></sup>, met ω het Teichmüller-karakter (de unieke manier om 𝔽<sub><i>p</i></sub><sup>×</sup> in ℤ<sub><i>p</i></sub><sup>×</sup> te leggen). Ik reken <i>g</i>(ω<sup>−<i>a</i></sup>) uit in ℤ/<i>p</i><sup>6</sup>[ζ<sub><i>p</i></sub>] en lees de valuatie af in de uniformisator π = ζ<sub><i>p</i></sub> − 1 (dat is: <i>v</i>(<i>p</i>) = <i>p</i> − 1). Uitkomst voor <i>a</i> = 0, …, <i>p</i> − 2:",
             "A check in the smallest case, which the header describes as ‘characters named by the valuation of their Gauss sum’: χ = ω<sup>−<i>a</i></sup>, with ω the Teichmüller character (the unique way to put 𝔽<sub><i>p</i></sub><sup>×</sup> into ℤ<sub><i>p</i></sub><sup>×</sup>). I compute <i>g</i>(ω<sup>−<i>a</i></sup>) in ℤ/<i>p</i><sup>6</sup>[ζ<sub><i>p</i></sub>] and read off the valuation in the uniformiser π = ζ<sub><i>p</i></sub> − 1 (that is: <i>v</i>(<i>p</i>) = <i>p</i> − 1). Result for <i>a</i> = 0, …, <i>p</i> − 2:")
        + tab(["<i>p</i>", N("valuatie van <i>g</i>(ω<sup>−<i>a</i></sup>) voor <i>a</i> = 0, 1, …", "valuation of <i>g</i>(ω<sup>−<i>a</i></sup>) for <i>a</i> = 0, 1, …")],
              [[str(p), ", ".join(str(x) for x in gv[p])] for p in (3, 5, 7, 11, 13)])
        + PP("De valuatie is steeds <i>a</i> (in π-eenheden), dus <i>a</i>/(<i>p</i> − 1) als <i>v</i>(<i>p</i>) = 1 is, en <i>a</i> ↦ <i>a</i>/(<i>p</i> − 1) modulo 1 is een injectieve homomorfie van ℤ/(<i>p</i> − 1) in ℚ/ℤ, precies wat het lemma zegt. Daarom kan de bron de karakters ‘noemen’ naar de valuatie van hun Gausssom. (<i>a</i> = 0 is het triviale karakter, met <i>g</i> = −1, een eenheid; dat valt buiten het lemma, dat een primitief karakter vraagt, en staat er alleen volledigheidshalve.) De volgende stap is klassiek: dezelfde Gausssommen vormen een Euler-systeem, Kolyvagin maakt er afgeleide klassen van, en Stickelberger zegt dat het getal <i>X</i> uit de vorige sectie ze doodt (<code>ComponentBound.lean</code>, kop).",
             "The valuation is always <i>a</i> (in π-units), so <i>a</i>/(<i>p</i> − 1) when <i>v</i>(<i>p</i>) = 1, and <i>a</i> ↦ <i>a</i>/(<i>p</i> − 1) modulo 1 is an injective homomorphism of ℤ/(<i>p</i> − 1) into ℚ/ℤ, exactly what the lemma says. That is why the source can ‘name’ the characters by the valuation of their Gauss sum. (<i>a</i> = 0 is the trivial character, with <i>g</i> = −1, a unit; that is outside the lemma, which asks χ primitive, and is shown only for completeness.) The next step is classical: the same Gauss sums form an Euler system, Kolyvagin makes derivative classes of them, and Stickelberger says that the number <i>X</i> of the previous section kills them (<code>ComponentBound.lean</code>, header).")
        + PP("<b>Het eindresultaat van de map.</b> Alles hierboven mondt uit in één stelling, met een verwijzing naar Mazur-Wiles en Greither:",
             "<b>The end result of the folder.</b> Everything above leads to one statement, with a reference to Mazur-Wiles and Greither:")
        + pre(CY + "OddSha/OddShaBound.lean", 63, 66, "shaOdd", nl="de docstring van <code>exists_length_shaOdd_le</code>", en="the docstring of <code>exists_length_shaOdd_le</code>")
        + PP("In woorden (mijn lezing): voor een CM-lichaam <i>E</i> binnen ℚ(ζ<sub><i>N</i></sub>) is er één geheel getal <i>X</i> ≠ 0, hoogstens 2<sup>4(<i>N</i>+<i>t</i>+3)<sup>27</sup></sup> maal het klassegetal, zodat de lengte van de oneven Sha-groep (met twist <i>e</i> &lt; <i>t</i>, bij elk priemgetal ℓ en elke macht ℓ<sup><i>n</i></sup>) hoogstens de valuatie van <i>X</i> is. Een Sha-groep is hier een groep klassen die bijna overal lokaal nul zijn (een Selmer-groep zonder het lokale deel), en ‘oneven’ is het oneven-zijn uit de vorige secties. De kop zegt dat alleen een bovengrens bewezen wordt, zonder de hoofdvermoeden (‘main conjecture’), en dat de kleine priemgetallen met een grove telling van voortbrengers van de straalklassengroep worden behandeld. Waar de uitspraak in het grote bewijs binnenkomt: in <code>New/Selmer/RibetElement.lean</code> en <code>New/Selmer/ReciprocityLaw.lean</code>, de bestanden die over de methode van Ribet en de oneven en even klassen gaan ([[l4-3|les 4.3]]). De kop van <code>RibetElement.lean</code> zegt ook dat de kristallijne verliezen boven ℓ betaalbaar zijn ([[l4-2|les 4.2]]); of dat deze map gebruikt, weet ik niet.",
             "In words (my reading): for a CM field <i>E</i> inside ℚ(ζ<sub><i>N</i></sub>) there is one integer <i>X</i> ≠ 0, at most 2<sup>4(<i>N</i>+<i>t</i>+3)<sup>27</sup></sup> times the class number, such that the length of the odd Sha group (with twist <i>e</i> &lt; <i>t</i>, at every prime ℓ and every power ℓ<sup><i>n</i></sup>) is at most the valuation of <i>X</i>. A Sha group here is a group of classes that are locally zero almost everywhere (a Selmer group without the local part), and ‘odd’ is the oddness of the previous sections. The header says that only an upper bound is proved, without the main conjecture, and that the small primes are handled by a crude count of generators of the ray class group. Where the statement enters the big proof: in <code>New/Selmer/RibetElement.lean</code> and <code>New/Selmer/ReciprocityLaw.lean</code>, the files about Ribet's method and the odd and even classes ([[l4-3|lesson 4.3]]). The header of <code>RibetElement.lean</code> also says that the crystalline losses above ℓ are affordable ([[l4-2|lesson 4.2]]); whether this folder is used for that, I do not know.")
        + PP("<b>Samengevat.</b> Een twist Υ = cyc<sup><i>e</i></sup>ψ (<a href=\"l4-1.html\">les 4.1</a>) maakt van cocykels een groep; Voronoi en Stickelberger leveren één getal <i>X</i> dat de oneven kant doodt; Kolyvagin-Rubin zegt dat weinig punten volstaan; en de grens voor de Sha-groep staat in één stelling, die het bewijs aan zijn Selmer-kant gebruikt. Dit past in de zin ‘een eindig aantal priemgetallen maakt alle Selmer-groepen kort’ uit <a href=\"l4-1.html\">4.1</a> en in stelling C (<a href=\"l3-8.html\">3.8</a>, <a href=\"l7-2.html\">7.2</a>), voor zover ik het kon volgen: van bestand tot bestand, niet van lemma tot lemma. Eerst nodig: <a href=\"p2-2.html\">P2.2</a> (karakters), <a href=\"p2-3.html\">P2.3</a> (L-functies), <a href=\"p3-4.html\">P3.4</a>, <a href=\"p3-5.html\">P3.5</a> en <a href=\"p4-5.html\">P4.5</a> (Galois-representaties).",
             "<b>In short.</b> A twist Υ = cyc<sup><i>e</i></sup>ψ (<a href=\"l4-1.html\">lesson 4.1</a>) turns cocycles into a group; Voronoi and Stickelberger deliver one number <i>X</i> that kills the odd side; Kolyvagin-Rubin says that few points suffice; and the bound for the Sha group is in one statement, which the proof uses on its Selmer side. This fits the sentence ‘a bounded number of primes makes all Selmer groups short’ of <a href=\"l4-1.html\">4.1</a> and theorem C (<a href=\"l3-8.html\">3.8</a>, <a href=\"l7-2.html\">7.2</a>), as far as I could follow: from file to file, not from lemma to lemma. Needed first: <a href=\"p2-2.html\">P2.2</a> (characters), <a href=\"p2-3.html\">P2.3</a> (L-functions), <a href=\"p3-4.html\">P3.4</a>, <a href=\"p3-5.html\">P3.5</a> and <a href=\"p4-5.html\">P4.5</a> (Galois representations).")
        + src("Zelf gedaan: de valuatietabel (Teichmüller-karakters modulo <i>p</i><sup>6</sup>, voor <i>p</i> = 3, 5, 7, 11, 13), de import-feiten van subject 1. Gelezen als tekst, met de links hierboven en " + lnk(CY + "Kolyvagin/ComponentBound.lean", 4, 21) + " (kop) en " + lnk(CY + "OddSha/OddShaBound.lean", 3, 12) + ". Ik heb niets gebouwd en geen bewijs gevolgd. De verwijzingen (Washington, Mazur-Wiles, Greither, Coates-Sinnott, Rubin) heb ik niet gelezen; ‘de kop noemt deze bron’ is alles wat ik erover zeg.",
              "Done by me: the valuation table (Teichmüller characters modulo <i>p</i><sup>6</sup>, for <i>p</i> = 3, 5, 7, 11, 13), the import facts of subject 1. Read as text, with the links above and " + lnk(CY + "Kolyvagin/ComponentBound.lean", 4, 21) + " (header) and " + lnk(CY + "OddSha/OddShaBound.lean", 3, 12) + ". I built nothing and followed no proof. The references (Washington, Mazur-Wiles, Greither, Coates-Sinnott, Rubin) I have not read; ‘the header names this source’ is all I say about them."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat is de Frobenius bij een priemgetal p ∤ n in Gal(ℚ(ζ_n)/ℚ) = (ℤ/n)^×, en wat bepaalt de orde ervan?", "What is the Frobenius at a prime p ∤ n in Gal(ℚ(ζ_n)/ℚ) = (ℤ/n)^×, and what does its order determine?", "b",
         [("het element −1; het aantal wortels van Φ_n", "the element −1; the number of roots of Φ_n"), ("het element p; de graad van de factoren van Φ_n modulo p", "the element p; the degree of the factors of Φ_n modulo p"), ("het element n; de klassegetal van ℚ(ζ_n)", "the element n; the class number of ℚ(ζ_n)")]),
        ("Voor ψ = Legendre modulo 7 is cyc^e·ψ oneven voor:", "For ψ = Legendre modulo 7, cyc^e·ψ is odd for:", "c",
         [("e oneven", "e odd"), ("alle e", "all e"), ("e even", "e even")]),
        ("Welke kant van het bewijs bereikt de map Lib/Cyclotomic, volgens mijn importgraaf?", "Which side of the proof does the folder Lib/Cyclotomic reach, according to my import graph?", "a",
         [("alleen de kant van stelling C (LongForms), niet ShortAndEnough", "only the side of theorem C (LongForms), not ShortAndEnough"), ("alleen stelling A en B", "only theorems A and B"), ("beide kanten even sterk", "both sides equally")])]))
    js = r"""function cyTrim(a){while(a.length&&a[a.length-1]===0)a.pop();return a;}
function cyMod(x,p){return ((x%p)+p)%p;}
function cyInv(x,p){var r=1,e=p-2,b=x%p;while(e>0){if(e&1)r=(r*b)%p;b=(b*b)%p;e>>=1;}return r;}
function cyDivmod(a,b,p){a=cyTrim(a.map(function(x){return cyMod(x,p);}));b=cyTrim(b.map(function(x){return cyMod(x,p);}));
var inv=cyInv(b[b.length-1],p),q=[],i;for(i=0;i<Math.max(0,a.length-b.length+1);i++)q.push(0);
while(a.length>=b.length&&a.length>0){var k=a.length-b.length,c=(a[a.length-1]*inv)%p;q[k]=c;
for(i=0;i<b.length;i++)a[k+i]=cyMod(a[k+i]-c*b[i],p);cyTrim(a);}
return [cyTrim(q),a];}
function cyMulmod(a,b,F,p){if(!a.length||!b.length)return [];var r=[],i,j;for(i=0;i<a.length+b.length-1;i++)r.push(0);
for(i=0;i<a.length;i++)for(j=0;j<b.length;j++)r[i+j]=(r[i+j]+a[i]*b[j])%p;return cyDivmod(r,F,p)[1];}
function cyPowmod(a,e,F,p){var r=[1];a=cyDivmod(a,F,p)[1];while(e>0){if(e&1)r=cyMulmod(r,a,F,p);a=cyMulmod(a,a,F,p);e>>=1;}return r;}
function cySub(a,b,p){var n=Math.max(a.length,b.length),r=[],i;for(i=0;i<n;i++)r.push(cyMod((i<a.length?a[i]:0)-(i<b.length?b[i]:0),p));return cyTrim(r);}
function cyGcd(a,b,p){a=cyTrim(a.map(function(x){return cyMod(x,p);}));b=cyTrim(b.map(function(x){return cyMod(x,p);}));
while(b.length){var t=cyDivmod(a,b,p)[1];a=b;b=t;}var inv=cyInv(a[a.length-1],p);return a.map(function(x){return (x*inv)%p;});}
function cyDdf(F,p){F=cyTrim(F.map(function(x){return cyMod(x,p);}));var h=[0,1],x=[0,1],res=[],d=1;
while(F.length-1>=2*d){h=cyPowmod(h,p,F,p);var g=cyGcd(F,cySub(h,x,p),p);
if(g.length-1>0){res.push([d,(g.length-1)/d]);F=cyDivmod(F,g,p)[0];h=cyDivmod(h,F,p)[1];}d++;}
if(F.length-1>0)res.push([F.length-1,1]);return res;}
var cyCache={};
function cyCyclo(n){if(cyCache[n])return cyCache[n];var a=[-1],i,d,k;for(i=1;i<n;i++)a.push(0);a.push(1);
for(d=1;d<n;d++){if(n%d===0){var b=cyCyclo(d),q=[];for(i=0;i<a.length-b.length+1;i++)q.push(0);a=a.slice();
for(k=a.length-b.length;k>=0;k--){var c=a[k+b.length-1];q[k]=c;for(i=0;i<b.length;i++)a[k+i]-=c*b[i];}a=q;}}
cyCache[n]=a;return a;}
function cyGcdInt(a,b){while(b){var t=a%b;a=b;b=t;}return a;}
function cyData(n,p){var units=[],a,i;for(a=1;a<=n;a++)if(cyGcdInt(a,n)===1)units.push(a);
var f=1,x=p%n;while(x!==1%n){x=(x*p)%n;f++;}
var H=[],y=1;for(i=0;i<f;i++){H.push(y);y=(y*p)%n;}H.sort(function(u,v){return u-v;});
var seen={},cos=[];for(i=0;i<units.length;i++){var u=units[i];if(seen[u])continue;var c=[],j;
for(j=0;j<H.length;j++){var w=(u*H[j])%n;if(c.indexOf(w)<0)c.push(w);}c.sort(function(s,t){return s-t;});
for(j=0;j<c.length;j++)seen[c[j]]=true;cos.push(c);}
return {phi:units.length,f:f,g:units.length/f,H:H,cosets:cos,ddf:cyDdf(cyCyclo(n),p)};}
function cySet(n,p){document.getElementById('cyN').value=n;document.getElementById('cyP').value=p;cy();}
function cyIsPrime(p){if(p<2)return false;var d;for(d=2;d*d<=p;d++)if(p%d===0)return false;return true;}
function cy(){var n=parseInt(document.getElementById('cyN').value,10),p=parseInt(document.getElementById('cyP').value,10);
function B(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
var out=document.getElementById('cyout');
if(isNaN(n)||isNaN(p)||n<2||n>60||!cyIsPrime(p)||p>97){out.innerHTML='<p class="caption">'+B('Kies n tussen 2 en 60 en een priemgetal p tot 97.','Pick n between 2 and 60 and a prime p up to 97.')+'</p>';return;}
if(n%p===0){out.innerHTML='<p class="caption">'+B('p deelt n: dan is p vertakt in \u211a(\u03b6_n) en is er geen Frobenius. Kies een p dat n niet deelt.','p divides n: then p is ramified in \u211a(\u03b6_n) and there is no Frobenius. Pick a p that does not divide n.')+'</p>';return;}
var d=cyData(n,p),h='<table class="nice"><tr><th>\u03c6(n)</th><th>f = ord<sub>n</sub>(p)</th><th>g = \u03c6(n)/f</th></tr><tr><td>'+d.phi+'</td><td>'+d.f+'</td><td>'+d.g+'</td></tr></table>';
h+='<p class="caption">'+B('Ontbindingsgroep \u27e8p\u27e9 in (\u2124/n)\u00d7: ','Decomposition group \u27e8p\u27e9 in (\u2124/n)\u00d7: ')+'{'+d.H.join(', ')+'}</p>';
var cs=[],i;for(i=0;i<d.cosets.length&&i<8;i++)cs.push('{'+d.cosets[i].join(', ')+'}');
h+='<p class="caption">'+B('Nevenklassen (de priemidealen boven p)','Cosets (the prime ideals above p)')+' ('+d.cosets.length+'): '+cs.join(' ')+(d.cosets.length>8?' \u2026':'')+'</p>';
var dd=[];for(i=0;i<d.ddf.length;i++)dd.push(d.ddf[i][1]+' \u00d7 '+B('graad ','degree ')+d.ddf[i][0]);
var ok=(d.ddf.length===1&&d.ddf[0][0]===d.f&&d.ddf[0][1]===d.g);
h+='<p class="caption">\u03a6<sub>'+n+'</sub> mod '+p+': '+dd.join(', ')+'. '+(ok?B('Dit komt overeen met f en g.','This agrees with f and g.'):B('Let op: dit komt NIET overeen.','Note: this does NOT agree.'))+'</p>';
out.innerHTML=h;}
document.addEventListener('DOMContentLoaded',cy);"""
    L["l11-5"] = page("11.5", "l11-4.html", "l11-6.html",
        ("Cyclotomische tekens en Stickelberger-getallen", "Cyclotomic characters and Stickelberger numbers"),
        ("De map Lib/Cyclotomic: de Frobenius in ℚ(ζ_n), de twist cyc^e·ψ, de Voronoi-congruentie, Gausssommen en de grens voor een Sha-groep, met kleine voorbeelden die je zelf kunt narekenen.",
         "The folder Lib/Cyclotomic: Frobenius in ℚ(ζ_n), the twist cyc^e·ψ, Voronoi's congruence, Gauss sums and the bound for a Sha group, with small examples you can recompute yourself."),
        b, js,
        status=status("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Het bewijs waar dit bij hoort is een door Lean gecontroleerd beweerd bewijs, niet door referenten beoordeeld. Deze les is door AI geschreven op niveau C: alleen het idee, over standaard getaltheorie die ik niet zelf heb bewezen. Ik heb vijf bestanden als tekst gelezen (koppen en uitspraken) en geen enkel bewijs gevolgd, en de boeken en artikelen die de koppen noemen niet gelezen. De getallen in de voorbeelden heb ik zelf nagerekend (Frobenius, Bernoulli-getallen, de Voronoi-congruentie, Gausssom-valuaties); de importgraaf is een tekstzoektocht, geen Lean-analyse. De Lean-regels zijn letterlijk uit de bron geknipt, hun uitleg is mijn lezing. Of de bron deze stellingen precies zo in het grote bewijs gebruikt, heb ik niet nagegaan.",
                      "Not a proof of the Riemann hypothesis, and not checked by a human. The proof this belongs to is a Lean-checked claimed proof, not refereed. This lesson was written by AI at level C: the idea only, about standard number theory that I did not prove myself. I read five files as text (headers and statements), followed no proof, and have not read the books and papers the headers name. I recomputed the numbers in the examples myself (Frobenius, Bernoulli numbers, Voronoi's congruence, Gauss sum valuations); the import graph is a text search, not a Lean analysis. The Lean lines are quoted verbatim from the source, their explanation is my reading. Whether the source uses these statements exactly like this in the big proof I did not check."))

    # ================================================================== 11.6
    cm_lines = {m: nlines(modfile(m)) for m in cm_mods}
    assert sum(cm_lines.values()) == 1868, sum(cm_lines.values())
    subdirs = sorted({m.split(".")[2] for m in cm_mods})
    assert subdirs == ["FormalGroup", "Genus", "KroneckerLimit", "LocalHeight", "MainTheorem", "Reciprocity", "Sigma"]
    imp_cm = importers(cm_mods)
    cm_outside = sorted({k for v in imp_cm.values() for k in v})
    # The 5 Cyclotomic files are not CM importers, and LocalBasics imports Cyclotomic, not CM
    assert all(m in rL and m in rS for m in cm_mods)
    cm_out_new = [k for k in cm_outside if k.startswith("New.")]
    cm_out_lib = [k for k in cm_outside if k.startswith("Lib.")]
    assert len(cm_outside) == 13 and len(cm_out_new) == 6 and len(cm_out_lib) == 7, (len(cm_outside), cm_outside)
    assert imp_cm["Lib.CM.Genus.QuadraticZeta"] == ["New.Heights.Heights"]
    assert imp_cm["Lib.CM.Reciprocity.SemilinearWeilLaw"] == ["New.Curve.ConjugatesOfJets"]
    assert imp_cm["Lib.CM.LocalHeight.EulerAdditionFormula"] == ["New.Curve.KatzDivisibility"]
    assert "Lib.Weil.CompactLift.RallisFormula" in imp_cm["Lib.CM.FormalGroup.FormalHeight"]
    ch_cm = chain(g, "New.Endgame.ShortAndEnough", "Lib.CM.Genus.QuadraticZeta")
    assert ch_cm == ["New.Endgame.ShortAndEnough", "New.Seesaw.SeesawTheorem", "New.Filling.FillingTheorem", "New.Filling.Moments",
                     "New.Heights.OneDeterminant", "New.Heights.Heights", "Lib.CM.Genus.QuadraticZeta"]

    # the curve and the lattice
    a1, a2, a3, a4, a6 = CM_CURVES[2][0]
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    c6 = -b2 ** 3 + 36 * b2 * b4 - 216 * b6
    disc = -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6
    assert (c4, c6, disc) == (105, 1323, -343) and Fraction(c4 ** 3, disc) == -3375
    assert 1728 * disc == c4 ** 3 - c6 ** 2
    jt = jinv((1 + 7 ** 0.5 * 1j) / 2)
    assert abs(jt - (-3375)) < 1e-6, jt
    # class numbers by counting reduced forms
    d_list = [7, 23, 31, 47, 71, 79, 103, 127, 151, 167, 191, 199]
    hs = [len(reduced_forms(-d)) for d in d_list]
    assert hs == [1, 3, 3, 5, 7, 5, 5, 5, 7, 11, 13, 9] and all(h % 2 == 1 for h in hs)
    assert all(d % 8 == 7 and is_prime(d) for d in d_list)
    others = [3, 11, 19, 43, 59, 67, 83]
    ho = [len(reduced_forms(-d)) for d in others]
    assert ho == [1, 1, 1, 1, 3, 1, 3] and all(h % 2 == 1 for h in ho) and all(d % 8 == 3 for d in others)
    for p in range(3, 400):
        if is_prime(p) and p % 4 == 3:
            assert len(reduced_forms(-p)) % 2 == 1, p
        if is_prime(p) and p % 4 == 1:
            assert len(reduced_forms(-4 * p)) % 2 == 0, p
    # 2 splits in Q(sqrt(-d)) iff x^2 + x + (d+1)/4 has a root mod 2 iff d = 7 mod 8
    for d in range(3, 400):
        if is_prime(d) and d % 4 == 3:
            has_root = any((x * x + x + (d + 1) // 4) % 2 == 0 for x in range(2))
            assert has_root == (d % 8 == 7), d
    # the Hilbert class polynomial of discriminant -23 from three numerical j-values
    f23 = reduced_forms(-23)
    assert f23 == [(1, 1, 6), (2, -1, 3), (2, 1, 3)]
    j23 = [jinv((-bb + 1j * math.sqrt(23)) / (2 * aa)) for (aa, bb, cc) in f23]
    e1 = sum(j23)
    e2 = j23[0] * j23[1] + j23[0] * j23[2] + j23[1] * j23[2]
    e3 = j23[0] * j23[1] * j23[2]
    for val, tgt in ((e1, -3491750), (e2, -5151296875), (e3, -12771880859375)):
        assert abs(val - tgt) < 1e-9 * abs(tgt) and abs(val.imag) < 1e-3 * 1 + 1e-9 * abs(tgt), (val, tgt)
    assert abs(j23[0].imag) < 1e-6 and j23[0].real < -3.49e6 and abs(j23[1] - j23[2].conjugate()) < 1e-6
    # ideals of norm n in Z[(1+sqrt(-7))/2] against the divisor sum  sum_{d | n} (-7/d)
    chi7 = lambda d: 0 if d % 7 == 0 else (1 if pow(d, 3, 7) == 1 else -1)
    for n in range(1, 301):
        sols = sum(1 for a in range(-40, 41) for bb in range(-40, 41) if (a - bb) % 2 == 0 and a * a + 7 * bb * bb == 4 * n)
        assert sols % 2 == 0
        assert sols // 2 == sum(chi7(d) for d in range(1, n + 1) if n % d == 0), n
    # a_p for the three curves, p <= 200
    cm_tab = {}
    for ci in range(3):
        D = CM_CURVES[ci][1]
        for p in [q for q in range(2, 201) if is_prime(q)]:
            r = cm_data(ci, p)
            cm_tab[(ci, p)] = r
            if r["kind"] == "inert":
                assert r["ap"] == 0, (ci, p)
            if r["kind"] == "split":
                assert r["b"] is not None and 0 < r["b"], (ci, p, r)
                assert abs(r["ap"]) <= 2 * math.sqrt(p)
            if r["kind"] in ("split", "inert"):                 # Hasse invariant (a_p mod p) vanishes exactly at the non-split primes
                assert (r["ap"] % p == 0) == (r["kind"] == "inert"), (ci, p)
    # d = 7: |a_p| is determined by 4p = a^2 + 7 b^2 up to sign
    for p in [q for q in range(2, 201) if is_prime(q) and q != 7]:
        r = cm_tab[(2, p)]
        if r["kind"] == "split":
            sol = [(a, bb) for a in range(0, 30) for bb in range(0, 30) if a * a + 7 * bb * bb == 4 * p and (a - bb) % 2 == 0]
            assert len(sol) == 1 and sol[0][0] == abs(r["ap"]) and sol[0][1] == r["b"], (p, sol, r)
    t7 = [(p, cm_tab[(2, p)]) for p in (2, 3, 5, 11, 13, 23, 29, 37, 43, 53)]
    assert [(p, r["kind"], r["ap"]) for p, r in t7] == [(2, "split", 1), (3, "inert", 0), (5, "inert", 0), (11, "split", 4), (13, "inert", 0),
                                                         (23, "split", 8), (29, "split", 2), (37, "split", -6), (43, "split", -12), (53, "split", -10)]
    n_split = sum(1 for p in [q for q in range(2, 201) if is_prime(q)] if cm_tab[(2, p)]["kind"] == "split")
    n_inert = sum(1 for p in [q for q in range(2, 201) if is_prime(q)] if cm_tab[(2, p)]["kind"] == "inert")

    cm_desc = {
        "Lib.CM.FormalGroup.FormalHeight": ("hoogte van de formele groep, Chowla-Selberg, de hoofdstelling van CM (zachte vorm)", "height of the formal group, Chowla-Selberg, the main theorem of CM (soft form)"),
        "Lib.CM.Genus.QuadraticZeta": ("het klassegetal van ℚ(√−d) is oneven; ζ<sub>K</sub> = ζ·L", "the class number of ℚ(√−d) is odd; ζ<sub>K</sub> = ζ·L"),
        "Lib.CM.KroneckerLimit.LogTheta": ("Kroneckers eerste limietformule; log θ, gehelen bij de limiet", "Kronecker's first limit formula; log θ, integrality at the limit"),
        "Lib.CM.LocalHeight.EulerAdditionFormula": ("Eulers optelformule voor gehele reeksen in de formele parameter", "Euler's addition formula for integral series in the formal parameter"),
        "Lib.CM.LocalHeight.IntegralParameter": ("lokale hoogten, Tates truc, gehele reeksen; goede reductie van de CM-kromme", "local heights, Tate's trick, integral series; good reduction of the CM curve"),
        "Lib.CM.LocalHeight.IsogenyIntegrality": ("torsietranslaten en isogenie-terugtrekkingen van de θ-functie zijn gehele reeksen", "torsion translates and isogeny pull-backs of the θ function are integral series"),
        "Lib.CM.MainTheorem.ConjugateCurve": ("de geconjugeerde CM-kromme en haar θ-functie", "the conjugate CM curve and its θ function"),
        "Lib.CM.Reciprocity.SemilinearWeilLaw": ("Galois-werking op CM-thetafuncties en op de eindige Weil-representatie", "Galois action on CM theta functions and on the finite Weil representation"),
        "Lib.CM.Sigma.CurveTheta": ("sigma- en thetafuncties van een rooster, optel- en verdubbelingsformules, uniformisatie", "sigma and theta functions of a lattice, addition and doubling formulas, uniformisation"),
        "Lib.CM.Sigma.PadicSeriesDefs": ("secties van graad <i>m</i>, Taylor-reeksen, de ring van gehelen van ℂ<sub>p</sub>", "sections of degree <i>m</i>, Taylor series, the ring of integers of ℂ<sub>p</sub>"),
        "Lib.CM.Sigma.SigmaFunction": ("de sigmafunctie als oneven θ-functie; nulpunten en optelformule", "the sigma function as an odd θ function; zeros and addition formula"),
    }
    cm_rows = []
    for m in cm_mods:
        ims = imp_cm[m]
        who = ", ".join("<code>%s</code>" % x.split(".")[-1] for x in ims) if ims else N("alleen binnen de map", "only inside the folder")
        cm_rows.append(["<code>%s</code>" % "/".join(m.split(".")[2:]), str(cm_lines[m]), N(*cm_desc[m]), who])

    b = ""
    b += subject(1, "Wat in de map staat, en wie hem gebruikt", "What is in the folder, and who uses it",
        PP("De map <code>Lib/CM</code> gaat over <b>complexe vermenigvuldiging</b> (CM): elliptische krommen waarvan de endomorfismen een grotere ring vormen dan ℤ, namelijk de gehelen van een imaginair kwadratisch lichaam ℚ(√−<i>d</i>). In de bron is <i>d</i> altijd een priemgetal dat congruent is aan 7 modulo 8 (de klasse <code>PrimeSevenModEight</code>); de kleinste is <i>d</i> = 7, dan 23, 31, 47. Elf bestanden in zeven mappen, samen 1 868 regels. Alle koppen zeggen dat het een <i>bekend resultaat</i> is (Silverman, Shimura, Milne, Katz, Mazur-Tate, …); de bron zet het in een vorm die op dit bewijs past.",
           "The folder <code>Lib/CM</code> is about <b>complex multiplication</b> (CM): elliptic curves whose endomorphisms form a ring larger than ℤ, namely the integers of an imaginary quadratic field ℚ(√−<i>d</i>). In the source <i>d</i> is always a prime congruent to 7 modulo 8 (the class <code>PrimeSevenModEight</code>); the smallest is <i>d</i> = 7, then 23, 31, 47. Eleven files in seven folders, 1,868 lines in all. All headers say that it is a <i>known result</i> (Silverman, Shimura, Milne, Katz, Mazur-Tate, …); the source puts it in a form that fits this proof.")
        + tab([N("bestand", "file"), N("regels", "lines"), N("wat de kop zegt (mijn samenvatting)", "what the header says (my summary)"), N("rechtstreeks geïmporteerd door", "imported directly by")], cm_rows)
        + pre("src/Lib/General/NumberTheory/QuadField.lean", 39, 40, "mod_eight", nl="de definitie van <code>PrimeSevenModEight</code> (staat buiten de map, in <code>Lib/General</code>)", en="the definition of <code>PrimeSevenModEight</code> (outside the folder, in <code>Lib/General</code>)")
        + PP("<b>Waar de map in het bewijs zit.</b> Weer met mijn importgraaf (een tekstzoektocht): alle elf bestanden zijn via imports bereikbaar vanuit <b>beide</b> eindbestanden, <code>ShortAndEnough.lean</code> (stelling A en B) en <code>LongForms.lean</code> (stelling C). Rechtstreeks geïmporteerd wordt de map door %d bestanden buiten de map: %d in <code>New/</code> (<code>Curve/FormalParameter</code>, <code>Curve/PeriodDefs</code>, <code>Curve/KatzDivisibility</code>, <code>Curve/ConjugatesOfJets</code>, <code>Heights/Heights</code>, <code>Seesaw/LatticeAndTorsionDefs</code>) en %d in <code>Lib/</code> (onder meer <code>General/Algebra/JetChainRule</code>, <code>General/Algebra/BlockFittingBound</code>, <code>General/Groups/IndexOfProduct</code>, <code>Shimura/GoodReduction/ThetaOrthogonality</code>, <code>Adelic/Hecke/ClassSumBounds</code>, <code>ClassField/LocalDuality/CrystallineDuality</code>, <code>Weil/CompactLift/RallisFormula</code>). Voorbeelden van de kortste ketens: <code>ShortAndEnough</code> › <code>SeesawTheorem</code> › <code>FillingTheorem</code> › <code>Moments</code> › <code>Heights/OneDeterminant</code> › <code>Heights/Heights</code> › <code>QuadraticZeta</code> (zes stappen); de <code>Curve/</code>-bestanden zijn de plek waar het over jets gaat ([[l3-7|3.7]], [[l7-4|7.4]], [[l7-6|7.6]]), de hoogten van [[l3-4|3.4]] staan in <code>Heights/Heights</code>, en het priemgetal <i>d</i> ≡ 7 modulo 8 is het getal waarmee de twists van [[l8-3|8.3]] gedraaid worden. Dat de map door beide kanten bereikbaar is, zegt dat het gereedschap op beide kanten voorkomt; wat er precies gebruikt wordt, heb ik niet gevolgd." % (len(cm_outside), len(cm_out_new), len(cm_out_lib)),
             "<b>Where the folder sits in the proof.</b> Again with my import graph (a text search): all eleven files are reachable by imports from <b>both</b> end files, <code>ShortAndEnough.lean</code> (theorems A and B) and <code>LongForms.lean</code> (theorem C). The folder is imported directly by %d files outside it: %d in <code>New/</code> (<code>Curve/FormalParameter</code>, <code>Curve/PeriodDefs</code>, <code>Curve/KatzDivisibility</code>, <code>Curve/ConjugatesOfJets</code>, <code>Heights/Heights</code>, <code>Seesaw/LatticeAndTorsionDefs</code>) and %d in <code>Lib/</code> (among them <code>General/Algebra/JetChainRule</code>, <code>General/Algebra/BlockFittingBound</code>, <code>General/Groups/IndexOfProduct</code>, <code>Shimura/GoodReduction/ThetaOrthogonality</code>, <code>Adelic/Hecke/ClassSumBounds</code>, <code>ClassField/LocalDuality/CrystallineDuality</code>, <code>Weil/CompactLift/RallisFormula</code>). An example of the shortest chains: <code>ShortAndEnough</code> › <code>SeesawTheorem</code> › <code>FillingTheorem</code> › <code>Moments</code> › <code>Heights/OneDeterminant</code> › <code>Heights/Heights</code> › <code>QuadraticZeta</code> (six steps); the <code>Curve/</code> files are where the jets live ([[l3-7|3.7]], [[l7-4|7.4]], [[l7-6|7.6]]), the heights of [[l3-4|3.4]] are in <code>Heights/Heights</code>, and the prime <i>d</i> ≡ 7 modulo 8 is the number by which the twists of [[l8-3|8.3]] are twisted. That the folder is reachable from both sides says that the tool occurs on both sides; what exactly is used I did not follow." % (len(cm_outside), len(cm_out_new), len(cm_out_lib)))
        + src("Zelf gedaan: de importgraaf van de 794 bestanden, de bereikbaarheid vanuit de twee eindbestanden, de directe importeurs en een kortste keten (alles met controles in de code van deze les), de regeltellingen (som 1 868). De beschrijvingen in de tabel zijn mijn samenvatting van de koppen, bijvoorbeeld " + lnk(CMP + "FormalGroup/FormalHeight.lean", 5, 26) + ", " + lnk(CMP + "LocalHeight/IntegralParameter.lean", 4, 12) + ", " + lnk(CMP + "Sigma/CurveTheta.lean", 5, 20) + " en " + lnk(CMP + "Genus/QuadraticZeta.lean", 4, 6) + ". Een importketen zegt dat een bestand bereikbaar is, niet dat een lemma erin echt wordt gebruikt.",
              "Done by me: the import graph of the 794 files, the reachability from the two end files, the direct importers and one shortest chain (all with checks in the code of this lesson), the line counts (sum 1,868). The descriptions in the table are my summary of the headers, for example " + lnk(CMP + "FormalGroup/FormalHeight.lean", 5, 26) + ", " + lnk(CMP + "LocalHeight/IntegralParameter.lean", 4, 12) + ", " + lnk(CMP + "Sigma/CurveTheta.lean", 5, 20) + " and " + lnk(CMP + "Genus/QuadraticZeta.lean", 4, 6) + ". An import chain says that a file is reachable, not that a lemma in it is actually used."))

    # ---- subject 2
    tabh = [[str(d), str(h), str(d % 8), N("ja", "yes")] for d, h in zip(d_list, hs)]
    b += subject(2, "Speelgoed 1: een kromme met CM door ℤ[(1+√−7)/2]", "Toy 1: a curve with CM by ℤ[(1+√−7)/2]",
        PP("Het kleinste geval uit de bron is <i>d</i> = 7: het lichaam ℚ(√−7), met ring van gehelen 𝒪 = ℤ[ω], ω = (1+√−7)/2, het rooster Λ = ℤ + ℤω in ℂ en de kromme ℂ/Λ. Een algebraïsche vergelijking voor die kromme is <i>y</i>² + <i>xy</i> = <i>x</i>³ − <i>x</i>² − 2<i>x</i> − 1. Ik rekende de invarianten uit de coëfficiënten: <i>c</i><sub>4</sub> = %d, <i>c</i><sub>6</sub> = %d, Δ = %s, en dus <i>j</i> = <i>c</i><sub>4</sub>³/Δ = −3375 (exact, als breuk). Dat dit de kromme van het rooster is, controleer ik van de andere kant: de <i>j</i>-functie van τ = (1+√−7)/2, uit de <i>q</i>-reeks van <i>E</i><sub>4</sub> en <i>E</i><sub>6</sub>, geeft −%s, dezelfde waarde op 6 cijfers. Het is een enkel getal dat twee werelden verbindt: het rooster (complex) en de vergelijking (algebraïsch)." % (c4, c6, sg(disc), ("%.6f" % abs(jt.real)).replace(".", ",")),
           "The smallest case in the source is <i>d</i> = 7: the field ℚ(√−7), with ring of integers 𝒪 = ℤ[ω], ω = (1+√−7)/2, the lattice Λ = ℤ + ℤω in ℂ and the curve ℂ/Λ. An algebraic equation for that curve is <i>y</i>² + <i>xy</i> = <i>x</i>³ − <i>x</i>² − 2<i>x</i> − 1. I computed the invariants from the coefficients: <i>c</i><sub>4</sub> = %d, <i>c</i><sub>6</sub> = %d, Δ = %s, and so <i>j</i> = <i>c</i><sub>4</sub>³/Δ = −3375 (exactly, as a fraction). That this is the curve of the lattice I check from the other side: the <i>j</i> function of τ = (1+√−7)/2, from the <i>q</i>-series of <i>E</i><sub>4</sub> and <i>E</i><sub>6</sub>, gives −%s, the same value to 6 digits. It is a single number that connects two worlds: the lattice (complex) and the equation (algebraic)." % (c4, c6, sg(disc), "%.6f" % abs(jt.real)))
        + PP("Waarom <i>d</i> ≡ 7 modulo 8 en priem? De bron noemt twee redenen in de koppen. (1) <b>Het klassegetal is oneven</b> (genustheorie): dat is de stelling <code>classGroup_sq_bijective</code>, dat kwadrateren een bijectie is van de klassengroep. (2) <b>2 splitst</b> in ℚ(√−<i>d</i>), en dat is nodig om ‘alle priemgetallen, ook 2 en de supersingulieren’ te behandelen (kop van <code>IntegralParameter.lean</code>). Beide heb ik nagerekend:",
             "Why <i>d</i> ≡ 7 modulo 8 and prime? The source names two reasons in its headers. (1) <b>The class number is odd</b> (genus theory): that is the statement <code>classGroup_sq_bijective</code>, that squaring is a bijection of the class group. (2) <b>2 splits</b> in ℚ(√−<i>d</i>), and that is needed to treat ‘all primes, including 2 and the supersingular ones’ (header of <code>IntegralParameter.lean</code>). I checked both:")
        + pre(CMP + "Genus/QuadraticZeta.lean", 39, 43, "class number is odd", nl="de docstring van <code>classGroup_sq_bijective</code>", en="the docstring of <code>classGroup_sq_bijective</code>")
        + tab(["<i>d</i>", N("klassegetal <i>h</i>(−<i>d</i>) (geteld)", "class number <i>h</i>(−<i>d</i>) (counted)"), "<i>d</i> mod 8", N("oneven?", "odd?")], tabh)
        + PP("Het klassegetal is het aantal gereduceerde positief definiete kwadratische vormen (<i>a</i>, <i>b</i>, <i>c</i>) van discriminant −<i>d</i> (<a href=\"p3-2.html\">P3.2</a>); ik telde ze. Alle waarden zijn oneven. De oneven-heid geldt trouwens voor <i>elk</i> priemgetal <i>d</i> ≡ 3 modulo 4 (ik controleerde alle <i>d</i> &lt; 400; ook <i>d</i> = 3, 11, 19, 43, 59, 67, 83 geven 1, 1, 1, 1, 3, 1, 3), terwijl de discriminanten −4<i>p</i> met <i>p</i> ≡ 1 modulo 4 een even klassegetal hebben (alle <i>p</i> &lt; 400 gecontroleerd). Wat ‘7 modulo 8’ er dus bij doet, is het tweede punt: het veeltermpje <i>x</i>² + <i>x</i> + (<i>d</i>+1)/4 heeft modulo 2 een wortel (2 splitst) precies als <i>d</i> ≡ 7 modulo 8 (alle <i>d</i> &lt; 400 gecontroleerd). In ℚ(√−7): 2 = ω·ω̄ met ω = (1+√−7)/2 van norm 2.",
             "The class number is the number of reduced positive definite quadratic forms (<i>a</i>, <i>b</i>, <i>c</i>) of discriminant −<i>d</i> (<a href=\"p3-2.html\">P3.2</a>); I counted them. All values are odd. The oddness holds, by the way, for <i>every</i> prime <i>d</i> ≡ 3 modulo 4 (I checked all <i>d</i> &lt; 400; also <i>d</i> = 3, 11, 19, 43, 59, 67, 83 give 1, 1, 1, 1, 3, 1, 3), while the discriminants −4<i>p</i> with <i>p</i> ≡ 1 modulo 4 have an even class number (all <i>p</i> &lt; 400 checked). So what ‘7 modulo 8’ adds is the second point: the small polynomial <i>x</i>² + <i>x</i> + (<i>d</i>+1)/4 has a root modulo 2 (2 splits) exactly when <i>d</i> ≡ 7 modulo 8 (all <i>d</i> &lt; 400 checked). In ℚ(√−7): 2 = ω·ω̄ with ω = (1+√−7)/2 of norm 2.")
        + PP("Een derde controle, op <code>eulerProd_one_eq_zeta_mul</code> in hetzelfde bestand (de zetafunctie van het lichaam is ζ(<i>s</i>)·<i>L</i>(<i>s</i>, χ)): in de taal van tellen betekent dat dat het aantal idealen van norm <i>n</i> gelijk is aan Σ<sub><i>k</i> | <i>n</i></sub> (−7/<i>k</i>). Omdat ℤ[ω] hoofdideaalring is (klassegetal 1), zijn de idealen van norm <i>n</i> de elementen van norm <i>n</i> tot op ±1. Ik telde die elementen (oplossingen van 4<i>n</i> = <i>a</i>² + 7<i>b</i>² met <i>a</i> ≡ <i>b</i> modulo 2) en vergeleek met de deler-som voor alle <i>n</i> ≤ 300: gelijk. Dit is een telling, geen Euler-product; het is dezelfde gelijkheid in de taal van Dirichlet-reeksen.",
             "A third check, on <code>eulerProd_one_eq_zeta_mul</code> in the same file (the zeta function of the field is ζ(<i>s</i>)·<i>L</i>(<i>s</i>, χ)): in the language of counting that means that the number of ideals of norm <i>n</i> equals Σ<sub><i>k</i> | <i>n</i></sub> (−7/<i>k</i>). Because ℤ[ω] is a principal ideal domain (class number 1), the ideals of norm <i>n</i> are the elements of norm <i>n</i> up to ±1. I counted those elements (solutions of 4<i>n</i> = <i>a</i>² + 7<i>b</i>² with <i>a</i> ≡ <i>b</i> modulo 2) and compared with the divisor sum for all <i>n</i> ≤ 300: equal. This is a count, not an Euler product; it is the same equality in the language of Dirichlet series.")
        + src("Zelf gedaan: <i>c</i><sub>4</sub>, <i>c</i><sub>6</sub>, Δ en <i>j</i> uit de coëfficiënten (exacte gehele getallen), <i>j</i>(τ) uit de <i>q</i>-reeks (60 termen), de klassegetallen door vormen te tellen, de wortel-controle modulo 2, en de idealentelling tot 300. Het lichaam en het rooster zijn mijn keuze; de bron werkt met willekeurige <i>d</i> ≡ 7 modulo 8 en met een <code>CMLattice</code> (zie " + lnk(CMP + "Sigma/CurveTheta.lean", 83, 87) + ") dat ook een 2-torsiepunt <i>t</i> bevat; dat punt komt in mijn speelgoed niet voor. Of de kromme hierboven precies een <code>CMLattice</code> geeft, heb ik niet nagegaan.",
              "Done by me: <i>c</i><sub>4</sub>, <i>c</i><sub>6</sub>, Δ and <i>j</i> from the coefficients (exact integers), <i>j</i>(τ) from the <i>q</i>-series (60 terms), the class numbers by counting forms, the root check modulo 2, and the ideal count up to 300. The field and the lattice are my choice; the source works with arbitrary <i>d</i> ≡ 7 modulo 8 and with a <code>CMLattice</code> (see " + lnk(CMP + "Sigma/CurveTheta.lean", 83, 87) + ") that also contains a 2-torsion point <i>t</i>; that point does not occur in my toy. Whether the curve above gives exactly a <code>CMLattice</code> I did not check."))

    # ---- subject 3
    b += subject(3, "Speelgoed 2: punten tellen en wat de Frobenius is", "Toy 2: counting points and what Frobenius is",
        PP("Reduceer de kromme modulo een priemgetal <i>p</i> en tel de punten: #<i>E</i>(𝔽<sub><i>p</i></sub>) = <i>p</i> + 1 − <i>a</i><sub><i>p</i></sub>. Het getal <i>a</i><sub><i>p</i></sub> is het spoor van de Frobenius op de kromme. Bij CM is dit extra begrijpelijk: de Frobenius is een endomorfisme, dus een element van de ring 𝒪 van het lichaam, en van norm <i>p</i>. Daaruit volgt (Deuring, standaard, hier niet bewezen):",
           "Reduce the curve modulo a prime <i>p</i> and count the points: #<i>E</i>(𝔽<sub><i>p</i></sub>) = <i>p</i> + 1 − <i>a</i><sub><i>p</i></sub>. The number <i>a</i><sub><i>p</i></sub> is the trace of Frobenius on the curve. With CM this is extra understandable: Frobenius is an endomorphism, so an element of the ring 𝒪 of the field, of norm <i>p</i>. From this follows (Deuring, standard, not proved here):")
        + ul(["als <i>p</i> <b>inert</b> is in het lichaam (er is geen element van norm <i>p</i>), dan is <i>a</i><sub><i>p</i></sub> = 0;",
              "als <i>p</i> <b>splitst</b>, dan is <i>a</i><sub><i>p</i></sub> het spoor van een element van 𝒪 met norm <i>p</i>, dus <i>a</i><sub><i>p</i></sub>² − 4<i>p</i> = −|<i>D</i>|·<i>b</i>² voor een geheel getal <i>b</i> &gt; 0 (hier is <i>D</i> de discriminant van het lichaam)."],
             ["if <i>p</i> is <b>inert</b> in the field (there is no element of norm <i>p</i>), then <i>a</i><sub><i>p</i></sub> = 0;",
              "if <i>p</i> <b>splits</b>, then <i>a</i><sub><i>p</i></sub> is the trace of an element of 𝒪 of norm <i>p</i>, so <i>a</i><sub><i>p</i></sub>² − 4<i>p</i> = −|<i>D</i>|·<i>b</i>² for an integer <i>b</i> &gt; 0 (here <i>D</i> is the discriminant of the field)."])
        + PP("Ik heb dit voor drie krommen nagegaan: <i>y</i>² = <i>x</i>³ − <i>x</i> (CM door ℤ[<i>i</i>], <i>D</i> = −4), <i>y</i>² = <i>x</i>³ + 1 (CM door ℤ[(1+√−3)/2], <i>D</i> = −3) en de kromme van de vorige sectie (<i>D</i> = −7). Voor alle priemgetallen <i>p</i> ≤ 200 (behalve de slechte priemgetallen van elke kromme) vond ik: bij inerte <i>p</i> altijd <i>a</i><sub><i>p</i></sub> = 0, bij gesplitste <i>p</i> altijd een geheel getal <i>b</i> &gt; 0 met <i>a</i><sub><i>p</i></sub>² − 4<i>p</i> = <i>D</i>·<i>b</i>². Voor de kromme met <i>D</i> = −7 bepaalt dat <i>a</i><sub><i>p</i></sub> tot op teken: 4<i>p</i> = <i>a</i>² + 7<i>b</i>² heeft precies één oplossing met <i>a</i> ≥ 0 en <i>a</i> ≡ <i>b</i> modulo 2 (voor alle gesplitste <i>p</i> ≤ 200 nagegaan), en |<i>a</i><sub><i>p</i></sub>| is die <i>a</i>. Het teken, of bij ℤ[<i>i</i>] en ℤ[(1+√−3)/2] welk van de meerdere elementen van norm <i>p</i> het is, hangt van een congruentievoorwaarde af die ik niet heb uitgewerkt. De kromme met <i>D</i> = −7 heeft in de eerste tien priemgetallen (behalve 7): <i>a</i><sub>2</sub> = 1, <i>a</i><sub>3</sub> = 0, <i>a</i><sub>5</sub> = 0, <i>a</i><sub>11</sub> = 4, <i>a</i><sub>13</sub> = 0 en zo verder; in de widget zie je er alle van.",
             "I checked this for three curves: <i>y</i>² = <i>x</i>³ − <i>x</i> (CM by ℤ[<i>i</i>], <i>D</i> = −4), <i>y</i>² = <i>x</i>³ + 1 (CM by ℤ[(1+√−3)/2], <i>D</i> = −3) and the curve of the previous section (<i>D</i> = −7). For all primes <i>p</i> ≤ 200 (except the bad primes of each curve) I found: at inert <i>p</i> always <i>a</i><sub><i>p</i></sub> = 0, at split <i>p</i> always an integer <i>b</i> &gt; 0 with <i>a</i><sub><i>p</i></sub>² − 4<i>p</i> = <i>D</i>·<i>b</i>². For the curve with <i>D</i> = −7 that fixes <i>a</i><sub><i>p</i></sub> up to sign: 4<i>p</i> = <i>a</i>² + 7<i>b</i>² has exactly one solution with <i>a</i> ≥ 0 and <i>a</i> ≡ <i>b</i> modulo 2 (checked for all split <i>p</i> ≤ 200), and |<i>a</i><sub><i>p</i></sub>| is that <i>a</i>. The sign, or for ℤ[<i>i</i>] and ℤ[(1+√−3)/2] which of the several elements of norm <i>p</i> it is, depends on a congruence condition that I did not work out. The curve with <i>D</i> = −7 has in the first ten primes (except 7): <i>a</i><sub>2</sub> = 1, <i>a</i><sub>3</sub> = 0, <i>a</i><sub>5</sub> = 0, <i>a</i><sub>11</sub> = 4, <i>a</i><sub>13</sub> = 0 and so on; the widget shows all of them.")
        + """<div class="figure"><div class="controls">
<label>CM <select id="cmC" onchange="cm()"><option value="0">y\u00b2 = x\u00b3 \u2212 x (Z[i])</option><option value="1">y\u00b2 = x\u00b3 + 1 (Z[(1+\u221a\u22123)/2])</option><option value="2" selected>y\u00b2 + xy = x\u00b3 \u2212 x\u00b2 \u2212 2x \u2212 1 (Z[(1+\u221a\u22127)/2])</option></select></label>
<label>p \u2264 <input id="cmP" type="number" value="60" min="5" max="150" style="width:4.5em" oninput="cm()"></label></div>
<div id="cmout"></div></div>"""
        + PP("Eén kolom is bijzonder: ‘<i>p</i> | <i>a</i><sub><i>p</i></sub>’. Dat <i>a</i><sub><i>p</i></sub> ≡ 0 modulo <i>p</i> is gelijkwaardig met een verdwijnende Hasse-invariant (de kromme is <i>supersingulier</i>, de formele groep heeft hoogte 2 in plaats van 1; standaard, ik zeg het hier zonder bewijs). Het eindresultaat: in de tabel is dit precies bij de inerte priemgetallen, in alle gevallen <i>p</i> ≤ 200. Dat is de uitspraak in de kop van <code>FormalHeight.lean</code>: ‘een verdwijnende Hasse-invariant dwingt een niet-gesplitst priemgetal af’:",
             "One column is special: ‘<i>p</i> | <i>a</i><sub><i>p</i></sub>’. That <i>a</i><sub><i>p</i></sub> ≡ 0 modulo <i>p</i> is equivalent to a vanishing Hasse invariant (the curve is <i>supersingular</i>, the formal group has height 2 instead of 1; standard, I say it here without proof). The end result: in the table this happens exactly at the inert primes, in all cases <i>p</i> ≤ 200. That is the statement in the header of <code>FormalHeight.lean</code>: ‘a vanishing Hasse invariant forces a non-split prime’:")
        + pre(CMP + "FormalGroup/FormalHeight.lean", 5, 10, "non-split prime", nl="de kop van <code>FormalHeight.lean</code>, eerste alinea", en="the header of <code>FormalHeight.lean</code>, first paragraph")
        + src("Alle getallen komen uit eigen puntentelling (Python en dezelfde code in JavaScript, met Node vergeleken voor alle priemgetallen tot 120 en alle drie de krommen): de widget telt de punten van de gegeven vergelijking door alle (<i>x</i>, <i>y</i>) modulo <i>p</i> te proberen. Voor de eerste twee krommen is <i>p</i> = 2, 3 slecht en overgeslagen, voor de derde <i>p</i> = 7. De uitleg over Frobenius als element van 𝒪 en over Hasse-invariant en hoogte is standaardtheorie die ik niet zelf heb bewezen; in de bron is alleen het stuk uit de kop ervan formeel behandeld (‘only upper bounds are given here’).",
              "All numbers come from my own point count (Python and the same code in JavaScript, compared with Node for all primes up to 120 and all three curves): the widget counts the points of the given equation by trying all (<i>x</i>, <i>y</i>) modulo <i>p</i>. For the first two curves <i>p</i> = 2, 3 are bad and skipped, for the third <i>p</i> = 7. The explanation about Frobenius as an element of 𝒪 and about Hasse invariant and height is standard theory that I did not prove myself; in the source only the part from its header is treated formally (‘only upper bounds are given here’)."))

    # ---- subject 4
    b += subject(4, "Geconjugeerde krommen, en de twee kanten van de map", "Conjugate curves, and the two sides of the folder",
        PP("De map heeft twee helften. De ene kant is <b>complex</b>: roosters, de sigma- en thetafuncties van Weierstrass, uniformisatie, de limietformule van Kronecker en de formule van Chowla-Selberg (<code>Sigma/</code>, <code>KroneckerLimit/</code>, <code>FormalGroup/</code>). De andere is <b><i>p</i>-adisch</b>: wat er gebeurt met dezelfde thetafunctie als je haar in ℂ<sub><i>p</i></sub> leest, welke Taylor-coëfficiënten gehele getallen zijn, en hoe groot de lokale hoogte van de kromme is (<code>LocalHeight/</code>). De brug tussen de twee is dat Galois-automorfismen van ℂ de ene kromme naar een <b>geconjugeerde kromme</b> sturen, zoals hier:",
           "The folder has two halves. One side is <b>complex</b>: lattices, the sigma and theta functions of Weierstrass, uniformisation, Kronecker's limit formula and the formula of Chowla-Selberg (<code>Sigma/</code>, <code>KroneckerLimit/</code>, <code>FormalGroup/</code>). The other is <b><i>p</i>-adic</b>: what happens to the same theta function when you read it in ℂ<sub><i>p</i></sub>, which Taylor coefficients are integers, and how large the local height of the curve is (<code>LocalHeight/</code>). The bridge between the two is that Galois automorphisms of ℂ send one curve to a <b>conjugate curve</b>, as here:")
        + pre(CMP + "FormalGroup/FormalHeight.lean", 32, 37, "Main theorem of complex multiplication", nl="<code>CMLattice.complex_multiplication_theta</code>, de docstring", en="<code>CMLattice.complex_multiplication_theta</code>, the docstring")
        + PP("Voor <i>d</i> = 7 is er maar één kromme (klassegetal 1), en σ stuurt haar naar zichzelf: het rooster heeft een rationale <i>j</i>-waarde (−3375). Voor <i>d</i> = 23 zijn er drie, want <i>h</i>(−23) = 3, en de drie <i>j</i>-waarden van de drie roosters zijn de wortels van één kubische vergelijking over ℤ, het <b>Hilbert-klassenpolynoom</b>. Ik heb ze uitgerekend uit de <i>q</i>-reeks, voor τ = (−<i>b</i> + √−23)/(2<i>a</i>) met (<i>a</i>, <i>b</i>, <i>c</i>) de drie gereduceerde vormen (1, 1, 6), (2, −1, 3), (2, 1, 3):",
             "For <i>d</i> = 7 there is only one curve (class number 1), and σ sends it to itself: the lattice has a rational <i>j</i> value (−3375). For <i>d</i> = 23 there are three, because <i>h</i>(−23) = 3, and the three <i>j</i> values of the three lattices are the roots of one cubic equation over ℤ, the <b>Hilbert class polynomial</b>. I computed them from the <i>q</i>-series, for τ = (−<i>b</i> + √−23)/(2<i>a</i>) with (<i>a</i>, <i>b</i>, <i>c</i>) the three reduced forms (1, 1, 6), (2, −1, 3), (2, 1, 3):")
        + tab([N("vorm", "form"), "τ", "<i>j</i>(τ)"],
              [["(%d, %s, %d)" % (f[0], sg(f[1]), f[2]), "(%s + √−23)/%d" % (sg(-f[1]), 2 * f[0]), jtxt(j23[i])] for i, f in enumerate(f23)])
        + PP("De drie getallen zijn de wortels van <i>x</i>³ + 3 491 750<i>x</i>² − 5 151 296 875<i>x</i> + 12 771 880 859 375: de elementaire symmetrische functies van de drie waarden zijn, tot op de rekenfout, −3 491 750, −5 151 296 875 en −12 771 880 859 375 (relatief verschil kleiner dan 10<sup>−9</sup>). Eén wortel is reëel, de andere twee zijn elkaars complex geconjugeerde. Wat de bron ‘de geconjugeerde kromme’ noemt (<code>CMLattice.galConjugate</code>) is in deze taal: een Galois-automorfisme van ℂ dat ℚ(√−23) vastlaat, verwisselt de drie krommen onderling. De hoofdstelling van de CM zegt dat dit verwisselen op het rooster zelf te lezen is, en de bron geeft er een ‘zachte vorm’ van, zonder de Artin-afbeelding (kop van <code>FormalHeight.lean</code>, regels 18 tot 22). Dat is wat ik begrijp van de bedoeling; hoe het bewijs verloopt heb ik niet gevolgd.",
             "The three numbers are the roots of <i>x</i>³ + 3,491,750<i>x</i>² − 5,151,296,875<i>x</i> + 12,771,880,859,375: the elementary symmetric functions of the three values are, up to the rounding error, −3,491,750, −5,151,296,875 and −12,771,880,859,375 (relative difference below 10<sup>−9</sup>). One root is real, the other two are each other's complex conjugates. What the source calls ‘the conjugate curve’ (<code>CMLattice.galConjugate</code>) is in this language: a Galois automorphism of ℂ that fixes ℚ(√−23) permutes the three curves among themselves. The main theorem of CM says that this permuting can be read off from the lattice itself, and the source gives a ‘soft form’ of it, without the Artin map (header of <code>FormalHeight.lean</code>, lines 18 to 22). That is what I understand of the intention; how the proof goes I did not follow.")
        + PP("Nog twee zinnen uit de koppen, zonder verdere uitleg van mij. Eerst de <i>p</i>-adische helft:",
             "Two more passages from the headers, without further explanation from me. First the <i>p</i>-adic half:")
        + pre(CMP + "LocalHeight/IntegralParameter.lean", 4, 10, "Tate's trick", nl="de kop van <code>IntegralParameter.lean</code>", en="the header of <code>IntegralParameter.lean</code>")
        + PP("En de brug naar de Weil-representatie van <a href=\"l9-2.html\">les 9.2</a>:",
             "And the bridge to the Weil representation of <a href=\"l9-2.html\">lesson 9.2</a>:")
        + pre(CMP + "Reciprocity/SemilinearWeilLaw.lean", 3, 9, "semilinear", nl="de kop van <code>SemilinearWeilLaw.lean</code>", en="the header of <code>SemilinearWeilLaw.lean</code>")
        + PP("Mijn lezing van die twee: de eerste zegt dat de thetafunctie van de kromme, ontwikkeld rond 0, in elk priemgetal <i>p</i> gehele coëfficiënten heeft in een passende parameter, met een uitgeschreven grens voor hoe snel de afgeleiden deelbaar worden (de ‘Katz-deelbaarheid’ van <code>New/Curve/KatzDivisibility.lean</code>, waar het bestand <code>EulerAdditionFormula</code> uit deze map wordt gebruikt); de tweede zegt dat de Galois-werking op die thetafuncties past in de Weil-representatie, met een expliciete factor. Wat ik niet heb gevolgd: hoe de gehelen van de eerste de ‘jets’ van <a href=\"l3-7.html\">les 3.7</a> en <a href=\"l7-4.html\">7.4</a> begrenzen, en waar de tweede bij de ketens van <a href=\"l3-5.html\">3.5</a> hoort.",
             "My reading of those two: the first says that the theta function of the curve, expanded around 0, has integral coefficients at every prime <i>p</i> in a suitable parameter, with an explicit bound for how fast the derivatives become divisible (the ‘Katz divisibility’ of <code>New/Curve/KatzDivisibility.lean</code>, which uses the file <code>EulerAdditionFormula</code> of this folder); the second says that the Galois action on those theta functions fits into the Weil representation, with an explicit factor. What I did not follow: how the integrality of the first bounds the ‘jets’ of <a href=\"l3-7.html\">lesson 3.7</a> and <a href=\"l7-4.html\">7.4</a>, and where the second belongs in the chains of <a href=\"l3-5.html\">3.5</a>.")
        + src("Zelf gedaan: de drie <i>j</i>-waarden en hun symmetrische functies (Python, complexe getallen, 60 termen van de <i>q</i>-reeks; de coëfficiënten van het Hilbert-klassenpolynoom heb ik uit het geheugen opgeschreven en door de berekening laten bevestigen: het is een controle, geen afleiding). Kronecker en Chowla-Selberg heb ik niet nagerekend: ik noem ze alleen als inhoud van " + lnk(CMP + "KroneckerLimit/LogTheta.lean", 3, 12) + " en " + lnk(CMP + "FormalGroup/FormalHeight.lean", 12, 16) + ".",
              "Done by me: the three <i>j</i> values and their symmetric functions (Python, complex numbers, 60 terms of the <i>q</i>-series; I wrote the coefficients of the Hilbert class polynomial down from memory and let the computation confirm them: it is a check, not a derivation). I did not recompute Kronecker and Chowla-Selberg: I only name them as the content of " + lnk(CMP + "KroneckerLimit/LogTheta.lean", 3, 12) + " and " + lnk(CMP + "FormalGroup/FormalHeight.lean", 12, 16) + "."))

    # ---- subject 5
    b += subject(5, "Waar dit in het bewijs zit, en wat ik niet weet", "Where this sits in the proof, and what I do not know",
        PP("<b>Wat ik wel kan zeggen</b> (alles uit de importgraaf en de koppen):",
           "<b>What I can say</b> (all from the import graph and the headers):")
        + ul(["Elf bestanden, 1 868 regels, bekende CM-theorie voor <i>d</i> ≡ 7 modulo 8 priem. Bereikbaar vanuit zowel <code>ShortAndEnough.lean</code> (A en B) als <code>LongForms.lean</code> (C).",
              "Rechtstreeks geïmporteerd door vier bestanden in <code>New/Curve/</code> (de namen: formele parameter, perioden, Katz-deelbaarheid, geconjugeerde jets), door <code>New/Heights/Heights.lean</code> (het bestand over de hoogten van <a href=\"l3-4.html\">3.4</a>; het importeert <code>Genus/QuadraticZeta</code>, het bestand over het oneven klassegetal, welk lemma het gebruikt heb ik niet nagegaan) en door <code>New/Seesaw/LatticeAndTorsionDefs.lean</code> (de zaagschommel van <a href=\"l3-5.html\">3.5</a>).",
              "In <code>Lib/</code> geïmporteerd door zeven bestanden, onder meer <code>General/Algebra/JetChainRule</code> en <code>BlockFittingBound</code> (de namen doen aan jets en blokken denken; ik heb die bestanden niet gelezen)."],
             ["Eleven files, 1,868 lines, known CM theory for <i>d</i> ≡ 7 modulo 8 prime. Reachable from both <code>ShortAndEnough.lean</code> (A and B) and <code>LongForms.lean</code> (C).",
              "Imported directly by four files in <code>New/Curve/</code> (the names: formal parameter, periods, Katz divisibility, conjugate jets), by <code>New/Heights/Heights.lean</code> (the file about the heights of <a href=\"l3-4.html\">3.4</a>; it imports <code>Genus/QuadraticZeta</code>, the file about the odd class number, which lemma it uses I did not check) and by <code>New/Seesaw/LatticeAndTorsionDefs.lean</code> (the seesaw of <a href=\"l3-5.html\">3.5</a>).",
              "In <code>Lib/</code> imported by seven files, among them <code>General/Algebra/JetChainRule</code> and <code>BlockFittingBound</code> (the names suggest jets and blocks; I did not read those files)."])
        + PP("<b>Wat ik niet weet.</b> Of alle elf bestanden echt door een stelling van A, B of C gebruikt worden, of alleen bereikbaar zijn doordat een bestand tussen twee andere ze importeert. Welke lemma&rsquo;s uit deze map in het bewijs van stelling A (grootte min deelbaarheid, <a href=\"l7-4.html\">7.4</a>) worden aangeroepen. Of de ‘zachte’ hoofdstelling van de CM de enige vorm is die nodig is, of dat de bron elders een sterkere gebruikt (de kop zegt van niet: het is alleen de uitspraak over een clusterpunt in de eindige adelen). En of de overeenkomst tussen de gehele reeksen hier en het ‘Kisin-module’-verlies van <a href=\"l4-2.html\">les 4.2</a> meer is dan woorden: <code>CrystallineDuality.lean</code> importeert <code>FormalHeight</code>, maar wat het ermee doet heb ik niet gelezen.",
             "<b>What I do not know.</b> Whether all eleven files are really used by a statement of A, B or C, or are only reachable because a file in between imports them. Which lemmas of this folder are called in the proof of theorem A (size minus divisibility, <a href=\"l7-4.html\">7.4</a>). Whether the ‘soft’ main theorem of CM is the only form that is needed, or the source uses a stronger one elsewhere (the header says no: it is only the statement about a cluster point in the finite adeles). And whether the resemblance between the integral series here and the ‘Kisin module’ loss of <a href=\"l4-2.html\">lesson 4.2</a> is more than words: <code>CrystallineDuality.lean</code> imports <code>FormalHeight</code>, but what it does with it I did not read.")
        + PP("<b>Samengevat.</b> Een CM-kromme is een kromme waarvan het rooster een ring van gehelen toelaat. Het speelgoed hierboven laat zien wat dat oplevert: één rationaal getal (<i>j</i> = −3375), een telling per priemgetal (<i>a</i><sub><i>p</i></sub> is het spoor van een element van norm <i>p</i>, en nul bij inerte priemgetallen) en een kubische vergelijking voor drie geconjugeerde krommen. De map levert het gereedschap om dezelfde dingen met thetafuncties, gehele reeksen en hoogten te doen, op beide kanten van het bewijs. Eerst nodig: <a href=\"p3-2.html\">P3.2</a> (klassegetal), <a href=\"p4-1.html\">P4.1</a> (modulaire vormen) en <a href=\"l9-2.html\">9.2</a>. De les over de twists en de kristallijne verliezen, waar dit bij hoort, zijn <a href=\"l4-1.html\">4.1</a> en <a href=\"l4-2.html\">4.2</a>.",
             "<b>In short.</b> A CM curve is a curve whose lattice admits a ring of integers. The toys above show what that gives: one rational number (<i>j</i> = −3375), a count per prime (<i>a</i><sub><i>p</i></sub> is the trace of an element of norm <i>p</i>, and zero at inert primes) and a cubic equation for three conjugate curves. The folder supplies the tool to do the same things with theta functions, integral series and heights, on both sides of the proof. Needed first: <a href=\"p3-2.html\">P3.2</a> (class number), <a href=\"p4-1.html\">P4.1</a> (modular forms) and <a href=\"l9-2.html\">9.2</a>. The lessons on twists and crystalline losses, to which this belongs, are <a href=\"l4-1.html\">4.1</a> and <a href=\"l4-2.html\">4.2</a>.")
        + src("Gelezen als tekst: de koppen en uitspraken van de elf bestanden (links hierboven en " + lnk(CMP + "MainTheorem/ConjugateCurve.lean", 3, 7) + ", " + lnk(CMP + "LocalHeight/EulerAdditionFormula.lean", 1, 8) + ", " + lnk("src/New/Curve/KatzDivisibility.lean", 1, 13) + "), zonder een enkel bewijs te volgen. Nergens is iets gebouwd. De verwijzingen in de koppen (Silverman, Shimura, Milne, Katz, Mazur-Tate, Bannai-Kobayashi, Deuring, Chowla-Selberg, Gross) heb ik niet gelezen.",
              "Read as text: the headers and statements of the eleven files (links above and " + lnk(CMP + "MainTheorem/ConjugateCurve.lean", 3, 7) + ", " + lnk(CMP + "LocalHeight/EulerAdditionFormula.lean", 1, 8) + ", " + lnk("src/New/Curve/KatzDivisibility.lean", 1, 13) + "), without following a single proof. Nothing was built. The references in the headers (Silverman, Shimura, Milne, Katz, Mazur-Tate, Bannai-Kobayashi, Deuring, Chowla-Selberg, Gross) I have not read."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat is a_p van een kromme met CM door ℤ[(1+√−7)/2] bij een priemgetal p dat inert is in ℚ(√−7)?", "What is a_p of a curve with CM by ℤ[(1+√−7)/2] at a prime p that is inert in ℚ(√−7)?", "a",
         [("0", "0"), ("p + 1", "p + 1"), ("het spoor van een element van norm p", "the trace of an element of norm p")]),
        ("Wat is de j-waarde van de kromme y² + xy = x³ − x² − 2x − 1, volgens mijn uitrekening?", "What is the j value of the curve y² + xy = x³ − x² − 2x − 1, according to my computation?", "c",
         [("0", "0"), ("1728", "1728"), ("−3375", "−3375")]),
        ("Vanuit welke eindbestanden is de map Lib/CM via imports bereikbaar?", "From which end files is the folder Lib/CM reachable by imports?", "b",
         [("alleen LongForms (stelling C)", "only LongForms (theorem C)"), ("zowel ShortAndEnough (A, B) als LongForms (C)", "both ShortAndEnough (A, B) and LongForms (C)"), ("geen van beide", "neither")])]))
    js = r"""var cmCurves=[{a:[0,0,0,-1,0],D:-4,bad:[2]},{a:[0,0,0,0,1],D:-3,bad:[2,3]},{a:[1,-1,0,-2,-1],D:-7,bad:[7]}];
function cmCount(a,p){var n=1,x,y,v;for(x=0;x<p;x++)for(y=0;y<p;y++){v=((y*y+a[0]*x*y+a[2]*y-(x*x*x+a[1]*x*x+a[3]*x+a[4]))%p+p)%p;if(v===0)n++;}return n;}
function cmKron(D,p){var r,e,b,i;if(p===2){var m=((D%8)+8)%8;return m===1?1:(m===5?-1:0);}
r=((D%p)+p)%p;if(r===0)return 0;e=(p-1)/2;b=1;for(i=0;i<e;i++)b=(b*r)%p;return b===1?1:-1;}
function cmIsq(n){if(n<0)return -1;var s=Math.round(Math.sqrt(n));return s*s===n?s:-1;}
function cmData(ci,p){var c=cmCurves[ci],np=cmCount(c.a,p),ap=p+1-np,k=cmKron(c.D,p),kind;
if(c.bad.indexOf(p)>=0)kind='bad';else kind=(k===1?'split':(k===-1?'inert':'ram'));
var b=null;if(kind==='split'){var t=ap*ap-4*p;b=cmIsq(t/c.D);if(b<0)b=null;}
return {np:np,ap:ap,kind:kind,b:b};}
function cmIsPrime(p){if(p<2)return false;var d;for(d=2;d*d<=p;d++)if(p%d===0)return false;return true;}
function cm(){var ci=parseInt(document.getElementById('cmC').value,10),M=parseInt(document.getElementById('cmP').value,10),p;
function B(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
var out=document.getElementById('cmout');
if(isNaN(M)||M<5||M>150||isNaN(ci)||ci<0||ci>2){out.innerHTML='<p class="caption">'+B('Kies p-grens tussen 5 en 150.','Pick a bound for p between 5 and 150.')+'</p>';return;}
var D=cmCurves[ci].D,h='<table class="nice"><tr><th>p</th><th>'+B('type in \u211a(\u221a'+D+')','type in \u211a(\u221a'+D+')')+'</th><th>#E(F_p)</th><th>a_p</th><th>(a_p\u00b2 \u2212 4p)/D</th><th>p | a_p</th><th>'+B('controle','check')+'</th></tr>';
var allok=true,nrows=0;
for(p=2;p<=M;p++){if(!cmIsPrime(p))continue;var d=cmData(ci,p),tn,q='\u2013',chk='\u2013',hv='\u2013';
tn=d.kind==='split'?B('splitst','splits'):(d.kind==='inert'?B('inert','inert'):(d.kind==='bad'?B('slecht (overgeslagen)','bad (skipped)'):B('vertakt','ramified')));
if(d.kind==='split'||d.kind==='inert'){hv=(d.ap%p===0)?B('ja','yes'):B('nee','no');}
if(d.kind==='split'){q=((d.ap*d.ap-4*p)/D)+(d.b!==null?' = '+d.b+'\u00b2':'');chk=(d.b!==null)?B('ok','ok'):B('FOUT','ERROR');if(d.b===null)allok=false;}
if(d.kind==='inert'){chk=(d.ap===0)?B('ok: a_p = 0','ok: a_p = 0'):B('FOUT','ERROR');if(d.ap!==0)allok=false;}
h+='<tr><td>'+p+'</td><td>'+tn+'</td><td>'+d.np+'</td><td><b>'+d.ap+'</b></td><td>'+q+'</td><td>'+hv+'</td><td>'+chk+'</td></tr>';nrows++;}
h+='</table><p class="caption">'+(allok?B('Alle controles kloppen: bij inerte p is a_p = 0, bij gesplitste p is (a_p\u00b2 \u2212 4p)/D een kwadraat.','All checks agree: at inert p, a_p = 0; at split p, (a_p\u00b2 \u2212 4p)/D is a square.'):B('Let op: een controle faalt.','Note: a check fails.'))+' ('+nrows+' '+B('rijen','rows')+')</p>';
out.innerHTML=h;}
document.addEventListener('DOMContentLoaded',cm);"""
    L["l11-6"] = page("11.6", "l11-5.html", None,
        ("Complexe vermenigvuldiging: krommen, thetafuncties en lokale hoogten", "Complex multiplication: curves, theta functions and local heights"),
        ("De map Lib/CM: elliptische krommen met een ring van gehelen als endomorfismen, voor priemgetallen d ≡ 7 modulo 8; met een kromme die je zelf kunt narekenen (j = −3375, a_p door te tellen) en de plek in het bewijs.",
         "The folder Lib/CM: elliptic curves whose endomorphisms form a ring of integers, for primes d ≡ 7 modulo 8; with a curve you can recompute yourself (j = −3375, a_p by counting) and its place in the proof."),
        b, js, end=("Einde van blok 11", "End of block 11"),
        status=status("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Het bewijs waar dit bij hoort is een door Lean gecontroleerd beweerd bewijs, niet door referenten beoordeeld. Deze les is door AI geschreven op niveau C: alleen het idee, over standaardwiskunde (complexe vermenigvuldiging) die ik niet zelf heb bewezen. Ik heb elf bestanden als tekst gelezen (koppen en uitspraken) en geen enkel bewijs gevolgd, en de verwijzingen uit de koppen niet gelezen. De getallen in de voorbeelden heb ik zelf nagerekend (de kromme, a_p, klassegetallen, het Hilbert-klassenpolynoom van discriminant −23); de importgraaf is een tekstzoektocht, geen Lean-analyse. De Lean-regels zijn letterlijk uit de bron geknipt, hun uitleg is mijn lezing. Welke lemma&rsquo;s uit de map het grote bewijs echt aanroept, heb ik niet nagegaan.",
                      "Not a proof of the Riemann hypothesis, and not checked by a human. The proof this belongs to is a Lean-checked claimed proof, not refereed. This lesson was written by AI at level C: the idea only, about standard mathematics (complex multiplication) that I did not prove myself. I read eleven files as text (headers and statements), followed no proof, and have not read the references of the headers. I recomputed the numbers in the examples myself (the curve, a_p, class numbers, the Hilbert class polynomial of discriminant −23); the import graph is a text search, not a Lean analysis. The Lean lines are quoted verbatim from the source, their explanation is my reading. Which lemmas of the folder the big proof really calls, I did not check."))
    return L
