# -*- coding: utf-8 -*-
"""Block 11, lessons 11.3 and 11.4: the folder src/Lib/PadicComparison (24 files, 3,517 lines), at level C (the idea only).
11.3  Two languages, one book: what a comparison theorem says. The three cohomology theories the folder compares, what
      'comparison' means in the source, what the Lean versions do and do not prove (headers quoted), Newton slopes.
11.4  The main statements and where the proof calls them. The statements the proof uses by name (found by a text search),
      the import chain from New/Main, the smallest example of the Frobenius relation, divided powers.
Source files read as text (pinned commit 72fead1): the headers of all 24 files of the folder, the docstrings of the statements
quoted below, and the call sites in Lib/Cohomology/PointClass/GaloisRep.lean. No proof in the folder was followed and nothing
was built or compiled.
Own computations (all redone at every build, with asserts, in the body of build()): the file and line counts of the folder; points
of y^2 = x^3 + ax + b over F_p, F_p^2 and F_p^3 by brute force against the trace of Frobenius (a_p = p + 1 - #E(F_p)); the unit
root of x^2 - a_p x + p modulo p^4 (Newton slopes); the relation  phi^2(P) - a_p phi(P) + p P = O  on every point P of E(F_p^2)
(and of E(F_p^3) for p = 5 and 7) with the group law implemented by me, and its failure for a_p + 1; the import graph of the 794
files under src/ (regex on import lines); by-name searches; the p-adic valuation of n!, the partial sums of exp(p) modulo
p^K; the cyclotomic character table. The two widgets were tested with Node against the same quantities in Python.
Nothing here is a proof of the Riemann hypothesis. Written by AI, read by no human."""
import collections
import html
import io
import os
import re
import itertools

ROOT = os.environ.get("GRH_COMPACT", "F:/projects/gleaner-ext/src/grh-lean/grh-compact")


# ---------------------------------------------------------------------- finite fields and elliptic curves (my own code)
class Fld(object):
    """F_{p^r} = F_p[t]/(t^r + c_{r-1} t^{r-1} + ... + c_0) for r in 1, 2, 3; elements are tuples of length r"""

    def __init__(self, p, r):
        self.p, self.r = p, r
        if r == 1:
            self.mod = (0,)
        else:
            self.mod = None
            for cs in itertools.product(range(p), repeat=r):
                if cs[0] == 0:
                    continue
                # for r in (2, 3) a monic polynomial is irreducible iff it has no root in F_p
                if all((pow(x, r, p) + sum(cs[i] * pow(x, i, p) for i in range(r))) % p for x in range(p)):
                    self.mod = cs
                    break
            assert self.mod is not None
        self.q = p ** r
        self.zero = (0,) * r
        self.one = (1,) + (0,) * (r - 1)

    def add(self, x, y):
        return tuple((a + b) % self.p for a, b in zip(x, y))

    def neg(self, x):
        return tuple((-a) % self.p for a in x)

    def sub(self, x, y):
        return tuple((a - b) % self.p for a, b in zip(x, y))

    def mul(self, x, y):
        r, p = self.r, self.p
        c = [0] * (2 * r - 1)
        for i, a in enumerate(x):
            if a:
                for j, b in enumerate(y):
                    c[i + j] += a * b
        for d in range(2 * r - 2, r - 1, -1):
            k = c[d] % p
            if k:
                for i in range(r):
                    c[d - r + i] -= k * self.mod[i]
            c[d] = 0
        return tuple(v % p for v in c[:r])

    def pw(self, x, e):
        res, b = self.one, x
        while e:
            if e & 1:
                res = self.mul(res, b)
            b = self.mul(b, b)
            e >>= 1
        return res

    def inv(self, x):
        assert x != self.zero
        return self.pw(x, self.q - 2)

    def const(self, n):
        return ((n % self.p),) + (0,) * (self.r - 1)

    def elements(self):
        return itertools.product(range(self.p), repeat=self.r)


def count_points(p, a, b, r):
    """number of points of y^2 = x^3 + a x + b over F_{p^r}, the point at infinity included (brute force over all x, y)"""
    F = Fld(p, r)
    sq = {}
    for y in F.elements():
        s = F.mul(y, y)
        sq[s] = sq.get(s, 0) + 1
    A, B = F.const(a), F.const(b)
    n = 1
    for x in F.elements():
        rhs = F.add(F.add(F.mul(F.mul(x, x), x), F.mul(A, x)), B)
        n += sq.get(rhs, 0)
    return n


class Curve(object):
    def __init__(self, p, a, b, r):
        self.F = F = Fld(p, r)
        self.A, self.B = F.const(a), F.const(b)
        self.p = p

    def add(self, P, Q):
        F = self.F
        if P is None:
            return Q
        if Q is None:
            return P
        x1, y1 = P
        x2, y2 = Q
        if x1 == x2:
            if F.add(y1, y2) == F.zero:
                return None
            lam = F.mul(F.add(F.mul(F.const(3), F.mul(x1, x1)), self.A), F.inv(F.mul(F.const(2), y1)))
        else:
            lam = F.mul(F.sub(y2, y1), F.inv(F.sub(x2, x1)))
        x3 = F.sub(F.sub(F.mul(lam, lam), x1), x2)
        y3 = F.sub(F.mul(lam, F.sub(x1, x3)), y1)
        return (x3, y3)

    def neg(self, P):
        return None if P is None else (P[0], self.F.neg(P[1]))

    def mulk(self, k, P):
        if k < 0:
            return self.mulk(-k, self.neg(P))
        R = None
        B = P
        while k:
            if k & 1:
                R = self.add(R, B)
            B = self.add(B, B)
            k >>= 1
        return R

    def points(self):
        F = self.F
        pts = [None]
        for x in F.elements():
            rhs = F.add(F.add(F.mul(F.mul(x, x), x), F.mul(self.A, x)), self.B)
            for y in F.elements():
                if F.mul(y, y) == rhs:
                    pts.append((x, y))
        return pts

    def frob(self, P):
        if P is None:
            return None
        F = self.F
        return (F.pw(P[0], self.p), F.pw(P[1], self.p))


def relation_violations(p, a, b, r, tr):
    """over all points P of E(F_{p^r}): how many have  phi^2(P) - tr * phi(P) + p * P  different from the point at infinity"""
    C = Curve(p, a, b, r)
    pts = C.points()
    bad = 0
    for P in pts:
        f1 = C.frob(P)
        f2 = C.frob(f1)
        t = C.add(C.add(f2, C.neg(C.mulk(tr, f1))), C.mulk(p, P))
        if t is not None:
            bad += 1
    return len(pts), bad


def vp_fact(p, n):
    """p-adic valuation of n! (Legendre)"""
    v, q = 0, p
    while q <= n:
        v += n // q
        q *= p
    return v


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    GC = GH[:-len("src/")]          # base url of grh-compact/
    esc = lambda s: html.escape(s, quote=False)

    # ------------------------------------------------------------------ source access (as in block9a)
    def lines_of(rel):
        with io.open(os.path.join(ROOT, rel), encoding="utf-8") as f:
            return [x.rstrip("\r").rstrip() for x in f.read().split("\n")]

    def cut(rel, a, b=None, expect=None):
        b = b or a
        t = "\n".join(lines_of(rel)[a - 1:b])
        assert "\u2014" not in t, ("em dash in quoted lines", rel, a, b)
        if expect:
            assert expect in t, ("line drift", rel, a, b, expect)
        return t

    def find(rel, snippet, nth=0, count=1):
        """1-based line number of the line that contains the snippet; the number of such lines must be `count`"""
        idx = [i + 1 for i, l in enumerate(lines_of(rel)) if snippet in l]
        assert len(idx) == count, (rel, snippet, idx)
        return idx[nth]

    def hdr(rel):
        """first and last line of the first /-! ... -/ comment of a file"""
        ls = lines_of(rel)
        a = next(i for i, l in enumerate(ls) if l.startswith("/-!"))
        b = next(i for i in range(a, len(ls)) if "-/" in ls[i])
        assert b - a < 40
        return a + 1, b + 1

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

    def qi(rel, a, expect):
        """an inline quotation of one line, cut from the file"""
        return "<code>" + esc(cut(rel, a, a, expect)) + "</code>"

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    def status(nl, en):
        return '<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>' + P(nl, en) + '</div>'

    def tab(head, rows):
        h = "".join("<th>%s</th>" % c for c in head)
        r = "".join("<tr>" + "".join("<td>%s</td>" % c for c in row) + "</tr>" for row in rows)
        return '<div style="overflow-x:auto"><table class="nice"><tr>%s</tr>%s</table></div>' % (h, r)

    def LL(page_, label):
        return '<a href="%s">%s</a>' % (page_, label)

    def term(c, sym):
        if c == 0:
            return ""
        sign = "+" if c > 0 else "−"
        m = abs(c)
        return " %s %s" % (sign, sym if (m == 1 and sym) else ("%d%s" % (m, sym)))

    def clabel(p, a, b):
        return "<i>p</i> = %d, <i>y</i>² = <i>x</i>³%s%s" % (p, term(a, "<i>x</i>"), term(b, ""))

    def ab(a, b):
        return "(<i>a</i>, <i>b</i>) = (%s, %s)" % (str(a).replace("-", "−"), str(b).replace("-", "−"))

    PC = "src/Lib/PadicComparison/"
    CF =PC + "CrystallineFrobenius/CrystallineCohomology.lean"
    GR = "src/Lib/Cohomology/PointClass/GaloisRep.lean"

    # ================================================================== own computations, redone at every build
    # ---- 1. the folder in numbers
    sub = sorted(d for d in os.listdir(os.path.join(ROOT, PC)) if os.path.isdir(os.path.join(ROOT, PC, d)))
    assert sub == ["Completion", "Crystalline", "CrystallineFrobenius", "Descent", "Duality", "HodgeTate", "Primitive", "ToricTower"]
    stats = {}
    for d in sub:
        fs = sorted(f for f in os.listdir(os.path.join(ROOT, PC, d)) if f.endswith(".lean"))
        n = 0
        for f in fs:
            with io.open(os.path.join(ROOT, PC, d, f), encoding="utf-8", newline="") as fh:
                n += fh.read().count("\n")
        stats[d] = (len(fs), n)
    assert stats == {"Completion": (1, 300), "Crystalline": (5, 693), "CrystallineFrobenius": (2, 406), "Descent": (4, 697),
                     "Duality": (2, 300), "HodgeTate": (6, 683), "Primitive": (3, 254), "ToricTower": (1, 184)}, stats
    assert sum(v[0] for v in stats.values()) == 24 and sum(v[1] for v in stats.values()) == 3517

    # ---- 2. curves over finite fields: counts, trace of Frobenius, Newton slopes
    curves = [(5, 1, 1), (7, 1, 1), (13, 2, 3), (13, -1, 0), (7, -1, 0), (11, -1, 0)]
    crow = []
    for (p, a, b) in curves:
        assert (4 * a ** 3 + 27 * b * b) % p != 0                # not singular
        n1, n2, n3 = count_points(p, a, b, 1), count_points(p, a, b, 2), count_points(p, a, b, 3)
        ap = p + 1 - n1
        assert ap * ap <= 4 * p                                   # Hasse
        assert n2 == p * p + 1 - (ap * ap - 2 * p)                # one polynomial x^2 - a_p x + p predicts F_{p^2} ...
        assert n3 == p ** 3 + 1 - (ap ** 3 - 3 * p * ap)          # ... and F_{p^3}  (alpha^3 + beta^3 = a^3 - 3 p a)
        crow.append((p, a, b, n1, ap, n2, n3))
    assert crow == [(5, 1, 1, 9, -3, 27, 108), (7, 1, 1, 5, 3, 55, 380), (13, 2, 3, 18, -4, 180, 2106),
                    (13, -1, 0, 8, 6, 160, 2216), (7, -1, 0, 8, 0, 64, 344), (11, -1, 0, 12, 0, 144, 1332)], crow
    # roots of x^2 - a_p x + p modulo p^4, by brute force, with their p-adic valuations
    def val(x, p, K):
        if x == 0:
            return K
        k = 0
        while x % p == 0:
            x //= p
            k += 1
        return k
    nrows = []
    for (p, a, b, n1, ap, n2, n3) in crow:
        K = 4
        M = p ** K
        roots = [x for x in range(M) if (x * x - ap * x + p) % M == 0]
        if ap % p:
            assert len(roots) == 2 and sorted(val(x, p, K) for x in roots) == [0, 1], (p, ap, roots)
            nrows.append((p, a, b, ap, "ord", "0 · 1"))
        else:
            assert ap == 0 and roots == [], (p, ap, roots)       # no root in Z_p: slopes 1/2 and 1/2
            nrows.append((p, a, b, ap, "ss", "½ · ½"))

    # ---- 3. the relation phi^2 - a_p phi + p = 0 on the points of E(F_{p^2}), and its failure for another trace
    rel_rows = []
    for (p, a, b, n1, ap, n2, n3) in crow:
        tot, bad0 = relation_violations(p, a, b, 2, ap)
        tot1, bad1 = relation_violations(p, a, b, 2, ap + 1)
        assert tot == tot1 == n2 and bad0 == 0 and bad1 == n2 - 1, (p, a, b, tot, bad0, bad1)
        rel_rows.append((p, a, b, ap, n2, bad0, bad1))
    for (p, a, b) in [(5, 1, 1), (7, 1, 1)]:                       # over F_{p^3} the Frobenius is not the identity
        ap = p + 1 - count_points(p, a, b, 1)
        tot, bad0 = relation_violations(p, a, b, 3, ap)
        assert bad0 == 0 and tot == count_points(p, a, b, 3)
    assert rel_rows == [(5, 1, 1, -3, 27, 0, 26), (7, 1, 1, 3, 55, 0, 54), (13, 2, 3, -4, 180, 0, 179),
                        (13, -1, 0, 6, 160, 0, 159), (7, -1, 0, 0, 64, 0, 63), (11, -1, 0, 0, 144, 0, 143)]

    # ---- 4. the import graph of the 794 files, by regex on the import lines
    mods = {}
    base = os.path.join(ROOT, "src")
    for dp, dn, fn in os.walk(base):
        for f in fn:
            if f.endswith(".lean"):
                rel = os.path.relpath(os.path.join(dp, f), base).replace(os.sep, "/")
                mods[rel[:-5].replace("/", ".")] = os.path.join(dp, f)
    assert len(mods) == 794
    imp = {}
    for m, pth in mods.items():
        with io.open(pth, encoding="utf-8") as fh:
            imp[m] = [x for x in re.findall(r"^import\s+(\S+)", fh.read(), flags=re.M) if x in mods]
    rev = collections.defaultdict(list)
    for m, l in imp.items():
        for x in l:
            rev[x].append(m)
    pcm = sorted(m for m in mods if m.startswith("Lib.PadicComparison."))
    assert len(pcm) == 24

    def chain(start, pred):
        prev = {start: None}
        q = collections.deque([start])
        while q:
            u = q.popleft()
            if pred(u) and u != start:
                c = []
                while u:
                    c.append(u)
                    u = prev[u]
                return c[::-1]
            for v in imp[u]:
                if v not in prev:
                    prev[v] = u
                    q.append(v)
    ch = chain("New.Main", lambda u: u.startswith("Lib.PadicComparison."))
    assert ch == ["New.Main", "New.Endgame.LongForms", "New.Selmer.FitTwistsExist", "New.Selmer.DenominatorBound",
                  "New.Selmer.TrianglePrimes", "Lib.Adelic.CuspForms.BaseLevel", "Lib.GaloisRep.Main.SphericalAllRanks",
                  "Lib.GaloisRep.Main.AvatarCompatibility", "Lib.GaloisRep.Main.SeedRepresentation",
                  "Lib.Cohomology.PointClass.GaloisRep", "Lib.PadicComparison.HodgeTate.HodgeTateVectors"], ch
    seen = {"New.Main"}
    q = collections.deque(["New.Main"])
    while q:
        u = q.popleft()
        for v in imp[u]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    assert all(m in seen for m in pcm)                              # all 24 files are reachable by imports from New.Main
    ch2 = chain("Lib.Cohomology.PointClass.GaloisRep", lambda u: u == "Lib.PadicComparison.CrystallineFrobenius.CrystallineCohomology")
    assert ch2 == ["Lib.Cohomology.PointClass.GaloisRep", "Lib.PadicComparison.HodgeTate.HodgeTateVectors",
                   "Lib.PadicComparison.CrystallineFrobenius.CrystallineCohomology"], ch2
    outside = {}
    for m in pcm:
        o = sorted(x for x in rev[m] if not x.startswith("Lib.PadicComparison."))
        if o:
            outside[m] = o
    assert outside == {
        "Lib.PadicComparison.Crystalline.PeriodLifting": ["Lib.Cohomology.Etale.EllAdicCohomology"],
        "Lib.PadicComparison.Descent.AlmostAcyclic": ["Lib.Cohomology.ProjectiveLine.PerfectLine", "Lib.General.Geometry.ChartedSchemes"],
        "Lib.PadicComparison.Descent.ReductionModP": ["Lib.Cohomology.ProperBaseChange.KummerLine", "Lib.General.Algebra.TensorCohomology"],
        "Lib.PadicComparison.Duality.IntegrationOverLine": ["Lib.Cohomology.ProjectiveLine.NormalizationPullback"],
        "Lib.PadicComparison.HodgeTate.GaloisTwist": ["Lib.Cohomology.PointClass.LinePointClass"],
        "Lib.PadicComparison.HodgeTate.HodgeTatePairs": ["Lib.Cohomology.ProjectiveLine.PerfectLine"],
        "Lib.PadicComparison.HodgeTate.HodgeTateVectors": ["Lib.Cohomology.PointClass.GaloisRep"],
        "Lib.PadicComparison.Primitive.PrimitivePeriods": ["Lib.Cohomology.SmoothBaseChange.SmoothBaseChange"],
        "Lib.PadicComparison.Primitive.TiltedTheory": ["Lib.Cohomology.ProjectiveLine.NormalizationPullback"]}, outside

    # ---- 5. by-name search for five statements outside the folder (text search, not a Lean analysis)
    def uses_outside(name):
        pat = re.compile(r"(?<![\w.])(?:ellAdicCohom\.)?" + re.escape(name) + r"(?![\w'])")
        hits = []
        for m, pth in mods.items():
            if m.startswith("Lib.PadicComparison."):
                continue
            with io.open(pth, encoding="utf-8") as fh:
                for i, l in enumerate(fh.read().split("\n"), 1):
                    if pat.search(l):
                        hits.append((m, i))
        return hits
    names_used = {}
    for nm in ("isCrystalline_and_linearFrob_rel", "galoisAction_eq_one_of_inertia", "congruence_relation",
               "exists_hasHodgeTateWeight", "continuous_galoisAction"):
        hs = uses_outside(nm)
        assert hs and all(m == "Lib.Cohomology.PointClass.GaloisRep" for m, i in hs), (nm, hs)
        names_used[nm] = [i for m, i in hs]
    assert names_used["isCrystalline_and_linearFrob_rel"] == [250, 284]
    assert names_used["galoisAction_eq_one_of_inertia"] == [256]
    assert names_used["congruence_relation"] == [280]
    assert names_used["exists_hasHodgeTateWeight"] == [266]
    cs2 = chain("New.Endgame.ShortAndEnough", lambda u: u == "Lib.Cohomology.PointClass.GaloisRep")
    assert cs2 and cs2[1] == "New.Rows.RowVolume" and cs2[-1] == "Lib.Cohomology.PointClass.GaloisRep", cs2
    gt_inside = find(PC + "HodgeTate/HodgeTateVectors.lean", "hodgeTateMap_galois_twist")      # used inside the folder

    # ---- 6. divided powers: p^n / n! is integral, and the exponential of p
    p3 = [(n, vp_fact(3, n), n - vp_fact(3, n)) for n in range(13)]
    assert [x[1] for x in p3] == [0, 0, 0, 1, 1, 1, 2, 2, 2, 4, 4, 4, 5]
    assert [x[2] for x in p3] == [0, 1, 2, 2, 3, 4, 4, 5, 6, 5, 6, 7, 7]
    for p in (2, 3, 5, 7, 11, 13):
        for n in range(0, 301):
            assert vp_fact(p, n) <= n                                 # p^n / n! is a p-adic integer (v_p(n!) <= n)
            assert vp_fact(p, n) * (p - 1) <= n - 1 or n == 0         # in fact v_p(n!) <= (n-1)/(p-1)

    def exp_partial(p, x_val, x_pow, K, Nn):
        """sum_{n<Nn} x^n / n! modulo p^K for x = p^x_pow (every term is a p-adic integer here)"""
        M = p ** K
        s = 0
        for n in range(Nn):
            v = vp_fact(p, n)
            u = 1
            for k in range(2, n + 1):                                 # n! with the p-part removed
                kk = k
                while kk % p == 0:
                    kk //= p
                u = u * kk
            tv = x_pow * n - v
            assert tv >= 0
            if tv < K:
                s = (s + pow(p, tv, M) * pow(u, -1, M)) % M
        return s
    def stable_from(p, xp, K, top):
        vals = [exp_partial(p, None, xp, K, N_) for N_ in range(top + 1)]
        n0 = top
        while n0 > 0 and vals[n0 - 1] == vals[top]:
            n0 -= 1
        assert all(vals[N_] == vals[top] for N_ in range(n0, top + 1))
        return n0
    n03 = stable_from(3, 1, 8, 60)
    assert n03 == 13, n03                                                          # terms n >= 13 vanish modulo 3^8
    e3n = (5, 10, 12, 13, 20, 40)
    e3 = {N_: exp_partial(3, 3, 1, 8, N_) for N_ in e3n}
    assert e3[12] != e3[13] and e3[13] == e3[20] == e3[40] and e3[5] != e3[10]
    for n in range(1, 201):
        assert vp_fact(2, n) == n - bin(n).count("1")                                    # Legendre in base 2
    jumps = []
    for j in range(1, 8):
        a0, a1 = exp_partial(2, 2, 1, 3, 2 ** j), exp_partial(2, 2, 1, 3, 2 ** j + 1)    # sum of 2^n/n! modulo 8
        assert (a1 - a0) % 4 == 2                                                         # the term n = 2^j is 2 mod 4
        jumps.append((2 ** j, a0 % 8, a1 % 8))
    n04 = stable_from(2, 2, 8, 60)
    assert n04 == 6, n04                                                          # 4^n/n! has valuation n + s_2(n) >= n + 1
    e4n = (3, 5, 6, 12, 20)
    e4 = {N_: exp_partial(2, 4, 2, 8, N_) for N_ in e4n}
    assert e4[3] != e4[5] != e4[6] and e4[6] == e4[12] == e4[20]

    # ---- 7. the cyclotomic character modulo 25: Frob_q acts on mu_25 by x -> x^q, so chi(Frob_q) = q (standard)
    cyc = []
    for q_ in (2, 3, 7, 11, 13):
        t = pow(q_, -1, 25)
        assert (t * q_) % 25 == 1
        cyc.append((q_, q_ % 25, t, (t * t) % 25))
    assert cyc == [(2, 2, 13, 19), (3, 3, 17, 14), (7, 7, 18, 24), (11, 11, 16, 6), (13, 13, 2, 4)], cyc

    # ================================================================== 11.3
    b = ""
    # ---------------- 1
    hrow = {}
    for d in sub:
        fs = sorted(f for f in os.listdir(os.path.join(ROOT, PC, d)) if f.endswith(".lean"))
        hrow[d] = fs
    mainfile = {"Completion": "RootSystems", "Crystalline": "CrystallineClasses", "CrystallineFrobenius": "CrystallineCohomology",
                "Descent": "AlmostAcyclic", "Duality": "IntegrationOverLine", "HodgeTate": "HodgeTateVectors",
                "Primitive": "PrimitiveComparison", "ToricTower": "CrystallineLines"}
    what = {"Completion": ("afgeleide volledigheid voor een hoofdideaal; periodenparen", "derived completeness for a principal ideal; period pairs"),
            "Crystalline": ("p-adische étale cohomologie met goede reductie is kristallijn", "p-adic étale cohomology with good reduction is crystalline"),
            "CrystallineFrobenius": ("congruentierelatie voor de kristallijne Frobenius; periodeisomorfisme; eindigheid en Galois-continuïteit", "congruence relation for the crystalline Frobenius; period isomorphism; finiteness and Galois continuity"),
            "Descent": ("bijna-acycliciteit van de structuurbundel voor de v-topologie; afdaling van torsiecohomologie", "almost acyclicity of the structure sheaf for the v-topology; descent of torsion cohomology"),
            "Duality": ("vergelijking van cohomologietheorieën via dualiteit: een diagonaalkern op producten van P¹", "comparison of cohomology theories by duality: a diagonal kernel on products of P¹"),
            "HodgeTate": ("de Hodge-Tate-afbeelding van Hodge-cohomologie naar p-adische étale cohomologie", "the Hodge-Tate map from Hodge cohomology to p-adic étale cohomology"),
            "Primitive": ("primitieve vergelijkingsstelling en periodeisomorfisme", "primitive comparison theorem and period isomorphism"),
            "ToricTower": ("Faltings' torische torens en hun Koszul-complexen", "Faltings' toric towers and their Koszul complexes")}
    rows = []
    for d in sub:
        mf = PC + d + "/" + mainfile[d] + ".lean"
        assert mainfile[d] + ".lean" in hrow[d]
        ha, hb = hdr(mf)
        rows.append(["<code>%s</code>" % d, str(stats[d][0]), str(stats[d][1]),
                     N(*what[d]), lnk(mf, ha, hb)])
    b += subject(1, "Drie manieren om naar één kromme te kijken", "Three ways to look at one curve",
        P("Neem een vergelijking als <i>y</i>² = <i>x</i>³ + <i>ax</i> + <i>b</i>, een <b>kromme</b> (" + LL("l6-2.html", "les 6.2") + " telde de oplossingen modulo een priemgetal). Uit zo'n kromme maken wiskundigen ruimten vol informatie, de <b>cohomologie</b>, en dat kan op meer dan één manier. Drie ervan komen in de map <code>Lib/PadicComparison</code> voor:",
          "Take an equation like <i>y</i>² = <i>x</i>³ + <i>ax</i> + <i>b</i>, a <b>curve</b> (" + LL("l6-2.html", "lesson 6.2") + " counted its solutions modulo a prime). From such a curve mathematicians make spaces full of information, the <b>cohomology</b>, and that can be done in more than one way. Three of them occur in the folder <code>Lib/PadicComparison</code>:")
        + tab([N("Theorie", "Theory"), N("Wat het is (in gewone woorden)", "What it is (in plain words)"), N("Wat het goed laat zien", "What it shows well")],
              [[N("p-adische étale", "p-adic étale"), N("een eindig-dimensionale vectorruimte <i>V</i> over ℚ<sub><i>p</i></sub> met een werking van de Galoisgroep (" + LL("p4-5.html", "P4.5") + ")", "a finite-dimensional vector space <i>V</i> over ℚ<sub><i>p</i></sub> with an action of the Galois group (" + LL("p4-5.html", "P4.5") + ")"),
                N("de Galois-werking: dit is de ruimte die het bewijs wil gebruiken", "the Galois action: this is the space the proof wants to use")],
               [N("kristallijn", "crystalline"), N("een ruimte met een afbeelding φ, de Frobenius; bestaat als de kromme 'goede reductie' modulo <i>p</i> heeft", "a space with a map φ, the Frobenius; it exists when the curve has 'good reduction' modulo <i>p</i>"),
                N("hoe de kromme modulo <i>p</i> eruitziet: tellen, Frobenius", "what the curve looks like modulo <i>p</i>: counting, Frobenius")],
               [N("Hodge-Tate / Hodge", "Hodge-Tate / Hodge"), N("gewone meetkundige ruimten (differentiaalvormen), met 'gewichten'", "ordinary geometric spaces (differential forms), with 'weights'"),
                N("hoe de Galoisgroep werkt, per gewicht, via een macht van een vast karakter", "how the Galois group acts, per weight, through a power of a fixed character")]])
        + P("Een <b>vergelijkingsstelling</b> zegt dat deze theorieën na vermenigvuldigen met een grote ring van &lsquo;perioden&rsquo; dezelfde informatie geven. <b>Analogie (alleen een beeld, geen definitie):</b> drie vertalingen van één boek, en de periodenring is het woordenboek dat zegt welk woord bij welk woord hoort. Wat je erbij wint: een eigenschap die je in de ene taal makkelijk ziet (Frobenius, tellen modulo <i>p</i>) kun je overzetten naar de taal die het bewijs nodig heeft (de Galois-werking).",
            "A <b>comparison theorem</b> says that after multiplying by a big ring of 'periods' these theories carry the same information. <b>Analogy (only a picture, not a definition):</b> three translations of one book, and the period ring is the dictionary that says which word goes with which. What you gain: a property that is easy to see in one language (Frobenius, counting modulo <i>p</i>) can be carried over to the language the proof needs (the Galois action).")
        + P("<b>Waarom het bewijs dit nodig heeft.</b> " + LL("l4-4.html", "Les 4.4") + " beschrijft hoe het bewijs Galois-representaties maakt uit de cohomologie van meetkundige objecten; in " + LL("l4-1.html", "4.1") + " en " + LL("l4-2.html", "4.2") + " moeten die representaties bij het priemgetal ℓ van een bepaald soort zijn (kristallijn, met voorgeschreven gewichten). Dat dit klopt, is de inhoud van deze map. Deze les gaat over de objecten en wat een vergelijking is; " + LL("l11-4.html", "les 11.4") + " over de hoofduitspraken en waar het bewijs ze aanroept.",
            "<b>Why the proof needs this.</b> " + LL("l4-4.html", "Lesson 4.4") + " describes how the proof makes Galois representations from the cohomology of geometric objects; in " + LL("l4-1.html", "4.1") + " and " + LL("l4-2.html", "4.2") + " those representations must be of a certain kind at the prime ℓ (crystalline, with prescribed weights). That this holds is the content of this folder. This lesson is about the objects and what a comparison is; " + LL("l11-4.html", "lesson 11.4") + " is about the main statements and where the proof calls them.")
        + P("De map in cijfers (door mij geteld; vergelijk de 24 bestanden van " + LL("l5-2.html", "les 5.2") + "), met per submap het bestand waarvan de kop de &lsquo;known result&rsquo; noemt:",
            "The folder in numbers (counted by me; compare the 24 files of " + LL("l5-2.html", "lesson 5.2") + "), with per subfolder the file whose header names the 'known result':")
        + tab([N("Submap", "Subfolder"), N("bestanden", "files"), N("regels", "lines"), N("waar de koppen het over hebben (mijn samenvatting)", "what the headers are about (my summary)"), N("kop", "header")], rows)
        + src("Elk bestand van de map begint met een koptekst &lsquo;Known result: &hellip;&rsquo; of &lsquo;Part of: &hellip;&rsquo; plus &lsquo;This file: &hellip;&rsquo;; de kolom rechts linkt naar de kop van het genoemde hoofdbestand. De tabel is mijn samenvatting van die koppen. In totaal 24 bestanden en 3 517 regels (telling van mij, regeleinden geteld zoals <code>wc -l</code>).",
              "Every file of the folder starts with a header 'Known result: ...' or 'Part of: ...' plus 'This file: ...'; the right column links to the header of the named main file. The table is my summary of those headers. In total 24 files and 3,517 lines (my count, line ends counted as <code>wc -l</code> does)."))
    # ---------------- 2
    fa = find(CF, "/-- Let Ω, the algebraic closure of ℚ, be an R-algebra, and Y proper")
    fb = find(CF, "lemma finite_padic_cohomology n")
    b += subject(2, "De objecten, en een kromme die je kunt tellen", "The objects, and a curve you can count",
        P("Dit is de uitspraak waarmee de bron zijn <i>p</i>-adische ruimte vastlegt. <i>H</i><sup><i>n</i></sup> is hier de cohomologie van <i>Y</i> over Ω (de algebraïsche getallen), met coëfficiënten in ℤ<sub><i>p</i></sub>:",
          "This is the statement with which the source fixes its <i>p</i>-adic space. <i>H</i><sup><i>n</i></sup> is here the cohomology of <i>Y</i> over Ω (the algebraic numbers), with coefficients in ℤ<sub><i>p</i></sub>:")
        + pre(CF, fa, fb, "finite_padic_cohomology", nl="<code>finite_padic_cohomology</code>", en="<code>finite_padic_cohomology</code>")
        + P("In woorden: voor een <i>Y</i> die &lsquo;proper&rsquo; is (zonder randen, zoals een gesloten kromme) en een atlas heeft (<code>IsCharted</code>; de precieze definitie heb ik niet gevolgd) is de cohomologie een eindig voortgebracht ℤ<sub><i>p</i></sub>-moduul; na delen door <i>p</i> (<i>V</i><sup><i>n</i></sup>(<i>Y</i>) = ℚ<sub><i>p</i></sub> ⊗ <i>H</i><sup><i>n</i></sup>, in de bron <code>ellAdicCohom</code>) is het een eindig-dimensionale vectorruimte over ℚ<sub><i>p</i></sub>, en de Galoisgroep werkt er continu op (de volgende uitspraak in het bestand). &lsquo;Berekend op testringen&rsquo; betekent dat het bewijs cohomologie als functor op een categorie van ringen <code>PadicTest</code> opbouwt; wat zulke testringen precies zijn, heb ik niet gevolgd.",
            "In words: for a <i>Y</i> that is 'proper' (no edges, like a closed curve) and has an atlas (<code>IsCharted</code>; I did not follow the precise definition) the cohomology is a finitely generated ℤ<sub><i>p</i></sub>-module; after dividing by <i>p</i> (<i>V</i><sup><i>n</i></sup>(<i>Y</i>) = ℚ<sub><i>p</i></sub> ⊗ <i>H</i><sup><i>n</i></sup>, in the source <code>ellAdicCohom</code>) it is a finite-dimensional vector space over ℚ<sub><i>p</i></sub>, and the Galois group acts on it continuously (the next statement in the file). 'Computed on test rings' means that the proof builds cohomology as a functor on a category of rings <code>PadicTest</code>; what such test rings are exactly, I did not follow.")
        + P("<b>Het kleinste voorbeeld (mijn eigen, standaardwiskunde).</b> Voor een kromme <i>E</i>: <i>y</i>² = <i>x</i>³ + <i>ax</i> + <i>b</i> zonder singuliere punten is <i>V</i><sup>1</sup> twee-dimensionaal, en de Frobenius bij <i>p</i> heeft karakteristiek polynoom <i>x</i>² − <i>a</i><sub><i>p</i></sub><i>x</i> + <i>p</i>, met <i>a</i><sub><i>p</i></sub> = <i>p</i> + 1 − #<i>E</i>(𝔽<sub><i>p</i></sub>). Met de wortels α, β van dat polynoom geldt voor elke macht: #<i>E</i>(𝔽<sub><i>p</i><sup><i>r</i></sup></sub>) = <i>p</i><sup><i>r</i></sup> + 1 − (α<sup><i>r</i></sup> + β<sup><i>r</i></sup>). Eén telling bij <i>r</i> = 1 voorspelt dus alle andere. Dat is de vorm van wat de &lsquo;Frobenius-polynoom is hetzelfde in elke theorie&rsquo; betekent (de kop van <code>CrystallineCohomology.lean</code> noemt Katz-Messing, <i>Some consequences of the Riemann hypothesis for varieties over finite fields</i>, 1974; zie sectie 4). Let op: dat is de Riemann-hypothese voor krommen over eindige lichamen (Hasse, Weil), de bewezen verwant uit " + LL("l6-2.html", "les 6.2") + ", niet het beweerde bewijs van de cursus.",
            "<b>The smallest example (my own, standard mathematics).</b> For a curve <i>E</i>: <i>y</i>² = <i>x</i>³ + <i>ax</i> + <i>b</i> without singular points, <i>V</i><sup>1</sup> is two-dimensional, and the Frobenius at <i>p</i> has characteristic polynomial <i>x</i>² − <i>a</i><sub><i>p</i></sub><i>x</i> + <i>p</i>, with <i>a</i><sub><i>p</i></sub> = <i>p</i> + 1 − #<i>E</i>(𝔽<sub><i>p</i></sub>). With the roots α, β of that polynomial one has for every power: #<i>E</i>(𝔽<sub><i>p</i><sup><i>r</i></sup></sub>) = <i>p</i><sup><i>r</i></sup> + 1 − (α<sup><i>r</i></sup> + β<sup><i>r</i></sup>). So one count at <i>r</i> = 1 predicts all the others. That is the shape of what 'the Frobenius polynomial is the same in every theory' means (the header of <code>CrystallineCohomology.lean</code> names Katz-Messing, <i>Some consequences of the Riemann hypothesis for varieties over finite fields</i>, 1974; see section 4). Note: that is the Riemann hypothesis for curves over finite fields (Hasse, Weil), the proved relative from " + LL("l6-2.html", "lesson 6.2") + ", not the claimed proof of this course.")
        + tab([N("kromme mod <i>p</i>", "curve mod <i>p</i>"), "#<i>E</i>(𝔽<sub><i>p</i></sub>)", "<i>a</i><sub><i>p</i></sub>", N("voorspeld #<i>E</i>(𝔽<sub><i>p</i><sup>2</sup></sub>)", "predicted #<i>E</i>(𝔽<sub><i>p</i><sup>2</sup></sub>)"), N("geteld", "counted"), N("voorspeld #<i>E</i>(𝔽<sub><i>p</i><sup>3</sup></sub>)", "predicted #<i>E</i>(𝔽<sub><i>p</i><sup>3</sup></sub>)"), N("geteld", "counted")],
              [[clabel(p, a, b),
                str(n1), str(ap).replace("-", "−"), str(p * p + 1 - (ap * ap - 2 * p)), str(n2), str(p ** 3 + 1 - (ap ** 3 - 3 * p * ap)), str(n3)] for (p, a, b, n1, ap, n2, n3) in crow])
        + P("Probeer het zelf. De widget telt alle punten met een brute-force lus (over 𝔽<sub><i>p</i></sub> en over 𝔽<sub><i>p</i><sup>2</sup></sub>) en vergelijkt met de voorspelling uit één telling.",
            "Try it yourself. The widget counts all points with a brute-force loop (over 𝔽<sub><i>p</i></sub> and over 𝔽<sub><i>p</i><sup>2</sup></sub>) and compares with the prediction from one count.")
        + """<div class="figure"><div class="controls">
<label>p <select id="fcp" onchange="fc()"><option>5</option><option selected>7</option><option>11</option><option>13</option><option>17</option><option>19</option><option>23</option></select></label>
<label>a <input id="fca" type="number" value="1" min="-30" max="30" style="width:4.5em" oninput="fc()"></label>
<label>b <input id="fcb" type="number" value="1" min="-30" max="30" style="width:4.5em" oninput="fc()"></label>
<span class="caption">y² = x³ + ax + b</span></div>
<div id="fcout"></div></div>"""
        + src("Alle getallen in de tabel (en de gelijkheid voor <i>r</i> = 2 en <i>r</i> = 3) heb ik in Python met brute force nagerekend (alle <i>x</i> en <i>y</i> in 𝔽<sub><i>p</i><sup><i>r</i></sup></sub>, met een zelf geschreven lichaam); de widget doet hetzelfde voor <i>r</i> = 1 en 2 in JavaScript en is met Node tegen Python vergeleken. De formule met α en β is standaard; ik heb haar hier alleen voor deze zes krommen en <i>r</i> ≤ 3 gecontroleerd. De bron bevat geen krommen: dit is mijn speelgoed.",
              "I recomputed all numbers in the table (and the equality for <i>r</i> = 2 and <i>r</i> = 3) in Python by brute force (all <i>x</i> and <i>y</i> in 𝔽<sub><i>p</i><sup><i>r</i></sup></sub>, with a field I wrote myself); the widget does the same for <i>r</i> = 1 and 2 in JavaScript and was compared with Python using Node. The formula with α and β is standard; I only checked it here for these six curves and <i>r</i> ≤ 3. The source contains no curves: this is my toy."))
    # ---------------- 3
    cs = find("src/Lib/Cohomology/Etale/Defs.lean", "structure Comparison (F' : AbFunctor C')")
    ep_a = find(CF, "/-- The period map. For a period pair")
    ep_b = find(CF, "Known result: Primitive comparison theorem and period isomorphism. -/")
    ic = find("src/Lib/General/Geometry/ChartedSchemes.lean", "/-- Given a comparison c from F to F' along φ, functors ψ, ψ' to D and η: ψ' → ψ∘φ, the property")
    ainf = find("src/Lib/PadicHodge/PeriodRings/Ainf.lean", "abbrev Ainf := WittVector p OFlat")
    bcris = find("src/Lib/PadicHodge/PeriodRings/AmaxStructure.lean", "def Bcris := Away")
    b += subject(3, "Wat &lsquo;vergelijken&rsquo; in de bron betekent", "What 'comparing' means in the source",
        P("De bron heeft het woord <b>comparison</b> als een gewone definitie, en die is veel kleiner dan de stellingen:",
          "The source has the word <b>comparison</b> as an ordinary definition, and it is much smaller than the theorems:")
        + pre("src/Lib/Cohomology/Etale/Defs.lean", cs - 2, cs, "structure Comparison", nl="<code>Comparison</code>", en="<code>Comparison</code>")
        + P("Dus: een vergelijking van een theorie <i>F</i> op <i>C</i> met een theorie <i>F</i>′ op <i>C</i>′ is een functor φ: <i>C</i>′ → <i>C</i> en een natuurlijke afbeelding <i>F</i>∘φ → <i>F</i>′. Dat is alles; of ze een bijectie geeft is een aparte eigenschap (<code>IsBijective</code>, <code>IsBijectiveOn</code> in " + lnk("src/Lib/General/Geometry/ChartedSchemes.lean", 28) + "). Het bewijs van een vergelijkingsstelling heeft in de bron de volgende vorm (mijn lezing van de koppen en namen, niet van de bewijzen): toon dat de afbeelding bijectief is op een paar eenvoudige objecten (producten van projectieve lijnen in <code>Duality</code>, kaarten die étale zijn over een torus in <code>ToricTower</code> en <code>Crystalline</code>) en laat zien dat de klasse van objecten waarvoor het geldt gesloten is onder korte exacte rijtjes. Die laatste stap staat zo:",
            "So: a comparison of a theory <i>F</i> on <i>C</i> with a theory <i>F</i>′ on <i>C</i>′ is a functor φ: <i>C</i>′ → <i>C</i> and a natural map <i>F</i>∘φ → <i>F</i>′. That is all; whether it is a bijection is a separate property (<code>IsBijective</code>, <code>IsBijectiveOn</code> in " + lnk("src/Lib/General/Geometry/ChartedSchemes.lean", 28) + "). In the source a comparison theorem has the following form (my reading of headers and names, not of the proofs): show that the map is bijective on a few simple objects (products of projective lines in <code>Duality</code>, charts that are étale over a torus in <code>ToricTower</code> and <code>Crystalline</code>) and show that the class of objects for which it holds is closed under short exact sequences. That last step reads:")
        + pre("src/Lib/General/Geometry/ChartedSchemes.lean", ic, ic + 2, "IsClosedClass", nl="de docstring van <code>Comparison.isClosedClass</code>", en="the docstring of <code>Comparison.isClosedClass</code>")
        + P("Lees: de eigenschap &lsquo;bijectief in elke graad&rsquo; geldt voor 0 en blijft gelden langs korte exacte rijtjes; wat dan nog te doen staat, is de eenvoudige objecten te controleren (in de bron heet dat <code>devissage</code>, en in <code>Duality</code> staan de bijbehorende <code>isGood_of_shortExact</code> en <code>isGood_of_retract</code>).",
            "Read: the property 'bijective in every degree' holds for 0 and keeps holding along short exact sequences; what remains is to check the simple objects (in the source this is called <code>devissage</code>, and <code>Duality</code> contains the corresponding <code>isGood_of_shortExact</code> and <code>isGood_of_retract</code>).")
        + P("<b>Het woordenboek.</b> De vergelijkingsstellingen van de map gaan niet tussen ℤ<sub><i>p</i></sub>-ruimten, maar tussen ruimten na vermenigvuldigen met een <b>periodenring</b>. Zo staat de <b>periodekaart</b> in de bron:",
            "<b>The dictionary.</b> The comparison theorems of the folder are not between ℤ<sub><i>p</i></sub>-spaces but between spaces after multiplying by a <b>period ring</b>. This is the <b>period map</b> in the source:")
        + pre(CF, ep_a, ep_b, "bijective for Y proper and charted over", nl="de docstring van <code>exists_period_map</code>", en="the docstring of <code>exists_period_map</code>")
        + P("Lees: voor een <i>periodenpaar</i> (<i>S</i>, <i>K</i>) (<code>IsPeriodRingPair</code>) is er een <i>K</i>-lineaire afbeelding <i>J</i> van <i>K</i> ⊗ <i>V</i><sup><i>n</i></sup>(<i>Y</i>) naar de cohomologie van <i>Y</i> met periodencoëfficiënten, natuurlijk in <i>Y</i>, verenigbaar met de Galois-twists, en <b>bijectief</b> voor <i>Y</i> proper en met een atlas. Dat is de periodenisomorfie. De ringen zelf staan niet in deze map: " + lnk("src/Lib/PadicHodge/PeriodRings/Ainf.lean", ainf) + " heeft " + qi("src/Lib/PadicHodge/PeriodRings/Ainf.lean", ainf, "abbrev Ainf := WittVector p OFlat") + " (Wittvectoren over een ring van gehele getallen van de tilt) en " + lnk("src/Lib/PadicHodge/PeriodRings/AmaxStructure.lean", bcris) + " heeft " + qi("src/Lib/PadicHodge/PeriodRings/AmaxStructure.lean", bcris, "def Bcris := Away") + ". Wat die ringen betekenen, heb ik niet nagezocht; ik noem alleen waar ze staan.",
            "Read: for a <i>period pair</i> (<i>S</i>, <i>K</i>) (<code>IsPeriodRingPair</code>) there is a <i>K</i>-linear map <i>J</i> from <i>K</i> ⊗ <i>V</i><sup><i>n</i></sup>(<i>Y</i>) to the cohomology of <i>Y</i> with period coefficients, natural in <i>Y</i>, compatible with the Galois twists, and <b>bijective</b> for <i>Y</i> proper and with an atlas. That is the period isomorphism. The rings themselves are not in this folder: " + lnk("src/Lib/PadicHodge/PeriodRings/Ainf.lean", ainf) + " has " + qi("src/Lib/PadicHodge/PeriodRings/Ainf.lean", ainf, "abbrev Ainf := WittVector p OFlat") + " (Witt vectors over a ring of integers of the tilt) and " + lnk("src/Lib/PadicHodge/PeriodRings/AmaxStructure.lean", bcris) + " has " + qi("src/Lib/PadicHodge/PeriodRings/AmaxStructure.lean", bcris, "def Bcris := Away") + ". What those rings mean I did not look up; I only say where they are.")
        + src("Gelezen als tekst; de uitleg van de namen (&lsquo;period pair&rsquo;, &lsquo;tilt&rsquo;, &lsquo;Witt vectors&rsquo;) is wat ik uit de docstrings kon halen, niet uit de literatuur. Geen artikel gelezen.",
              "Read as text; the explanation of the names ('period pair', 'tilt', 'Witt vectors') is what I could get from the docstrings, not from the literature. I read no paper."))
    # ---------------- 4
    cc_a, cc_b = find(PC + "Crystalline/CrystallineClasses.lean", "Known result: Crystalline comparison, which says"), 0
    cc_b = cc_a + 3
    ht_a = find(PC + "HodgeTate/HodgeTateVectors.lean", "Known result: The Hodge–Tate map from Hodge cohomology")
    ht_b = ht_a + 3
    cr_a = find(CF, "Known result: The congruence relation for the crystalline Frobenius.")
    cr_b = cr_a + 3
    pr_a = find(CF, "Known result: The primitive comparison theorem and the period isomorphism.")
    b += subject(4, "Wat de Lean-versies wél en niet zeggen", "What the Lean versions do and do not say",
        P("Dit is het belangrijkste om te onthouden bij deze map: de Lean-uitspraken zijn niet altijd de volledige leerboekstellingen, en de koppen zeggen dat zelf. Drie koppen, letterlijk:",
          "This is the most important thing to remember about this folder: the Lean statements are not always the full textbook theorems, and the headers say so themselves. Three headers, verbatim:")
        + pre(PC + "Crystalline/CrystallineClasses.lean", cc_a - 0, cc_b, "Only crystallinity is proved here", nl="<code>CrystallineClasses.lean</code>", en="<code>CrystallineClasses.lean</code>")
        + pre(PC + "HodgeTate/HodgeTateVectors.lean", ht_a, ht_b, "Bijectivity is not proved", nl="<code>HodgeTateVectors.lean</code>", en="<code>HodgeTateVectors.lean</code>")
        + pre(CF, cr_a, cr_b, "carried directly to a relation among", nl="<code>CrystallineCohomology.lean</code>", en="<code>CrystallineCohomology.lean</code>")
        + tab([N("Bestand", "File"), N("wat de kop zegt dat er bewezen is", "what the header says is proved"), N("wat er niet bij zit, volgens de kop", "what is not included, according to the header")],
              [["<code>CrystallineClasses</code>", N("<i>p</i>-adische étale cohomologie met goede reductie is kristallijn", "<i>p</i>-adic étale cohomology with good reduction is crystalline"), N("geen filtratie, geen identificatie met kristallijne cohomologie", "no filtration, no identification with crystalline cohomology")],
               ["<code>HodgeTateVectors</code>", N("de natuurlijke multiplicatieve afbeelding naar het deel van gewicht <i>h</i>", "the natural multiplicative map into the part of weight <i>h</i>"), N("bijectiviteit niet bewezen", "bijectivity not proved")],
               ["<code>CrystallineCohomology</code>", N("een relatie tussen Frobenius-twists van afbeeldingen, gegeven op punten van de speciale vezel, geldt als relatie tussen operatoren", "a relation among Frobenius twists of maps, given on points of the special fibre, holds as a relation among operators"), N("de route via cyclusklassen uit de literatuur wordt vermeden", "the route through cycle classes from the literature is avoided")]])
        + P("De linkerkolom en de middelste kolom volgen de koppen; de rechterkolom is mijn leesbeurt van dezelfde zinnen. Dat de leerboekversie van de kristallijne vergelijking meer zegt (de filtratie en de identificatie met kristallijne cohomologie) weet ik uit algemene kennis en niet uit de bron; ik heb het niet nagezocht. Het verschil is geen fout: het bewijs hoeft alleen te weten dat de representaties kristallijn zijn en welke gewichten voorkomen, en dat is wat dit deel uitlevert (zie " + LL("l11-4.html", "les 11.4") + ").",
            "The left column and the middle column follow the headers; the right column is my reading of the same sentences. That the textbook version of the crystalline comparison says more (the filtration and the identification with crystalline cohomology) I know from general knowledge, not from the source; I did not look it up. The difference is not an error: the proof only needs to know that the representations are crystalline and which weights occur, and that is what this part delivers (see " + LL("l11-4.html", "lesson 11.4") + ").")
        + P("Daarnaast staat in dezelfde bestanden een derde soort uitspraak: &lsquo;<i>The version here is for constant coefficients and smooth proper algebraic varieties, ... without almost finiteness</i>&rsquo; (kop van de primitieve vergelijking, " + lnk(CF, pr_a, pr_a + 3) + "). Ook daar is de versie dus bewust zo smal als het bewijs nodig heeft.",
            "Besides, the same files contain a third kind of statement: 'The version here is for constant coefficients and smooth proper algebraic varieties, ... without almost finiteness' (header of the primitive comparison, " + lnk(CF, pr_a, pr_a + 3) + "). So there too the version is deliberately as narrow as the proof needs.")
        + src("Alleen de koppen en docstrings gelezen. Of de smallere uitspraken precies genoeg zijn voor het bewijs, volgt pas uit het gebruik in " + LL("l11-4.html", "les 11.4") + "; daar kijk ik naar de aanroepen.",
              "Only headers and docstrings read. Whether the narrower statements are exactly enough for the proof follows only from their use in " + LL("l11-4.html", "lesson 11.4") + "; there I look at the calls."))
    # ---------------- 5
    b += subject(5, "Newton en Hodge: wat de kromme laat zien", "Newton and Hodge: what the curve shows",
        P("Twee dingen die je aan het speelgoed kunt aflezen, en die in de bron terugkomen. Ten eerste de <b>hellingen van de Frobenius</b>: de <i>p</i>-adische grootte van de wortels van <i>x</i>² − <i>a</i><sub><i>p</i></sub><i>x</i> + <i>p</i>. Het product van de wortels is <i>p</i> (grootte 1). Is <i>a</i><sub><i>p</i></sub> niet deelbaar door <i>p</i>, dan is één wortel een <i>p</i>-adische eenheid (grootte 0) en de andere heeft grootte 1: de hellingen zijn <b>0 en 1</b> (&lsquo;gewoon&rsquo;, <i>ordinary</i>). Is <i>a</i><sub><i>p</i></sub> wel deelbaar door <i>p</i> (voor <i>p</i> ≥ 5 en de grens van Hasse betekent dat <i>a</i><sub><i>p</i></sub> = 0), dan heeft het polynoom geen wortel in ℚ<sub><i>p</i></sub>, de twee wortels zijn elkaars geconjugeerde in een kwadratische uitbreiding en elk heeft grootte ½: de hellingen zijn <b>½ en ½</b> (&lsquo;supersingulier&rsquo;). Brute force, wortels modulo <i>p</i><sup>4</sup>:",
          "Two things you can read off the toy, and that return in the source. First the <b>slopes of the Frobenius</b>: the <i>p</i>-adic size of the roots of <i>x</i>² − <i>a</i><sub><i>p</i></sub><i>x</i> + <i>p</i>. The product of the roots is <i>p</i> (size 1). If <i>a</i><sub><i>p</i></sub> is not divisible by <i>p</i>, one root is a <i>p</i>-adic unit (size 0) and the other has size 1: the slopes are <b>0 and 1</b> ('ordinary'). If <i>a</i><sub><i>p</i></sub> is divisible by <i>p</i> (for <i>p</i> ≥ 5 and the Hasse bound that means <i>a</i><sub><i>p</i></sub> = 0), the polynomial has no root in ℚ<sub><i>p</i></sub>, the two roots are each other's conjugate in a quadratic extension and each has size ½: the slopes are <b>½ and ½</b> ('supersingular'). Brute force, roots modulo <i>p</i><sup>4</sup>:")
        + tab([N("kromme", "curve"), "<i>a</i><sub><i>p</i></sub>", N("wortels van <i>x</i>² − <i>a</i><sub><i>p</i></sub><i>x</i> + <i>p</i> modulo <i>p</i><sup>4</sup>", "roots of <i>x</i>² − <i>a</i><sub><i>p</i></sub><i>x</i> + <i>p</i> modulo <i>p</i><sup>4</sup>"), N("hellingen", "slopes"), N("type", "type")],
              [["<i>p</i> = %d, " % p + ab(a, b), str(ap).replace("-", "−"),
                N("twee wortels, groottes 0 en 1", "two roots, sizes 0 and 1") if k == "ord" else N("geen wortel", "no root"), sl,
                N("gewoon", "ordinary") if k == "ord" else N("supersingulier", "supersingular")] for (p, a, b, ap, k, sl) in nrows])
        + P("Ten tweede de <b>Hodge-Tate-gewichten</b>. Voor een kromme heeft <i>V</i><sup>1</sup> twee gewichten, 0 en 1 (welk teken erbij hoort hangt van de conventie af; de conventie van de bron heb ik niet nagezocht). In het gewone geval vallen de hellingen en de gewichten samen; in het supersinguliere geval niet (standaard, uit mijn hoofd; niet nagekeken). Dat <i>V</i> door gewichten wordt beschreven is wat <code>HodgeTate/</code> doet; hoe Galois op het deel van gewicht <i>h</i> werkt staat in " + LL("l11-4.html", "les 11.4") + ".",
            "Second, the <b>Hodge-Tate weights</b>. For a curve <i>V</i><sup>1</sup> has two weights, 0 and 1 (which sign goes with which depends on the convention; I did not look up the source's convention). In the ordinary case the slopes and the weights coincide; in the supersingular case they do not (standard, from memory; I did not check it). That <i>V</i> is described by weights is what <code>HodgeTate/</code> does; how Galois acts on the part of weight <i>h</i> is in " + LL("l11-4.html", "lesson 11.4") + ".")
        + P("De hellingen zijn geen onderdeel van de Lean-bestanden die ik las; ze laten zien wat &lsquo;Frobenius-eigenwaarden bij <i>p</i>&rsquo; in het kleinste geval betekent. Het begrip <i>kristallijn</i> zelf wordt in een andere map gedefinieerd (<code>Lib/PadicHodge</code>, " + lnk("src/Lib/PadicHodge/Crystalline/Defs.lean", find("src/Lib/PadicHodge/Crystalline/Defs.lean", "abbrev IsCrystalline := IsAdmissible ρ ⊤")) + ", " + qi("src/Lib/PadicHodge/Crystalline/Defs.lean", find("src/Lib/PadicHodge/Crystalline/Defs.lean", "abbrev IsCrystalline := IsAdmissible ρ ⊤"), "abbrev IsCrystalline := IsAdmissible ρ ⊤") + "); wat &lsquo;admissible&rsquo; daar betekent heb ik niet gevolgd.",
            "The slopes are not part of the Lean files I read; they show what 'Frobenius eigenvalues at <i>p</i>' means in the smallest case. The notion <i>crystalline</i> itself is defined in another folder (<code>Lib/PadicHodge</code>, " + lnk("src/Lib/PadicHodge/Crystalline/Defs.lean", find("src/Lib/PadicHodge/Crystalline/Defs.lean", "abbrev IsCrystalline := IsAdmissible ρ ⊤")) + ", " + qi("src/Lib/PadicHodge/Crystalline/Defs.lean", find("src/Lib/PadicHodge/Crystalline/Defs.lean", "abbrev IsCrystalline := IsAdmissible ρ ⊤"), "abbrev IsCrystalline := IsAdmissible ρ ⊤") + "); what 'admissible' means there I did not follow.")
        + src("Elke rij van de tabel is met brute force over ℤ/<i>p</i><sup>4</sup> nagerekend (de wortels en hun <i>p</i>-adische grootte); dat de hellingen in het supersinguliere geval ½ zijn volgt uit &lsquo;geen wortel in ℚ<sub><i>p</i></sub>&rsquo; plus &lsquo;product is <i>p</i>&rsquo; en is standaard, niet getest. Dat Newton en Hodge samenvallen in het gewone geval heb ik niet nagekeken.",
              "Every row of the table was recomputed by brute force over ℤ/<i>p</i><sup>4</sup> (the roots and their <i>p</i>-adic size); that the slopes in the supersingular case are ½ follows from 'no root in ℚ<sub><i>p</i></sub>' plus 'product is <i>p</i>' and is standard, not tested. That Newton and Hodge coincide in the ordinary case I did not check."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Een kromme heeft over 𝔽<sub>5</sub> negen punten (<i>a</i><sub>5</sub> = −3). Hoeveel punten voorspelt de Frobenius-polynoom over 𝔽<sub>25</sub>?", "A curve has nine points over 𝔽<sub>5</sub> (<i>a</i><sub>5</sub> = −3). How many points does the Frobenius polynomial predict over 𝔽<sub>25</sub>?", "c",
         [("9", "9"), ("25", "25"), ("27", "27")]),
        ("Wat bewijst de Lean-versie van de kristallijne vergelijking, volgens de kop van <code>CrystallineClasses.lean</code>?", "What does the Lean version of the crystalline comparison prove, according to the header of <code>CrystallineClasses.lean</code>?", "b",
         [("de volledige identificatie met kristallijne cohomologie, met filtratie", "the full identification with crystalline cohomology, with filtration"), ("alleen dat de cohomologie kristallijn is", "only that the cohomology is crystalline"), ("dat de Riemann-hypothese waar is", "that the Riemann hypothesis is true")]),
        ("Waarom zijn de hellingen 0 en 1 als <i>p</i> het getal <i>a</i><sub><i>p</i></sub> niet deelt?", "Why are the slopes 0 and 1 when <i>p</i> does not divide <i>a</i><sub><i>p</i></sub>?", "a",
         [("het product van de wortels is <i>p</i> en een wortel is een eenheid, dus de andere heeft grootte 1", "the product of the roots is <i>p</i> and one root is a unit, so the other has size 1"), ("omdat 0 en 1 de enige gehele getallen zijn", "because 0 and 1 are the only integers"), ("omdat <i>p</i> = 1", "because <i>p</i> = 1")])]))
    js1 = """function fcMod(x,p){x=x%p;return x<0?x+p:x;}
function fcPow(x,e,p){var r=1,b=fcMod(x,p);while(e>0){if(e&1)r=(r*b)%p;b=(b*b)%p;e=Math.floor(e/2);}return r;}
function fcNonres(p){for(var n=2;n<p;n++){if(fcPow(n,(p-1)/2,p)===p-1)return n;}return -1;}
function fcCount1(p,a,b){var sq=[],i,y,x,r,n=1;for(i=0;i<p;i++)sq.push(0);for(y=0;y<p;y++)sq[(y*y)%p]++;
a=fcMod(a,p);b=fcMod(b,p);for(x=0;x<p;x++){r=fcMod(x*x*x+a*x+b,p);n+=sq[r];}return n;}
function fcCount2(p,a,b){var nn=fcNonres(p),q=p*p,sq=[],i,y0,y1,x0,x1,u0,u1,c0,c1,n=1;a=fcMod(a,p);b=fcMod(b,p);
for(i=0;i<q;i++)sq.push(0);
for(y0=0;y0<p;y0++)for(y1=0;y1<p;y1++)sq[((y0*y0+nn*y1*y1)%p)+p*((2*y0*y1)%p)]++;
for(x0=0;x0<p;x0++)for(x1=0;x1<p;x1++){u0=(x0*x0+nn*x1*x1)%p;u1=(2*x0*x1)%p;
c0=(u0*x0+nn*u1*x1)%p;c1=(u0*x1+u1*x0)%p;n+=sq[((c0+a*x0+b)%p)+p*((c1+a*x1)%p)];}
return n;}
function fcPoly(ap,p){if(ap===0)return 'x\\u00b2 + '+p;return 'x\\u00b2 '+(ap<0?'+ '+(-ap):'\\u2212 '+ap)+'x + '+p;}
function fc(){var p=parseInt(document.getElementById('fcp').value,10),a=parseInt(document.getElementById('fca').value,10),b=parseInt(document.getElementById('fcb').value,10);
function B(x,y){return '<span class="nl">'+x+'</span><span class="en">'+y+'</span>';}
if(isNaN(a))a=0;if(isNaN(b))b=0;
if(fcMod(4*a*a*a+27*b*b,p)===0){document.getElementById('fcout').innerHTML='<p class="caption">'+B('Deze kromme is singulier modulo '+p+' (4a\\u00b3 + 27b\\u00b2 is deelbaar door '+p+'). Kies andere a en b.','This curve is singular modulo '+p+' (4a\\u00b3 + 27b\\u00b2 is divisible by '+p+'). Pick other a and b.')+'</p>';return;}
var n1=fcCount1(p,a,b),ap=p+1-n1,n2=fcCount2(p,a,b),pred=p*p+1-(ap*ap-2*p),hasse=(ap*ap<=4*p);
var ord=(fcMod(ap,p)!==0);
var h='<table class="nice"><tr><th>'+B('grootheid','quantity')+'</th><th>'+B('waarde','value')+'</th></tr>';
h+='<tr><td>#E(F<sub>p</sub>)</td><td><b>'+n1+'</b></td></tr>';
h+='<tr><td>a<sub>p</sub> = p + 1 \\u2212 #E(F<sub>p</sub>)</td><td><b>'+ap+'</b> ('+B('Hasse: a','Hasse: a')+'<sub>p</sub>\\u00b2 \\u2264 4p: '+(hasse?B('ja','yes'):B('nee','no'))+')</td></tr>';
h+='<tr><td>'+B('Frobenius-polynoom','Frobenius polynomial')+'</td><td>'+fcPoly(ap,p)+'</td></tr>';
h+='<tr><td>'+B('hellingen','slopes')+'</td><td>'+(ord?B('0 en 1 (gewoon)','0 and 1 (ordinary)'):B('\\u00bd en \\u00bd (supersingulier)','\\u00bd and \\u00bd (supersingular)'))+'</td></tr>';
h+='<tr><td>'+B('voorspeld #E(F<sub>p\\u00b2</sub>) = p\\u00b2 + 1 \\u2212 (a\\u00b2 \\u2212 2p)','predicted #E(F<sub>p\\u00b2</sub>) = p\\u00b2 + 1 \\u2212 (a\\u00b2 \\u2212 2p)')+'</td><td><b>'+pred+'</b></td></tr>';
h+='<tr><td>'+B('geteld #E(F<sub>p\\u00b2</sub>) (brute force)','counted #E(F<sub>p\\u00b2</sub>) (brute force)')+'</td><td><b>'+n2+'</b></td></tr></table>';
h+='<p class="caption">'+(pred===n2?B('Voorspelling en telling stemmen overeen.','Prediction and count agree.'):B('Let op: voorspelling en telling verschillen (dat zou een fout zijn).','Note: prediction and count differ (that would be a mistake).'))+'</p>';
document.getElementById('fcout').innerHTML=h;}
document.addEventListener('DOMContentLoaded',fc);"""
    L["l11-3"] = page("11.3", "l11-2.html", "l11-4.html",
        ("Twee talen, één boek: wat een vergelijkingsstelling zegt", "Two languages, one book: what a comparison theorem says"),
        ("De map PadicComparison in gewone woorden: welke ruimten ze vergelijkt, wat &lsquo;vergelijken&rsquo; in de bron betekent, wat de Lean-versies wel en niet bewijzen, en een kromme die je kunt tellen.",
         "The folder PadicComparison in plain words: which spaces it compares, what 'comparing' means in the source, what the Lean versions do and do not prove, and a curve you can count."),
        b, js1,
        end=("Einde van blok 11", "End of block 11"),
        status=status("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Het bewijs waar dit bij hoort is een door Lean gecontroleerd beweerd bewijs, niet door referenten beoordeeld. Deze les is door AI geschreven op niveau C: alleen het idee. <i>p</i>-adische Hodge-theorie is zwaar; ik heb haar niet zelf bewezen en geen artikel gelezen. De getallen in het speelgoed (puntentellingen, hellingen, bestands- en regelaantallen) heb ik zelf nagerekend; de Lean-regels zijn letterlijk uit de bron geknipt en hun uitleg is mijn lezing van koppen en docstrings. Geen enkel bewijs in de map is gevolgd en niets is gebouwd.",
                      "Not a proof of the Riemann hypothesis, and not checked by a human. The proof this belongs to is a Lean-checked claimed proof, not refereed. This lesson was written by AI at level C: the idea only. <i>p</i>-adic Hodge theory is heavy; I did not prove it myself and read no paper. I recomputed the numbers in the toy (point counts, slopes, file and line counts) myself; the Lean lines are quoted verbatim from the source and their explanation is my reading of headers and docstrings. No proof in the folder was followed and nothing was built."))

    # ================================================================== 11.4
    b = ""
    cr_doc_a = find(CF, "/-- Congruence relation in ℓ-adic cohomology.")
    cr_doc_b = find(CF, "lemma congruence_relation [IsProper W.hom]")
    in_a = find(CF, "/-- For Y proper and charted over R (`IsCharted`), Ω the algebraic closure of ℚ, A a")
    in_b = find(CF, "lemma galoisAction_eq_one_of_inertia")
    cry_a = find(CF, "/-- R noetherian, mapping into the place A above p of Ω")
    cry_b = find(CF, "Known result: Congruence relation for the crystalline Frobenius. -/")
    cry_d = find(CF, "(a i)) : let ρ := galoisAction R Ω _ Y n; IsCrystalline ρ ∧")
    stl = find("src/New/Lift/SparseThickLetters.lean", "IsCrystalline.linearFrob_eq_one")
    HV = PC + "HodgeTate/HodgeTateVectors.lean"
    hv_a = find(HV, "/-- Let Y (smooth, charted over Ω) and W be proper over R, A a place of Ω above p containing R,")
    hv_b = find(HV, "Known result: Hodge–Tate map from Hodge cohomology to p-adic étale cohomology. -/")
    GW = PC + "HodgeTate/GaloisWeight.lean"
    gw_a = find(GW, "/-- Let g ∈ G_p fix E, let t ∈ k equal χ(g⁻¹)")
    gw_b = find(GW, "same image under `restrictToPairs`. -/")
    b += subject(1, "Twee soorten priemgetallen: ℓ ≠ p en ℓ = p", "Two kinds of primes: ℓ ≠ p and ℓ = p",
        P("Een Galois-representatie op <i>V</i> = ℚ<sub>ℓ</sub> ⊗ <i>H</i><sup><i>n</i></sup>(<i>Y</i>) wordt bij een priemgetal <i>p</i> van de grondring op twee verschillende manieren bekeken (een voorbeeld: " + LL("p4-5.html", "P4.5") + "). Als <i>p</i> ≠ ℓ: dan is de representatie bij goede reductie <b>onvertakt</b>, en de Frobenius bij <i>p</i> is goed gedefinieerd. Als <i>p</i> = ℓ: dan is de representatie in het algemeen wél vertakt, maar ze is <b>kristallijn</b> (de eigenschap uit " + LL("l11-3.html", "les 11.3") + ") met voorgeschreven gewichten. De map bewijst beide. Eerst het eerste geval, waar het speelgoed uit 11.3 direct op past.",
          "A Galois representation on <i>V</i> = ℚ<sub>ℓ</sub> ⊗ <i>H</i><sup><i>n</i></sup>(<i>Y</i>) is looked at in two different ways at a prime <i>p</i> of the base ring (an example: " + LL("p4-5.html", "P4.5") + "). If <i>p</i> ≠ ℓ: then, with good reduction, the representation is <b>unramified</b> and the Frobenius at <i>p</i> is well defined. If <i>p</i> = ℓ: then the representation is in general ramified, but it is <b>crystalline</b> (the property from " + LL("l11-3.html", "lesson 11.3") + ") with prescribed weights. The folder proves both. First the first case, to which the toy of 11.3 applies directly.")
        + P("<b>Uitspraak 1: de congruentierelatie.</b>", "<b>Statement 1: the congruence relation.</b>")
        + pre(CF, cr_doc_a, cr_doc_b, "congruence_relation", nl="<code>congruence_relation</code>", en="<code>congruence_relation</code>")
        + P("In woorden: <i>g</i> is een <i>p</i><sup><i>f</i></sup>-Frobenius bij een plaats <i>A</i>; de <code>CongruenceRelation</code> zegt dat een gewogen som van Frobenius-machten van afbeeldingen <i>u</i><sub><i>i</i></sub>: <i>W</i> → <i>Y</i> op de punten van de speciale vezel (de vezel modulo <i>p</i>) nul is. Dan geldt Σ <i>m</i><sub><i>i</i></sub> <i>u</i><sub><i>i</i></sub><sup>*</sup> <i>g</i><sup>−<i>e</i><sub><i>i</i></sub></sup> = 0 als relatie tussen operatoren op de ℓ-adische cohomologie. De kop van het bestand zegt het zo: een relatie tussen Frobenius-twists van afbeeldingen, gegeven op punten van de speciale vezel, wordt direct een relatie tussen operatoren (sectie 4 van " + LL("l11-3.html", "11.3") + "). In het speelgoed heeft ze de vorm van de relatie <i>F</i>² − <i>a</i><sub><i>p</i></sub><i>F</i> + <i>p</i> = 0 van sectie 3 hieronder (de Eichler-Shimura-relatie uit de kop van <code>GaloisRep.lean</code> is een geval ervan voor modulaire krommen; hoe ver dat gaat in de bron heb ik niet gevolgd).",
            "In words: <i>g</i> is a <i>p</i><sup><i>f</i></sup>-Frobenius at a place <i>A</i>; the <code>CongruenceRelation</code> says that a weighted sum of Frobenius powers of maps <i>u</i><sub><i>i</i></sub>: <i>W</i> → <i>Y</i> on the points of the special fibre (the fibre modulo <i>p</i>) is zero. Then Σ <i>m</i><sub><i>i</i></sub> <i>u</i><sub><i>i</i></sub><sup>*</sup> <i>g</i><sup>−<i>e</i><sub><i>i</i></sub></sup> = 0 holds as a relation between operators on the ℓ-adic cohomology. The header of the file puts it like this: a relation among Frobenius twists of maps, given on points of the special fibre, becomes directly a relation among operators (section 4 of " + LL("l11-3.html", "11.3") + "). In the toy it has the shape of the relation <i>F</i>² − <i>a</i><sub><i>p</i></sub><i>F</i> + <i>p</i> = 0 of section 3 below (the Eichler-Shimura relation from the header of <code>GaloisRep.lean</code> is a case of it for modular curves; how far that goes in the source I did not follow).")
        + P("<b>Uitspraak 2: de traagheid werkt triviaal.</b>", "<b>Statement 2: inertia acts trivially.</b>")
        + pre(CF, in_a, in_b, "galoisAction_eq_one_of_inertia", nl="<code>galoisAction_eq_one_of_inertia</code>", en="<code>galoisAction_eq_one_of_inertia</code>")
        + P("De tweede uitspraak zegt dat de representatie bij zo'n <i>p</i> onvertakt is. Het bewijs is twee regels, en ze roepen de eerste uitspraak aan:",
            "The second statement says that at such a <i>p</i> the representation is unramified. The proof is two lines, and they call the first statement:")
        + pre(CF, in_b, in_b + 2, "congruence_relation", nl="het begin van het bewijs van <code>galoisAction_eq_one_of_inertia</code>", en="the start of the proof of <code>galoisAction_eq_one_of_inertia</code>")
        + P("Mijn lezing van die regels (niet nagerekend in Lean): <code>![𝟙 _, 𝟙 _]</code> zijn twee keer de identiteit als afbeelding, <code>![-1, 1]</code> de gewichten −1 en 1 en <code>(↑)</code> de machten 0 en 1 van de Frobenius; de relatie wordt dan −<i>x</i> + <i>g</i><sup>−1</sup><i>x</i> = 0, dat wil zeggen <i>g</i><i>x</i> = <i>x</i> voor een element <i>g</i> van de traagheidsgroep. Dit is het gemakkelijke geval: er komen geen <i>p</i>-adische periodenringen aan te pas.",
            "My reading of those lines (not recomputed in Lean): <code>![𝟙 _, 𝟙 _]</code> are two copies of the identity map, <code>![-1, 1]</code> the weights −1 and 1 and <code>(↑)</code> the powers 0 and 1 of the Frobenius; the relation then becomes −<i>x</i> + <i>g</i><sup>−1</sup><i>x</i> = 0, that is <i>g</i><i>x</i> = <i>x</i> for an element <i>g</i> of the inertia group. This is the easy case: no <i>p</i>-adic period rings are involved.")
        + src("Gelezen: de docstrings van beide uitspraken en de eerste regel van het bewijs van de tweede. Het bewijs van de eerste heb ik niet gevolgd. De bron noemt voor beide Stacks (Tags 0GKD, 03SN), SGA 5 en Deligne, <i>Formes modulaires et représentations ℓ-adiques</i> (Bourbaki 355) in de kop (" + lnk(CF, 15, 19) + "); die artikelen heb ik niet gelezen.",
              "Read: the docstrings of both statements and the first line of the proof of the second. I did not follow the proof of the first. For both the header names Stacks (Tags 0GKD, 03SN), SGA 5 and Deligne, <i>Formes modulaires et représentations ℓ-adiques</i> (Bourbaki 355) (" + lnk(CF, 15, 19) + "); I have not read those papers."))
    b += subject(2, "Bij ℓ = p: kristallijn, en de gewichten", "At ℓ = p: crystalline, and the weights",
        P("<b>Uitspraak 3: kristallijn, met een Frobenius-relatie.</b> De docstring en de conclusie:",
          "<b>Statement 3: crystalline, with a Frobenius relation.</b> The docstring and the conclusion:")
        + pre(CF, cry_a, cry_b, "Congruence relation for the crystalline Frobenius", nl="de docstring van <code>ellAdicCohom.isCrystalline_and_linearFrob_rel</code>", en="the docstring of <code>ellAdicCohom.isCrystalline_and_linearFrob_rel</code>")
        + pre(CF, cry_d - 1, cry_d + 1, "IsCrystalline ρ ∧", nl="de laatste regels van de uitspraak: de conclusie", en="the last lines of the statement: the conclusion")
        + P("De conclusie heeft twee delen: <code>IsCrystalline ρ</code> (de Galois-representatie ρ op <i>V</i><sup><i>n</i></sup>(<i>Y</i>) is kristallijn) en een som van operatoren die nul is, met de lineaire Frobenius <code>linearFrob</code>. De voorwaarde is dezelfde congruentierelatie als in uitspraak 1, nu bij een plaats <i>A</i> boven <i>p</i> en voor de <i>p</i>-adische representatie zelf. De bron schrijft dat de relatie &lsquo;door cyclusklassen&rsquo; in de literatuur loopt en dat hier de relatie op punten direct naar de operatoren wordt gebracht (de kop). Het woord <i>kristallijn</i> komt ook voor in de New-bestanden over &lsquo;kristallijne verliezen&rsquo; (" + LL("l4-2.html", "les 4.2") + "), bijvoorbeeld in " + lnk("src/New/Lift/SparseThickLetters.lean", stl) + " (<code>IsCrystalline.linearFrob_eq_one</code>); hoe ze daar gebruikt worden, heb ik niet gevolgd.",
            "The conclusion has two parts: <code>IsCrystalline ρ</code> (the Galois representation ρ on <i>V</i><sup><i>n</i></sup>(<i>Y</i>) is crystalline) and a sum of operators that is zero, with the linear Frobenius <code>linearFrob</code>. The hypothesis is the same congruence relation as in statement 1, now at a place <i>A</i> above <i>p</i> and for the <i>p</i>-adic representation itself. The source writes that in the literature the relation goes 'through cycle classes' and that here the relation on points is brought directly to the operators (the header). The word <i>crystalline</i> also occurs in the New files about 'crystalline losses' (" + LL("l4-2.html", "lesson 4.2") + "), for example in " + lnk("src/New/Lift/SparseThickLetters.lean", stl) + " (<code>IsCrystalline.linearFrob_eq_one</code>); how they are used there I did not follow.")
        + P("<b>Uitspraak 4: Hodge-Tate-gewichten.</b>", "<b>Statement 4: Hodge-Tate weights.</b>")
        + pre(HV, hv_a, hv_b, "Hodge–Tate map from Hodge cohomology", nl="<code>exists_hasHodgeTateWeight</code>", en="<code>exists_hasHodgeTateWeight</code>")
        + P("Een klasse <i>x</i> in de Hodge-cohomologie (differentiaalvormen) levert een vector <i>v</i> in ℂ<sub><i>p</i></sub> ⊗ <i>V</i><sup><i>q</i>+<i>h</i></sup>(<i>Y</i>) van Hodge-Tate-gewicht <i>h</i>; dit is de &lsquo;ontbonden&rsquo; beschrijving van <i>V</i> uit " + LL("l11-3.html", "11.3") + ". Wat het gewicht <i>h</i> betekent, zegt het kleine bestand <code>GaloisWeight.lean</code>:",
            "A class <i>x</i> in Hodge cohomology (differential forms) gives a vector <i>v</i> in ℂ<sub><i>p</i></sub> ⊗ <i>V</i><sup><i>q</i>+<i>h</i></sup>(<i>Y</i>) of Hodge-Tate weight <i>h</i>; this is the 'decomposed' description of <i>V</i> from " + LL("l11-3.html", "11.3") + ". What the weight <i>h</i> means is said by the small file <code>GaloisWeight.lean</code>:")
        + pre(GW, gw_a, gw_b, "same image under `restrictToPairs`", nl="<code>hodgeTateMap_galois_twist</code>", en="<code>hodgeTateMap_galois_twist</code>")
        + P("In woorden: een element <i>g</i> van de Galoisgroep werkt op het deel van graad <i>h</i> door vermenigvuldigen met <i>t</i><sup><i>h</i></sup>, waar <i>t</i> = χ(<i>g</i><sup>−1</sup>) en χ het <b>cyclotomische karakter</b> is (de kop van het bestand: &lsquo;Galois acts on Hodge-Tate images of degree <i>h</i> through a cyclotomic power&rsquo;). Het kleinste voorbeeld, voor <i>p</i> = 5 modulo 25 (standaard: Frob<sub><i>q</i></sub> werkt op de 25-ste eenheidswortels door <i>x</i> ↦ <i>x</i><sup><i>q</i></sup>, dus χ(Frob<sub><i>q</i></sub>) = <i>q</i>; de conventie van de bron met <i>g</i><sup>−1</sup> heb ik niet nagezocht):",
            "In words: an element <i>g</i> of the Galois group acts on the part of degree <i>h</i> by multiplication by <i>t</i><sup><i>h</i></sup>, where <i>t</i> = χ(<i>g</i><sup>−1</sup>) and χ is the <b>cyclotomic character</b> (the header of the file: 'Galois acts on Hodge-Tate images of degree <i>h</i> through a cyclotomic power'). The smallest example, for <i>p</i> = 5 modulo 25 (standard: Frob<sub><i>q</i></sub> acts on the 25th roots of unity by <i>x</i> ↦ <i>x</i><sup><i>q</i></sup>, so χ(Frob<sub><i>q</i></sub>) = <i>q</i>; I did not look up the source's convention with <i>g</i><sup>−1</sup>):")
        + tab(["<i>q</i>", "χ(Frob<sub><i>q</i></sub>) = <i>q</i> mod 25", N("<i>t</i> = <i>q</i><sup>−1</sup> mod 25 (gewicht 1)", "<i>t</i> = <i>q</i><sup>−1</sup> mod 25 (weight 1)"), N("<i>t</i><sup>2</sup> mod 25 (gewicht 2)", "<i>t</i><sup>2</sup> mod 25 (weight 2)")],
              [[str(q_), str(c), str(t), str(t2)] for (q_, c, t, t2) in cyc])
        + P("De rij voor gewicht 0 is overal 1; voor een kromme komen de gewichten 0 en 1 voor, dus <i>V</i> ⊗ ℂ<sub><i>p</i></sub> is een som van een stuk waarop Galois triviaal werkt en een stuk waarop Galois door χ werkt. Dat is het &lsquo;Hodge-Tate-ontbinden&rsquo; van <i>V</i>. Controle: <i>t</i>·<i>q</i> ≡ 1 modulo 25 voor alle rijen (zelf nagerekend).",
            "The row for weight 0 is 1 everywhere; for a curve the weights 0 and 1 occur, so <i>V</i> ⊗ ℂ<sub><i>p</i></sub> is a sum of a piece on which Galois acts trivially and a piece on which Galois acts through χ. That is the 'Hodge-Tate decomposition' of <i>V</i>. Check: <i>t</i>·<i>q</i> ≡ 1 modulo 25 for all rows (recomputed by me).")
        + src("Gelezen: de docstrings van <code>exists_hasHodgeTateWeight</code> (" + lnk(HV, hv_a, hv_b) + ") en <code>hodgeTateMap_galois_twist</code> (" + lnk(GW, gw_a, gw_b) + ") en de kop van <code>GaloisWeight.lean</code> (" + lnk(GW, 3, 6) + "). Het bewijs van <code>hodgeTateMap_galois_twist</code> is 25 regels tactieken; ik heb het niet gevolgd. De tweede wordt binnen de map door <code>HodgeTateVectors.lean</code> aangeroepen (regel " + str(gt_inside) + "). Of de &lsquo;gewichten 0 en 1 voor een kromme&rsquo; precies met de conventie van de bron overeenkomen, heb ik niet nagezocht.",
              "Read: the docstrings of <code>exists_hasHodgeTateWeight</code> (" + lnk(HV, hv_a, hv_b) + ") and <code>hodgeTateMap_galois_twist</code> (" + lnk(GW, gw_a, gw_b) + ") and the header of <code>GaloisWeight.lean</code> (" + lnk(GW, 3, 6) + "). The proof of <code>hodgeTateMap_galois_twist</code> is 25 lines of tactics; I did not follow it. The second is called inside the folder by <code>HodgeTateVectors.lean</code> (line " + str(gt_inside) + "). Whether 'weights 0 and 1 for a curve' matches the source's convention exactly I did not look up."))
    b += subject(3, "Het kleinste voorbeeld: <i>F</i>² − <i>a</i><sub><i>p</i></sub><i>F</i> + <i>p</i> = 0 op punten", "The smallest example: <i>F</i>² − <i>a</i><sub><i>p</i></sub><i>F</i> + <i>p</i> = 0 on points",
        P("De congruentierelatie zegt: wat op punten van de speciale vezel geldt, geldt op de cohomologie. Het speelgoed is het geval van een kromme <i>E</i> over 𝔽<sub><i>p</i></sub> met de Frobenius-afbeelding φ(<i>x</i>, <i>y</i>) = (<i>x</i><sup><i>p</i></sup>, <i>y</i><sup><i>p</i></sup>). Op de <b>punten</b> van <i>E</i> (met de optelling van punten op een kromme, de &lsquo;groepswet&rsquo;) geldt de relatie",
          "The congruence relation says: what holds on points of the special fibre holds on cohomology. The toy is the case of a curve <i>E</i> over 𝔽<sub><i>p</i></sub> with the Frobenius map φ(<i>x</i>, <i>y</i>) = (<i>x</i><sup><i>p</i></sup>, <i>y</i><sup><i>p</i></sup>). On the <b>points</b> of <i>E</i> (with the addition of points on a curve, the 'group law') the relation holds")
        + P("φ²(<i>P</i>) − <i>a</i><sub><i>p</i></sub> φ(<i>P</i>) + <i>p</i>·<i>P</i> = <i>O</i> voor elk punt <i>P</i>, met <i>a</i><sub><i>p</i></sub> = <i>p</i> + 1 − #<i>E</i>(𝔽<sub><i>p</i></sub>) en <i>O</i> het nulpunt van de optelling.",
            "φ²(<i>P</i>) − <i>a</i><sub><i>p</i></sub> φ(<i>P</i>) + <i>p</i>·<i>P</i> = <i>O</i> for every point <i>P</i>, with <i>a</i><sub><i>p</i></sub> = <i>p</i> + 1 − #<i>E</i>(𝔽<sub><i>p</i></sub>) and <i>O</i> the zero of the addition.", "caption")
        + P("Dezelfde coëfficiënten <i>x</i>² − <i>a</i><sub><i>p</i></sub><i>x</i> + <i>p</i> als in 11.3: wat op punten geldt, is de karakteristieke relatie die de cohomologie ook ziet. Ik heb de groepswet zelf geïmplementeerd en de relatie gecontroleerd op <b>alle</b> punten van <i>E</i>(𝔽<sub><i>p</i><sup>2</sup></sub>), en voor <i>p</i> = 5 en 7 ook op alle punten van <i>E</i>(𝔽<sub><i>p</i><sup>3</sup></sub>) (waar φ² niet de identiteit is). Dan met een ander getal in plaats van <i>a</i><sub><i>p</i></sub>:",
            "The same coefficients <i>x</i>² − <i>a</i><sub><i>p</i></sub><i>x</i> + <i>p</i> as in 11.3: what holds on points is the characteristic relation that the cohomology also sees. I implemented the group law myself and checked the relation on <b>all</b> points of <i>E</i>(𝔽<sub><i>p</i><sup>2</sup></sub>), and for <i>p</i> = 5 and 7 also on all points of <i>E</i>(𝔽<sub><i>p</i><sup>3</sup></sub>) (where φ² is not the identity). Then with another number in place of <i>a</i><sub><i>p</i></sub>:")
        + tab([N("kromme", "curve"), "<i>a</i><sub><i>p</i></sub>", N("punten van <i>E</i>(𝔽<sub><i>p</i><sup>2</sup></sub>)", "points of <i>E</i>(𝔽<sub><i>p</i><sup>2</sup></sub>)"), N("punten waar de relatie faalt met <i>a</i><sub><i>p</i></sub>", "points where the relation fails with <i>a</i><sub><i>p</i></sub>"), N("falen met <i>a</i><sub><i>p</i></sub> + 1", "fail with <i>a</i><sub><i>p</i></sub> + 1")],
              [["<i>p</i> = %d, " % p + ab(a, b), str(ap).replace("-", "−"), str(n2), str(b0), str(b1)] for (p, a, b, ap, n2, b0, b1) in rel_rows])
        + P("Met <i>a</i><sub><i>p</i></sub> + 1 faalt de relatie in deze zes gevallen op alle punten behalve <i>O</i>: de coëfficiënten van het polynoom liggen dus vast. Probeer het zelf; de widget kiest <i>p</i>, <i>a</i> en <i>b</i> en probeert vijf waarden van het getal rond <i>a</i><sub><i>p</i></sub>. In de 380 gevallen die ik zo met Node en Python testte (95 krommen, elk met vier andere waarden) faalde de relatie steeds op minstens 80 procent van de punten; bij ±2 zijn er soms enkele punten die toch voldoen.",
            "With <i>a</i><sub><i>p</i></sub> + 1 the relation fails in these six cases at all points except <i>O</i>: so the coefficients of the polynomial are pinned down. Try it yourself; the widget picks <i>p</i>, <i>a</i> and <i>b</i> and tries five values of the number around <i>a</i><sub><i>p</i></sub>. In the 380 cases that I tested this way with Node and Python (95 curves, four other values each) the relation always failed at at least 80 per cent of the points; for ±2 there are sometimes a few points that satisfy it anyway.")
        + """<div class="figure"><div class="controls">
<label>p <select id="frp" onchange="fr()"><option>5</option><option selected>7</option><option>11</option><option>13</option><option>17</option><option>19</option><option>23</option></select></label>
<label>a <input id="fra" type="number" value="1" min="-30" max="30" style="width:4.5em" oninput="fr()"></label>
<label>b <input id="frb" type="number" value="1" min="-30" max="30" style="width:4.5em" oninput="fr()"></label>
<span class="caption">y² = x³ + ax + b over F<sub>p</sub>; φ(x, y) = (x<sup>p</sup>, y<sup>p</sup>)</span></div>
<div id="frout"></div></div>"""
        + src("Het speelgoed staat niet in de bron; de bron werkt algemeen, met tests en periodenringen, en bewijst de relatie voor cohomologie, niet voor punten van een kromme. Ik zeg alleen: dit is de smalste, nu op te schrijven versie van wat de uitspraak doet. Alles in de tabel (punten, de gelijkheid voor <i>a</i><sub><i>p</i></sub> en het falen voor <i>a</i><sub><i>p</i></sub> + 1) is door mij met brute force berekend; de widget (𝔽<sub><i>p</i><sup>2</sup></sub>) is met Node tegen Python vergeleken. Dat de relatie voor elke kromme geldt is standaard (Hasse; Cayley-Hamilton voor Frobenius op de Tate-module), niet iets wat ik bewijs.",
              "The toy is not in the source; the source works in general, with tests and period rings, and proves the relation for cohomology, not for points of a curve. I only say: this is the narrowest version I can write down of what the statement does. Everything in the table (points, the equality for <i>a</i><sub><i>p</i></sub> and the failure for <i>a</i><sub><i>p</i></sub> + 1) was computed by brute force by me; the widget (𝔽<sub><i>p</i><sup>2</sup></sub>) was compared with Python using Node. That the relation holds for every curve is standard (Hasse; Cayley-Hamilton for Frobenius on the Tate module), not something I prove."))
    # ---------------- 4
    ga = lambda nm: names_used[nm]
    hcr_line = find(GR, "have hcr [PadicPlaceEmbedding E A ℓ] i := (isCrystalline_and_linearFrob_rel E hR i")
    assert hcr_line == 250
    gdoc_a = find(GR, "/-- For a model of neat level over a localisation of O_E where safe primes survive")
    gdoc_b = find(GR, "Eichler-Shimura. -/")
    chain_txt = " › ".join("<code>%s</code>" % m.split(".")[-1] for m in ch)
    b += subject(4, "Waar het bewijs ze aanroept", "Where the proof calls them",
        P("Een zoekopdracht op naam in de 770 bestanden buiten de map geeft voor de vijf uitspraken uit sectie 1 en 2 hetzelfde bestand: <code>Lib/Cohomology/PointClass/GaloisRep.lean</code>. De regels (zelf gevonden): <code>isCrystalline_and_linearFrob_rel</code> op " + ", ".join(str(i) for i in ga("isCrystalline_and_linearFrob_rel")) + ", <code>galoisAction_eq_one_of_inertia</code> op " + str(ga("galoisAction_eq_one_of_inertia")[0]) + ", <code>exists_hasHodgeTateWeight</code> op " + str(ga("exists_hasHodgeTateWeight")[0]) + ", <code>congruence_relation</code> op " + str(ga("congruence_relation")[0]) + " en <code>continuous_galoisAction</code> op " + ", ".join(str(i) for i in ga("continuous_galoisAction")) + ". De lemma waarin ze staan is <code>Model.exists_galois_rep</code>; zo staat het in de docstring:",
          "A search by name in the 770 files outside the folder gives the same file for the five statements of sections 1 and 2: <code>Lib/Cohomology/PointClass/GaloisRep.lean</code>. The lines (found by me): <code>isCrystalline_and_linearFrob_rel</code> at " + ", ".join(str(i) for i in ga("isCrystalline_and_linearFrob_rel")) + ", <code>galoisAction_eq_one_of_inertia</code> at " + str(ga("galoisAction_eq_one_of_inertia")[0]) + ", <code>exists_hasHodgeTateWeight</code> at " + str(ga("exists_hasHodgeTateWeight")[0]) + ", <code>congruence_relation</code> at " + str(ga("congruence_relation")[0]) + " and <code>continuous_galoisAction</code> at " + ", ".join(str(i) for i in ga("continuous_galoisAction")) + ". The lemma they sit in is <code>Model.exists_galois_rep</code>; this is its docstring:")
        + pre(GR, gdoc_a, gdoc_b, "Eichler-Shimura", nl="de docstring van <code>Model.exists_galois_rep</code>", en="the docstring of <code>Model.exists_galois_rep</code>")
        + P("Lees: voor een <i>model</i> (een meetkundig object van een bepaald &lsquo;nette&rsquo; niveau, gebouwd uit de Shimura-variëteiten van " + LL("l4-4.html", "les 4.4") + ") bestaat er een continue representatie ρ van de Galoisgroep, die bij elke &lsquo;veilige&rsquo; plaats <i>w</i> voldoet aan een <code>SphericalClause</code> (de Hecke-polynoom is de karakteristieke polynoom van Frobenius, voor <i>w</i> ∤ ℓ) en waarvan de gewichten &lsquo;springen&rsquo; waar de vorm voorkomt. De bron noemt het bekend (kop: &lsquo;Galois representation cut out of cohomology by a Hecke eigensystem; Eichler-Shimura&rsquo;). De namen van de vier uitspraken staan in het bewijs: kristallijn (regel " + str(hcr_line) + "), traagheid (regel " + str(ga("galoisAction_eq_one_of_inertia")[0]) + "), Hodge-Tate-gewichten (regel " + str(ga("exists_hasHodgeTateWeight")[0]) + ") en de congruentierelatie (regel " + str(ga("congruence_relation")[0]) + "). Aan de namen en de docstring lees ik: kristallijn en traagheid voor de kwaliteit van ρ, de gewichten voor de &lsquo;sprongen&rsquo;, de congruentierelatie voor de Hecke-polynoom; het bewijs zelf (ongeveer zestig regels tactieken) heb ik niet gevolgd. De eerste aanroep:",
            "Read: for a <i>model</i> (a geometric object of a certain 'neat' level, built from the Shimura varieties of " + LL("l4-4.html", "lesson 4.4") + ") there is a continuous representation ρ of the Galois group that satisfies a <code>SphericalClause</code> at each 'safe' place <i>w</i> (the Hecke polynomial is the characteristic polynomial of Frobenius, for <i>w</i> ∤ ℓ) and whose weights 'jump' where the form occurs. The source calls it known (header: 'Galois representation cut out of cohomology by a Hecke eigensystem; Eichler-Shimura'). The names of the four statements occur in the proof: crystalline (line " + str(hcr_line) + "), inertia (line " + str(ga("galoisAction_eq_one_of_inertia")[0]) + "), Hodge-Tate weights (line " + str(ga("exists_hasHodgeTateWeight")[0]) + ") and the congruence relation (line " + str(ga("congruence_relation")[0]) + "). From the names and the docstring I read: crystalline and inertia for the quality of ρ, the weights for the 'jumps', the congruence relation for the Hecke polynomial; I did not follow the proof itself (about sixty lines of tactics). The first call:")
        + pre(GR, hcr_line, hcr_line + 1, "isCrystalline_and_linearFrob_rel", nl="<code>hcr</code>, die kristallijniteit in de rest van het bewijs aanlevert", en="<code>hcr</code>, which supplies crystallinity in the rest of the proof")
        + P("<b>De keten vanaf de top.</b> Met een breedte-eerst zoekopdracht op de <code>import</code>-regels (mijn eigen script over alle 794 bestanden onder <code>src/</code>) is de kortste importketen van <code>New.Main</code> naar een bestand van de map:",
            "<b>The chain from the top.</b> With a breadth-first search over the <code>import</code> lines (my own script over all 794 files under <code>src/</code>) the shortest import chain from <code>New.Main</code> to a file of the folder is:")
        + '<p class="caption">' + chain_txt + "</p>"
        + P("Dus: <code>New.Main</code> › <code>LongForms</code> › <code>FitTwistsExist</code> (de twists van " + LL("l4-1.html", "les 4.1") + ", stelling C: " + LL("l3-8.html", "3.8") + ", " + LL("l7-2.html", "7.2") + ") › … › <code>AvatarCompatibility</code> en <code>SeedRepresentation</code> (de Galois-representaties van " + LL("l4-4.html", "les 4.4") + ") › <code>GaloisRep</code> (de lemma hierboven) › <code>HodgeTateVectors</code>. Alle 24 bestanden van de map zijn vanuit <code>New.Main</code> door imports bereikbaar (mijn telling), maar slechts negen bestanden van de map worden rechtstreeks door een bestand erbuiten geïmporteerd:",
            "So: <code>New.Main</code> › <code>LongForms</code> › <code>FitTwistsExist</code> (the twists of " + LL("l4-1.html", "lesson 4.1") + ", theorem C: " + LL("l3-8.html", "3.8") + ", " + LL("l7-2.html", "7.2") + ") › … › <code>AvatarCompatibility</code> and <code>SeedRepresentation</code> (the Galois representations of " + LL("l4-4.html", "lesson 4.4") + ") › <code>GaloisRep</code> (the lemma above) › <code>HodgeTateVectors</code>. All 24 files of the folder are reachable from <code>New.Main</code> by imports (my count), but only nine files of the folder are imported directly by a file outside it:")
        + tab([N("bestand van de map", "file of the folder"), N("geïmporteerd door (buiten de map)", "imported by (outside the folder)")],
              [["<code>%s</code>" % m.split("Lib.PadicComparison.")[1], ", ".join("<code>%s</code>" % x.replace("Lib.", "", 1) for x in o)] for m, o in sorted(outside.items())])
        + P("De rest van de map (onder andere <code>CrystallineCohomology</code>, waar de uitspraken 1 tot 3 staan) bereikt de rest van het bewijs alleen via die negen en via de importketens binnen de map: <code>GaloisRep</code> importeert <code>HodgeTateVectors</code>, en dat importeert <code>CrystallineCohomology</code> (mijn zoekopdracht). De map hangt dus aan de keten van " + LL("l4-4.html", "les 4.4") + " via <code>GaloisRep</code>; ze is ook vanuit <code>New.Endgame.ShortAndEnough</code> bereikbaar (volgens mijn zoekopdracht via <code>RowVolume</code> › … › <code>GaloisRep</code>), maar dat is een importpad en geen bewijs van gebruik.",
            "The rest of the folder (among others <code>CrystallineCohomology</code>, where statements 1 to 3 are) reaches the rest of the proof only through those nine and through the import chains inside the folder: <code>GaloisRep</code> imports <code>HodgeTateVectors</code>, and that imports <code>CrystallineCohomology</code> (my search). So the folder hangs on the chain of " + LL("l4-4.html", "lesson 4.4") + " through <code>GaloisRep</code>; it is also reachable from <code>New.Endgame.ShortAndEnough</code> (by my search through <code>RowVolume</code> › … › <code>GaloisRep</code>), but that is an import path and no proof of use.")
        + src("Dit is een tekstzoekopdracht, geen Lean-analyse: een gebruik via <code>simp</code>-verzamelingen, instanties of notatie mis ik, en een import is geen gebruik. Dat ik &lsquo;niets anders vond&rsquo; betekent niet dat niets anders de uitspraken gebruikt. Ik heb geen ander bestand van <code>Lib/Cohomology</code> gelezen dan de koppen en de aangehaalde regels van <code>GaloisRep.lean</code>.",
              "This is a text search, not a Lean analysis: a use through <code>simp</code> sets, instances or notation I miss, and an import is not use. That I 'found nothing else' does not mean nothing else uses the statements. I read no file of <code>Lib/Cohomology</code> other than the headers and the quoted lines of <code>GaloisRep.lean</code>."))
    # ---------------- 5
    pd_a = find(PC + "Crystalline/CrystallineTests.lean", "/-- The ideal 𝔡(S) of the elements x of S such that n! divides x^n for every n. -/")
    pm_a = find(PC + "Crystalline/TestGenericFibre.lean", "/-- If S is p-torsion-free and p-adically complete, then p lies in the ideal 𝔡(S) of the x such")
    pm_b = find(PC + "Crystalline/TestGenericFibre.lean", "lemma IsCompleteTorsionFree.p_mem_pdIdeal")
    pm_c = find(PC + "Crystalline/TestGenericFibre.lean", "(pow_dvd_pow _ (padicValNat_factorial_le p n))")
    b += subject(5, "Het binnenwerk, en een gedeelde macht", "The inner workings, and a divided power",
        P("Wat de map doet om de uitspraken van sectie 1 tot 4 te bewijzen, is uit de koppen af te lezen (ik volgde geen bewijs). De bouwstenen, elk in een submap van " + LL("l11-3.html", "11.3") + ":",
          "What the folder does to prove the statements of sections 1 to 4 can be read off the headers (I followed no proof). The building blocks, each in a subfolder from " + LL("l11-3.html", "11.3") + ":")
        + tab([N("submap", "subfolder"), N("rol, volgens de koppen", "role, according to the headers")],
              [["<code>Duality</code>", N("vergelijk twee theorieën op producten van P¹ met een diagonaalkern; verplaats de kernklasse één coördinaat tegelijk (<code>MovingKernel</code>)", "compare two theories on products of P¹ with a diagonal kernel; move the kernel class one coordinate at a time (<code>MovingKernel</code>)")],
               ["<code>Descent</code>", N("bijna-acycliciteit voor perfecte algebra's en afdaling langs v-overdekkingen: één test dekt alle punten (<code>TestCover</code>); volg een klasse via Zorn tot een valuatiering (<code>VDescent</code>)", "almost acyclicity for perfect algebras and descent along v-covers: one test covers all points (<code>TestCover</code>); follow a class by Zorn to a valuation ring (<code>VDescent</code>)")],
               ["<code>Primitive</code>", N("de primitieve vergelijking modulo <i>p</i> en het optillen naar periodencoëfficiënten (<code>PrimitivePeriods</code>)", "the primitive comparison modulo <i>p</i> and its lift to period coefficients (<code>PrimitivePeriods</code>)")],
               ["<code>ToricTower</code>, <code>Crystalline</code>", N("lokaal op kaarten die étale zijn over een torus, één coördinaat tegelijk; Wang-rijtjes in plaats van het Koszul-complex; het Poincaré-lemma voor gedeelde machten", "locally on charts étale over a torus, one coordinate at a time; Wang sequences instead of the Koszul complex; the Poincaré lemma for divided powers")],
               ["<code>Completion</code>", N("afgeleide volledigheid: een rij is volledig als <i>x</i><sub><i>n</i></sub> − <i>a</i><i>x</i><sub><i>n</i>+1</sub> bijectief is", "derived completeness: a module is complete if <i>x</i><sub><i>n</i></sub> − <i>a</i><i>x</i><sub><i>n</i>+1</sub> is bijective on sequences")]])
        + P("Eén stukje daarvan kun je zelf narekenen: de <b>gedeelde machten</b>. De kristallijne kant werkt met ringen modulo het ideaal 𝔡(<i>S</i>) van de elementen <i>x</i> waarvoor <i>n</i>! een deler is van <i>x</i><sup><i>n</i></sup> voor elke <i>n</i> (de gedeelde-machtenstructuur: je mag <i>x</i><sup><i>n</i></sup>/<i>n</i>! delen). Zo staat de definitie en het eerste lemma erover in de bron:",
            "One piece of it you can recompute yourself: <b>divided powers</b>. The crystalline side works with rings modulo the ideal 𝔡(<i>S</i>) of the elements <i>x</i> for which <i>n</i>! divides <i>x</i><sup><i>n</i></sup> for every <i>n</i> (the divided power structure: you may divide <i>x</i><sup><i>n</i></sup>/<i>n</i>!). This is the definition and the first lemma about it in the source:")
        + pre(PC + "Crystalline/CrystallineTests.lean", pd_a, pd_a, "The ideal 𝔡(S)", nl="de definitie <code>pdIdeal</code> (de regel erna is het bewijs dat het een ideaal is)", en="the definition <code>pdIdeal</code> (the line after it proves that it is an ideal)")
        + pre(PC + "Crystalline/TestGenericFibre.lean", pm_a, pm_b, "p_mem_pdIdeal", nl="<code>IsCompleteTorsionFree.p_mem_pdIdeal</code>", en="<code>IsCompleteTorsionFree.p_mem_pdIdeal</code>")
        + P("Lees: in een ring <i>S</i> zonder <i>p</i>-torsie en <i>p</i>-adisch volledig (dus elk getal dat niet door <i>p</i> deelbaar is, is daar een eenheid) ligt <i>p</i> zelf in het ideaal. Het bewijs, zoals ik het lees, splitst <i>n</i>! in een macht <i>p</i><sup><i>v</i></sup> maal een eenheid (<code>ordProj_mul_ordCompl_eq_self</code>) en sluit af met <code>pow_dvd_pow _ (padicValNat_factorial_le p n)</code> (regel " + str(pm_c) + "): <i>p</i><sup><i>v</i></sup> deelt <i>p</i><sup><i>n</i></sup> omdat <i>v</i> ≤ <i>n</i>. Dat de Mathlib-lemma <code>padicValNat_factorial_le</code> precies dat zegt, heb ik niet nagezocht; zij is wat ik uit de naam lees.",
            "Read: in a ring <i>S</i> without <i>p</i>-torsion and <i>p</i>-adically complete (so every number not divisible by <i>p</i> is a unit there) <i>p</i> itself lies in the ideal. The proof, as I read it, splits <i>n</i>! into a power <i>p</i><sup><i>v</i></sup> times a unit (<code>ordProj_mul_ordCompl_eq_self</code>) and closes with <code>pow_dvd_pow _ (padicValNat_factorial_le p n)</code> (line " + str(pm_c) + "): <i>p</i><sup><i>v</i></sup> divides <i>p</i><sup><i>n</i></sup> because <i>v</i> ≤ <i>n</i>. That the Mathlib lemma <code>padicValNat_factorial_le</code> says exactly that I did not look up; it is what I read from its name.")
        + P("<b>De rekening.</b> Voor <i>p</i> = 3 en <i>n</i> = 0 tot 12: de macht van 3 in <i>n</i>! is <i>v</i> = ⌊<i>n</i>/3⌋ + ⌊<i>n</i>/9⌋ + …, en 3<sup><i>n</i></sup>/<i>n</i>! heeft dus grootte <i>n</i> − <i>v</i> ≥ 0:",
            "<b>The calculation.</b> For <i>p</i> = 3 and <i>n</i> = 0 to 12: the power of 3 in <i>n</i>! is <i>v</i> = ⌊<i>n</i>/3⌋ + ⌊<i>n</i>/9⌋ + …, and 3<sup><i>n</i></sup>/<i>n</i>! therefore has size <i>n</i> − <i>v</i> ≥ 0:")
        + tab(["<i>n</i>"] + [str(x[0]) for x in p3], [["<i>v</i><sub>3</sub>(<i>n</i>!)"] + [str(x[1]) for x in p3], ["<i>n</i> − <i>v</i><sub>3</sub>(<i>n</i>!)"] + [str(x[2]) for x in p3]])
        + P("Ik heb <i>v</i><sub><i>p</i></sub>(<i>n</i>!) ≤ <i>n</i> gecontroleerd voor <i>p</i> = 2, 3, 5, 7, 11, 13 en alle <i>n</i> ≤ 300 (en de scherpere grens <i>v</i> ≤ (<i>n</i> − 1)/(<i>p</i> − 1)). Dat <i>p</i><sup><i>n</i></sup>/<i>n</i>! een <i>p</i>-adisch geheel getal is geldt dus ook voor <i>p</i> = 2. Iets anders is of de reeks Σ <i>p</i><sup><i>n</i></sup>/<i>n</i>! (de exponentiële functie in <i>p</i>) <i>p</i>-adisch convergeert; dat staat niet in de bron, maar het laat zien waarom &lsquo;deelbaar door <i>n</i>!&rsquo; een eigen eis is:",
            "I checked <i>v</i><sub><i>p</i></sub>(<i>n</i>!) ≤ <i>n</i> for <i>p</i> = 2, 3, 5, 7, 11, 13 and all <i>n</i> ≤ 300 (and the sharper bound <i>v</i> ≤ (<i>n</i> − 1)/(<i>p</i> − 1)). That <i>p</i><sup><i>n</i></sup>/<i>n</i>! is a <i>p</i>-adic integer therefore also holds for <i>p</i> = 2. Something else is whether the series Σ <i>p</i><sup><i>n</i></sup>/<i>n</i>! (the exponential at <i>p</i>) converges <i>p</i>-adically; that is not in the source, but it shows why 'divisible by <i>n</i>!' is a requirement of its own:")
        + tab([N("reeks", "series"), N("deelsom Σ<sub><i>n</i>&lt;<i>N</i></sub>", "partial sum Σ<sub><i>n</i>&lt;<i>N</i></sub>"), N("uitkomst (mijn berekening)", "result (my computation)")],
              [["Σ 3<sup><i>n</i></sup>/<i>n</i>! modulo 3<sup>8</sup>", "<i>N</i> = " + ", ".join(str(k) for k in e3n), ", ".join(str(e3[k]) for k in e3n) + N(". Vanaf <i>N</i> = %d verandert er niets meer (getest tot 60): convergent." % n03, ". From <i>N</i> = %d nothing changes any more (tested up to 60): convergent." % n03)],
               ["Σ 2<sup><i>n</i></sup>/<i>n</i>! modulo 8", N("<i>S</i>(<i>N</i>) → <i>S</i>(<i>N</i> + 1) voor <i>N</i> = 2, 4, 8, 16", "<i>S</i>(<i>N</i>) → <i>S</i>(<i>N</i> + 1) for <i>N</i> = 2, 4, 8, 16"), ", ".join("%d: %d → %d" % (k, a0, a1) for (k, a0, a1) in jumps[:4]) + N(". De term <i>n</i> = 2<sup><i>j</i></sup> heeft grootte 1 en is 2 modulo 4: de som blijft springen (getest <i>j</i> ≤ 7): <b>niet</b> convergent.", ". The term <i>n</i> = 2<sup><i>j</i></sup> has size 1 and is 2 modulo 4: the sum keeps jumping (tested <i>j</i> ≤ 7): <b>not</b> convergent.")],
               ["Σ 4<sup><i>n</i></sup>/<i>n</i>! modulo 2<sup>8</sup>", "<i>N</i> = " + ", ".join(str(k) for k in e4n), ", ".join(str(e4[k]) for k in e4n) + N(". Vanaf <i>N</i> = %d verandert er niets meer (getest tot 60): convergent." % n04, ". From <i>N</i> = %d nothing changes any more (tested up to 60): convergent." % n04)]])
        + P("De les: dat <i>p</i> in het ideaal 𝔡 ligt (gedeelde machten bestaan) is iets anders dan dat de exponentiële reeks in <i>p</i> convergeert; voor <i>p</i> = 2 geldt het eerste en niet het tweede. Het speelgoed zegt niets over hoe de bron de gedeelde machten in de kristallijne bouw gebruikt; hiervoor verwijs ik naar de kop van <code>CrystallineClasses.lean</code> (&lsquo;ringen modulo elementen met gedeelde machten&rsquo;). Of het ook zo in de bewijzen van de map voorkomt, heb ik niet gevolgd.",
            "The lesson: that <i>p</i> lies in the ideal 𝔡 (divided powers exist) is something other than that the exponential series at <i>p</i> converges; for <i>p</i> = 2 the first holds and the second does not. The toy says nothing about how the source uses divided powers in the crystalline construction; for that I refer to the header of <code>CrystallineClasses.lean</code> ('rings modulo elements with divided powers'). Whether it also occurs like this in the proofs of the folder I did not follow.")
        + src("Alle getallen van de twee tabellen heb ik in Python met exacte gehele getallen berekend (de termen <i>p</i><sup><i>n</i></sup>/<i>n</i>! modulo <i>p</i><sup><i>K</i></sup> als <i>p</i><sup><i>n</i>−<i>v</i></sup> maal de inverse eenheid). De regels van <code>pdIdeal</code> en <code>p_mem_pdIdeal</code> zijn letterlijk geknipt; het bewijs (regels " + str(pm_b) + " tot " + str(pm_c) + ") heb ik alleen op het eind gelezen. Wat de rol van dit ideaal in het grote bewijs is, heb ik niet gevolgd.",
              "I computed all numbers of the two tables in Python with exact integers (the terms <i>p</i><sup><i>n</i></sup>/<i>n</i>! modulo <i>p</i><sup><i>K</i></sup> as <i>p</i><sup><i>n</i>−<i>v</i></sup> times the inverse unit). The lines of <code>pdIdeal</code> and <code>p_mem_pdIdeal</code> are quoted verbatim; I read the proof (lines " + str(pm_b) + " to " + str(pm_c) + ") only at its end. What the role of this ideal is in the big proof I did not follow."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Wat zegt <code>galoisAction_eq_one_of_inertia</code> in gewone woorden?", "What does <code>galoisAction_eq_one_of_inertia</code> say in plain words?", "c",
         [("dat de Galoisgroep triviaal is", "that the Galois group is trivial"), ("dat <i>p</i> = ℓ", "that <i>p</i> = ℓ"), ("dat de traagheidsgroep bij goede reductie en ℓ ≠ <i>p</i> triviaal werkt op de cohomologie (onvertakt)", "that the inertia group acts trivially on the cohomology, with good reduction and ℓ ≠ <i>p</i> (unramified)")]),
        ("In welk bestand buiten de map vond mijn zoekopdracht de aanroepen van <code>isCrystalline_and_linearFrob_rel</code>?", "In which file outside the folder did my search find the calls of <code>isCrystalline_and_linearFrob_rel</code>?", "b",
         [("<code>New/Main.lean</code>", "<code>New/Main.lean</code>"), ("<code>Lib/Cohomology/PointClass/GaloisRep.lean</code>", "<code>Lib/Cohomology/PointClass/GaloisRep.lean</code>"), ("in geen enkel bestand", "in no file")]),
        ("Wat gebeurt er in het speelgoed met <i>F</i>² − <i>aF</i> + <i>p</i> op de punten van <i>E</i>(𝔽<sub><i>p</i><sup>2</sup></sub>) als je <i>a</i><sub><i>p</i></sub> vervangt door <i>a</i><sub><i>p</i></sub> + 1?", "What happens in the toy to <i>F</i>² − <i>aF</i> + <i>p</i> on the points of <i>E</i>(𝔽<sub><i>p</i><sup>2</sup></sub>) when you replace <i>a</i><sub><i>p</i></sub> by <i>a</i><sub><i>p</i></sub> + 1?", "a",
         [("de relatie faalt op (in de tabel: alle behalve <i>O</i>) vrijwel alle punten", "the relation fails at (in the table: all except <i>O</i>) almost all points"), ("er verandert niets", "nothing changes"), ("de relatie geldt dan op de helft van de punten", "the relation then holds at half of the points")])]))
    js2 = """function fcMod(x,p){x=x%p;return x<0?x+p:x;}
function frPow(x,e,p){var r=1,b=fcMod(x,p);while(e>0){if(e&1)r=(r*b)%p;b=(b*b)%p;e=Math.floor(e/2);}return r;}
function frNonres(p){for(var n=2;n<p;n++){if(frPow(n,(p-1)/2,p)===p-1)return n;}return -1;}
function frCount1(p,a,b){var sq=[],i,y,x,r,n=1;for(i=0;i<p;i++)sq.push(0);for(y=0;y<p;y++)sq[(y*y)%p]++;
a=fcMod(a,p);b=fcMod(b,p);for(x=0;x<p;x++){r=fcMod(x*x*x+a*x+b,p);n+=sq[r];}return n;}
function frField(p){var nn=frNonres(p);
var F={p:p,nn:nn,
add:function(u,v){return [(u[0]+v[0])%p,(u[1]+v[1])%p];},
sub:function(u,v){return [fcMod(u[0]-v[0],p),fcMod(u[1]-v[1],p)];},
neg:function(u){return [fcMod(-u[0],p),fcMod(-u[1],p)];},
mul:function(u,v){return [(u[0]*v[0]+nn*u[1]*v[1])%p,(u[0]*v[1]+u[1]*v[0])%p];},
inv:function(u){var N0=fcMod(u[0]*u[0]-nn*u[1]*u[1],p),Ni=frPow(N0,p-2,p);return [(u[0]*Ni)%p,fcMod(-u[1]*Ni,p)];},
eq:function(u,v){return u[0]===v[0]&&u[1]===v[1];},
c:function(n){return [fcMod(n,p),0];}};
return F;}
function frCurve(p,a,b){var F=frField(p),A=F.c(a),B=F.c(b);
var C={F:F,A:A,B:B};
C.add=function(P,Q){if(P===null)return Q;if(Q===null)return P;var lam,x3,y3;
if(F.eq(P[0],Q[0])){if(F.eq(F.add(P[1],Q[1]),F.c(0)))return null;
lam=F.mul(F.add(F.mul(F.c(3),F.mul(P[0],P[0])),A),F.inv(F.mul(F.c(2),P[1])));}
else{lam=F.mul(F.sub(Q[1],P[1]),F.inv(F.sub(Q[0],P[0])));}
x3=F.sub(F.sub(F.mul(lam,lam),P[0]),Q[0]);y3=F.sub(F.mul(lam,F.sub(P[0],x3)),P[1]);return [x3,y3];};
C.neg=function(P){return P===null?null:[P[0],F.neg(P[1])];};
C.mulk=function(k,P){if(k<0)return C.mulk(-k,C.neg(P));var R=null,Bp=P;while(k>0){if(k&1)R=C.add(R,Bp);Bp=C.add(Bp,Bp);k=Math.floor(k/2);}return R;};
C.frob=function(P){return P===null?null:[[P[0][0],fcMod(-P[0][1],p)],[P[1][0],fcMod(-P[1][1],p)]];};
C.points=function(){var pts=[null],ys={},y0,y1,x0,x1,s,k,rhs,x,j,sq;
for(y0=0;y0<p;y0++)for(y1=0;y1<p;y1++){s=F.mul([y0,y1],[y0,y1]);k=s[0]+p*s[1];if(!ys[k])ys[k]=[];ys[k].push([y0,y1]);}
for(x0=0;x0<p;x0++)for(x1=0;x1<p;x1++){x=[x0,x1];rhs=F.add(F.add(F.mul(F.mul(x,x),x),F.mul(A,x)),B);k=rhs[0]+p*rhs[1];
if(ys[k])for(j=0;j<ys[k].length;j++)pts.push([x,ys[k][j]]);}
return pts;};
return C;}
function frViol(p,a,b,tr){var C=frCurve(p,a,b),pts=C.points(),bad=0,i,P,f1,f2,t;
for(i=0;i<pts.length;i++){P=pts[i];f1=C.frob(P);f2=C.frob(f1);t=C.add(C.add(f2,C.neg(C.mulk(tr,f1))),C.mulk(p,P));if(t!==null)bad++;}
return [pts.length,bad];}
function fr(){var p=parseInt(document.getElementById('frp').value,10),a=parseInt(document.getElementById('fra').value,10),b=parseInt(document.getElementById('frb').value,10),d,r,h;
function B(x,y){return '<span class="nl">'+x+'</span><span class="en">'+y+'</span>';}
if(isNaN(a))a=0;if(isNaN(b))b=0;
if(fcMod(4*a*a*a+27*b*b,p)===0){document.getElementById('frout').innerHTML='<p class="caption">'+B('Deze kromme is singulier modulo '+p+'. Kies andere a en b.','This curve is singular modulo '+p+'. Pick other a and b.')+'</p>';return;}
var ap=p+1-frCount1(p,a,b);
h='<p class="caption">'+B('a_p = ','a_p = ')+'<b>'+ap+'</b></p><table class="nice"><tr><th>'+B('getal t in F\\u00b2 \\u2212 tF + p','number t in F\\u00b2 \\u2212 tF + p')+'</th><th>'+B('punten van E(F_p\\u00b2)','points of E(F_p\\u00b2)')+'</th><th>'+B('punten waar de relatie faalt','points where the relation fails')+'</th></tr>';
for(d=-2;d<=2;d++){r=frViol(p,a,b,ap+d);h+='<tr'+(d===0?' style="font-weight:bold"':'')+'><td>t = a_p'+(d===0?'':(d>0?' + '+d:' \\u2212 '+(-d)))+' = '+(ap+d)+'</td><td>'+r[0]+'</td><td>'+r[1]+'</td></tr>';}
h+='</table><p class="caption">'+B('Alleen t = a_p laat de relatie op alle punten kloppen (de vetgedrukte rij); bij de andere waarden faalt ze op de meeste punten.','Only t = a_p makes the relation hold at all points (the bold row); for the other values it fails at most points.')+'</p>';
document.getElementById('frout').innerHTML=h;}
document.addEventListener('DOMContentLoaded',fr);"""
    L["l11-4"] = page("11.4", "l11-3.html", "l11-5.html",
        ("De hoofdstellingen en waar het bewijs ze aanroept", "The main statements and where the proof calls them"),
        ("Welke uitspraken van de map het bewijs aanroept (volgens een zoekopdracht op naam en de importgraaf), wat ze in gewone woorden zeggen, en het kleinste voorbeeld van de Frobenius-relatie op de punten van een kromme.",
         "Which statements of the folder the proof calls (according to a search by name and the import graph), what they say in plain words, and the smallest example of the Frobenius relation on the points of a curve."),
        b, js2,
        end=("Einde van blok 11", "End of block 11"),
        status=status("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Het bewijs waar dit bij hoort is een door Lean gecontroleerd beweerd bewijs, niet door referenten beoordeeld. Deze les is door AI geschreven op niveau C: alleen het idee. Ik heb de docstrings en koppen gelezen en de aanroepen in <code>GaloisRep.lean</code>, maar geen bewijs in de map gevolgd en geen artikel gelezen. De getallen (punten, relatie, gedeelde machten, de importgraaf) heb ik zelf berekend; de Lean-regels zijn letterlijk geknipt, hun uitleg is mijn lezing. Welke rol de map precies in de drie stellingen A, B en C speelt, heb ik niet gevolgd; ik zie alleen de importketen en de aanroepen op naam.",
                      "Not a proof of the Riemann hypothesis, and not checked by a human. The proof this belongs to is a Lean-checked claimed proof, not refereed. This lesson was written by AI at level C: the idea only. I read the docstrings and headers and the calls in <code>GaloisRep.lean</code>, but followed no proof in the folder and read no paper. I computed the numbers (points, the relation, divided powers, the import graph) myself; the Lean lines are quoted verbatim, their explanation is my reading. What role the folder exactly plays in the three theorems A, B and C I did not follow; I only see the import chain and the calls by name."))
    return L
