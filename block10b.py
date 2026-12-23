# -*- coding: utf-8 -*-
"""Block 10, lessons 10.3 and 10.4, at level C (the idea only).
10.3  GL_n over a finite field: Green and Shintani.  Source files read as text (pinned commit 72fead1): Lib/LocalGL/Green/
      (headers, the definitions of IsLabel, labelChar, labelIdem and the statements of the main lemmas), Lib/LocalGL/Shintani/
      (headers and the statements of shintani_lift_labelChar, DescendsTo.card_mul_classInner, isIrrChar_labelChar).
      No Lean proof was followed.
10.4  The local side: Iwahori, Tadic, Taylor-Wiles and the trace formula.  Source files read as text: Lib/LocalGL/Iwahori/
      HeckeCounts.lean, Lib/LocalGL/Tadic/ChainLemma.lean (headers and the two statements), Lib/LocalGL/TaylorWiles/
      AuxPlaceOperators.lean (header and the Higman statement), Lib/LocalGL/TraceFormula/ (headers only).
Own computations (all redone at every build, with asserts, in the body of build()):
  10.3: brute-force conjugacy classes of GL_2(F_q) for q = 2, 3, 5; the labels of degree 2 over F_q as polynomials and as Frobenius
  orbits of characters of F_{q^2}^x; the character table of GL_2(F_q) written from the standard formulas and checked (orthonormal,
  one per class, regular character, sum of squared degrees); cuspidality as vanishing of the means over the upper triangular
  matrices with fixed diagonal; the shares d^2/|G| of the characters in the regular representation against the bound of the
  source; Shintani norm classes for GL_2(F_4) over F_2 and GL_2(F_9) over F_3 (brute force) and the inner product identity for a
  class function supported on the non-trivial coset.
  10.4: the left K-cosets of K diag(p 1_j, 1) K counted as lattices (subspaces of F_p^N), against Gaussian binomials, and the
  Hecke polynomial of the trivial representation; the index of I_1 meet t I_1 t^-1 in I_1 for GL_2 modulo p^m; a test of the
  inequality and the string rule of the chain lemma on exponent vectors; primes q = 1 mod 3^v and the Higman constant c for
  permutation modules of C_9 and S_3 (integer lattice membership); the import graph of the pinned source (direct importers of
  Lib/LocalGL and reachability from New.Main). The two widgets were tested with Node against the same quantities in Python.
Nothing in the Lean source was built or compiled; no proof in it was followed."""
import cmath
import html
import io
import itertools
import math
import os
import random
import re
import collections
from fractions import Fraction

ROOT = os.environ.get("GRH_COMPACT", "F:/projects/gleaner-ext/src/grh-lean/grh-compact")


# ====================================================================== finite field F_{q^2}, GL_2(F_q): module level helpers
class F2(object):
    """F_{q^2} for a prime q. Elements are indices e = u + q*v meaning u + v*t with t^2 = a t + b (t^2 - a t - b irreducible,
    the first (a, b) in the order a = 0.., b = 1.. ). g = the smallest index of full multiplicative order."""

    def __init__(self, q):
        self.q = q
        found = None
        for a in range(q):
            for b in range(1, q):
                if all((x * x - a * x - b) % q for x in range(q)):
                    found = (a, b)
                    break
            if found:
                break
        self.a, self.b = found
        a, b = found
        n = q * q
        self.n = n

        def uv(e):
            return e % q, e // q

        def idx(u, v):
            return (u % q) + q * (v % q)
        self.idx = idx
        self.ADD = [[idx(uv(x)[0] + uv(y)[0], uv(x)[1] + uv(y)[1]) for y in range(n)] for x in range(n)]
        self.MUL = [[idx(uv(x)[0] * uv(y)[0] + b * uv(x)[1] * uv(y)[1],
                         uv(x)[0] * uv(y)[1] + uv(y)[0] * uv(x)[1] + a * uv(x)[1] * uv(y)[1]) for y in range(n)] for x in range(n)]
        self.NEG = [idx(-uv(x)[0], -uv(x)[1]) for x in range(n)]
        self.exps = None
        for g in range(2, n):
            p = [1]
            while True:
                nx = self.MUL[p[-1]][g]
                if nx == 1:
                    break
                p.append(nx)
            if len(p) == n - 1:
                self.gen = g
                self.exps = p
                break
        assert self.exps is not None
        self.dlog = {e: k for k, e in enumerate(self.exps)}
        m = n - 1
        self.INV = [0] + [self.exps[(-self.dlog[e]) % m] for e in range(1, n)]
        self.SIG = [0] + [self.exps[(self.dlog[e] * q) % m] for e in range(1, n)]        # Frobenius x -> x^q
        self.ELL = {}                                                                     # (t, D) -> a root z of z^2 - t z + D
        for t in range(q):
            for D in range(1, q):
                if all((x * x - t * x + D) % q for x in range(q)):
                    for z in range(q, n):
                        z2 = self.MUL[z][z]
                        if self.ADD[self.ADD[z2][self.NEG[self.MUL[t][z]]]][D] == 0:
                            self.ELL[(t, D)] = z
                            break
                    assert (t, D) in self.ELL


def gl2_elements(q):
    return [(a, b, c, d) for a in range(q) for b in range(q) for c in range(q) for d in range(q) if (a * d - b * c) % q]


def gmul(g, h, q):
    a, b, c, d = g
    e, f, gg, hh = h
    return ((a * e + b * gg) % q, (a * f + b * hh) % q, (c * e + d * gg) % q, (c * f + d * hh) % q)


def ginv(g, q):
    a, b, c, d = g
    di = pow((a * d - b * c) % q, -1, q)
    return ((d * di) % q, (-b * di) % q, (-c * di) % q, (a * di) % q)


def gkind(g, q):
    """central a / unip a (non-semisimple, eigenvalue a) / split (x, y) / ell (trace, det)"""
    a, b, c, d = g
    t = (a + d) % q
    D = (a * d - b * c) % q
    if b == 0 and c == 0 and a == d:
        return ("central", a)
    roots = [x for x in range(1, q) if (x * x - t * x + D) % q == 0]
    if len(roots) == 2:
        return ("split", tuple(roots))
    if len(roots) == 1:
        return ("unip", roots[0])
    return ("ell", (t, D))


def gl2_classes(q):
    els = gl2_elements(q)
    seen = set()
    classes = []
    for g in els:
        if g in seen:
            continue
        orb = {gmul(gmul(x, g, q), ginv(x, q), q) for x in els}
        seen |= orb
        classes.append((g, len(orb)))
    return els, classes


def char_table(q, F):
    """Characters of GL_2(F_q) from the standard formulas, as (family, label, degree, f(kind)); family cusp / ps / one / st."""
    m = q * q - 1

    def theta(j, e):
        return cmath.exp(2j * math.pi * ((j * F.dlog[e]) % m) / m)
    chars = []
    seenorb = set()
    for j in range(m):
        o = tuple(sorted({j, (q * j) % m}))
        if len(o) == 2 and o not in seenorb:
            seenorb.add(o)

            def f(kd, j=j):
                t, v = kd
                if t == "central":
                    return (q - 1) * theta(j, v)
                if t == "unip":
                    return -theta(j, v)
                if t == "split":
                    return 0
                zeta = F.ELL[v]
                return -(theta(j, zeta) + theta(j, F.SIG[zeta]))
            chars.append(("cusp", o, q - 1, f))
    for m1 in range(q - 1):
        for m2 in range(m1 + 1, q - 1):
            def f(kd, m1=m1, m2=m2):
                t, v = kd
                if t == "central":
                    return (q + 1) * theta(m1, v) * theta(m2, v)
                if t == "unip":
                    return theta(m1, v) * theta(m2, v)
                if t == "split":
                    x, y = v
                    return theta(m1, x) * theta(m2, y) + theta(m1, y) * theta(m2, x)
                return 0
            chars.append(("ps", (m1, m2), q + 1, f))
    for mm in range(q - 1):
        def f(kd, mm=mm):
            t, v = kd
            if t in ("central", "unip"):
                return theta(mm, F.MUL[v][v])
            if t == "split":
                return theta(mm, F.MUL[v[0]][v[1]])
            return theta(mm, v[1])
        chars.append(("one", (mm,), 1, f))

        def f2(kd, mm=mm):
            t, v = kd
            if t == "central":
                return q * theta(mm, F.MUL[v][v])
            if t == "unip":
                return 0
            if t == "split":
                return theta(mm, F.MUL[v[0]][v[1]])
            return -theta(mm, v[1])
        chars.append(("st", (mm,), q, f2))
    return chars


def label_rows(q, F):
    """The labels of degree 2 over F_q: [type, key, polynomial, dimension], in a fixed order (the JS widget does the same)."""
    m = q * q - 1
    rows = []
    for x in range(1, q):
        for y in range(x + 1, q):
            c1, c0 = (-(x + y)) % q, (x * y) % q
            rows.append(["split", "{%d, %d}" % (F.dlog[x] // (q + 1), F.dlog[y] // (q + 1)), "X\u00b2 + %d X + %d" % (c1, c0), q + 1])
    for j in range(m):
        qj = (q * j) % m
        if qj != j and j < qj:
            z = F.exps[j]
            s = F.SIG[z]
            t = F.ADD[z][s]
            D = F.MUL[z][s]
            assert t < q and D < q and D != 0
            rows.append(["irr", "{%d, %d}" % (j, qj), "X\u00b2 + %d X + %d" % ((-t) % q, D), q - 1])
    return rows


def shintani_data(q):
    """GL_2(F_{q^2}) with the Frobenius twisted conjugation g -> x g sigma(x)^-1 and the norm N(g) = g sigma(g)."""
    F = F2(q)
    n = F.n
    M, A, NG = F.MUL, F.ADD, F.NEG

    def sub(x, y):
        return A[x][NG[y]]
    els = [(a, b, c, d) for a in range(n) for b in range(n) for c in range(n) for d in range(n) if M[a][d] != M[b][c]]

    def det(g):
        return sub(M[g[0]][g[3]], M[g[1]][g[2]])

    def mul(g, h):
        a, b, c, d = g
        e, f, gg, hh = h
        return (A[M[a][e]][M[b][gg]], A[M[a][f]][M[b][hh]], A[M[c][e]][M[d][gg]], A[M[c][f]][M[d][hh]])

    def inv(g):
        a, b, c, d = g
        di = F.INV[det(g)]
        return (M[d][di], M[NG[b]][di], M[NG[c]][di], M[a][di])

    def sig(g):
        return tuple(F.SIG[x] for x in g)
    xs = [(x, inv(sig(x))) for x in els]
    seen = set()
    sclasses = []
    for g in els:
        if g in seen:
            continue
        orb = {mul(mul(x, g), sx) for x, sx in xs}
        seen |= orb
        sclasses.append((g, len(orb)))
    return F, els, mul, sig, det, sclasses


def inv_class_key(g, F, q):
    """Invariants of the GL_2(F_q)-class of a matrix over F_{q^2} that is conjugate to one over F_q: (scalar?, trace, det)."""
    a, b, c, d = g
    t = F.ADD[a][d]
    D = F.ADD[F.MUL[a][d]][F.NEG[F.MUL[b][c]]]
    assert t < q and D < q            # in F_q
    scalar = (b == 0 and c == 0 and a == d)
    return (scalar, t, D)


def gl2_class_key(g, q):
    a, b, c, d = g
    return (b == 0 and c == 0 and a == d, (a + d) % q, (a * d - b * c) % q)


# ---------------------------------------------------------------------- part B helpers
def all_subspaces(p, Nn):
    """dict dim -> set of subspaces (frozensets of vectors) of F_p^N, built by adding one vector at a time."""
    vecs = list(itertools.product(range(p), repeat=Nn))
    zero = tuple([0] * Nn)
    subs = {0: {frozenset([zero])}}
    for d in range(1, Nn + 1):
        nxt = set()
        for U in subs[d - 1]:
            for v in vecs:
                if v in U:
                    continue
                W = set(U)
                for c in range(1, p):
                    cv = tuple((c * x) % p for x in v)
                    for u in U:
                        W.add(tuple((a + b) % p for a, b in zip(u, cv)))
                nxt.add(frozenset(W))
        subs[d] = nxt
    return subs


def gauss_binom(Nn, j, q):
    num = Fraction(1)
    for i in range(j):
        num *= Fraction(q ** (Nn - i) - 1, q ** (i + 1) - 1)
    assert num.denominator == 1
    return int(num)


def poly_from_roots(roots):
    c = [1]
    for r in roots:
        nc = [0] * (len(c) + 1)
        for i, x in enumerate(c):
            nc[i + 1] += x
            nc[i] -= r * x
        c = nc
    return c            # low degree first


def zspan_contains(vecs, target):
    """Is target in the Z-span of the integer vectors? (integer row echelon form by gcd steps)"""
    n = len(target)
    M = [list(v) for v in vecs if any(v)]
    piv = []
    for c in range(n):
        while True:
            cand = [r for r in M if r[c] != 0]
            if len(cand) <= 1:
                break
            cand.sort(key=lambda r: abs(r[c]))
            pr = cand[0]
            for r in cand[1:]:
                f = r[c] // pr[c]
                for k in range(n):
                    r[k] -= f * pr[k]
        cand = [r for r in M if r[c] != 0]
        if cand:
            pr = cand[0]
            M.remove(pr)
            piv.append((c, pr))
    t = list(target)
    for c, pr in piv:
        if t[c] % pr[c] != 0:
            return False
        f = t[c] // pr[c]
        for k in range(n):
            t[k] -= f * pr[k]
    return not any(t)


def higman_min_c(mats):
    """mats = integer matrices (lists of lists) of the group elements acting on Z^m, g^-1 = transpose (permutation matrices).
    Returns the least c >= 1 such that c * Id = sum_g g^-1 Psi g for some integer matrix Psi."""
    m = len(mats[0])
    vecs = []
    for x in range(m):
        for y in range(m):
            tot = [[0] * m for _ in range(m)]
            for P in mats:
                # P^T E_xy P : entry (a, b) = sum P[x][a] * P[y][b]  (E_xy has a 1 at (x, y))
                for a in range(m):
                    if P[x][a]:
                        for b in range(m):
                            if P[y][b]:
                                tot[a][b] += P[x][a] * P[y][b]
            vecs.append([tot[a][b] for a in range(m) for b in range(m)])
    ident = [1 if a == b else 0 for a in range(m) for b in range(m)]
    c = 1
    while True:
        if zspan_contains(vecs, [c * x for x in ident]):
            return c, vecs
        c += 1
        assert c < 1000


def perm_matrix(perm):
    m = len(perm)
    P = [[0] * m for _ in range(m)]
    for x, y in enumerate(perm):
        P[y][x] = 1          # P e_x = e_perm(x)
    return P


def chain_test(Nn, e, tol=1e-9):
    """The two statements of the chain lemma, tested on the roots c_i = q^x_i, x_i = (N-1)/2 + e_i (exponents, q cancels).
    Returns the rows and the two violation counts."""
    xs = [(Nn - 1) / 2.0 + v for v in e]

    def has(v):
        return any(abs(x - v) < tol for x in xs)
    rows = []
    ineq_bad = 0
    str_bad = 0
    for x in xs:
        qc = has(x + 1)
        ok = (2 * x >= Nn - 2 - tol)
        k = Nn - 2 * x
        ki = int(round(k))
        need = (k > 0.5 and abs(k - ki) < tol)
        sok = True
        if need:
            sok = all(has(x + t) for t in range(ki))
        if (not qc) and (not ok):
            ineq_bad += 1
        if need and not sok:
            str_bad += 1
        rows.append((x, qc, ok, ki if need else 0, sok))
    return rows, ineq_bad, str_bad


def import_graph(ROOT):
    R = ROOT + "/src"
    imps, lines = {}, {}
    for dp, dn, fn in os.walk(R):
        for f in fn:
            if f.endswith(".lean"):
                p = os.path.join(dp, f).replace(chr(92), "/")
                mod = p[len(R) + 1:-5].replace("/", ".")
                imps[mod] = []
                with io.open(p, encoding="utf-8") as fh:
                    for i, ln in enumerate(fh.read().split("\n"), 1):
                        mm = re.match(r"import\s+(\S+)", ln)
                        if mm:
                            imps[mod].append((mm.group(1), i))
    par = {"New.Main": None}
    dq = collections.deque(["New.Main"])
    while dq:
        m = dq.popleft()
        for d, _ in imps.get(m, []):
            if d in imps and d not in par:
                par[d] = m
                dq.append(d)
    return imps, par


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    GC = GH[:-len("src/")]          # base url of grh-compact/
    esc = lambda s: html.escape(s, quote=False)

    # ------------------------------------------------------------------ source access (as in block9a)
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

    def dec(s):
        """a decimal number: comma in Dutch, point in English"""
        return N(s.replace(".", ","), s)

    def tab(head, rows):
        h = "".join("<th>%s</th>" % c for c in head)
        r = "".join("<tr>" + "".join("<td>%s</td>" % c for c in row) + "</tr>" for row in rows)
        return '<table class="nice"><tr>%s</tr>%s</table>' % (h, r)

    def line_of(rel, needle):
        """the line number of the first line of the file containing the needle (so that links follow the text)"""
        with io.open(os.path.join(ROOT, rel), encoding="utf-8") as f:
            for i, ln in enumerate(f.read().split("\n"), 1):
                if needle in ln:
                    return i
        raise AssertionError((rel, needle))

    # ================================================================== own computations, lesson 10.3
    LG = "src/Lib/LocalGL/"
    QS = (2, 3, 5)
    cls = {}          # q -> dict of results
    for q in QS:
        F = F2(q)
        els, classes = gl2_classes(q)
        G = len(els)
        assert G == q * (q - 1) ** 2 * (q + 1) and len(classes) == q * q - 1
        by = collections.defaultdict(list)
        for rep, sz in classes:
            by[gkind(rep, q)[0]].append(sz)
        exp = {"central": (q - 1, {1}), "unip": (q - 1, {q * q - 1}), "split": ((q - 1) * (q - 2) // 2, {q * (q + 1)}),
               "ell": (q * (q - 1) // 2, {q * (q - 1)})}
        for k, (cnt, szs) in exp.items():
            assert len(by[k]) == cnt and (cnt == 0 or set(by[k]) == szs), (q, k)
        assert sum(sz for _, sz in classes) == G
        # characters
        chars = char_table(q, F)
        kinds = [gkind(g, q) for g in els]
        vals = [[f(k) for k in kinds] for (_, _, _, f) in chars]
        assert len(chars) == q * q - 1
        dev = 0.0
        for i in range(len(chars)):
            for j in range(len(chars)):
                s = sum(vals[i][x] * vals[j][x].conjugate() for x in range(G)) / G
                dev = max(dev, abs(s - (1 if i == j else 0)))
        assert dev < 1e-12, (q, dev)
        regdev = max(abs(sum(chars[i][2] * vals[i][x] for i in range(len(chars))) - (G if els[x] == (1, 0, 0, 1) else 0)) for x in range(G))
        assert regdev < 1e-9, (q, regdev)
        assert sum(c[2] ** 2 for c in chars) == G
        assert all(abs(vals[i][els.index((1, 0, 0, 1))] - chars[i][2]) < 1e-12 for i in range(len(chars)))
        # cuspidality: the mean over the upper triangular matrices [[a, u], [0, d]] with fixed diagonal, for every (a, d)
        nz = {}
        for fam in ("cusp", "ps", "one", "st"):
            nz[fam] = [0, 0]          # (number of (a, d) with a non-zero mean, number of (a, d))
        idx_of = {g: i for i, g in enumerate(els)}
        for ci, (fam, lab, deg, f) in enumerate(chars):
            for a in range(1, q):
                for d in range(1, q):
                    mean = sum(vals[ci][idx_of[(a, u, 0, d)]] for u in range(q)) / q
                    nz[fam][1] += 1
                    if abs(mean) > 1e-9:
                        nz[fam][0] += 1
        assert nz["cusp"][0] == 0 and nz["one"][0] > 0 and nz["st"][0] > 0 and (q == 2 or nz["ps"][0] > 0), (q, nz)
        # families by number
        fam_count = collections.Counter(c[0] for c in chars)
        assert fam_count["cusp"] == q * (q - 1) // 2 and fam_count["ps"] == (q - 1) * (q - 2) // 2
        assert fam_count["one"] == q - 1 and fam_count["st"] == q - 1
        # shares
        share_split = Fraction((q + 1) ** 2, G)
        share_cusp = Fraction((q - 1) ** 2, G)
        bound = Fraction(1) - Fraction(2, q)
        bound = bound / q ** 2
        assert (q == 2 and bound == 0) or share_split >= bound
        assert share_cusp >= bound and share_split >= bound
        lab_share = fam_count["cusp"] * share_cusp + fam_count["ps"] * share_split
        non_share = Fraction((q - 1) * (1 + q * q), G)
        assert lab_share + non_share == 1
        cls[q] = dict(G=G, ncl=len(classes), sizes=sorted(sz for _, sz in classes), dev=dev, regdev=regdev, nz=nz, fam=fam_count,
                      share_split=share_split, share_cusp=share_cusp, bound=bound, lab_share=lab_share, non_share=non_share)
    assert cls[2]["G"] == 6 and cls[3]["G"] == 48 and cls[5]["G"] == 480
    assert cls[3]["ncl"] == 8 and cls[5]["ncl"] == 24 and cls[2]["ncl"] == 3

    # labels as polynomials: brute force count and the match with Frobenius orbits
    lab = {}
    for q in (2, 3, 5, 7):
        F = F2(q)
        rows = label_rows(q, F)
        polys = [(c1, c0) for c1 in range(q) for c0 in range(1, q)]
        sqfree = [(c1, c0) for (c1, c0) in polys if not any((c1, c0) == ((-2 * a) % q, (a * a) % q) for a in range(1, q))]
        irr = [(c1, c0) for (c1, c0) in sqfree if all((x * x + c1 * x + c0) % q for x in range(q))]
        spl = [pc for pc in sqfree if pc not in irr]
        assert len(sqfree) == (q - 1) ** 2 and len(irr) == q * (q - 1) // 2 and len(spl) == (q - 1) * (q - 2) // 2
        assert len(rows) == (q - 1) ** 2 == len(set(r[2] for r in rows))
        pset = set("X\u00b2 + %d X + %d" % pc for pc in sqfree)
        assert pset == set(r[2] for r in rows)
        assert set("X\u00b2 + %d X + %d" % pc for pc in irr) == set(r[2] for r in rows if r[0] == "irr")
        # a root of an irreducible label, as an element of F_{q^2}, has Frobenius orbit {j, qj}: both roots of the polynomial
        for r in rows:
            if r[0] == "irr":
                j, qj = [int(x) for x in r[1].strip("{}").split(",")]
                for z in (F.exps[j], F.exps[qj]):
                    z2 = F.MUL[z][z]
                    c1 = int(r[2].split()[2])
                    c0 = int(r[2].split()[5])
                    val = F.ADD[F.ADD[z2][F.MUL[c1][z]]][c0]
                    assert val == 0
        lab[q] = rows
    rows3 = lab[3]
    assert [r[0] for r in rows3] == ["split", "irr", "irr", "irr"] and [r[1] for r in rows3] == ["{0, 1}", "{1, 3}", "{2, 6}", "{5, 7}"]
    assert [r[2] for r in rows3] == ["X\u00b2 + 0 X + 2", "X\u00b2 + 1 X + 2", "X\u00b2 + 0 X + 1", "X\u00b2 + 2 X + 2"], [r[2] for r in rows3]

    # Shintani toy: k = F_q, k' = F_{q^2} (prime degree 2), q = 2 and 3
    shin = {}
    for q in (2, 3):
        F, els2, mul2, sig2, det2, scl = shintani_data(q)
        Gp = len(els2)
        assert Gp == (q ** 4 - 1) * (q ** 4 - q ** 2)
        elsk, classes_k = gl2_classes(q)
        Gk = len(elsk)
        keyk = {}
        for rep, sz in classes_k:
            keyk[gl2_class_key(rep, q)] = sz
        assert len(keyk) == len(classes_k)
        assert len(scl) == len(classes_k)                                   # as many sigma-classes as classes of GL_2(F_q)
        img = {}
        for rep, sz in scl:
            nrm = mul2(rep, sig2(rep))
            kk = inv_class_key(nrm, F, q)
            assert kk in keyk and kk not in img
            img[kk] = sz
            assert sz * Gk == Gp * keyk[kk], (q, sz, keyk[kk])               # |sigma-class| = |G'| |class of N(g)| / |G|
        assert set(img) == set(keyk)
        # N(g) for every g has the invariants of a class of GL_2(F_q)
        norm_class = []
        for g in els2:
            kk = inv_class_key(mul2(g, sig2(g)), F, q)
            assert kk in keyk
            norm_class.append(kk)
        rnd = random.Random(10 + q)
        ids = sorted(keyk)
        Fv = {k: complex(rnd.randint(-5, 5), rnd.randint(-5, 5)) for k in ids}
        Gv = {k: complex(rnd.randint(-5, 5), rnd.randint(-5, 5)) for k in ids}
        s_prime = sum(Fv[k] * Gv[k].conjugate() for k in norm_class)          # sum over G(k') of F(N g) conj G(N g)
        s_k = sum(Fv[gl2_class_key(h, q)] * Gv[gl2_class_key(h, q)].conjugate() for h in elsk)
        # N <Phi, Psi> = <F, G>  for Phi supported on the coset G sigma:  (2 / (2 |G'|)) s_prime = s_k / |G|
        assert s_prime * Gk == s_k * Gp, (q, s_prime, s_k)
        shin[q] = dict(Gp=Gp, Gk=Gk, ncl=len(scl), sizes=sorted(sz for _, sz in scl), cls_sizes=sorted(keyk.values()))
    assert shin[2]["sizes"] == [30, 60, 90] and shin[3]["sizes"] == [120, 120, 720, 720, 720, 960, 960, 1440]
    assert shin[2]["Gp"] == 180 and shin[3]["Gp"] == 5760

    # n = 1: the norm F_{q^2}^x -> F_q^x is onto, q + 1 to 1, and the classes are the cosets of the image of x -> x^(1-q)
    F3 = F2(3)
    nm = collections.Counter(F3.MUL[z][F3.SIG[z]] for z in range(1, 9))
    assert sorted(nm.items()) == [(1, 4), (2, 4)]

    # ================================================================== own computations, lesson 10.4
    # (1) lattices between p O^N and O^N of index p^j = subspaces of F_p^N of dimension N - j
    gb_rows = []
    for (p, Nn) in ((2, 2), (3, 2), (2, 3), (3, 3), (5, 3), (2, 4), (3, 4)):
        subs = all_subspaces(p, Nn)
        counts = [len(subs[Nn - j]) for j in range(Nn + 1)]
        assert counts == [gauss_binom(Nn, j, p) for j in range(Nn + 1)]
        coeffs = [(-1) ** j * p ** (j * (j - 1) // 2) * counts[j] for j in range(Nn + 1)]          # coefficient of X^(N-j)
        prod = poly_from_roots([p ** i for i in range(Nn)])
        assert [prod[Nn - j] for j in range(Nn + 1)] == coeffs, (p, Nn)
        gb_rows.append((p, Nn, counts))
    assert gb_rows[2][2] == [1, 7, 7, 1] and gb_rows[3][2] == [1, 13, 13, 1] and gb_rows[5][2] == [1, 15, 35, 15, 1]
    assert gb_rows[0][2] == [1, 3, 1] and gb_rows[4][2] == [1, 31, 31, 1]
    # (2) the degree of the double coset I_1 t I_1: the index of I_1 meet t I_1 t^-1 in I_1, counted in GL_2(Z/p^m)
    iw_rows = []
    for p, m in ((2, 4), (3, 3)):
        # I_1 modulo p^m: a, d = 1 mod p; c = 0 mod p; b arbitrary
        pm = p ** m
        ones = [x for x in range(pm) if x % p == 1 % p]
        zer = [x for x in range(pm) if x % p == 0]
        for (a1, a2) in ((0, 0), (1, 0), (2, 0), (3, 1)):
            e = a1 - a2
            assert e <= m
            tot = good = 0
            for a in ones:
                for d in ones:
                    for c in zer:
                        for b in range(pm):
                            tot += 1
                            # h = t^-1 g t with t = diag(p^a1, p^a2): h12 = b / p^e, h21 = c p^e; h in I_1 iff h12 integral
                            # (h21 = c p^e is = 0 mod p because c is, and e >= 0; the diagonal is unchanged)
                            h12 = Fraction(b, p ** e)
                            h21 = c * p ** e
                            if h12.denominator == 1 and h21 % p == 0:
                                good += 1
            assert tot % good == 0
            index = tot // good
            formula = p ** (a1 - a2)                       # prod_{i<j} ||t_j / t_i||, ||p|| = 1/p
            assert index == formula
            iw_rows.append((p, (a1, a2), index))
    assert iw_rows[1][2] == 2 and iw_rows[6][2] == 9 and iw_rows[7][2] == 9
    dom3 = (2, 1, 0)
    deg3 = {p: p ** sum(dom3[i] - dom3[j] for i in range(3) for j in range(i + 1, 3)) for p in (2, 3)}
    assert deg3 == {2: 16, 3: 81}
    # (3) chain lemma tests
    presets = [
        ("triv3", 3, [1, 0, -1]), ("triv2", 2, [0.5, -0.5]), ("comp", 2, [0.3, -0.3]), ("far", 2, [1, -1]), ("temp", 2, [0, 0]),
        ("speh", 4, [0.7, -0.3, 0.3, -0.7]), ("broken", 3, [1, -0.5, -0.5]),
    ]
    ch = {}
    for key, Nn, e in presets:
        rows_, ib, sb = chain_test(Nn, e)
        ch[key] = (rows_, ib, sb)
    assert (ch["triv3"][1], ch["triv3"][2]) == (0, 0) and (ch["triv2"][1], ch["triv2"][2]) == (0, 0)
    assert (ch["comp"][1], ch["comp"][2]) == (0, 0) and (ch["temp"][1], ch["temp"][2]) == (0, 0) and (ch["speh"][1], ch["speh"][2]) == (0, 0)
    assert ch["far"][1] == 1 and ch["far"][2] == 1          # root q^(-1/2): q c is not a root, |c|^2 = q^-1 < 1, and the string would have length 3
    assert ch["broken"][1] == 0 and ch["broken"][2] == 2    # two roots q^(1/2) need q^(3/2), which is no root
    assert [r[0] for r in ch["triv3"][0]] == [2.0, 1.0, 0.0]
    # a real data point: the trivial representation of GL_N has t_j = Gaussian binomial, roots 1, q, ..., q^(N-1): a string of length N
    # (4) Taylor-Wiles primes and the Higman constant
    def primes_upto(n):
        return [x for x in range(2, n + 1) if all(x % y for y in range(2, int(x ** 0.5) + 1))]
    PR = primes_upto(200)
    tw = {v: [x for x in PR if x % (3 ** v) == 1] for v in (1, 2, 3)}
    assert tw[1][:6] == [7, 13, 19, 31, 37, 43] and tw[2] == [19, 37, 73, 109, 127, 163, 181, 199] and tw[3] == [109, 163]
    assert len(tw[1]) == 21 and len(tw[2]) == 8 and len(tw[3]) == 2, (len(tw[1]), len(tw[2]), len(tw[3]))
    assert sum(1 for x in range(1, 19) if pow(x, 9, 19) == 1) == 9 and sum(1 for x in range(1, 7) if pow(x, 9, 7) == 1) == 3
    # Higman: Delta = C_9 acting on Z[Delta / H] for |H| = 1, 3, 9; S_3 on 3 points, on 2 points, on both
    def cyc_mats(mdim):
        return [perm_matrix([(x + g) % mdim for x in range(mdim)]) for g in range(9)]
    hg = {}
    for mdim, h in ((9, 1), (3, 3), (1, 9)):
        mats = cyc_mats(mdim)
        c, vecs = higman_min_c(mats)
        assert c == h, (mdim, c)
        # explicit Psi = E_00: sum_g g^-1 E_00 g = h Id
        tot = [[0] * mdim for _ in range(mdim)]
        for Pm in mats:
            for a in range(mdim):
                for b in range(mdim):
                    tot[a][b] += Pm[0][a] * Pm[0][b]
        assert tot == [[h if a == b else 0 for b in range(mdim)] for a in range(mdim)]
        hg[h] = c
    perms3 = list(itertools.permutations(range(3)))

    def sign(pm):
        inv = sum(1 for a in range(3) for b in range(a + 1, 3) if pm[a] > pm[b])
        return inv % 2
    m3 = [perm_matrix(list(pm)) for pm in perms3]
    m2 = [perm_matrix([0, 1] if sign(pm) == 0 else [1, 0]) for pm in perms3]
    m32 = []
    for A_, B_ in zip(m3, m2):
        T = [[0] * 5 for _ in range(5)]
        for a in range(3):
            for b in range(3):
                T[a][b] = A_[a][b]
        for a in range(2):
            for b in range(2):
                T[3 + a][3 + b] = B_[a][b]
        m32.append(T)
    c3, _ = higman_min_c(m3)
    c2, _ = higman_min_c(m2)
    c32, _ = higman_min_c(m32)
    assert (c3, c2, c32) == (2, 3, 6)
    # (5) the import graph of the pinned source
    imps, par = import_graph(ROOT)
    loc = sorted(m for m in imps if m.startswith("Lib.LocalGL"))
    assert len(imps) == 794 and len(loc) == 23
    assert all(m in par for m in loc)                                  # every file of Lib/LocalGL is in the import closure of New.Main
    direct = sorted((a, b, ln) for a, l in imps.items() if not a.startswith("Lib.LocalGL") for (b, ln) in l if b.startswith("Lib.LocalGL"))
    assert len(direct) == 17 and len({a for a, _, _ in direct}) == 17
    inpath = {}
    for m in loc:
        c = [m]
        while par[c[-1]]:
            c.append(par[c[-1]])
        inpath[m] = c
    assert len(inpath["Lib.LocalGL.Green.LabelIdempotents"]) - 1 == 5 and len(inpath["Lib.LocalGL.Tadic.ChainLemma"]) - 1 == 8
    assert len(inpath["Lib.LocalGL.TaylorWiles.AuxPlaceOperators"]) - 1 == 5 and len(inpath["Lib.LocalGL.Shintani.ShintaniLifting"]) - 1 == 8
    assert "New.Endgame.LongForms" in inpath["Lib.LocalGL.Tadic.ChainLemma"] and "New.Endgame.LongForms" in inpath["Lib.LocalGL.TaylorWiles.AuxPlaceOperators"]
    with_lines = {}
    for rel_mod in loc:
        with io.open(os.path.join(ROOT, "src", rel_mod.replace(".", "/") + ".lean"), encoding="utf-8") as fh:
            with_lines[rel_mod] = len(fh.read().split("\n")) - 1
    tot_lines = sum(with_lines.values())
    assert tot_lines == 3220, tot_lines

    def imp_line(importer, target):
        for a, b, ln in direct:
            if a == importer and b == target:
                return ln
        raise AssertionError((importer, target))

    def rel_of(mod):
        return "src/" + mod.replace(".", "/") + ".lean"

    # lines where the importers use a named lemma (checked below by cut with an anchor)
    u_label = line_of("src/Lib/GaloisRep/LocalGlobal/LabelCompatibility.lean", "shintani_lift_labelChar")
    u_bad = line_of("src/New/Trace/BadShare.lean", "labelChar_degree_bounds")
    u_chain1 = line_of("src/New/Selmer/HeckeString.lean", "isRoot_string_of_norm")
    u_chain2 = line_of("src/New/Patching/OnePrimeTie.lean", "chain_lemma")
    u_hig1 = line_of("src/New/Patching/OnePrimeTie.lean", "exists_higman_operator")
    u_iw = line_of("src/Lib/GaloisRep/BaseChange/BaseChangeEigenchar.lean", "hecke_dominant_eq_iwahoriDegree_smul")
    u_partial = line_of(LG + "Iwahori/HeckeCounts.lean", "The sum of ρ(g) over the lattices")
    cut("src/Lib/GaloisRep/LocalGlobal/LabelCompatibility.lean", u_label, u_label, "shintani_lift_labelChar")
    cut("src/New/Trace/BadShare.lean", u_bad, u_bad, "labelChar_degree_bounds")
    cut("src/New/Selmer/HeckeString.lean", u_chain1, u_chain1, "isRoot_string_of_norm")
    cut("src/New/Patching/OnePrimeTie.lean", u_chain2, u_chain2, "chain_lemma")
    cut("src/New/Patching/OnePrimeTie.lean", u_hig1, u_hig1, "exists_higman_operator")
    cut("src/Lib/GaloisRep/BaseChange/BaseChangeEigenchar.lean", u_iw, u_iw, "hecke_dominant_eq_iwahoriDegree_smul")

    def pct(fr):
        return "%.4f" % float(fr)

    # ================================================================== 10.3
    b = ""
    b += subject(1, "Waarom een eindige groep, en GL\u2082(F_q) geteld", "Why a finite group, and GL\u2082(F_q) counted",
        P("Bij een priemplaats <i>w</i> van het getallenlichaam (<a href=\"p3-3.html\">P3.3</a>) is er een <b>restveld</b> F<sub><i>q</i></sub> met <i>q</i> elementen. De groep GL<sub><i>n</i></sub> van de gehele getallen bij <i>w</i> heeft een afbeelding op de <b>eindige groep GL<sub><i>n</i></sub>(F<sub><i>q</i></sub>)</b>: je kijkt naar de matrices modulo <i>w</i>. Wat het bewijs lokaal bij zo&rsquo;n priemgetal over een vorm wil zeggen, komt voor een deel neer op het kennen van de <b>karakters</b> van die eindige groep (<a href=\"p4-4.html\">P4.4</a>). De bron zegt het in de kop van <code>ParahoricTypeLabel.lean</code> zo:",
          "At a prime place <i>w</i> of the number field (<a href=\"p3-3.html\">P3.3</a>) there is a <b>residue field</b> F<sub><i>q</i></sub> with <i>q</i> elements. The group GL<sub><i>n</i></sub> of the integers at <i>w</i> maps onto the <b>finite group GL<sub><i>n</i></sub>(F<sub><i>q</i></sub>)</b>: you look at the matrices modulo <i>w</i>. What the proof wants to say about a form at such a prime comes in part down to knowing the <b>characters</b> of that finite group (<a href=\"p4-4.html\">P4.4</a>). The source says it so in the header of <code>ParahoricTypeLabel.lean</code>:")
        + pre("src/Lib/GaloisRep/LocalGlobal/ParahoricTypeLabel.lean", 7, 7, "Parahoric types", nl="de kop van <code>ParahoricTypeLabel.lean</code>", en="the header of <code>ParahoricTypeLabel.lean</code>")
        + P("&lsquo;Type&rsquo; is hier: hoe de compacte groep op een vorm werkt, via een representatie van de eindige groep; &lsquo;label&rsquo; is een veelterm die die representatie een naam geeft (volgende sectie). Dat is mijn lezing van de kop; ik heb het bestand niet verder gevolgd. De map <code>LocalGL/Green</code> (10 bestanden) en <code>LocalGL/Shintani</code> (2) is de kant van de eindige groep.",
            "&lsquo;Type&rsquo; here means: how the compact group acts on a form, through a representation of the finite group; &lsquo;label&rsquo; is a polynomial that names that representation (next section). That is my reading of the header; I did not follow the file further. The folder <code>LocalGL/Green</code> (10 files) and <code>LocalGL/Shintani</code> (2) is the finite-group side.")
        + P("<b>Het kleinste interessante geval is GL<sub>2</sub>(F<sub><i>q</i></sub>).</b> Ik heb alle inverteerbare 2 × 2-matrices over F<sub><i>q</i></sub> opgesomd en de conjugatieklassen als banen uitgerekend (<i>g</i> ↦ <i>xgx</i><sup>−1</sup> voor alle <i>x</i>). Er zijn vier soorten klassen: <b>centraal</b> (<i>a</i>·1), <b>niet-halfeenvoudig</b> (<i>a</i>·(1 + <i>N</i>), een dubbele eigenwaarde maar geen scalar), <b>gesplitst</b> (twee verschillende eigenwaarden <i>x</i>, <i>y</i> in F<sub><i>q</i></sub>) en <b>elliptisch</b> (eigenwaarden in F<sub><i>q</i><sup>2</sup></sub> maar niet in F<sub><i>q</i></sub>). Het aantal klassen en de grootte van een klas heb ik per soort geteld; de formules in de laatste kolom komen uit de tellingen en gelden voor alle <i>q</i> (hier alleen voor drie waarden gecontroleerd).",
            "<b>The smallest interesting case is GL<sub>2</sub>(F<sub><i>q</i></sub>).</b> I listed all invertible 2 × 2 matrices over F<sub><i>q</i></sub> and computed the conjugacy classes as orbits (<i>g</i> ↦ <i>xgx</i><sup>−1</sup> for all <i>x</i>). There are four kinds of classes: <b>central</b> (<i>a</i>·1), <b>non-semisimple</b> (<i>a</i>·(1 + <i>N</i>), a double eigenvalue but not a scalar), <b>split</b> (two different eigenvalues <i>x</i>, <i>y</i> in F<sub><i>q</i></sub>) and <b>elliptic</b> (eigenvalues in F<sub><i>q</i><sup>2</sup></sub> but not in F<sub><i>q</i></sub>). I counted the number of classes and the size of a class per kind; the formulas in the last column come from the counts and hold for all <i>q</i> (checked here only for three values).")
        + tab([N("soort klasse", "kind of class"), "<i>q</i> = 2", "<i>q</i> = 3", "<i>q</i> = 5", N("formule (aantal klassen × grootte)", "formula (number of classes × size)")],
              [[N("centraal", "central")] + ["%d × 1" % (q - 1) for q in QS] + ["(<i>q</i> − 1) × 1"],
               [N("niet-halfeenvoudig", "non-semisimple")] + ["%d × %d" % (q - 1, q * q - 1) for q in QS] + ["(<i>q</i> − 1) × (<i>q</i>² − 1)"],
               [N("gesplitst", "split")] + ["%d × %d" % ((q - 1) * (q - 2) // 2, q * (q + 1)) for q in QS] + ["(<i>q</i> − 1)(<i>q</i> − 2)/2 × <i>q</i>(<i>q</i> + 1)"],
               [N("elliptisch", "elliptic")] + ["%d × %d" % (q * (q - 1) // 2, q * (q - 1)) for q in QS] + ["<i>q</i>(<i>q</i> − 1)/2 × <i>q</i>(<i>q</i> − 1)"],
               [N("totaal: klassen", "total: classes")] + [str(cls[q]["ncl"]) for q in QS] + ["<i>q</i>² − 1"],
               [N("totaal: |GL₂(F_q)|", "total: |GL₂(F_q)|")] + [str(cls[q]["G"]) for q in QS] + ["<i>q</i>(<i>q</i> − 1)²(<i>q</i> + 1)"]])
        + src("Alles in de tabel heb ik zelf geteld (alle matrices, alle conjugaties), voor <i>q</i> = 2, 3, 5; de laatste kolom is de formule waar de getallen mee kloppen. Het zijn standaardfeiten over GL<sub>2</sub>; de bron bewijst iets veel algemeners (GL<sub><i>n</i></sub>, alle <i>q</i>).",
              "I counted everything in the table myself (all matrices, all conjugations), for <i>q</i> = 2, 3, 5; the last column is the formula the numbers fit. These are standard facts about GL<sub>2</sub>; the source proves something far more general (GL<sub><i>n</i></sub>, all <i>q</i>)."))
    b += subject(2, "Labels: veeltermen en Frobenius-banen", "Labels: polynomials and Frobenius orbits",
        P("Green (1955) beschreef alle karakters van GL<sub><i>n</i></sub>(F<sub><i>q</i></sub>). De bron neemt daar een deel van: alleen de karakters met een zogeheten <b>kwadraatvrij label</b> (en de karakters van de determinant). De kop zegt het zo:",
          "Green (1955) described all characters of GL<sub><i>n</i></sub>(F<sub><i>q</i></sub>). The source takes a part of that: only the characters with a so-called <b>squarefree label</b> (and the characters of the determinant). The header says it so:")
        + pre(LG + "Green/LabelDegree.lean", 3, 10, "Known result: Green's characters", nl="de kop van <code>LabelDegree.lean</code>", en="the header of <code>LabelDegree.lean</code>")
        + P("Een label is gewoon een veelterm, en dit is de definitie:", "A label is simply a polynomial, and this is the definition:")
        + pre(LG + "Green/FrobeniusOrbits.lean", 46, 48, "def IsLabel", nl="<code>IsLabel</code>", en="<code>IsLabel</code>")
        + P("Dus: monisch, kwadraatvrij (geen herhaalde factor), graad <i>r</i>, en constante term niet nul. Over F<sub><i>q</i></sub> bij <i>r</i> = 2 zijn dat er (<i>q</i> − 1)²; ik heb ze geteld. Waarom een veelterm een karakter &lsquo;noemt&rsquo;: de wortels van het label liggen in een groter lichaam, en een vast gekozen <b>injectief karakter</b> <i>T</i> van de eenhedengroep van dat lichaam maakt van elke wortel een karakter van een eindig lichaam (<code>thetaChar</code>, regels 32 tot 34 van <code>FrobeniusOrbits.lean</code>; mijn lezing). Het lemma dat de wortels van een onherleidbare veelterm beschrijft:",
            "So: monic, squarefree (no repeated factor), degree <i>r</i>, and nonzero constant term. Over F<sub><i>q</i></sub> with <i>r</i> = 2 there are (<i>q</i> − 1)² of them; I counted them. Why a polynomial &lsquo;names&rsquo; a character: the roots of the label lie in a bigger field, and a fixed chosen <b>injective character</b> <i>T</i> of the unit group of that field turns every root into a character of a finite field (<code>thetaChar</code>, lines 32 to 34 of <code>FrobeniusOrbits.lean</code>; my reading). The lemma that describes the roots of an irreducible polynomial:")
        + pre(LG + "Green/FrobeniusOrbits.lean", 85, 85, "aroots_eq_frobenius_orbit", nl="<code>aroots_eq_frobenius_orbit</code>", en="<code>aroots_eq_frobenius_orbit</code>")
        + P("In woorden: de wortels van een onherleidbare <i>P</i> zijn <i>x</i>, <i>x</i><sup><i>q</i></sup>, <i>x</i><sup><i>q</i><sup>2</sup></sup>, … (een <b>Frobenius-baan</b>), zoveel als de graad van <i>P</i>. Voor <i>q</i> = 3 staat dat hieronder uitgeschreven. Het lichaam F<sub>9</sub> heeft een eenhedengroep van orde 8, cyclisch; ik kies de kleinste voortbrenger <i>g</i> en schrijf een element <i>g</i><sup><i>j</i></sup> als <i>j</i> in ℤ/8. Een wortel <i>x</i> = <i>g</i><sup><i>j</i></sup> van een onherleidbaar label heeft baan {<i>j</i>, 3<i>j</i> mod 8}. Gesplitste labels (<i>X</i> − <i>x</i>)(<i>X</i> − <i>y</i>) met <i>x</i>, <i>y</i> in F<sub>3</sub><sup>×</sup> krijgen de twee &lsquo;indices&rsquo; van <i>x</i> en <i>y</i> in ℤ/2.",
            "In words: the roots of an irreducible <i>P</i> are <i>x</i>, <i>x</i><sup><i>q</i></sup>, <i>x</i><sup><i>q</i><sup>2</sup></sup>, … (a <b>Frobenius orbit</b>), as many as the degree of <i>P</i>. For <i>q</i> = 3 it is written out below. The field F<sub>9</sub> has a cyclic unit group of order 8; I pick the smallest generator <i>g</i> and write an element <i>g</i><sup><i>j</i></sup> as <i>j</i> in ℤ/8. A root <i>x</i> = <i>g</i><sup><i>j</i></sup> of an irreducible label has orbit {<i>j</i>, 3<i>j</i> mod 8}. Split labels (<i>X</i> − <i>x</i>)(<i>X</i> − <i>y</i>) with <i>x</i>, <i>y</i> in F<sub>3</sub><sup>×</sup> get the two &lsquo;indices&rsquo; of <i>x</i> and <i>y</i> in ℤ/2.")
        + tab([N("soort", "kind"), N("label (veelterm)", "label (polynomial)"), N("baan / paar", "orbit / pair"), N("dimensie van het karakter", "dimension of the character")],
              [[N("gesplitst", "split") if r[0] == "split" else N("onherleidbaar", "irreducible"), "<i>" + r[2] + "</i>", r[1], str(r[3])] for r in rows3])
        + P("Kies hieronder een <i>q</i> en bekijk alle labels van graad 2. Let op de aantallen: <i>q</i>(<i>q</i> − 1)/2 onherleidbare labels (banen van lengte 2 in ℤ/(<i>q</i><sup>2</sup> − 1)), (<i>q</i> − 1)(<i>q</i> − 2)/2 gesplitste labels, samen (<i>q</i> − 1)². De overige 2(<i>q</i> − 1) karakters van GL<sub>2</sub> hebben geen kwadraatvrij label (het zijn <i>χ</i>∘det en Steinberg maal <i>χ</i>); die laat de bron aan de kant (behalve de determinant-karakters).",
            "Pick a <i>q</i> below and look at all labels of degree 2. Note the counts: <i>q</i>(<i>q</i> − 1)/2 irreducible labels (orbits of length 2 in ℤ/(<i>q</i><sup>2</sup> − 1)), (<i>q</i> − 1)(<i>q</i> − 2)/2 split labels, together (<i>q</i> − 1)². The other 2(<i>q</i> − 1) characters of GL<sub>2</sub> have no squarefree label (they are <i>χ</i>∘det and Steinberg times <i>χ</i>); the source leaves those aside (except the determinant characters).")
        + """<div class="figure"><div class="controls">
<label>q <select id="lbq" onchange="lb()"><option>2</option><option selected>3</option><option>5</option><option>7</option></select></label></div>
<div id="lbout"></div></div>"""
        + src("De tabellen hierboven en in de widget heb ik in Python uitgerekend (veld F<sub><i>q</i><sup>2</sup></sub> zelf gebouwd, wortels gezocht, banen bepaald) en de aantallen gecontroleerd met een telling van alle veeltermen <i>X</i>² + <i>c</i><sub>1</sub><i>X</i> + <i>c</i><sub>0</sub> over F<sub><i>q</i></sub>; de widget (Node) geeft dezelfde rijen. Dat de index van een wortel de naam van het karakter is, is mijn lezing van <code>thetaChar</code>; ik heb de definitie niet nagerekend in Lean.",
              "I computed the tables above and in the widget in Python (built the field F<sub><i>q</i><sup>2</sup></sub> myself, searched the roots, determined the orbits) and checked the counts with a count of all polynomials <i>X</i>² + <i>c</i><sub>1</sub><i>X</i> + <i>c</i><sub>0</sub> over F<sub><i>q</i></sub>; the widget (Node) gives the same rows. That the index of a root is the name of the character is my reading of <code>thetaChar</code>; I did not recompute the definition in Lean."))
    b += subject(3, "Greens stelling in het klein: de karaktertabel van GL\u2082(F_q)", "Green's theorem in the small: the character table of GL\u2082(F_q)",
        P("Dit is de stelling van de bron, als uitspraak:", "This is the theorem of the source, as a statement:")
        + pre(LG + "Shintani/LabelCharacters.lean", 462, 467, "Green's theorem", nl="<code>IsLabel.isIrrChar_labelChar</code>", en="<code>IsLabel.isIrrChar_labelChar</code>")
        + P("De klassefunctie Ξ<sub><i>c</i></sub> is het product (door parabolische inductie) van de karakters τ<sub><i>P</i></sub> van de onherleidbare factoren <i>P</i> van <i>c</i>. Voor GL<sub>2</sub> kan ik de lijst van alle karakters opschrijven (standaard, uit mijn hoofd, daarna gecontroleerd):",
            "The class function Ξ<sub><i>c</i></sub> is the product (by parabolic induction) of the characters τ<sub><i>P</i></sub> of the irreducible factors <i>P</i> of <i>c</i>. For GL<sub>2</sub> I can write down the list of all characters (standard, from memory, then checked):")
        + tab([N("karakter", "character"), N("aantal", "number"), N("dimensie", "dimension"), N("centraal <i>a</i>", "central <i>a</i>"), N("<i>a</i>(1 + <i>N</i>)", "<i>a</i>(1 + <i>N</i>)"), N("gesplitst (<i>x</i>, <i>y</i>)", "split (<i>x</i>, <i>y</i>)"), N("elliptisch, eigenwaarde ζ", "elliptic, eigenvalue ζ")],
              [[N("cuspidaal θ (label: onherleidbaar)", "cuspidal θ (label: irreducible)"), "<i>q</i>(<i>q</i> − 1)/2", "<i>q</i> − 1", "(<i>q</i> − 1)θ(<i>a</i>)", "−θ(<i>a</i>)", "0", "−(θ(ζ) + θ(ζ<sup><i>q</i></sup>))"],
               [N("hoofdreeks α, β (label: gesplitst)", "principal series α, β (label: split)"), "(<i>q</i> − 1)(<i>q</i> − 2)/2", "<i>q</i> + 1", "(<i>q</i> + 1)α(<i>a</i>)β(<i>a</i>)", "α(<i>a</i>)β(<i>a</i>)", "α(<i>x</i>)β(<i>y</i>) + α(<i>y</i>)β(<i>x</i>)", "0"],
               ["<i>χ</i>∘det", "<i>q</i> − 1", "1", "<i>χ</i>(<i>a</i>²)", "<i>χ</i>(<i>a</i>²)", "<i>χ</i>(<i>xy</i>)", "<i>χ</i>(ζ<sup><i>q</i> + 1</sup>)"],
               [N("Steinberg maal <i>χ</i>", "Steinberg times <i>χ</i>"), "<i>q</i> − 1", "<i>q</i>", "<i>q</i> <i>χ</i>(<i>a</i>²)", "0", "<i>χ</i>(<i>xy</i>)", "−<i>χ</i>(ζ<sup><i>q</i> + 1</sup>)"]])
        + P("Hier zijn θ een karakter van F<sub><i>q</i><sup>2</sup></sub><sup>×</sup> met θ ≠ θ<sup><i>q</i></sup>, en α ≠ β en <i>χ</i> karakters van F<sub><i>q</i></sub><sup>×</sup>. De twee onderste rijen hebben geen kwadraatvrij label. <b>Wat ik gecontroleerd heb</b>, voor <i>q</i> = 2, 3, 5, met alle matrices en complexe getallen: (1) het aantal karakters is het aantal klassen (<i>q</i>² − 1); (2) ⟨χ<sub><i>i</i></sub>, χ<sub><i>j</i></sub>⟩ = δ<sub><i>ij</i></sub> (grootste afwijking over alle paren: minder dan 10<sup>−12</sup>); (3) de som van de dimensies in het kwadraat is |G| (6, 48, 480), en Σ<sub><i>i</i></sub> dim χ<sub><i>i</i></sub> · χ<sub><i>i</i></sub>(<i>g</i>) is |G| in <i>g</i> = 1 en 0 elders: het karakter van de regulaire representatie. Orthonormale klassefuncties, evenveel als klassen, met precies de juiste regulaire som: dat past op de lijst van alle irreducibele karakters. Dat het <i>echte</i> karakters zijn (en geen virtuele) laat ik aan de standaardtheorie; dat is wat de bron bewijst.",
            "Here θ is a character of F<sub><i>q</i><sup>2</sup></sub><sup>×</sup> with θ ≠ θ<sup><i>q</i></sup>, and α ≠ β and <i>χ</i> are characters of F<sub><i>q</i></sub><sup>×</sup>. The two bottom rows have no squarefree label. <b>What I checked</b>, for <i>q</i> = 2, 3, 5, with all matrices and complex numbers: (1) the number of characters is the number of classes (<i>q</i>² − 1); (2) ⟨χ<sub><i>i</i></sub>, χ<sub><i>j</i></sub>⟩ = δ<sub><i>ij</i></sub> (largest deviation over all pairs: less than 10<sup>−12</sup>); (3) the sum of the squared dimensions is |G| (6, 48, 480), and Σ<sub><i>i</i></sub> dim χ<sub><i>i</i></sub> · χ<sub><i>i</i></sub>(<i>g</i>) is |G| at <i>g</i> = 1 and 0 elsewhere: the character of the regular representation. Orthonormal class functions, as many as classes, with exactly the right regular sum: that fits the list of all irreducible characters. That they are <i>real</i> characters (not virtual ones) I leave to the standard theory; that is what the source proves.")
        + P("<b>Cuspidaal.</b> De bron bewijst van elke τ<sub><i>P</i></sub> dat ze cuspidaal is, in deze vorm:",
            "<b>Cuspidal.</b> The source proves of every τ<sub><i>P</i></sub> that it is cuspidal, in this form:")
        + pre(LG + "Green/GreenTau.lean", 23, 26, "isCuspidal_greenTau", nl="<code>isCuspidal_greenTau</code>", en="<code>isCuspidal_greenTau</code>")
        + P("In GL<sub>2</sub> zijn de blokdriehoeksmatrices de bovendriehoeksmatrices [[<i>a</i>, <i>u</i>], [0, <i>d</i>]] met blokken 1 × 1. Ik lees &lsquo;gemiddelde over blokdriehoeksmatrices met gegeven diagonaal&rsquo; dus als (1/<i>q</i>) Σ<sub><i>u</i></sub> χ([[<i>a</i>, <i>u</i>], [0, <i>d</i>]]), voor elke <i>a</i>, <i>d</i> ≠ 0. Dat heb ik voor alle karakters en alle (<i>a</i>, <i>d</i>) uitgerekend: bij de cuspidale karakters is het gemiddelde <b>altijd nul</b>, bij de andere drie families niet:",
            "In GL<sub>2</sub> the block triangular matrices are the upper triangular matrices [[<i>a</i>, <i>u</i>], [0, <i>d</i>]] with 1 × 1 blocks. So I read &lsquo;mean over block triangular matrices with given diagonal&rsquo; as (1/<i>q</i>) Σ<sub><i>u</i></sub> χ([[<i>a</i>, <i>u</i>], [0, <i>d</i>]]), for every <i>a</i>, <i>d</i> ≠ 0. I computed that for all characters and all (<i>a</i>, <i>d</i>): for the cuspidal characters the mean is <b>always zero</b>, for the other three families it is not:")
        + tab([N("karakter van GL₂(F_q)", "character of GL₂(F_q)"), "<i>q</i> = 3", "<i>q</i> = 5"],
              [[N("cuspidaal", "cuspidal"), "0 / %d" % (cls[3]["nz"]["cusp"][1]), "0 / %d" % (cls[5]["nz"]["cusp"][1])]] +
              [[nm_, "%d / %d" % (cls[3]["nz"][fk][0], cls[3]["nz"][fk][1]), "%d / %d" % (cls[5]["nz"][fk][0], cls[5]["nz"][fk][1])]
               for nm_, fk in ((N("hoofdreeks", "principal series"), "ps"), ("<i>χ</i>∘det", "one"), (N("Steinberg maal <i>χ</i>", "Steinberg times <i>χ</i>"), "st"))])
        + P("Elke cel is: (aantal paren (<i>a</i>, <i>d</i>) waarbij het gemiddelde niet nul is, opgeteld over alle karakters van die familie) / (aantal paren, opgeteld over de familie). Bij de cuspidale rij staat 0, zoals het bronlemma voor <i>n</i> = 2 vraagt. Of de definitie van <code>IsCuspidal</code> in de bron letterlijk dit is, voor de blokgrootte 1 + 1, heb ik niet nagelezen; ik lees het zo uit de docstring.",
            "Each cell is: (number of pairs (<i>a</i>, <i>d</i>) where the mean is not zero, summed over all characters of that family) / (number of pairs, summed over the family). The cuspidal row says 0, as the source lemma asks for <i>n</i> = 2. Whether the definition of <code>IsCuspidal</code> in the source is literally this, for block size 1 + 1, I did not check; I read it so from the docstring.")
        + src("Gelezen als tekst: " + lnk(LG + "Shintani/LabelCharacters.lean", 462, 467) + ", " + lnk(LG + "Green/GreenTau.lean", 23, 26) + ", " + lnk(LG + "Green/LabelDegree.lean", 3, 10) + ". Wat ik niet heb gedaan: een Lean-bewijs volgen, Green (1955) lezen, of de Ξ<sub><i>c</i></sub> uit de bron (met de gekozen <i>T</i> en de tekens van <code>greenTau</code>) zelf uitrekenen. De koppeling &lsquo;label hoort bij het karakter in mijn tabel&rsquo; is de standaard (Green), niet iets wat ik in Lean controleerde.",
              "Read as text: " + lnk(LG + "Shintani/LabelCharacters.lean", 462, 467) + ", " + lnk(LG + "Green/GreenTau.lean", 23, 26) + ", " + lnk(LG + "Green/LabelDegree.lean", 3, 10) + ". What I did not do: follow a Lean proof, read Green (1955), or compute the Ξ<sub><i>c</i></sub> of the source (with the chosen <i>T</i> and the signs of <code>greenTau</code>) myself. The pairing &lsquo;this label belongs to the character in my table&rsquo; is the standard one (Green), not something I checked in Lean."))
    b += subject(4, "Gewicht in de regulaire representatie en de ondergrens", "Weight in the regular representation and the lower bound",
        P("Elke irreducibele representatie van een eindige groep <i>G</i> komt in de regulaire representatie voor met vermenigvuldiging gelijk aan haar dimensie <i>d</i>; haar <b>aandeel</b> (zeg maar gewicht) is dus <i>d</i>²/|<i>G</i>|, en de aandelen van alle irreducibele representaties tellen op tot 1. In de bron staat dat aandeel in een groepsalgebra-element, <code>labelIdem</code>:",
          "Every irreducible representation of a finite group <i>G</i> occurs in the regular representation with multiplicity equal to its dimension <i>d</i>; its <b>share</b> (its weight, if you like) is therefore <i>d</i>²/|<i>G</i>|, and the shares of all irreducible representations add up to 1. In the source that share sits in a group algebra element, <code>labelIdem</code>:")
        + pre(LG + "Green/FrobeniusOrbits.lean", 59, 60, "Ξ_c(1)/|G|", nl="<code>labelIdem</code>", en="<code>labelIdem</code>")
        + P("De coëfficiënt van <i>e</i><sub><i>c</i></sub> bij het eenheidselement is Ξ<sub><i>c</i></sub>(1)·conj Ξ<sub><i>c</i></sub>(1)/|<i>G</i>| = <i>d</i>²/|<i>G</i>|: precies het aandeel (dat lees ik rechtstreeks uit de definitie). Het lemma dat een ondergrens geeft:",
            "The coefficient of <i>e</i><sub><i>c</i></sub> at the identity is Ξ<sub><i>c</i></sub>(1)·conj Ξ<sub><i>c</i></sub>(1)/|<i>G</i>| = <i>d</i>²/|<i>G</i>|: exactly the share (I read that straight from the definition). The lemma that gives a lower bound:")
        + pre(LG + "Green/LabelDegree.lean", 32, 34, "labelIdem", nl="<code>labelChar_degree_bounds</code>", en="<code>labelChar_degree_bounds</code>")
        + P("Voor <i>r</i> = 2 zegt het: het aandeel is minstens (1 − 2/<i>q</i>)/<i>q</i>². Hier zijn de getallen uit mijn tabel van GL<sub>2</sub>, met exacte breuken:",
            "For <i>r</i> = 2 it says: the share is at least (1 − 2/<i>q</i>)/<i>q</i>². Here are the numbers from my table of GL<sub>2</sub>, with exact fractions:")
        + tab(["<i>q</i>", "|G|", N("gesplitst label: <i>d</i>²/|G|", "split label: <i>d</i>²/|G|"), N("onherleidbaar label: <i>d</i>²/|G|", "irreducible label: <i>d</i>²/|G|"), N("ondergrens (1 − 2/<i>q</i>)/<i>q</i>²", "lower bound (1 − 2/<i>q</i>)/<i>q</i>²"), N("alle labels samen", "all labels together"), N("de rest (geen label)", "the rest (no label)")],
              [[str(q), str(cls[q]["G"]),
                ("%s = %s" % (str(cls[q]["share_split"]), dec(pct(cls[q]["share_split"])))) if cls[q]["fam"]["ps"] else "-",
                "%s = %s" % (str(cls[q]["share_cusp"]), dec(pct(cls[q]["share_cusp"]))), str(cls[q]["bound"]),
                "%s = %s" % (str(cls[q]["lab_share"]), dec(pct(cls[q]["lab_share"]))), "%s = %s" % (str(cls[q]["non_share"]), dec(pct(cls[q]["non_share"])))] for q in QS])
        + P("Elke rij van de tabel is een controle van de bovenstaande ongelijkheid (ik heb ze met exacte breuken getoetst; bij <i>q</i> = 2 is de ondergrens 0). De karakters <i>zonder</i> label (<i>χ</i>∘det en Steinberg) hebben samen aandeel (1 + <i>q</i>²)/(<i>q</i>(<i>q</i>² − 1)), ongeveer 1/<i>q</i> voor grote <i>q</i>: de &lsquo;slechte&rsquo; types zijn schaars. Dat is ook de gedachte van een bestand verderop in het bewijs:",
            "Each row of the table is a check of the inequality above (I tested them with exact fractions; at <i>q</i> = 2 the bound is 0). The characters <i>without</i> a label (<i>χ</i>∘det and Steinberg) have together the share (1 + <i>q</i>²)/(<i>q</i>(<i>q</i>² − 1)), about 1/<i>q</i> for large <i>q</i>: the &lsquo;bad&rsquo; types are rare. That is also the idea of a file further on in the proof:")
        + pre("src/New/Trace/BadShare.lean", 3, 6, "Bad types have small share", nl="de kop van <code>BadShare.lean</code> (de zin loopt door op regel 7)", en="the header of <code>BadShare.lean</code> (the sentence goes on in line 7)")
        + P("Het bestand gebruikt het ondergrens-lemma letterlijk (regel " + str(u_bad) + ", <code>labelChar_degree_bounds</code>), voor een product van groepen GL<sub><i>r</i></sub>(F<sub><i>q</i></sub>) (één per plaats <i>w</i>, zo lees ik de regels rond de aanhaling). Wat ik niet heb gevolgd: de optelling over de factoren en de &lsquo;goede types&rsquo; die het bestand definieert. Dat de uitspraak in de kop (&lsquo;een veelvoud van 1/<i>q</i> per factor&rsquo;) precies mijn getal (1 + <i>q</i>²)/(<i>q</i>(<i>q</i>² − 1)) is, beweer ik niet: mijn rest is de rest voor GL<sub>2</sub> zonder een bepaalde keuze van &lsquo;goed&rsquo;.",
            "The file uses the lower-bound lemma literally (line " + str(u_bad) + ", <code>labelChar_degree_bounds</code>), for a product of groups GL<sub><i>r</i></sub>(F<sub><i>q</i></sub>) (one per place <i>w</i>, so I read the lines around the citation). What I did not follow: the summation over the factors and the &lsquo;good types&rsquo; that the file defines. That the statement in the header (&lsquo;a multiple of 1/<i>q</i> per factor&rsquo;) is exactly my number (1 + <i>q</i>²)/(<i>q</i>(<i>q</i>² − 1)) I do not claim: my rest is the rest for GL<sub>2</sub> without a particular choice of &lsquo;good&rsquo;.")
        + src("De aandelen, de som 1 en de ongelijkheid heb ik uitgerekend met de karakters uit de vorige sectie (dimensies <i>q</i> ± 1, <i>q</i>, 1) en |G| uit de telling; de ondergrens-formule komt uit de docstring van <code>labelChar_degree_bounds</code>. Het lemma zelf (voor alle <i>n</i> en <i>q</i>) heb ik niet bewezen of nagelezen.",
              "I computed the shares, the sum 1 and the inequality with the characters of the previous section (dimensions <i>q</i> ± 1, <i>q</i>, 1) and |G| from the count; the bound formula comes from the docstring of <code>labelChar_degree_bounds</code>. The lemma itself (for all <i>n</i> and <i>q</i>) I neither proved nor read through."))
    b += subject(5, "Shintani: van GL(F_{q\u00b2}) naar GL(F_q), en waar de bron dit gebruikt", "Shintani: from GL(F_{q\u00b2}) to GL(F_q), and where the source uses this",
        P("Het lichaam F<sub><i>q</i><sup>2</sup></sub> heeft de Frobenius σ: <i>x</i> ↦ <i>x</i><sup><i>q</i></sup>, die op matrices werkt door op de ingangen te werken. Twee matrices <i>g</i>, <i>g</i>′ in GL<sub><i>n</i></sub>(F<sub><i>q</i><sup>2</sup></sub>) heten <b>σ-geconjugeerd</b> als <i>g</i>′ = <i>x g</i> σ(<i>x</i>)<sup>−1</sup>; de <b>norm</b> is <i>N</i>(<i>g</i>) = <i>g</i>·σ(<i>g</i>). Voor <i>n</i> = 1 is dat de gewone norm F<sub><i>q</i><sup>2</sup></sub><sup>×</sup> → F<sub><i>q</i></sub><sup>×</sup>, <i>z</i> ↦ <i>z</i><sup><i>q</i> + 1</sup> (ik heb geteld: voor <i>q</i> = 3 neemt ze elke waarde in F<sub>3</sub><sup>×</sup> precies 4 keer aan). <b>Shintani&rsquo;s idee</b>: de σ-klassen van GL<sub><i>n</i></sub>(F<sub><i>q</i><sup>2</sup></sub>) staan via de norm in bijectie met de klassen van GL<sub><i>n</i></sub>(F<sub><i>q</i></sub>), en daardoor kun je een karakter van GL<sub><i>n</i></sub>(F<sub><i>q</i></sub>) &lsquo;optillen&rsquo;: er is een σ-stabiel karakter van GL<sub><i>n</i></sub>(F<sub><i>q</i><sup>2</sup></sub>) dat op σ-klassen de waarden van het karakter op de norm aanneemt. De kop van het bestand:",
          "The field F<sub><i>q</i><sup>2</sup></sub> has the Frobenius σ: <i>x</i> ↦ <i>x</i><sup><i>q</i></sup>, which acts on matrices by acting on the entries. Two matrices <i>g</i>, <i>g</i>′ in GL<sub><i>n</i></sub>(F<sub><i>q</i><sup>2</sup></sub>) are called <b>σ-conjugate</b> if <i>g</i>′ = <i>x g</i> σ(<i>x</i>)<sup>−1</sup>; the <b>norm</b> is <i>N</i>(<i>g</i>) = <i>g</i>·σ(<i>g</i>). For <i>n</i> = 1 that is the ordinary norm F<sub><i>q</i><sup>2</sup></sub><sup>×</sup> → F<sub><i>q</i></sub><sup>×</sup>, <i>z</i> ↦ <i>z</i><sup><i>q</i> + 1</sup> (I counted: for <i>q</i> = 3 it takes every value of F<sub>3</sub><sup>×</sup> exactly 4 times). <b>Shintani&rsquo;s idea</b>: the σ-classes of GL<sub><i>n</i></sub>(F<sub><i>q</i><sup>2</sup></sub>) are in bijection, via the norm, with the classes of GL<sub><i>n</i></sub>(F<sub><i>q</i></sub>), and so you can &lsquo;lift&rsquo; a character of GL<sub><i>n</i></sub>(F<sub><i>q</i></sub>): there is a σ-stable character of GL<sub><i>n</i></sub>(F<sub><i>q</i><sup>2</sup></sub>) that takes on σ-classes the values of the character at the norm. The header of the file:")
        + pre(LG + "Shintani/ShintaniLifting.lean", 3, 8, "Shintani descent for GL_n", nl="de kop van <code>ShintaniLifting.lean</code>", en="the header of <code>ShintaniLifting.lean</code>")
        + P("Let op: de bron zegt van zichzelf &lsquo;<i>it gives no bijection</i>&rsquo;; de bijectie hieronder is dus mijn eigen telling van het standaardverhaal, niet iets uit de bron. Wat de bron wel bewijst, is het optillen van de karakters Ξ<sub><i>c</i></sub>:",
            "Note that the source says of itself &lsquo;<i>it gives no bijection</i>&rsquo;; the bijection below is therefore my own count of the standard story, not something from the source. What the source does prove is the lifting of the characters Ξ<sub><i>c</i></sub>:")
        + pre(LG + "Shintani/ShintaniLifting.lean", 170, 175, "shintani_lift_labelChar", nl="<code>shintani_lift_labelChar</code>", en="<code>shintani_lift_labelChar</code>")
        + P("De rechterkant is mooi om te lezen: <code>c.map (algebraMap k k')</code> is hetzelfde label, gezien over het grotere lichaam. Een label over F<sub><i>q</i></sub> tilt dus op naar <i>hetzelfde</i> label over F<sub><i>q</i><sup>2</sup></sub> (als het lichaam graad 2 over F<sub><i>q</i></sub> is, een priemgetal). En een identiteit die de inwendige producten bewaart:",
            "The right-hand side reads nicely: <code>c.map (algebraMap k k')</code> is the same label, seen over the bigger field. A label over F<sub><i>q</i></sub> therefore lifts to the <i>same</i> label over F<sub><i>q</i><sup>2</sup></sub> (when the field has degree 2 over F<sub><i>q</i></sub>, a prime). And an identity that keeps inner products:")
        + pre(LG + "Shintani/ShintaniLifting.lean", 159, 162, "card_mul_classInner", nl="<code>DescendsTo.card_mul_classInner</code> (de uitspraak loopt door in regel 163)", en="<code>DescendsTo.card_mul_classInner</code> (the statement goes on in line 163)")
        + P("Het gaat over klassefuncties Φ, Ψ op het halfdirecte product van GL<sub><i>n</i></sub>(F<sub><i>q</i><sup>2</sup></sub>) met de Galoisgroep (hier orde <i>N</i> = 2), die op σ-klassen neerkomen op functies <i>F</i>, <i>G</i> op klassen van GL<sub><i>n</i></sub>(F<sub><i>q</i></sub>). Het eenvoudigste geval heb ik uitgerekend: Φ nul op GL<sub><i>n</i></sub>(F<sub><i>q</i><sup>2</sup></sub>) zelf, en Φ(<i>g</i>σ) = <i>F</i>(<i>N</i>(<i>g</i>)) op de andere nevenklasse (zelfde voor Ψ en <i>G</i>). Dan is de eerste term rechts nul en zegt de formule ⟨Φ, Ψ⟩ · 2 = ⟨<i>F</i>, <i>G</i>⟩, met links het gemiddelde over alle 2|<i>G</i>′| elementen van het halfdirecte product en rechts het gemiddelde over GL<sub><i>n</i></sub>(F<sub><i>q</i></sub>). Dat heb ik met willekeurige complexe waarden (gehele real en imaginair deel) van <i>F</i>, <i>G</i> op alle klassen nagerekend, exact.",
            "It is about class functions Φ, Ψ on the semidirect product of GL<sub><i>n</i></sub>(F<sub><i>q</i><sup>2</sup></sub>) with the Galois group (here of order <i>N</i> = 2), which on σ-classes come down to functions <i>F</i>, <i>G</i> on classes of GL<sub><i>n</i></sub>(F<sub><i>q</i></sub>). I computed the simplest case: Φ zero on GL<sub><i>n</i></sub>(F<sub><i>q</i><sup>2</sup></sub>) itself, and Φ(<i>g</i>σ) = <i>F</i>(<i>N</i>(<i>g</i>)) on the other coset (same for Ψ and <i>G</i>). Then the first term on the right is zero and the formula says ⟨Φ, Ψ⟩ · 2 = ⟨<i>F</i>, <i>G</i>⟩, with on the left the mean over all 2|<i>G</i>′| elements of the semidirect product and on the right the mean over GL<sub><i>n</i></sub>(F<sub><i>q</i></sub>). I checked that with random complex values (integer real and imaginary part) of <i>F</i>, <i>G</i> on all classes, exactly.")
        + tab([N("", ""), N("<i>q</i> = 2 (F₄ over F₂)", "<i>q</i> = 2 (F₄ over F₂)"), N("<i>q</i> = 3 (F₉ over F₃)", "<i>q</i> = 3 (F₉ over F₃)")],
              [[N("|GL₂(F_{q²})|", "|GL₂(F_{q²})|"), str(shin[2]["Gp"]), str(shin[3]["Gp"])],
               [N("aantal σ-klassen", "number of σ-classes"), str(shin[2]["ncl"]), str(shin[3]["ncl"])],
               [N("aantal klassen van GL₂(F_q)", "number of classes of GL₂(F_q)"), str(cls[2]["ncl"]), str(cls[3]["ncl"])],
               [N("groottes van de σ-klassen", "sizes of the σ-classes"), ", ".join(map(str, shin[2]["sizes"])), ", ".join(map(str, shin[3]["sizes"]))],
               [N("= |G(F_{q²})| · (grootte van de klasse van <i>N</i>(<i>g</i>)) / |G(F_q)|", "= |G(F_{q²})| · (size of the class of <i>N</i>(<i>g</i>)) / |G(F_q)|"), N("klopt voor elke klasse", "holds for every class"), N("klopt voor elke klasse", "holds for every class")],
               [N("identiteit ⟨Φ, Ψ⟩ · 2 = ⟨F, G⟩ (willekeurige F, G)", "identity ⟨Φ, Ψ⟩ · 2 = ⟨F, G⟩ (random F, G)"), N("klopt", "holds"), N("klopt", "holds")]])
        + P("De middelste rijen zijn de bijectie (en het formaat van elke σ-klasse is <i>wat je verwacht</i>: |<i>G</i>′| gedeeld door de centralisator van <i>N</i>(<i>g</i>), want de stabilisator van een σ-klasse is de centralisator van de norm in de kleine groep). Dat <i>N</i> de σ-klassen op de klassen afbeeldt en dat dat injectief en surjectief is, heb ik hier voor GL<sub>2</sub> bij <i>q</i> = 2 en 3 nagegaan; in Lean staat het niet (&lsquo;no bijection&rsquo;).",
            "The middle rows are the bijection (and the size of each σ-class is <i>what you expect</i>: |<i>G</i>′| divided by the centraliser of <i>N</i>(<i>g</i>), because the stabiliser of a σ-class is the centraliser of the norm in the small group). That <i>N</i> maps the σ-classes to the classes and that this is injective and surjective I checked here for GL<sub>2</sub> at <i>q</i> = 2 and 3; it is not in Lean (&lsquo;no bijection&rsquo;).")
        + P("<b>Waar het bewijs dit gebruikt.</b> Ik heb de import-grafiek van de gepinde bron zelf uitgerekend (" + str(len(imps)) + " modules): alle " + str(len(loc)) + " bestanden van <code>Lib/LocalGL</code> (" + str(tot_lines) + " regels) staan in de importafsluiting van <code>New.Main</code>, en " + str(len(direct)) + " bestanden daarbuiten importeren er rechtstreeks een. Voor de eindige-groepkant:",
            "<b>Where the proof uses this.</b> I computed the import graph of the pinned source myself (" + str(len(imps)) + " modules): all " + str(len(loc)) + " files of <code>Lib/LocalGL</code> (" + str(tot_lines) + " lines) are in the import closure of <code>New.Main</code>, and " + str(len(direct)) + " files outside it import one directly. For the finite-group side:")
        + tab([N("bestand in LocalGL", "file in LocalGL"), N("rechtstreekse importeur (regel van de import)", "direct importer (line of the import)"), N("benoemd gebruik (regel)", "named use (line)"), N("kortste importketen naar <code>New.Main</code>", "shortest import chain to <code>New.Main</code>")],
              [[lnk(LG + "Green/LabelIdempotents.lean"), lnk(rel_of("Lib.Adelic.Hecke.ClassSumBounds"), imp_line("Lib.Adelic.Hecke.ClassSumBounds", "Lib.LocalGL.Green.LabelIdempotents")) + "; " + lnk(rel_of("Lib.General.Groups.CentralConvolution"), imp_line("Lib.General.Groups.CentralConvolution", "Lib.LocalGL.Green.LabelIdempotents")) + "; " + lnk(rel_of("Lib.Weil.CompactLift.RallisFormula"), imp_line("Lib.Weil.CompactLift.RallisFormula", "Lib.LocalGL.Green.LabelIdempotents")), "-", str(len(inpath["Lib.LocalGL.Green.LabelIdempotents"]) - 1)],
               [lnk(LG + "Green/FrobeniusOrbits.lean"), "-", "<code>labelIdem</code>: " + lnk("src/New/Trace/BadShare.lean", u_bad), str(len(inpath["Lib.LocalGL.Green.FrobeniusOrbits"]) - 1)],
               [lnk(LG + "Green/LabelDegree.lean"), "-", "<code>labelChar_degree_bounds</code>: " + lnk("src/New/Trace/BadShare.lean", u_bad), str(len(inpath["Lib.LocalGL.Green.LabelDegree"]) - 1)],
               [lnk(LG + "Green/GreenTau.lean"), lnk(rel_of("Lib.GaloisRep.LocalGlobal.TameExponent"), imp_line("Lib.GaloisRep.LocalGlobal.TameExponent", "Lib.LocalGL.Green.GreenTau")) + "; " + lnk(rel_of("Lib.General.Algebra.FaithfulChar"), imp_line("Lib.General.Algebra.FaithfulChar", "Lib.LocalGL.Green.GreenTau")), "-", str(len(inpath["Lib.LocalGL.Green.GreenTau"]) - 1)],
               [lnk(LG + "Green/CuspidalAtScalars.lean"), lnk(rel_of("New.TwistedHecke.Counting"), imp_line("New.TwistedHecke.Counting", "Lib.LocalGL.Green.CuspidalAtScalars")), "-", str(len(inpath["Lib.LocalGL.Green.CuspidalAtScalars"]) - 1)],
               [lnk(LG + "Shintani/ShintaniLifting.lean"), lnk(rel_of("Lib.GaloisRep.LocalGlobal.ParahoricTypeLabel"), imp_line("Lib.GaloisRep.LocalGlobal.ParahoricTypeLabel", "Lib.LocalGL.Shintani.ShintaniLifting")), "<code>shintani_lift_labelChar</code>: " + lnk("src/Lib/GaloisRep/LocalGlobal/LabelCompatibility.lean", u_label), str(len(inpath["Lib.LocalGL.Shintani.ShintaniLifting"]) - 1)]])
        + P("De kolom &lsquo;kortste importketen&rsquo; telt het aantal import-stappen van <code>New.Main</code> naar het bestand (een breedte-eerst-zoektocht in de grafiek, die ik zelf draaide); het zegt dat het bestand <i>meegecompileerd</i> wordt, niet dat de eindstelling logisch op elke uitspraak erin leunt. Het &lsquo;benoemde gebruik&rsquo; is een zoektocht naar de naam van het lemma (de regel is gecontroleerd). Opvallend: <code>labelIdem</code> en de ondergrens worden aangehaald in <code>New/Trace</code>, dat over het aandeel van slechte types gaat; hoe dat in de stellingen A, B, C (<a href=\"l3-3.html\">3.3</a>) past, heb ik niet gevolgd; de ketens van <a href=\"l3-5.html\">3.5</a> en de twists van <a href=\"l4-1.html\">4.1</a> zijn de plaatsen waar ik het verwacht, maar dat is een verwachting. De rol van de lokale type-labels bij de Hecke-polynomen staat in <a href=\"l9-2.html\">9.2</a>.",
            "The column &lsquo;shortest import chain&rsquo; counts the import steps from <code>New.Main</code> to the file (a breadth-first search in the graph, which I ran myself); it says the file is <i>compiled in</i>, not that the final theorem logically leans on every statement in it. The &lsquo;named use&rsquo; is a search for the name of the lemma (the line is checked). Striking: <code>labelIdem</code> and the lower bound are cited in <code>New/Trace</code>, which is about the share of bad types; how that fits theorems A, B, C (<a href=\"l3-3.html\">3.3</a>) I did not follow; the chains of <a href=\"l3-5.html\">3.5</a> and the twists of <a href=\"l4-1.html\">4.1</a> are the places where I expect it, but that is an expectation. The role of the local type labels in the Hecke polynomials is in <a href=\"l9-2.html\">9.2</a>.")
        + src("Gelezen als tekst: " + lnk(LG + "Shintani/ShintaniLifting.lean", 3, 8) + ", " + lnk(LG + "Shintani/ShintaniLifting.lean", 159, 162) + ", " + lnk(LG + "Shintani/ShintaniLifting.lean", 170, 175) + " en de koppen van <code>LabelCharacters.lean</code> (" + lnk(LG + "Shintani/LabelCharacters.lean", 4, 14) + "). Shintani (1976) en Silberger-Zink (2008) heb ik niet gelezen. Het optillen van <i>karakters</i> (de waarden van het optilkarakter) heb ik niet uitgerekend, alleen de combinatoriek eromheen (klassen, groottes, het inwendig product van twee functies op de norm).",
              "Read as text: " + lnk(LG + "Shintani/ShintaniLifting.lean", 3, 8) + ", " + lnk(LG + "Shintani/ShintaniLifting.lean", 159, 162) + ", " + lnk(LG + "Shintani/ShintaniLifting.lean", 170, 175) + " and the headers of <code>LabelCharacters.lean</code> (" + lnk(LG + "Shintani/LabelCharacters.lean", 4, 14) + "). I did not read Shintani (1976) or Silberger-Zink (2008). The lifting of <i>characters</i> (the values of the lifted character) I did not compute, only the combinatorics around it (classes, sizes, the inner product of two functions on the norm)."))
    b += subject("\u2713", "Controleer jezelf", "Check yourself", quiz([
        ("Hoeveel conjugatieklassen heeft GL\u2082(F\u2083)?", "How many conjugacy classes does GL\u2082(F\u2083) have?", "a",
         [("8", "8"), ("6", "6"), ("12", "12")]),
        ("Wat is een label in de bron?", "What is a label in the source?", "b",
         [("een conjugatieklasse van matrices", "a conjugacy class of matrices"), ("een monische, kwadraatvrije veelterm met constante term ongelijk aan nul", "a monic, squarefree polynomial with nonzero constant term"), ("een karakter van F_q", "a character of F_q")]),
        ("Hoeveel \u03c3-klassen heeft GL\u2082(F\u2084) voor de Frobenius van F\u2084 over F\u2082?", "How many \u03c3-classes does GL\u2082(F\u2084) have for the Frobenius of F\u2084 over F\u2082?", "c",
         [("180", "180"), ("6", "6"), ("3", "3")])]))
    js103 = r"""function lbMd(x,q){return ((x%q)+q)%q;}
function lbField(q){
 var n=q*q,a=-1,b=-1,A,B,x,ok,g,i,exps=null;
 for(A=0;A<q&&a<0;A++)for(B=1;B<q&&a<0;B++){ok=true;for(x=0;x<q;x++)if(lbMd(x*x-A*x-B,q)===0){ok=false;break;}if(ok){a=A;b=B;}}
 function idx(u,v){return lbMd(u,q)+q*lbMd(v,q);}
 function mul(x,y){var u1=x%q,v1=Math.floor(x/q),u2=y%q,v2=Math.floor(y/q);return idx(u1*u2+b*v1*v2,u1*v2+u2*v1+a*v1*v2);}
 function add(x,y){return idx(x%q+y%q,Math.floor(x/q)+Math.floor(y/q));}
 for(g=2;g<n&&exps===null;g++){var p=[1],nx;while(true){nx=mul(p[p.length-1],g);if(nx===1)break;p.push(nx);}if(p.length===n-1)exps=p;}
 var dl={};for(i=0;i<exps.length;i++)dl[exps[i]]=i;
 return {n:n,exps:exps,dl:dl,mul:mul,add:add};}
function lbRows(q){
 var F=lbField(q),m=q*q-1,rows=[],x,y,j,qj,z,s,t,D;
 for(x=1;x<q;x++)for(y=x+1;y<q;y++)rows.push(['split','{'+(F.dl[x]/(q+1))+', '+(F.dl[y]/(q+1))+'}','X\u00b2 + '+lbMd(-(x+y),q)+' X + '+((x*y)%q),q+1]);
 for(j=0;j<m;j++){qj=(q*j)%m;if(qj!==j&&j<qj){z=F.exps[j];s=F.exps[qj];t=F.add(z,s);D=F.mul(z,s);rows.push(['irr','{'+j+', '+qj+'}','X\u00b2 + '+lbMd(-t,q)+' X + '+D,q-1]);}}
 return rows;}
function lb(){var q=parseInt(document.getElementById('lbq').value,10),rows=lbRows(q),i,h;
 function B(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
 var ns=0,ni=0;for(i=0;i<rows.length;i++){if(rows[i][0]==='split')ns++;else ni++;}
 var G=q*(q-1)*(q-1)*(q+1),lab=ns*(q+1)*(q+1)+ni*(q-1)*(q-1),non=(q-1)*(1+q*q);
 h='<table class="nice"><tr><th>'+B('soort','kind')+'</th><th>'+B('label (veelterm)','label (polynomial)')+'</th><th>'+B('baan / paar','orbit / pair')+'</th><th>'+B('dimensie','dimension')+'</th></tr>';
 for(i=0;i<rows.length;i++){var r=rows[i];h+='<tr><td>'+(r[0]==='split'?B('gesplitst','split'):B('onherleidbaar','irreducible'))+'</td><td><i>'+r[2]+'</i></td><td>'+r[1]+'</td><td>'+r[3]+'</td></tr>';}
 h+='</table><p class="caption">'+B(rows.length+(rows.length===1?' label':' labels')+' = '+ns+' gesplitst + '+ni+' onherleidbaar; (q \u2212 1)\u00b2 = '+((q-1)*(q-1))+'. Dimensies in het kwadraat: '+lab+', plus '+non+' van de 2(q \u2212 1) karakters zonder label, samen '+(lab+non)+' = |G| = '+G+'.',rows.length+(rows.length===1?' label':' labels')+' = '+ns+' split + '+ni+' irreducible; (q \u2212 1)\u00b2 = '+((q-1)*(q-1))+'. Squared dimensions: '+lab+', plus '+non+' from the 2(q \u2212 1) characters without a label, together '+(lab+non)+' = |G| = '+G+'.')+'</p>';
 document.getElementById('lbout').innerHTML=h;}
document.addEventListener('DOMContentLoaded',lb);"""
    L["l10-3"] = page("10.3", "l10-2.html", "l10-4.html",
        ("GL\u2099 over een eindig lichaam: Green en Shintani", "GL\u2099 over a finite field: Green and Shintani"),
        ("De eindige groep GL\u2099(F_q) en haar karakters, genoemd door veeltermen (Green), en het optillen naar een groter lichaam (Shintani): de ideeën, in GL\u2082 voor kleine q helemaal na te rekenen.",
         "The finite group GL\u2099(F_q) and its characters, named by polynomials (Green), and the lifting to a bigger field (Shintani): the ideas, in GL\u2082 for small q fully recomputable."),
        b, js103,
        status=status("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Het bewijs waar dit bij hoort is een door Lean gecontroleerd beweerd bewijs, niet door referenten beoordeeld. Deze les is door AI geschreven op niveau C: alleen het idee. Ik heb GL<sub>2</sub>(F<sub><i>q</i></sub>) voor <i>q</i> = 2, 3, 5 helemaal uitgerekend (klassen, de karaktertabel, aandelen, en voor Shintani de σ-klassen van GL<sub>2</sub>(F<sub>4</sub>) en GL<sub>2</sub>(F<sub>9</sub>)); de formules van de karaktertabel zijn standaard en door mij gecontroleerd, niet afgeleid. De Lean-regels zijn letterlijk uit de bron geknipt; hun uitleg is mijn lezing van de kop en de uitspraak, geen bewijs heb ik gevolgd. Green (1955), Shintani (1976) en Silberger-Zink (2008) heb ik niet gelezen. De Ξ<sub><i>c</i></sub> van de bron heb ik niet zelf uitgerekend.",
                      "Not a proof of the Riemann hypothesis, and not checked by a human. The proof this belongs to is a Lean-checked claimed proof, not refereed. This lesson was written by AI at level C: the idea only. I computed GL<sub>2</sub>(F<sub><i>q</i></sub>) completely for <i>q</i> = 2, 3, 5 (classes, the character table, shares, and for Shintani the σ-classes of GL<sub>2</sub>(F<sub>4</sub>) and GL<sub>2</sub>(F<sub>9</sub>)); the formulas of the character table are standard and checked by me, not derived. The Lean lines are quoted verbatim from the source; their explanation is my reading of the header and the statement, I followed no proof. I did not read Green (1955), Shintani (1976) or Silberger-Zink (2008). I did not compute the Ξ<sub><i>c</i></sub> of the source myself."))

    # ================================================================== 10.4
    b = ""
    b += subject(1, "De lokale Hecke-operatoren: tellen met roosters", "The local Hecke operators: counting with lattices",
        P("Neem een priemgetal <i>p</i>, de gehele <i>p</i>-adische getallen ℤ<sub><i>p</i></sub> en de groep GL<sub><i>N</i></sub>(ℚ<sub><i>p</i></sub>) met de compacte ondergroep <i>K</i> = GL<sub><i>N</i></sub>(ℤ<sub><i>p</i></sub>). (Bij een getallenlichaam staat ℤ<sub><i>p</i></sub> voor de gehele elementen van het lokale lichaam bij een plaats <i>w</i>, met restveld F<sub><i>q</i></sub>; ik reken hieronder met <i>q</i> = <i>p</i>.) Een vector in een representatie van GL<sub><i>N</i></sub>(ℚ<sub><i>p</i></sub>) die door heel <i>K</i> vast blijft heet <b>sferisch</b>. Op zulke vectoren werken de Hecke-operatoren <i>T</i><sub><i>j</i></sub>, <i>j</i> = 0, …, <i>N</i>: de som van <i>ρ</i>(<i>g</i>) over de linker-nevenklassen <i>gK</i> in de dubbele nevenklasse van diag(<i>p</i>, …, <i>p</i>, 1, …, 1) (<i>j</i> keer <i>p</i>). De bron definieert die dubbele nevenklasse zo:",
          "Take a prime <i>p</i>, the <i>p</i>-adic integers ℤ<sub><i>p</i></sub> and the group GL<sub><i>N</i></sub>(ℚ<sub><i>p</i></sub>) with the compact subgroup <i>K</i> = GL<sub><i>N</i></sub>(ℤ<sub><i>p</i></sub>). (For a number field ℤ<sub><i>p</i></sub> stands for the integers of the local field at a place <i>w</i>, with residue field F<sub><i>q</i></sub>; below I compute with <i>q</i> = <i>p</i>.) A vector in a representation of GL<sub><i>N</i></sub>(ℚ<sub><i>p</i></sub>) that stays fixed under all of <i>K</i> is called <b>spherical</b>. On such vectors act the Hecke operators <i>T</i><sub><i>j</i></sub>, <i>j</i> = 0, …, <i>N</i>: the sum of <i>ρ</i>(<i>g</i>) over the left cosets <i>gK</i> in the double coset of diag(<i>p</i>, …, <i>p</i>, 1, …, 1) (<i>j</i> times <i>p</i>). The source defines that double coset so:")
        + pre("src/Lib/Adelic/Unitary/SpaceDefs.lean", 75, 78, "basicDoubleCoset", nl="<code>basicDoubleCoset</code>", en="<code>basicDoubleCoset</code>")
        + P("Lees: <i>g</i> en ϖ<i>g</i><sup>−1</sup> hebben gehele ingangen (ϖ een uniformisator, hier <i>p</i>) en det <i>g</i> heeft orde <i>j</i>. Een nevenklasse <i>gK</i> is een <b>rooster</b> <i>L</i> = <i>g</i>ℤ<sub><i>p</i></sub><sup><i>N</i></sup>; de voorwaarden zeggen <i>p</i>ℤ<sub><i>p</i></sub><sup><i>N</i></sup> ⊂ <i>L</i> ⊂ ℤ<sub><i>p</i></sub><sup><i>N</i></sup> met index <i>p</i><sup><i>j</i></sup>. Zulke roosters zijn de deelruimten van dimensie <i>N</i> − <i>j</i> van ℤ<sub><i>p</i></sub><sup><i>N</i></sup>/<i>p</i> = F<sub><i>p</i></sub><sup><i>N</i></sup>. Het aantal nevenklassen is dus een <b>Gaussische binomiaal</b>. Ik heb de deelruimten opgesomd en geteld:",
            "Read: <i>g</i> and ϖ<i>g</i><sup>−1</sup> have integral entries (ϖ a uniformiser, here <i>p</i>) and det <i>g</i> has order <i>j</i>. A coset <i>gK</i> is a <b>lattice</b> <i>L</i> = <i>g</i>ℤ<sub><i>p</i></sub><sup><i>N</i></sup>; the conditions say <i>p</i>ℤ<sub><i>p</i></sub><sup><i>N</i></sup> ⊂ <i>L</i> ⊂ ℤ<sub><i>p</i></sub><sup><i>N</i></sup> with index <i>p</i><sup><i>j</i></sup>. Such lattices are the subspaces of dimension <i>N</i> − <i>j</i> of ℤ<sub><i>p</i></sub><sup><i>N</i></sup>/<i>p</i> = F<sub><i>p</i></sub><sup><i>N</i></sup>. The number of cosets is therefore a <b>Gaussian binomial</b>. I listed the subspaces and counted them:")
        + tab(["<i>p</i>", "<i>N</i>", N("aantal nevenklassen in <i>T</i><sub><i>j</i></sub>, <i>j</i> = 0, 1, …, <i>N</i>", "number of cosets in <i>T</i><sub><i>j</i></sub>, <i>j</i> = 0, 1, …, <i>N</i>")],
              [[str(p), str(Nn), ", ".join(map(str, counts))] for (p, Nn, counts) in gb_rows])
        + P("Op de <b>triviale representatie</b> (de vector 1) werkt elke <i>g</i> als 1; dan is <i>t</i><sub><i>j</i></sub> dit aantal. De bron definieert de Hecke-veelterm van een sferische eigenvector zo:",
            "On the <b>trivial representation</b> (the vector 1) every <i>g</i> acts as 1; then <i>t</i><sub><i>j</i></sub> is this number. The source defines the Hecke polynomial of a spherical eigenvector so:")
        + pre("src/Lib/Weil/Unramified/SphericalHecke.lean", 122, 125, "heckePoly", nl="<code>heckePoly</code>", en="<code>heckePoly</code>")
        + P("Ik heb de veelterm Σ<sub><i>j</i></sub> (−1)<sup><i>j</i></sup> <i>p</i><sup><i>j</i>(<i>j</i>−1)/2</sup> <i>t</i><sub><i>j</i></sub> <i>X</i><sup><i>N</i>−<i>j</i></sup> met de getallen uit de tabel uitgeschreven en vergeleken met het product ∏<sub><i>i</i> &lt; <i>N</i></sub> (<i>X</i> − <i>p</i><sup><i>i</i></sup>): ze zijn gelijk voor alle zeven rijen van de tabel. Bijvoorbeeld <i>N</i> = 3, <i>p</i> = 2: <i>X</i>³ − 7<i>X</i>² + 14<i>X</i> − 8 = (<i>X</i> − 1)(<i>X</i> − 2)(<i>X</i> − 4). <b>De wortels van de triviale representatie zijn 1, <i>p</i>, …, <i>p</i><sup><i>N</i>−1</sup>: een &lsquo;string&rsquo;.</b> Voor een algemene sferische vector zijn de wortels de Satake-parameters, tot een vaste factor <i>q</i><sup>(<i>N</i>−1)/2</sup>: dat is mijn lezing van de normalisatie, afgeleid uit het geval van de triviale representatie (daar zijn de &lsquo;unitair genormaliseerde&rsquo; parameters <i>q</i><sup>(<i>N</i>−1)/2</sup>, …, <i>q</i><sup>−(<i>N</i>−1)/2</sup>, de standaardwaarde, zoals ik die ken); ik heb het niet in de bron nagekeken.",
            "I wrote out the polynomial Σ<sub><i>j</i></sub> (−1)<sup><i>j</i></sup> <i>p</i><sup><i>j</i>(<i>j</i>−1)/2</sup> <i>t</i><sub><i>j</i></sub> <i>X</i><sup><i>N</i>−<i>j</i></sup> with the numbers from the table and compared it with the product ∏<sub><i>i</i> &lt; <i>N</i></sub> (<i>X</i> − <i>p</i><sup><i>i</i></sup>): they are equal for all seven rows of the table. For example <i>N</i> = 3, <i>p</i> = 2: <i>X</i>³ − 7<i>X</i>² + 14<i>X</i> − 8 = (<i>X</i> − 1)(<i>X</i> − 2)(<i>X</i> − 4). <b>The roots for the trivial representation are 1, <i>p</i>, …, <i>p</i><sup><i>N</i>−1</sup>: a &lsquo;string&rsquo;.</b> For a general spherical vector the roots are the Satake parameters, up to a fixed factor <i>q</i><sup>(<i>N</i>−1)/2</sup>: that is my reading of the normalisation, derived from the trivial-representation case (there the &lsquo;unitarily normalised&rsquo; parameters are <i>q</i><sup>(<i>N</i>−1)/2</sup>, …, <i>q</i><sup>−(<i>N</i>−1)/2</sup>, the standard value as I know it); I did not check it in the source.")
        + src("De aantallen en de gelijkheid van veeltermen heb ik zelf uitgerekend (alle deelruimten van F<sub><i>p</i></sub><sup><i>N</i></sup> opgesomd; <i>N</i> = 4 alleen voor <i>p</i> = 2, 3). Bron: " + lnk("src/Lib/Adelic/Unitary/SpaceDefs.lean", 75, 78) + ", " + lnk("src/Lib/Weil/Unramified/SphericalHecke.lean", 122, 125) + ". Dat de Hecke-operator van de bron precies deze som is (met <i>K</i> van maat 1), lees ik uit de docstring van <code>partialHecke</code> (" + lnk(LG + "Iwahori/HeckeCounts.lean", u_partial) + ": &lsquo;the sum of ρ(<i>g</i>) over the lattices&rsquo;); de definitie van <code>heckeFun</code> heb ik niet gelezen. De link met de les over de Hecke-overdracht staat in <a href=\"l9-2.html\">9.2</a>.",
              "I computed the counts and the equality of polynomials myself (all subspaces of F<sub><i>p</i></sub><sup><i>N</i></sup> listed; <i>N</i> = 4 only for <i>p</i> = 2, 3). Source: " + lnk("src/Lib/Adelic/Unitary/SpaceDefs.lean", 75, 78) + ", " + lnk("src/Lib/Weil/Unramified/SphericalHecke.lean", 122, 125) + ". That the Hecke operator of the source is exactly this sum (with <i>K</i> of measure 1) I read from the docstring of <code>partialHecke</code> (" + lnk(LG + "Iwahori/HeckeCounts.lean", u_partial) + ": &lsquo;the sum of ρ(<i>g</i>) over the lattices&rsquo;); I did not read the definition of <code>heckeFun</code>. The link with the lesson on the Hecke transfer is in <a href=\"l9-2.html\">9.2</a>."))
    b += subject(2, "Iwahori: dieper dan sferisch", "Iwahori: deeper than spherical",
        P("Sferische vectoren zijn niet genoeg: het bewijs werkt ook met vectoren die alleen vast zijn onder een kleinere groep, de <b>Iwahori-groep</b> <i>I</i> (matrices in GL<sub><i>N</i></sub>(ℤ<sub><i>p</i></sub>) die modulo <i>p</i> bovendriehoeks zijn) en nog kleiner, de <b>pro-<i>p</i>-Iwahori-groep</b> <i>I</i><sub>1</sub> (daarbij ook diagonaal ≡ 1 modulo <i>p</i>). De ruimte van <i>I</i><sub>1</sub>-vaste vectoren is groter en erop werkt een veel fijner stel operatoren, <i>U</i><sub><i>t</i></sub>, voor diagonaalmatrices <i>t</i>. De map <code>LocalGL/Iwahori</code> (6 bestanden, " + str(sum(with_lines[m] for m in loc if ".Iwahori." in m)) + " regels) werkt dat uit. De kop van het Tadić-bestand zegt in één zin wat de bedoeling is:",
          "Spherical vectors are not enough: the proof also works with vectors that are only fixed by a smaller group, the <b>Iwahori group</b> <i>I</i> (matrices in GL<sub><i>N</i></sub>(ℤ<sub><i>p</i></sub>) that are upper triangular modulo <i>p</i>) and smaller still, the <b>pro-<i>p</i> Iwahori group</b> <i>I</i><sub>1</sub> (with also the diagonal ≡ 1 modulo <i>p</i>). The space of <i>I</i><sub>1</sub>-fixed vectors is bigger and a much finer set of operators acts on it, <i>U</i><sub><i>t</i></sub>, for diagonal matrices <i>t</i>. The folder <code>LocalGL/Iwahori</code> (6 files, " + str(sum(with_lines[m] for m in loc if ".Iwahori." in m)) + " lines) works that out. The header of the Tadi\u0107 file says in one sentence what the purpose is:")
        + pre("src/Lib/LocalGL/Tadic/ChainLemma.lean", 11, 14, "operators U_t on fixed vectors replace Jacquet modules", nl="de kop van <code>ChainLemma.lean</code>", en="the header of <code>ChainLemma.lean</code>")
        + P("&lsquo;Jacquet-modulen&rsquo; zijn de standaardmanier om de &lsquo;exponenten&rsquo; van een representatie te lezen (de karakters waarmee de diagonaal werkt); hier worden ze vervangen door eigenvectoren van de <i>U</i><sub><i>t</i></sub> op vaste vectoren, en dat is de keuze van de bron (mijn lezing van de kop). Eén telling zit er direct in:",
            "&lsquo;Jacquet modules&rsquo; are the standard way to read the &lsquo;exponents&rsquo; of a representation (the characters by which the diagonal acts); here they are replaced by eigenvectors of the <i>U</i><sub><i>t</i></sub> on fixed vectors, and that is the choice of the source (my reading of the header). One count is in it directly:")
        + pre(LG + "Iwahori/HeckeCounts.lean", 22, 28, "iwahoriDegree", nl="<code>iwahoriDegree</code> en de docstring van <code>hecke_dominant_eq_iwahoriDegree_smul</code>", en="<code>iwahoriDegree</code> and the docstring of <code>hecke_dominant_eq_iwahoriDegree_smul</code>")
        + P("De Hecke-operator van de dubbele nevenklasse <i>I</i><sub>1</sub><i>tI</i><sub>1</sub> op <i>I</i><sub>1</sub>-vaste vectoren is dus een getal maal <i>U</i><sub><i>t</i></sub>, en dat getal is het aantal nevenklassen in <i>I</i><sub>1</sub><i>tI</i><sub>1</sub>/<i>I</i><sub>1</sub>: ∏<sub><i>i</i>&lt;<i>j</i></sub> ‖<i>t</i><sub><i>j</i></sub>/<i>t</i><sub><i>i</i></sub>‖. Dat getal heb ik voor GL<sub>2</sub> met een telling gecontroleerd: het aantal nevenklassen is de index van <i>I</i><sub>1</sub> ∩ <i>tI</i><sub>1</sub><i>t</i><sup>−1</sup> in <i>I</i><sub>1</sub>, die ik in GL<sub>2</sub>(ℤ/<i>p</i><sup><i>m</i></sup>) geteld heb (voor <i>t</i> = diag(<i>p</i><sup><i>a</i><sub>1</sub></sup>, <i>p</i><sup><i>a</i><sub>2</sub></sup>) met <i>a</i><sub>1</sub> ≥ <i>a</i><sub>2</sub>; de norm van <i>p</i> is 1/<i>p</i>):",
            "So the Hecke operator of the double coset <i>I</i><sub>1</sub><i>tI</i><sub>1</sub> on <i>I</i><sub>1</sub>-fixed vectors is a number times <i>U</i><sub><i>t</i></sub>, and that number is the count of cosets in <i>I</i><sub>1</sub><i>tI</i><sub>1</sub>/<i>I</i><sub>1</sub>: ∏<sub><i>i</i>&lt;<i>j</i></sub> ‖<i>t</i><sub><i>j</i></sub>/<i>t</i><sub><i>i</i></sub>‖. I checked that number for GL<sub>2</sub> with a count: the number of cosets is the index of <i>I</i><sub>1</sub> ∩ <i>tI</i><sub>1</sub><i>t</i><sup>−1</sup> in <i>I</i><sub>1</sub>, which I counted in GL<sub>2</sub>(ℤ/<i>p</i><sup><i>m</i></sup>) (for <i>t</i> = diag(<i>p</i><sup><i>a</i><sub>1</sub></sup>, <i>p</i><sup><i>a</i><sub>2</sub></sup>) with <i>a</i><sub>1</sub> ≥ <i>a</i><sub>2</sub>; the norm of <i>p</i> is 1/<i>p</i>):")
        + tab(["<i>p</i>", "(<i>a</i><sub>1</sub>, <i>a</i><sub>2</sub>)", N("index geteld", "index counted"), N("∏ ‖<i>t</i><sub>2</sub>/<i>t</i><sub>1</sub>‖ = <i>p</i><sup><i>a</i><sub>1</sub> − <i>a</i><sub>2</sub></sup>", "∏ ‖<i>t</i><sub>2</sub>/<i>t</i><sub>1</sub>‖ = <i>p</i><sup><i>a</i><sub>1</sub> − <i>a</i><sub>2</sub></sup>")],
              [[str(p), "(%d, %d)" % a, str(ix), str(p ** (a[0] - a[1]))] for (p, a, ix) in iw_rows])
        + P("Voor GL<sub>3</sub> en <i>t</i> = diag(<i>p</i><sup>2</sup>, <i>p</i>, 1) geeft de formule <i>p</i><sup>1+2+1</sup> = <i>p</i><sup>4</sup>: 16 voor <i>p</i> = 2 en 81 voor <i>p</i> = 3 (alleen de formule, niet geteld). In de tabel is het geteld; de formule van de bron staat voor alle <i>N</i>.",
            "For GL<sub>3</sub> and <i>t</i> = diag(<i>p</i><sup>2</sup>, <i>p</i>, 1) the formula gives <i>p</i><sup>1+2+1</sup> = <i>p</i><sup>4</sup>: 16 for <i>p</i> = 2 and 81 for <i>p</i> = 3 (only the formula, not counted). In the table it is counted; the formula of the source is for all <i>N</i>.")
        + P("Wat ik van de overige vijf bestanden weet, is hun kop (de zin &lsquo;This file:&rsquo;): <code>ExponentOfLabel</code> (een type van diepte nul geïnduceerd door determinant-karakters geeft een gesorteerde tamme Iwahori-eigenvector), <code>HeckeOnLineStabiliser</code> (de <i>U</i>-operator van diag(ϖ, 1, …, 1) bewaart de karakter-eigenruimten van de parahoor-groep die een lijn vastlegt), <code>IwahoriConjugation</code> (elementen van <i>I</i><sub>1</sub><i>tI</i><sub>1</sub> met strikt dominante <i>t</i> zijn getwist geconjugeerd naar de torus), <code>IwahoriInjective</code> (kwadratische relatie van de Iwahori-Hecke-algebra; een strikt dominante <i>U</i>-operator is injectief) en <code>SortedExponents</code> (exponenten sorteren). Ik heb ze alleen op kop gelezen en geen bewijs gevolgd.",
            "What I know of the other five files is their header (the sentence &lsquo;This file:&rsquo;): <code>ExponentOfLabel</code> (a depth-zero type induced from determinant characters gives a sorted tame Iwahori eigenvector), <code>HeckeOnLineStabiliser</code> (the <i>U</i> operator of diag(ϖ, 1, …, 1) preserves the character eigenspaces of the parahoric that fixes a line), <code>IwahoriConjugation</code> (elements of <i>I</i><sub>1</sub><i>tI</i><sub>1</sub> with strictly dominant <i>t</i> are twisted-conjugate into the torus), <code>IwahoriInjective</code> (quadratic relation of the Iwahori Hecke algebra; some strictly dominant <i>U</i> operator is injective) and <code>SortedExponents</code> (sorting exponents). I read them by header only and followed no proof.")
        + src("Gelezen als tekst: " + lnk(LG + "Iwahori/HeckeCounts.lean", 22, 28) + " (en de volgende regels) en de koppen van de andere bestanden (" + lnk(LG + "Iwahori/ExponentOfLabel.lean", 3, 12) + "). De index heb ik zelf uitgerekend (modulo <i>p</i><sup><i>m</i></sup> met <i>m</i> groot genoeg, <i>p</i> = 2, 3). Hoe de bron de aantallen bewijst (via <code>C = ∏ O/(t_i/t_j)</code>, zie het bewijs) heb ik niet gevolgd. Gebruik in het bewijs: de formule wordt aangehaald in " + lnk("src/Lib/GaloisRep/BaseChange/BaseChangeEigenchar.lean", u_iw) + " (<code>hecke_dominant_eq_iwahoriDegree_smul</code>).",
              "Read as text: " + lnk(LG + "Iwahori/HeckeCounts.lean", 22, 28) + " (and the lines after it) and the headers of the other files (" + lnk(LG + "Iwahori/ExponentOfLabel.lean", 3, 12) + "). I computed the index myself (modulo <i>p</i><sup><i>m</i></sup> with <i>m</i> large enough, <i>p</i> = 2, 3). How the source proves the counts (via <code>C = ∏ O/(t_i/t_j)</code>, see the proof) I did not follow. Use in the proof: the formula is cited in " + lnk("src/Lib/GaloisRep/BaseChange/BaseChangeEigenchar.lean", u_iw) + " (<code>hecke_dominant_eq_iwahoriDegree_smul</code>)."))
    b += subject(3, "Tadi\u0107: Satake-parameters komen in strings", "Tadi\u0107: Satake parameters come in strings",
        P("Tadi\u0107 (1986) classificeerde de <b>unitaire</b> representaties van GL<sub><i>N</i></sub>(ℚ<sub><i>p</i></sub>). Het bewijs gebruikt daarvan maar een klein stuk: wat de unitariteit zegt over de <b>wortels van de Hecke-veelterm</b> van een sferische vector. Dit zijn de twee uitspraken van de bron:",
          "Tadi\u0107 (1986) classified the <b>unitary</b> representations of GL<sub><i>N</i></sub>(ℚ<sub><i>p</i></sub>). The proof uses only a small piece of it: what unitarity says about the <b>roots of the Hecke polynomial</b> of a spherical vector. These are the two statements of the source:")
        + pre(LG + "Tadic/ChainLemma.lean", 73, 78, "Chain lemma", nl="<code>chain_lemma</code> (docstring)", en="<code>chain_lemma</code> (docstring)")
        + pre(LG + "Tadic/ChainLemma.lean", 161, 167, "isRoot_string_of_norm", nl="<code>isRoot_string_of_norm</code>", en="<code>isRoot_string_of_norm</code>")
        + P("In gewone woorden, voor de wortels <i>c</i> van de Hecke-veelterm (<i>q</i> het aantal elementen van het restveld): (1) als <i>c</i> een wortel is maar <i>qc</i> niet, dan is |<i>c</i>|² ≥ <i>q</i><sup><i>N</i>−2</sup>; (2) als |<i>c</i>|²<i>q</i><sup><i>k</i></sup> = <i>q</i><sup><i>N</i></sup>, dan zijn <i>c</i>, <i>cq</i>, …, <i>cq</i><sup><i>k</i>−1</sup> allemaal wortels. Schrijf <i>c</i> = <i>q</i><sup><i>x</i></sup>. Dan wordt (1): <i>x</i> ≥ (<i>N</i> − 2)/2 aan elk &lsquo;einde van een string&rsquo;, en (2): is <i>k</i> = <i>N</i> − 2<i>x</i> een positief geheel getal, dan moeten <i>x</i>, <i>x</i> + 1, …, <i>x</i> + <i>k</i> − 1 allemaal wortelexponenten zijn. Voor de triviale representatie (wortels 1, <i>q</i>, …, <i>q</i><sup><i>N</i>−1</sup>, dus <i>x</i> = 0, 1, …, <i>N</i> − 1) klopt dat: bij <i>x</i> = 0 is <i>k</i> = <i>N</i> en de string is de hele rij. De test hieronder doet dit voor elk rijtje exponenten.",
            "In plain words, for the roots <i>c</i> of the Hecke polynomial (<i>q</i> the number of elements of the residue field): (1) if <i>c</i> is a root but <i>qc</i> is not, then |<i>c</i>|² ≥ <i>q</i><sup><i>N</i>−2</sup>; (2) if |<i>c</i>|²<i>q</i><sup><i>k</i></sup> = <i>q</i><sup><i>N</i></sup>, then <i>c</i>, <i>cq</i>, …, <i>cq</i><sup><i>k</i>−1</sup> are all roots. Write <i>c</i> = <i>q</i><sup><i>x</i></sup>. Then (1) becomes: <i>x</i> ≥ (<i>N</i> − 2)/2 at every &lsquo;end of a string&rsquo;, and (2): if <i>k</i> = <i>N</i> − 2<i>x</i> is a positive integer, then <i>x</i>, <i>x</i> + 1, …, <i>x</i> + <i>k</i> − 1 must all be root exponents. For the trivial representation (roots 1, <i>q</i>, …, <i>q</i><sup><i>N</i>−1</sup>, so <i>x</i> = 0, 1, …, <i>N</i> − 1) that holds: at <i>x</i> = 0 we have <i>k</i> = <i>N</i> and the string is the whole row. The test below does this for any list of exponents.")
        + P("Je geeft <i>N</i> en de &lsquo;Satake-exponenten&rsquo; <i>e</i><sub>1</sub>, …, <i>e</i><sub><i>N</i></sub> (reële getallen; de wortels zijn <i>q</i><sup><i>x</i><sub><i>i</i></sub></sup> met <i>x</i><sub><i>i</i></sub> = (<i>N</i> − 1)/2 + <i>e</i><sub><i>i</i></sub>, dezelfde normalisatie als in sectie 1). De test zegt per wortel of de twee uitspraken van de bron niet worden geschonden. Het is <b>alleen een noodzakelijke voorwaarde</b>: wat de bron zegt van een <i>unitaire</i> sferische vector; of een gegeven rijtje echt bij een unitaire representatie hoort, zegt de test niet.",
            "You give <i>N</i> and the &lsquo;Satake exponents&rsquo; <i>e</i><sub>1</sub>, …, <i>e</i><sub><i>N</i></sub> (real numbers; the roots are <i>q</i><sup><i>x</i><sub><i>i</i></sub></sup> with <i>x</i><sub><i>i</i></sub> = (<i>N</i> − 1)/2 + <i>e</i><sub><i>i</i></sub>, the same normalisation as in section 1). The test says for each root whether the two statements of the source are not violated. It is <b>only a necessary condition</b>: what the source says of a <i>unitary</i> spherical vector; whether a given list really belongs to a unitary representation the test does not say.")
        + """<div class="figure"><div class="controls">
<label>preset <select id="chP" onchange="chPre()"><option value="0">N = 3, trivial rep</option><option value="1">N = 2, trivial rep</option><option value="2">N = 2, complementary series s = 0.3</option><option value="3">N = 2, s = 1 (beyond)</option><option value="4">N = 2, tempered (0, 0)</option><option value="5">N = 4, Speh type, s = 0.2</option><option value="6">N = 3, broken string</option></select></label>
<label>N <select id="chN" onchange="ch()"><option>2</option><option selected>3</option><option>4</option></select></label>
<label>q <select id="chq" onchange="ch()"><option>2</option><option selected>3</option><option>5</option></select></label>
<label>e <input id="che" type="text" value="1 0 -1" style="width:12em" oninput="ch()"></label></div>
<div id="chout"></div></div>"""
        + P("Wat je ziet. <b>Triviale representatie, <i>N</i> = 3</b>: wortels 1, <i>q</i>, <i>q</i>²; geen schending. <b>Complementaire reeks, <i>N</i> = 2, <i>s</i> = 0,3</b> (exponenten ±0,3): geen schending. <b>Voorbij het unitaire gebied, <i>s</i> = 1</b>: de wortel <i>q</i><sup>−1/2</sup> heeft <i>qc</i> geen wortel, en |<i>c</i>|² = 1/<i>q</i> &lt; 1 = <i>q</i><sup><i>N</i>−2</sup>: schending van (1); dat past bij het bekende feit dat de hoofdreeks van GL<sub>2</sub> met parameter <i>s</i> alleen unitair is voor |<i>s</i>| ≤ 1/2 (standaard, niet door mij gecontroleerd). <b>Speh-type, <i>N</i> = 4</b>: de exponenten (<i>s</i> + 1/2, <i>s</i> − 1/2, −<i>s</i> + 1/2, −<i>s</i> − 1/2) vormen twee strings van lengte 2; geen schending. <b>Gebroken string, <i>N</i> = 3</b>: twee wortels <i>q</i><sup>1/2</sup>, waarvoor (2) <i>q</i><sup>3/2</sup> eist, die geen wortel is: schending van (2).",
            "What you see. <b>Trivial representation, <i>N</i> = 3</b>: roots 1, <i>q</i>, <i>q</i>²; no violation. <b>Complementary series, <i>N</i> = 2, <i>s</i> = 0.3</b> (exponents ±0.3): no violation. <b>Beyond the unitary range, <i>s</i> = 1</b>: the root <i>q</i><sup>−1/2</sup> has <i>qc</i> no root, and |<i>c</i>|² = 1/<i>q</i> &lt; 1 = <i>q</i><sup><i>N</i>−2</sup>: a violation of (1); that fits the known fact that the principal series of GL<sub>2</sub> with parameter <i>s</i> is unitary only for |<i>s</i>| ≤ 1/2 (standard, not checked by me). <b>Speh type, <i>N</i> = 4</b>: the exponents (<i>s</i> + 1/2, <i>s</i> − 1/2, −<i>s</i> + 1/2, −<i>s</i> − 1/2) form two strings of length 2; no violation. <b>Broken string, <i>N</i> = 3</b>: two roots <i>q</i><sup>1/2</sup>, for which (2) demands <i>q</i><sup>3/2</sup>, which is no root: a violation of (2).")
        + P("<b>Waar het bewijs dit gebruikt.</b> Het lemma zelf wordt in twee bestanden aangehaald: <code>isRoot_string_of_norm</code> in " + lnk("src/New/Selmer/HeckeString.lean", u_chain1) + " (kop: &lsquo;Strings of roots of Hecke polynomials, from the eigenvalue 1 of a Galois representation&rsquo;) en <code>chain_lemma</code> in " + lnk("src/New/Patching/OnePrimeTie.lean", u_chain2) + " (kop: &lsquo;Deformed trace at one auxiliary level bounds the denominator&rsquo;). Het bestand zelf wordt geïmporteerd door " + lnk("src/Lib/GaloisRep/EvenRank/ThetaLift.lean", imp_line("Lib.GaloisRep.EvenRank.ThetaLift", "Lib.LocalGL.Tadic.ChainLemma")) + ", de thetalift naar grotere rang, waarvan de kop zegt dat &lsquo;its Hecke polynomials are twisted and gain the string of a character of U(1)&rsquo; (dat is de lift uit <a href=\"l9-1.html\">9.1</a> met een extra string). De kortste importketen van <code>New.Main</code> naar het bestand heeft " + str(len(inpath["Lib.LocalGL.Tadic.ChainLemma"]) - 1) + " stappen en loopt door <code>New.Endgame.LongForms</code> (de plek uit <a href=\"l3-3.html\">3.3</a>). Hoe de string in de zin van het bewijs uit <a href=\"l4-1.html\">4.1</a> werkt, heb ik niet gevolgd.",
            "<b>Where the proof uses this.</b> The lemma itself is cited in two files: <code>isRoot_string_of_norm</code> in " + lnk("src/New/Selmer/HeckeString.lean", u_chain1) + " (header: &lsquo;Strings of roots of Hecke polynomials, from the eigenvalue 1 of a Galois representation&rsquo;) and <code>chain_lemma</code> in " + lnk("src/New/Patching/OnePrimeTie.lean", u_chain2) + " (header: &lsquo;Deformed trace at one auxiliary level bounds the denominator&rsquo;). The file itself is imported by " + lnk("src/Lib/GaloisRep/EvenRank/ThetaLift.lean", imp_line("Lib.GaloisRep.EvenRank.ThetaLift", "Lib.LocalGL.Tadic.ChainLemma")) + ", the theta lift to larger rank, whose header says that &lsquo;its Hecke polynomials are twisted and gain the string of a character of U(1)&rsquo; (that is the lift of <a href=\"l9-1.html\">9.1</a> with an extra string). The shortest import chain from <code>New.Main</code> to the file has " + str(len(inpath["Lib.LocalGL.Tadic.ChainLemma"]) - 1) + " steps and goes through <code>New.Endgame.LongForms</code> (the place from <a href=\"l3-3.html\">3.3</a>). How the string works in the sense of the proof of <a href=\"l4-1.html\">4.1</a> I did not follow.")
        + src("De presets en de test heb ik in Python en in de widget (Node, zelfde uitvoer) uitgerekend; de formules <i>x</i> ≥ (<i>N</i> − 2)/2 en <i>k</i> = <i>N</i> − 2<i>x</i> zijn mijn omschrijving van de twee uitspraken. Tadi\u0107 (1986) en Bernstein (1983) heb ik niet gelezen; het bewijs van het lemma (ongeveer 80 regels) heb ik niet gevolgd.",
              "I computed the presets and the test in Python and in the widget (Node, same output); the formulas <i>x</i> ≥ (<i>N</i> − 2)/2 and <i>k</i> = <i>N</i> − 2<i>x</i> are my rewriting of the two statements. I did not read Tadi\u0107 (1986) or Bernstein (1983); the proof of the lemma (about 80 lines) I did not follow."))
    b += subject(4, "Taylor-Wiles: hulpplaatsen en de Higman-operator", "Taylor-Wiles: auxiliary places and the Higman operator",
        P("De Taylor-Wiles-methode (<a href=\"l4-3.html\">4.3</a>) gebruikt extra priemgetallen waar je de situatie bewust ruwer maakt. In de bron heten ze <b>hulpplaatsen</b>:",
          "The Taylor-Wiles method (<a href=\"l4-3.html\">4.3</a>) uses extra primes at which you deliberately make the situation rougher. In the source they are called <b>auxiliary places</b>:")
        + pre("src/Lib/Adelic/CuspForms/BaseLevel.lean", 124, 130, "dvd_q_sub_one", nl="<code>TaylorWilesPlaces</code>", en="<code>TaylorWilesPlaces</code>")
        + P("De kern is de regel <code>dvd_q_sub_one</code>: <i>m</i> deelt <i>q</i> − 1, met <i>m</i> = ℓ<sup><i>ν</i></sup> een macht van het priemgetal ℓ van de Galoisrepresentaties. Dan heeft de eenhedengroep F<sub><i>q</i></sub><sup>×</sup> (cyclisch van orde <i>q</i> − 1) een ondergroep van orde ℓ<sup><i>ν</i></sup>. Ik heb het voor ℓ = 3 gecontroleerd: er zijn " + str(len(tw[1])) + " priemgetallen <i>q</i> ≡ 1 modulo 3 onder 200 (7, 13, 19, 31, 37, 43, …), " + str(len(tw[2])) + " met <i>q</i> ≡ 1 modulo 9 (" + ", ".join(map(str, tw[2])) + ") en " + str(len(tw[3])) + " met <i>q</i> ≡ 1 modulo 27 (" + ", ".join(map(str, tw[3])) + "). Bij <i>q</i> = 19 zijn er precies 9 elementen met <i>x</i><sup>9</sup> = 1, bij <i>q</i> = 7 (7 ≡ 1 modulo 3, niet modulo 9) maar 3.",
            "The core is the rule <code>dvd_q_sub_one</code>: <i>m</i> divides <i>q</i> − 1, with <i>m</i> = ℓ<sup><i>ν</i></sup> a power of the prime ℓ of the Galois representations. Then the unit group F<sub><i>q</i></sub><sup>×</sup> (cyclic of order <i>q</i> − 1) has a subgroup of order ℓ<sup><i>ν</i></sup>. I checked this for ℓ = 3: there are " + str(len(tw[1])) + " primes <i>q</i> ≡ 1 modulo 3 below 200 (7, 13, 19, 31, 37, 43, …), " + str(len(tw[2])) + " with <i>q</i> ≡ 1 modulo 9 (" + ", ".join(map(str, tw[2])) + ") and " + str(len(tw[3])) + " with <i>q</i> ≡ 1 modulo 27 (" + ", ".join(map(str, tw[3])) + "). At <i>q</i> = 19 there are exactly 9 elements with <i>x</i><sup>9</sup> = 1, at <i>q</i> = 7 (7 ≡ 1 modulo 3, not modulo 9) only 3.")
        + P("Op zulke plaatsen werkt de eindige groep ∏<sub><i>j</i></sub> GL<sub><i>n</i></sub>(<i>k</i><sub><i>w</i><sub><i>j</i></sub></sub>) op de vormen van het hoofdniveau, en een eindige ondergroep Δ ervan (de bron laat elke eindige ondergroep toe; als voorbeeld denk ik aan de scalairen van orde ℓ<sup><i>ν</i></sup>, dat is mijn voorbeeld) maakt van de vormen een modulus over ℤ<sub>ℓ</sub>[Δ]. &lsquo;Vrij&rsquo; over ℤ<sub>ℓ</sub>[Δ] is wat je wilt; de bron bewijst iets zwakkers, in de vorm van het <b>Higman-criterium</b>:",
            "At such places the finite group ∏<sub><i>j</i></sub> GL<sub><i>n</i></sub>(<i>k</i><sub><i>w</i><sub><i>j</i></sub></sub>) acts on the forms of principal level, and a finite subgroup Δ of it (the source allows any finite subgroup; as an example I think of the scalars of order ℓ<sup><i>ν</i></sup>, that is my example) makes the forms a module over ℤ<sub>ℓ</sub>[Δ]. &lsquo;Free&rsquo; over ℤ<sub>ℓ</sub>[Δ] is what you want; the source proves something weaker, in the form of the <b>Higman criterion</b>:")
        + pre(LG + "TaylorWiles/AuxPlaceOperators.lean", 96, 100, "Higman", nl="<code>exists_higman_operator</code>", en="<code>exists_higman_operator</code>")
        + P("Higman: een Δ-module <i>M</i> is projectief precies dan als de identiteit van de vorm Σ<sub><i>g</i></sub> <i>g</i><sup>−1</sup>Ψ<i>g</i> is (voor een geschikte Ψ). De bron krijgt dat niet voor de identiteit, maar voor <i>c</i> maal de identiteit, met <i>c</i> een gemeen veelvoud van de ordes van de stabilisatoren: &lsquo;vrij tot op de ordes van de stabilisatoren&rsquo;. <b>Dit kleine geval heb ik zelf uitgerekend</b>: een groep Δ die op een verzameling werkt, en de permutatiemodulus ℤ[<i>X</i>]. De kleinste <i>c</i> met <i>c</i>·1 = Σ<sub><i>g</i></sub> <i>g</i><sup>−1</sup>Ψ<i>g</i> voor een Ψ met gehele coëfficiënten (een lid van het ℤ-opspansel, gecontroleerd met een gehele rijreductie):",
            "Higman: a Δ-module <i>M</i> is projective exactly when the identity has the form Σ<sub><i>g</i></sub> <i>g</i><sup>−1</sup>Ψ<i>g</i> (for a suitable Ψ). The source does not get that for the identity, but for <i>c</i> times the identity, with <i>c</i> a common multiple of the orders of the stabilisers: &lsquo;free up to the orders of the stabilisers&rsquo;. <b>This small case I computed myself</b>: a group Δ acting on a set, and the permutation module ℤ[<i>X</i>]. The smallest <i>c</i> with <i>c</i>·1 = Σ<sub><i>g</i></sub> <i>g</i><sup>−1</sup>Ψ<i>g</i> for a Ψ with integer coefficients (membership of the ℤ-span, checked by integer row reduction):")
        + tab([N("groep en verzameling", "group and set"), N("orden van de stabilisatoren", "orders of the stabilisers"), N("kleinste <i>c</i>", "smallest <i>c</i>")],
              [["C₉ " + N("op", "on") + " C₉ (" + N("vrij", "free") + ")", "1", str(hg[1])],
               ["C₉ " + N("op", "on") + " C₉/C₃", "3", str(hg[3])],
               ["C₉ " + N("op een punt", "on one point"), "9", str(hg[9])],
               ["S₃ " + N("op 3 punten", "on 3 points"), "2", str(c3)],
               ["S₃ " + N("op 2 punten (via het teken)", "on 2 points (through the sign)"), "3", str(c2)],
               ["S₃ " + N("op beide samen", "on both together"), "2, 3", str(c32)]])
        + P("Het patroon: <i>c</i> is het kleinste gemene veelvoud van de ordes van de stabilisatoren, en is 1 precies als de actie vrij is. Voor een ℓ-groep Δ en een niet-vrije actie heeft <i>c</i> een macht van ℓ erin, en dan kun je niet delen: dat is wat &lsquo;tot op de ordes&rsquo; hier betekent. Dat dit het patroon is, volgt in het speelgoed uit de orbietsom (de coëfficiënt van de diagonale baan is een veelvoud van de stabilisator); in de bron staat het als <code>card_aut_dvd</code> en de wegingsfunctie in het bewijs, dat ik niet gevolgd heb.",
            "The pattern: <i>c</i> is the least common multiple of the orders of the stabilisers, and is 1 exactly when the action is free. For an ℓ-group Δ and a non-free action <i>c</i> has a power of ℓ in it, and then you cannot divide: that is what &lsquo;up to the orders&rsquo; means here. That this is the pattern follows in the toy from the orbit sum (the coefficient of the diagonal orbit is a multiple of the stabiliser); in the source it is <code>card_aut_dvd</code> and the weight function in the proof, which I did not follow.")
        + P("<b>Waar het bewijs dit gebruikt.</b> <code>exists_higman_operator</code> wordt aangehaald in " + lnk("src/New/Patching/OnePrimeTie.lean", u_hig1) + " (kop: &lsquo;Deformed trace at one auxiliary level bounds the denominator&rsquo;), en de andere helft van de map (<code>HeckeAlgebra.lean</code>) wordt geïmporteerd door " + lnk("src/New/Selmer/BaseLevelOfLabel.lean", imp_line("New.Selmer.BaseLevelOfLabel", "Lib.LocalGL.TaylorWiles.HeckeAlgebra")) + ": &lsquo;An auxiliary pair with apt labels <i>c</i> gives a <code>BaseLevel</code> of forms containing the image of the idempotent of <i>c</i>&rsquo;. Daar komen dus de labels van <a href=\"l10-3.html\">les 10.3</a> en de hulpplaatsen samen: het label <i>c</i> kiest het type, de idempotent <i>e</i><sub><i>c</i></sub> projecteert erop. De rol van deze twee bestanden in de twist-stelling staat in <a href=\"l4-3.html\">4.3</a>; wat zij precies bijdragen aan de getallen daar, heb ik niet gevolgd.",
            "<b>Where the proof uses this.</b> <code>exists_higman_operator</code> is cited in " + lnk("src/New/Patching/OnePrimeTie.lean", u_hig1) + " (header: &lsquo;Deformed trace at one auxiliary level bounds the denominator&rsquo;), and the other half of the folder (<code>HeckeAlgebra.lean</code>) is imported by " + lnk("src/New/Selmer/BaseLevelOfLabel.lean", imp_line("New.Selmer.BaseLevelOfLabel", "Lib.LocalGL.TaylorWiles.HeckeAlgebra")) + ": &lsquo;An auxiliary pair with apt labels <i>c</i> gives a <code>BaseLevel</code> of forms containing the image of the idempotent of <i>c</i>&rsquo;. So there the labels of <a href=\"l10-3.html\">lesson 10.3</a> and the auxiliary places come together: the label <i>c</i> chooses the type, the idempotent <i>e</i><sub><i>c</i></sub> projects onto it. The role of these two files in the twist theorem is in <a href=\"l4-3.html\">4.3</a>; what exactly they contribute to the numbers there I did not follow.")
        + src("Gelezen als tekst: " + lnk("src/Lib/Adelic/CuspForms/BaseLevel.lean", 124, 130) + ", " + lnk(LG + "TaylorWiles/AuxPlaceOperators.lean", 3, 10) + " en " + lnk(LG + "TaylorWiles/AuxPlaceOperators.lean", 96, 101) + ". De priemgetallen en de tabel van <i>c</i> heb ik zelf uitgerekend. Taylor-Wiles (1995) en Clozel-Harris-Taylor (2008) heb ik niet gelezen; ik heb de eigenlijke Higman-operator van de bron (op vormen van hoofdniveau) niet nagerekend, alleen het getalpatroon in permutatiemodulen.",
              "Read as text: " + lnk("src/Lib/Adelic/CuspForms/BaseLevel.lean", 124, 130) + ", " + lnk(LG + "TaylorWiles/AuxPlaceOperators.lean", 3, 10) + " and " + lnk(LG + "TaylorWiles/AuxPlaceOperators.lean", 96, 101) + ". I computed the primes and the table of <i>c</i> myself. I did not read Taylor-Wiles (1995) or Clozel-Harris-Taylor (2008); I did not recompute the actual Higman operator of the source (on forms of principal level), only the number pattern in permutation modules."))
    b += subject(5, "Het spoor: alleen de koppen gelezen", "The trace formula: only the headers read",
        P("De map <code>TraceFormula</code> (2 bestanden, " + str(with_lines["Lib.LocalGL.TraceFormula.TraceComparison"] + with_lines["Lib.LocalGL.TraceFormula.ChangingSigns"]) + " regels) is de lichtste van de vijf, en de enige waar ik <b>geen eigen rekenvoorbeeld</b> bij heb: dat is geen smaakkeuze maar een grens van wat ik kan narekenen. Wat het bestand doet, volgens de kop:",
          "The folder <code>TraceFormula</code> (2 files, " + str(with_lines["Lib.LocalGL.TraceFormula.TraceComparison"] + with_lines["Lib.LocalGL.TraceFormula.ChangingSigns"]) + " lines) is the lightest of the five, and the only one for which I have <b>no computed example</b>: that is not a matter of taste but a limit of what I can recompute. What the file does, according to its header:")
        + pre(LG + "TraceFormula/TraceComparison.lean", 6, 17, "Comparison of simple trace formulas", nl="de kop van <code>TraceComparison.lean</code>", en="the header of <code>TraceComparison.lean</code>")
        + P("Het idee in gewone woorden. Een <b>spoorformule</b> schrijft het spoor van een Hecke-operator op de ruimte van vormen als een som over (geconjugeerde klassen van) elementen van de groep. Heb je twee unitaire groepen die alleen op de reële plaatsen verschillen (bijvoorbeeld een definiete en een niet-definiete), dan kan het spoor aan de ene kant gelijk zijn aan het spoor aan de andere kant. Dat is wat het eerste blok van de kop zegt: <i>gelijke Hecke-sporen op unitaire groepen die op reële plaatsen verschillen</i>. Het tweede blok is het <b>Selberg-principe</b>: voor een geschikte idempotent verdwijnen de baanintegralen buiten de elliptische verzameling, en als de baanintegraal van een rationaal punt met onherleidbare karakteristieke veelterm ongelijk aan nul is, hebben alle eigenwaarden absolute waarde 1. Het tweede bestand zegt van zichzelf:",
            "The idea in plain words. A <b>trace formula</b> writes the trace of a Hecke operator on the space of forms as a sum over (conjugacy classes of) elements of the group. If you have two unitary groups that differ only at the real places (say a definite and a non-definite one), the trace on one side can equal the trace on the other. That is what the first block of the header says: <i>equal Hecke traces on unitary groups that differ at real places</i>. The second block is the <b>Selberg principle</b>: for a suitable idempotent the orbital integrals vanish off the elliptic set, and if the orbital integral of a rational point with irreducible characteristic polynomial is nonzero, all eigenvalues have absolute value 1. The second file says of itself:")
        + pre(LG + "TraceFormula/ChangingSigns.lean", 11, 12, "Changing", nl="de kop van <code>ChangingSigns.lean</code>", en="the header of <code>ChangingSigns.lean</code>")
        + P("&lsquo;Eindig veel dubbele nevenklassen van frames van gegeven signatuur&rsquo; is een eindigheid van klassengetal-type, &lsquo;tekens van elliptische klassen veranderen met een globaal element dat lokaal een norm is&rsquo; is, lees ik, de benadering die nodig is om van de ene groep naar de andere over te steken (mijn lezing). Meer dan het bestand zegt, weet ik niet: ik behandel het als een doos en heb geen bewijs gevolgd.",
            "&lsquo;Finitely many double cosets of frames of given signature&rsquo; is a finiteness of class-number type, &lsquo;changing the signs of elliptic classes by a global element that is locally a norm&rsquo; is, I read, the approximation needed to cross from one group to the other (my reading). More than the file says I do not know: I treat it as a box and followed no proof.")
        + tab([N("bestand", "file"), N("wie importeert het (regel)", "who imports it (line)"), N("kop van de importeur (kort)", "header of the importer (short)")],
              [[lnk(LG + "TraceFormula/TraceComparison.lean"), lnk("src/New/Rows/LineCoordinates.lean", imp_line("New.Rows.LineCoordinates", "Lib.LocalGL.TraceFormula.TraceComparison")),
                N("&lsquo;Twisted theta forms lie on one line&rsquo; (rijen, <a href=\"l3-5.html\">3.5</a>, <a href=\"l3-6.html\">3.6</a>)", "&lsquo;Twisted theta forms lie on one line&rsquo; (rows, <a href=\"l3-5.html\">3.5</a>, <a href=\"l3-6.html\">3.6</a>)")],
               [lnk(LG + "TraceFormula/ChangingSigns.lean"), lnk("src/Lib/Shimura/Transfer/MarkedPairs.lean", imp_line("Lib.Shimura.Transfer.MarkedPairs", "Lib.LocalGL.TraceFormula.ChangingSigns")) + "; " + lnk("src/New/Selmer/FitTwists.lean", imp_line("New.Selmer.FitTwists", "Lib.LocalGL.TraceFormula.ChangingSigns")),
                N("&lsquo;Transfer of eigensystems between inner forms of a unitary group differing at a real place&rsquo;; &lsquo;Adjoint of the Hecke polynomial operator…&rsquo; (twists, <a href=\"l4-1.html\">4.1</a>)", "&lsquo;Transfer of eigensystems between inner forms of a unitary group differing at a real place&rsquo;; &lsquo;Adjoint of the Hecke polynomial operator…&rsquo; (twists, <a href=\"l4-1.html\">4.1</a>)")]])
        + P("De koppeling met de lessen (rijen en twists) is mijn lezing van de namen van de importers, niet iets wat de bestanden zeggen. Wat <b>wel</b> uit de import-grafiek volgt, is dat dit werk in de afsluiting van <code>New.Main</code> zit: alle " + str(len(loc)) + " bestanden van de map <code>LocalGL</code>, dus ook deze twee (kortste keten: " + str(len(inpath["Lib.LocalGL.TraceFormula.TraceComparison"]) - 1) + " stappen voor <code>TraceComparison</code>, " + str(len(inpath["Lib.LocalGL.TraceFormula.ChangingSigns"]) - 1) + " voor <code>ChangingSigns</code>). Of het bewijs bij elk lemma in die afsluiting werkelijk op het bestand leunt, heb ik niet nagegaan.",
            "The link with the lessons (rows and twists) is my reading of the names of the importers, not something the files say. What <b>does</b> follow from the import graph is that this work sits in the closure of <code>New.Main</code>: all " + str(len(loc)) + " files of the folder <code>LocalGL</code>, so these two as well (shortest chain: " + str(len(inpath["Lib.LocalGL.TraceFormula.TraceComparison"]) - 1) + " steps for <code>TraceComparison</code>, " + str(len(inpath["Lib.LocalGL.TraceFormula.ChangingSigns"]) - 1) + " for <code>ChangingSigns</code>). Whether the proof really leans on the file at each lemma in that closure I did not check.")
        + src("Gelezen als tekst: " + lnk(LG + "TraceFormula/TraceComparison.lean", 6, 17) + ", " + lnk(LG + "TraceFormula/ChangingSigns.lean", 5, 12) + " en de uitspraak van de hoofdstelling <code>exists_trace_eq</code> (regel " + str(line_of(LG + "TraceFormula/TraceComparison.lean", "theorem exists_trace_eq")) + "), waarvan ik de woorden (&lsquo;∃ t, ∀ …, ∑ ⟪b i, ρ h (b i)⟫ = t&rsquo;) niet heb uitgelegd. Labesse (2011), Arthur-Clozel (1989) en Harish-Chandra (1966) heb ik niet gelezen. De grafiek-getallen in deze les (aantal modules, importers, kortste ketens) heb ik met een eigen script uit de bestanden berekend; ze zeggen iets over importeren, niet over bewijzen.",
              "Read as text: " + lnk(LG + "TraceFormula/TraceComparison.lean", 6, 17) + ", " + lnk(LG + "TraceFormula/ChangingSigns.lean", 5, 12) + " and the statement of the main theorem <code>exists_trace_eq</code> (line " + str(line_of(LG + "TraceFormula/TraceComparison.lean", "theorem exists_trace_eq")) + "), whose wording (&lsquo;∃ t, ∀ …, ∑ ⟪b i, ρ h (b i)⟫ = t&rsquo;) I have not explained. I did not read Labesse (2011), Arthur-Clozel (1989) or Harish-Chandra (1966). The graph numbers in this lesson (number of modules, importers, shortest chains) I computed from the files with my own script; they say something about importing, not about proofs."))
    b += subject("\u2713", "Controleer jezelf", "Check yourself", quiz([
        ("Hoeveel linker-nevenklassen zitten er in de dubbele nevenklasse van diag(2, 2, 1) in GL\u2083(\u211a\u2082) (een Hecke-operator T\u2082 voor p = 2)?", "How many left cosets are there in the double coset of diag(2, 2, 1) in GL\u2083(\u211a\u2082) (a Hecke operator T\u2082 for p = 2)?", "a",
         [("7", "7"), ("3", "3"), ("8", "8")]),
        ("Welke wortels heeft de Hecke-veelterm van de triviale representatie van GL\u2083(\u211a_p)?", "Which roots does the Hecke polynomial of the trivial representation of GL\u2083(\u211a_p) have?", "b",
         [("p, p, p", "p, p, p"), ("1, p, p\u00b2", "1, p, p\u00b2"), ("1, 1, p\u00b3", "1, 1, p\u00b3")]),
        ("Wat is de kleinste c in het Higman-criterium voor C\u2089 op ℤ[C\u2089/C\u2083]?", "What is the smallest c in the Higman criterion for C\u2089 acting on \u2124[C\u2089/C\u2083]?", "c",
         [("1", "1"), ("9", "9"), ("3", "3")])]))
    js104 = r"""var chPresets=[[3,'1 0 -1'],[2,'0.5 -0.5'],[2,'0.3 -0.3'],[2,'1 -1'],[2,'0 0'],[4,'0.7 -0.3 0.3 -0.7'],[3,'1 -0.5 -0.5']];
function chTest(N,e){var tol=1e-9,xs=[],i,j,rows=[],ib=0,sb=0;
 for(i=0;i<e.length;i++)xs.push((N-1)/2+e[i]);
 function has(v){for(j=0;j<xs.length;j++)if(Math.abs(xs[j]-v)<tol)return true;return false;}
 for(i=0;i<xs.length;i++){var x=xs[i],qc=has(x+1),ok=(2*x>=N-2-tol),k=N-2*x,ki=Math.round(k),need=(k>0.5&&Math.abs(k-ki)<tol),sok=true,t;
  if(need){for(t=0;t<ki;t++)if(!has(x+t))sok=false;}
  if(!qc&&!ok)ib++;if(need&&!sok)sb++;
  rows.push([x,qc,ok,need?ki:0,sok]);}
 return {rows:rows,ib:ib,sb:sb};}
function chPre(){var p=chPresets[parseInt(document.getElementById('chP').value,10)];document.getElementById('chN').value=p[0];document.getElementById('che').value=p[1];ch();}
function ch(){var N=parseInt(document.getElementById('chN').value,10),q=parseInt(document.getElementById('chq').value,10),i;
 function B(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
 function f(x,d){var s=x.toFixed(d);return B(s.replace('.',','),s);}
 var txt=document.getElementById('che').value.replace(/,/g,'.').replace(/;/g,' ').trim().split(/\s+/),e=[];
 for(i=0;i<txt.length;i++){if(txt[i]==='')continue;var v=parseFloat(txt[i]);if(isNaN(v)){document.getElementById('chout').innerHTML='<p class="caption">'+B('Ik begrijp "'+txt[i]+'" niet.','I do not understand "'+txt[i]+'".')+'</p>';return;}e.push(v);}
 if(e.length!==N){document.getElementById('chout').innerHTML='<p class="caption">'+B('Geef precies '+N+' getallen (nu '+e.length+').','Give exactly '+N+' numbers (now '+e.length+').')+'</p>';return;}
 var r=chTest(N,e),h='<table class="nice"><tr><th>x</th><th>c = q<sup>x</sup></th><th>'+B('is qc een wortel?','is qc a root?')+'</th><th>'+B('|c|\u00b2 \u2265 q<sup>N\u22122</sup> (alleen als qc geen wortel is)','|c|\u00b2 \u2265 q<sup>N\u22122</sup> (only if qc is no root)')+'</th><th>'+B('string: k','string: k')+'</th><th>'+B('string compleet?','string complete?')+'</th></tr>';
 for(i=0;i<r.rows.length;i++){var w=r.rows[i],c=Math.pow(q,w[0]);
  h+='<tr><td>'+f(w[0],3)+'</td><td>'+f(c,3)+'</td><td>'+(w[1]?B('ja','yes'):B('nee','no'))+'</td><td>'+(w[1]?'-':(w[2]?B('ja','yes'):'<b>'+B('nee: schending','no: violation')+'</b>'))+'</td><td>'+(w[3]>0?w[3]:'-')+'</td><td>'+(w[3]>0?(w[4]?B('ja','yes'):'<b>'+B('nee: schending','no: violation')+'</b>'):'-')+'</td></tr>';}
 h+='</table><p class="caption">'+(r.ib+r.sb===0?B('Geen schending van de twee uitspraken van de bron (noodzakelijke voorwaarde, geen bewijs van unitariteit).','No violation of the two statements of the source (a necessary condition, not a proof of unitarity).'):B('Schendingen: '+r.ib+' van de ongelijkheid, '+r.sb+' van de string-regel. Zo\'n rijtje hoort dus niet bij een unitaire sferische vector.','Violations: '+r.ib+' of the inequality, '+r.sb+' of the string rule. So such a list does not belong to a unitary spherical vector.'))+'</p>';
 document.getElementById('chout').innerHTML=h;}
document.addEventListener('DOMContentLoaded',ch);"""
    L["l10-4"] = page("10.4", "l10-3.html", "l10-5.html",
        ("De lokale kant: Iwahori, Tadi\u0107, Taylor-Wiles en het spoor", "The local side: Iwahori, Tadi\u0107, Taylor-Wiles and the trace formula"),
        ("Hecke-tellingen met roosters, de Iwahori-groep, strings van Satake-parameters, de Higman-operator bij hulpplaatsen en twee spoorformule-bestanden: kleine gevallen die je zelf kunt narekenen, en een eerlijke lijst van wat ik alleen op kop las.",
         "Hecke counts with lattices, the Iwahori group, strings of Satake parameters, the Higman operator at auxiliary places and two trace formula files: small cases you can recompute yourself, and an honest list of what I read by header only."),
        b, js104,
        status=status("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Het bewijs waar dit bij hoort is een door Lean gecontroleerd beweerd bewijs, niet door referenten beoordeeld. Deze les is door AI geschreven op niveau C: alleen het idee, en bij de spoorformule niet eens dat: alleen de koppen. Ik heb zelf uitgerekend: de aantallen nevenklassen van de Hecke-operatoren, de index in de Iwahori-groep (GL<sub>2</sub>), een test van de twee uitspraken van het kettinglemma op rijtjes exponenten, de Taylor-Wiles-priemgetallen en de Higman-constante <i>c</i> in permutatiemodulen, en de import-grafiek van de bron. Ik heb geen enkel Lean-bewijs gevolgd. Tadi\u0107 (1986), Casselman (1980), Taylor-Wiles (1995), Labesse (2011) en de andere artikelen die de koppen noemen heb ik niet gelezen. De koppeling met de stellingen A, B en C is waar ik haar noem een verwachting, geen afleiding.",
                      "Not a proof of the Riemann hypothesis, and not checked by a human. The proof this belongs to is a Lean-checked claimed proof, not refereed. This lesson was written by AI at level C: the idea only, and for the trace formula not even that: the headers only. I computed myself: the coset counts of the Hecke operators, the index in the Iwahori group (GL<sub>2</sub>), a test of the two statements of the chain lemma on lists of exponents, the Taylor-Wiles primes and the Higman constant <i>c</i> in permutation modules, and the import graph of the source. I followed no Lean proof. I did not read Tadi\u0107 (1986), Casselman (1980), Taylor-Wiles (1995), Labesse (2011) or the other papers that the headers name. The link with theorems A, B and C is, where I mention it, an expectation, not a derivation."))
    return L
