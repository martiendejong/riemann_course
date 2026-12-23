# -*- coding: utf-8 -*-
"""Block 10, lessons 10.1 and 10.2: Schur modules and weights; branching GL(n+1) to GL(n) and the dual, at level C (the idea only).
10.1  Source folder src/Lib/GLn/SchurModule (11 files, 1063 lines) plus the definitions in Lib/General/Algebra/ZerosCostDegree.lean.
      Read as text (headers, statements, doc comments, a few definitions); no proof followed.
10.2  Source folders src/Lib/GLn/Branching (2 files, 477 lines) and src/Lib/GLn/Dual (3 files, 200 lines). Read as text; no proof followed.
Own computations (all redone at every build, with asserts, in the body of build(); helper functions are defined at module level):
  - polynomials in the entries of a generic matrix, products of minors, exact rank over Q (Fractions);
  - semistandard tableaux (SSYT), Kostka numbers, the Weyl dimension formula, the bialternant (Weyl character) formula;
  - the Schur matrix S(z) of a 3x3 integer matrix on the SSYT basis, multiplicativity S(zw) = S(z) S(w), diagonal case;
  - the Fischer pairing, the Gram matrix of the kernel f(y^T x), G F = hook number times the identity, positivity, invariance;
  - branching GL(n+1) to GL(n): interlacing patterns, multiplicity one by peeling the restricted character, dimension count;
  - the dual: Jacobi's complementary minors identity, the dual shape, the Cartan component of V (x) W^*.
The widgets were tested with Node against the same quantities in Python. Nothing in the Lean source was built or compiled."""
import html
import io
import itertools
import math
import os
import random
import re
from collections import Counter, defaultdict
from fractions import Fraction

ROOT = os.environ.get("GRH_COMPACT", "F:/projects/gleaner-ext/src/grh-lean/grh-compact")


# ====================================================================================== own computations (module level helpers)
def col_heights(lam):
    """column heights of the partition lam (row lengths), left to right"""
    return [sum(1 for x in lam if x > j) for j in range(lam[0])] if lam and lam[0] > 0 else []


def ssyt(lam, n):
    """all semistandard tableaux of shape lam with entries 0..n-1, as tuples of rows"""
    cells = [(i, j) for i in range(len(lam)) for j in range(lam[i])]
    out = []
    T = {}

    def rec(k):
        if k == len(cells):
            out.append(tuple(tuple(T[(i, j)] for j in range(lam[i])) for i in range(len(lam))))
            return
        i, j = cells[k]
        lo = 0
        if j > 0:
            lo = max(lo, T[(i, j - 1)])
        if i > 0:
            lo = max(lo, T[(i - 1, j)] + 1)
        for v in range(lo, n):
            T[(i, j)] = v
            rec(k + 1)
        T.pop((i, j), None)

    rec(0)
    return out


def tab_columns(rows):
    h = col_heights([len(r) for r in rows])
    return tuple(tuple(rows[i][j] for i in range(h[j])) for j in range(len(h)))


def content(rows, n):
    c = [0] * n
    for r in rows:
        for v in r:
            c[v] += 1
    return tuple(c)


def weyl_dim(lam):
    n = len(lam)
    num, den = 1, 1
    for i in range(n):
        for j in range(i + 1, n):
            num *= lam[i] - lam[j] + j - i
            den *= j - i
    assert num % den == 0
    return num // den


def hook_product(lam):
    lam = [x for x in lam if x > 0]
    conj = col_heights(lam)
    p = 1
    for i, r in enumerate(lam):
        for j in range(r):
            p *= (r - j - 1) + (conj[j] - i - 1) + 1
    return p


def kostka_weights(lam, n):
    """weight (content) -> number of SSYT, entries 0..n-1"""
    cnt = Counter()
    for t in ssyt(lam, n):
        cnt[content(t, n)] += 1
    return cnt


def bialternant(lam, x):
    """Weyl character formula: det(x_i^(lam_j + n-1-j)) / det(x_i^(n-1-j)), exact (Fractions), distinct x"""
    n = len(lam)

    def det(M):
        M = [[Fraction(v) for v in r] for r in M]
        d = Fraction(1)
        for c in range(n):
            p = next((r for r in range(c, n) if M[r][c] != 0), None)
            if p is None:
                return Fraction(0)
            if p != c:
                M[c], M[p] = M[p], M[c]
                d = -d
            d *= M[c][c]
            for r in range(c + 1, n):
                f = M[r][c] / M[c][c]
                for k in range(c, n):
                    M[r][k] -= f * M[c][k]
        return d
    A = [[Fraction(x[i]) ** (lam[j] + n - 1 - j) for j in range(n)] for i in range(n)]
    B = [[Fraction(x[i]) ** (n - 1 - j) for j in range(n)] for i in range(n)]
    return det(A) / det(B)


# ---------- polynomials in the entries y[a][i] of an n x n matrix, as dicts {exponent tuple: int}
def padd(p, q):
    r = dict(p)
    for k, v in q.items():
        w = r.get(k, 0) + v
        if w:
            r[k] = w
        else:
            r.pop(k, None)
    return r


def pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            w = r.get(k, 0) + v1 * v2
            if w:
                r[k] = w
            else:
                r.pop(k, None)
    return r


def pscale(p, c):
    return {k: v * c for k, v in p.items()} if c else {}


def perm_sign(p):
    s = 1
    p = list(p)
    for i in range(len(p)):
        while p[i] != i:
            j = p[i]
            p[i], p[j] = p[j], p[i]
            s = -s
    return s


def pdet(entries, h):
    """determinant of an h x h matrix of polynomials (Leibniz)"""
    tot = {}
    for sg in itertools.permutations(range(h)):
        term = None
        for r in range(h):
            e = entries[r][sg[r]]
            term = e if term is None else pmul(term, e)
            if not term:
                break
        if term:
            tot = padd(tot, pscale(term, perm_sign(sg)))
    return tot


class Ring:
    def __init__(self, n):
        self.n = n
        self.nv = n * n
        self.one = {tuple([0] * self.nv): 1}

    def var(self, a, i):
        e = [0] * self.nv
        e[a * self.n + i] = 1
        return {tuple(e): 1}

    def minor(self, rows):
        h = len(rows)
        return pdet([[self.var(rows[r], c) for c in range(h)] for r in range(h)], h)

    def tableau_poly(self, cols):
        p = self.one
        for c in cols:
            p = pmul(p, self.minor(c))
        return p

    def subst_minor(self, z, rows):
        """minor of rows `rows` (first h columns) of the matrix z*y, a polynomial in y"""
        n, h = self.n, len(rows)
        ent = [[None] * h for _ in range(h)]
        for r in range(h):
            for c in range(h):
                p = {}
                for b in range(n):
                    if z[rows[r]][b]:
                        p = padd(p, pscale(self.var(b, c), z[rows[r]][b]))
                ent[r][c] = p
        return pdet(ent, h)

    def subst_tableau(self, z, cols):
        p = self.one
        for c in cols:
            p = pmul(p, self.subst_minor(z, c))
        return p


def rank_of(polys):
    """exact rank over Q of a list of polynomials (as vectors over the monomials), Fractions"""
    piv = {}                       # pivot monomial -> reduced vector (dict)
    r = 0
    for p in polys:
        v = {k: Fraction(c) for k, c in p.items()}
        while v:
            k = min(v)
            if k in piv:
                f = v[k] / piv[k][k]
                for kk, cc in piv[k].items():
                    w = v.get(kk, 0) - f * cc
                    if w:
                        v[kk] = w
                    else:
                        v.pop(kk, None)
            else:
                piv[k] = v
                r += 1
                break
    return r


def solve_in_basis(basis, target):
    """coordinates c with sum c_j basis[j] = target (exact); asserts that they exist"""
    d = len(basis)
    mons = sorted(set().union(*[set(b) for b in basis]) | set(target))
    # normal equations are avoided: gaussian elimination on [basis^T | target]
    rows = [[Fraction(basis[j].get(m, 0)) for j in range(d)] + [Fraction(target.get(m, 0))] for m in mons]
    piv = []
    r = 0
    for c in range(d):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        assert p is not None, "basis not independent"
        rows[r], rows[p] = rows[p], rows[r]
        f = rows[r][c]
        rows[r] = [v / f for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                g = rows[i][c]
                rows[i] = [a - g * b for a, b in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    for i in range(r, len(rows)):
        assert rows[i][d] == 0, "target not in the span"
    return [rows[i][d] for i in range(d)]


def fischer(p, q):
    s = 0
    for k, v in p.items():
        if k in q:
            f = 1
            for e in k:
                f *= math.factorial(e)
            s += f * v * q[k]
    return s


def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mat_inv(A):
    n = len(A)
    M = [[Fraction(v) for v in r] + [Fraction(int(i == j)) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c] != 0)
        M[c], M[p] = M[p], M[c]
        f = M[c][c]
        M[c] = [v / f for v in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0:
                g = M[i][c]
                M[i] = [a - g * b for a, b in zip(M[i], M[c])]
    return [r[n:] for r in M]


def mat_det(A):
    n = len(A)
    M = [[Fraction(v) for v in r] for r in A]
    d = Fraction(1)
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            M[c], M[p] = M[p], M[c]
            d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]
            for k in range(c, n):
                M[i][k] -= f * M[c][k]
    return d


def leading_minors_positive(A):
    return all(mat_det([r[:k] for r in A[:k]]) > 0 for k in range(1, len(A) + 1))


def interlacing_patterns(lam):
    """all mu with lam_i >= mu_i >= lam_{i+1}, i = 1..n (lam has n+1 parts)"""
    rng = [range(lam[i + 1], lam[i] + 1) for i in range(len(lam) - 1)]
    return [mu for mu in itertools.product(*rng)]


def peel(counter, n):
    """decompose a character of GL_n (a Counter weight -> mult) into irreducible polynomial characters by peeling
    the lexicographically largest weight; returns {highest weight: multiplicity}"""
    c = Counter({k: v for k, v in counter.items() if v})
    out = {}
    cache = {}
    while c:
        w = max(c)
        m = c[w]
        assert m > 0, ("negative multiplicity", w, m)
        assert all(w[i] >= w[i + 1] for i in range(n - 1)) and min(w) >= 0, ("not dominant", w)
        if w not in cache:
            cache[w] = kostka_weights(w, n)
        for k, v in cache[w].items():
            c[k] -= m * v
            if c[k] == 0:
                del c[k]
        out[w] = m
    return out


def compute():
    """everything the two lessons state as a number; returns a dict, asserts as it goes"""
    R = {}
    # ---------------------------------------------------------------- 10.1 : dimension and weights
    rk = []
    for n, lam in [(2, (2, 0)), (2, (3, 1)), (2, (2, 2)), (3, (1, 0, 0)), (3, (1, 1, 0)), (3, (2, 0, 0)), (3, (2, 1, 0)), (3, (2, 2, 0)),
                   (3, (3, 1, 0)), (3, (3, 2, 0)), (3, (2, 1, 1)), (3, (3, 2, 1))]:
        ring = Ring(n)
        hs = col_heights(lam)
        # all products of minors with these column heights: columns = increasing tuples of rows, unordered multiset of columns
        seen = set()
        allp = []
        for cols in itertools.product(*[list(itertools.combinations(range(n), h)) for h in hs]):
            key = tuple(sorted(cols))
            if key in seen:
                continue
            seen.add(key)
            allp.append(ring.tableau_poly(key))
        tabs = ssyt(list(lam), n)
        std = [ring.tableau_poly(tab_columns(t)) for t in tabs]
        r_all = rank_of(allp)
        r_std = rank_of(std)
        r_both = rank_of(std + allp)
        assert r_all == r_std == r_both == len(tabs) == weyl_dim(lam), (n, lam, r_all, r_std, r_both, len(tabs), weyl_dim(lam))
        rk.append((n, lam, len(seen), len(tabs), r_all, r_std, weyl_dim(lam)))
    R["rank_rows"] = rk
    # Kostka numbers for GL_3, lam = (3,1,0) and (2,1,0)
    kos = kostka_weights((2, 1, 0), 3)
    assert sorted(kos.items()) == sorted({(2, 1, 0): 1, (2, 0, 1): 1, (1, 2, 0): 1, (0, 2, 1): 1, (1, 0, 2): 1, (0, 1, 2): 1, (1, 1, 1): 2}.items())
    assert sum(kos.values()) == 8
    k31 = kostka_weights((3, 1, 0), 3)
    assert sum(k31.values()) == 15 == weyl_dim((3, 1, 0))
    for w, v in k31.items():                                       # symmetric under permuting the weight
        for p in itertools.permutations(range(3)):
            assert k31[tuple(w[p[i]] for i in range(3))] == v
    R["k21"] = kos
    R["k31"] = k31
    # the character: SSYT sum equals the bialternant at integer points (this is the identity quoted from IsStdTableauSet / weyl_character)
    for lam in [(2, 1, 0), (3, 1, 0), (2, 2, 1), (4, 2, 0)]:
        for x in [(2, 3, 5), (1, 4, 9), (2, -3, 7)]:
            s1 = sum(Fraction(x[0]) ** c[0] * Fraction(x[1]) ** c[1] * Fraction(x[2]) ** c[2] * m for c, m in kostka_weights(lam, 3).items())
            assert s1 == bialternant(lam, x), (lam, x)
    R["s21_235"] = bialternant((2, 1, 0), (2, 3, 5))
    # ---------------------------------------------------------------- Schur matrix of a 3 x 3 integer matrix
    n = 3
    lam = (2, 1, 0)
    ring = Ring(n)
    tabs = ssyt(list(lam), n)
    cols = [tab_columns(t) for t in tabs]
    basis = [ring.tableau_poly(c) for c in cols]

    def schur_matrix(z):
        return [solve_in_basis(basis, ring.subst_tableau(z, c)) for c in cols]
    z1 = [[1, 2, 0], [0, 1, 3], [2, 0, 1]]
    z2 = [[1, 0, 1], [1, 1, 0], [0, 2, 1]]
    S1, S2 = schur_matrix(z1), schur_matrix(z2)
    zz = [[sum(z1[i][k] * z2[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    S12 = schur_matrix(zz)
    assert S12 == mat_mul(S1, S2) and S12 != mat_mul(S2, S1)
    assert all(v.denominator == 1 for r in S1 for v in r)
    Id = [[Fraction(int(i == j)) for j in range(8)] for i in range(8)]
    assert schur_matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) == Id
    x = (2, 3, 5)
    D = schur_matrix([[2, 0, 0], [0, 3, 0], [0, 0, 5]])
    for i, t in enumerate(tabs):
        for j in range(8):
            assert D[i][j] == (Fraction(2 ** content(t, 3)[0] * 3 ** content(t, 3)[1] * 5 ** content(t, 3)[2]) if i == j else 0)
    tr = sum(D[i][i] for i in range(8))
    assert tr == bialternant(lam, x)
    R["schur"] = dict(z1=z1, z2=z2, S1_diag_sum=sum(S1[i][i] for i in range(8)), trace_diag=tr)
    # ---------------------------------------------------------------- Gram form
    F = [[fischer(basis[i], basis[j]) for j in range(8)] for i in range(8)]
    hp = ring.one
    for h in (2, 1):                                               # highestPoly: leading principal minors, kappa(2) = 1, kappa(1) = 1
        hp = pmul(hp, ring.minor(tuple(range(h))))
    hook = fischer(hp, hp)
    assert hook == 3 == hook_product([2, 1])
    # kernel f(y^T x) = prod of leading principal minors of (y^T x), expanded on the basis b_i(x) b_j(y)
    rnd = random.Random(7)

    def evalp(p, vals):
        s = 0
        for k, v in p.items():
            t = v
            for e, a in zip(k, vals):
                if e:
                    t *= a ** e
            s += t
        return s

    def mats_vals(M):
        return [M[a][i] for a in range(3) for i in range(3)]
    rows_, rhs = [], []
    for _ in range(90):
        X = [[rnd.randint(-3, 3) for _ in range(3)] for _ in range(3)]
        Y = [[rnd.randint(-3, 3) for _ in range(3)] for _ in range(3)]
        M = [[sum(Y[a][i] * X[a][c] for a in range(3)) for c in range(3)] for i in range(3)]    # (y^T x)
        K = (M[0][0] * M[1][1] - M[0][1] * M[1][0]) * M[0][0]
        bx = [evalp(b, mats_vals(X)) for b in basis]
        by = [evalp(b, mats_vals(Y)) for b in basis]
        rows_.append([Fraction(bx[i] * by[j]) for i in range(8) for j in range(8)] + [Fraction(K)])
        rhs.append(K)
    # solve for G (64 unknowns)
    nrow = len(rows_)
    rr = 0
    for c in range(64):
        p = next((i for i in range(rr, nrow) if rows_[i][c] != 0), None)
        assert p is not None, "sample points do not determine G"
        rows_[rr], rows_[p] = rows_[p], rows_[rr]
        f = rows_[rr][c]
        rows_[rr] = [v / f for v in rows_[rr]]
        for i in range(nrow):
            if i != rr and rows_[i][c] != 0:
                g = rows_[i][c]
                rows_[i] = [a - g * b for a, b in zip(rows_[i], rows_[rr])]
        rr += 1
    for i in range(rr, nrow):
        assert rows_[i][64] == 0, "kernel is not in the span of b_i(x) b_j(y)"
    G = [[rows_[i * 8 + j][64] for j in range(8)] for i in range(8)]
    assert all(v.denominator == 1 for r in G for v in r)
    assert all(G[i][j] == G[j][i] for i in range(8) for j in range(8))
    assert leading_minors_positive(G)
    GF = mat_mul(G, [[Fraction(v) for v in r] for r in F])
    assert GF == [[Fraction(hook) * int(i == j) for j in range(8)] for i in range(8)]
    # G S(z) = S(z^T)^T G
    zt = [[z1[j][i] for j in range(3)] for i in range(3)]
    St = schur_matrix(zt)
    Stt = [[St[j][i] for j in range(8)] for i in range(8)]
    assert mat_mul(G, S1) == mat_mul(Stt, G)
    # Fischer pairing invariant under an orthogonal substitution (3-4-5 rotation in the first two rows)
    Q = [[Fraction(3, 5), Fraction(-4, 5), 0], [Fraction(4, 5), Fraction(3, 5), 0], [0, 0, 1]]
    Sq = schur_matrix(Q)
    # <b_i o Q, b_j o Q> = sum_kl Sq[i][k] Sq[j][l] F[k][l]  must equal F[i][j]
    FF = mat_mul(mat_mul(Sq, [[Fraction(v) for v in r] for r in F]), [[Sq[j][i] for j in range(8)] for i in range(8)])
    assert FF == [[Fraction(v) for v in r] for r in F]
    R["gram"] = dict(F=F, G=G, hook=hook, det_F=mat_det(F), det_G=mat_det(G),
                     diag_G=[int(G[i][i]) for i in range(8)], diag_F=[int(F[i][i]) for i in range(8)])
    # hook numbers for several shapes: <f,f> with f the product of the leading principal minors
    hooks = []
    for n_, lam_ in [(3, (2, 0, 0)), (3, (3, 0, 0)), (3, (1, 1, 0)), (3, (2, 1, 0)), (3, (2, 2, 0)), (3, (3, 1, 0)), (3, (3, 2, 0)), (2, (4, 0)), (2, (3, 1))]:
        rg = Ring(n_)
        f = rg.one
        for h in col_heights(list(lam_)):
            f = pmul(f, rg.minor(tuple(range(h))))
        hv = fischer(f, f)
        assert hv == hook_product(lam_), (lam_, hv, hook_product(lam_))
        hooks.append((n_, lam_, hv))
    R["hooks"] = hooks
    hooks_full = []
    for n_, lam_ in [(3, (1, 1, 1)), (3, (2, 1, 1)), (3, (3, 2, 1)), (3, (2, 2, 2)), (4, (1, 1, 1, 1))]:      # shapes with a full-height column (determinant included in f)
        rg = Ring(n_)
        f = rg.one
        for h in col_heights(list(lam_)):
            f = pmul(f, rg.minor(tuple(range(h))))
        hv = fischer(f, f)
        assert hv == hook_product(lam_), (lam_, hv)
        hooks_full.append((n_, lam_, hv))
    R["hooks_full"] = hooks_full
    sym = []
    for k in range(1, 7):                                          # one row: <y00^k, y00^k> = k!
        rg = Ring(2)
        f = rg.one
        for _ in range(k):
            f = pmul(f, rg.minor((0,)))
        assert fischer(f, f) == math.factorial(k)
        sym.append((k, math.factorial(k)))
    R["sym"] = sym
    # ---------------------------------------------------------------- 10.2 : branching, multiplicity one
    cases = []
    ncase = 0
    for m, top in [(2, 6), (3, 4), (4, 3)]:                        # GL_m restricted to GL_{m-1}, lam_1 <= top
        for lam in itertools.combinations_with_replacement(range(top, -1, -1), m):
            lam = tuple(sorted(lam, reverse=True))
            ch = Counter()
            for w, v in kostka_weights(lam, m).items():
                ch[w[:m - 1]] += v
            dec = peel(ch, m - 1)
            ip = interlacing_patterns(lam)
            assert sorted(dec) == sorted(ip), (lam, dec, ip)
            assert all(v == 1 for v in dec.values())
            assert sum(weyl_dim(mu) for mu in ip) == weyl_dim(lam)
            ncase += 1
            cases.append((m, lam, len(ip)))
    R["branch_cases"] = ncase
    R["branch_per_m"] = Counter(m for m, _, _ in cases)
    # restriction identity of characters at integer points, bialternant on both sides
    for lam in [(3, 1, 0), (4, 2, 1, 0), (5, 3, 3, 0)]:
        m = len(lam)
        xs = (2, 3, 5, 7)[:m - 1]
        for s in (11, 13):
            lhs = bialternant(lam, xs + (s,))
            rhs = sum(Fraction(s) ** (sum(lam) - sum(mu)) * bialternant(mu, xs) for mu in interlacing_patterns(lam))
            assert lhs == rhs, (lam, s)
    ip = interlacing_patterns((3, 1, 0))
    R["ip310"] = [(mu, weyl_dim(mu)) for mu in ip]
    assert sorted(R["ip310"]) == [((1, 0), 2), ((1, 1), 1), ((2, 0), 3), ((2, 1), 2), ((3, 0), 4), ((3, 1), 3)]
    assert sum(d for _, d in R["ip310"]) == 15
    # norm bound (L^L)^3
    R["normbound"] = [(L, (L ** L) ** 3) for L in (2, 3, 4)]
    assert R["normbound"] == [(2, 64), (3, 19683), (4, 16777216)]
    # ---------------------------------------------------------------- the dual
    # Jacobi complementary minors: det(g) * minor_{I,J}(g^-1) = (-1)^(sum I + sum J) minor_{J^c, I^c}(g)
    rnd = random.Random(11)
    ng = 4
    checked = 0
    for _ in range(3):
        while True:
            g = [[rnd.randint(-3, 3) for _ in range(ng)] for _ in range(ng)]
            if mat_det(g) != 0:
                break
        gi = mat_inv(g)
        dg = mat_det(g)
        for k in range(1, ng):
            for I in itertools.combinations(range(ng), k):
                for J in itertools.combinations(range(ng), k):
                    Ic = tuple(i for i in range(ng) if i not in I)
                    Jc = tuple(j for j in range(ng) if j not in J)
                    lhs = dg * mat_det([[gi[i][j] for j in J] for i in I])
                    rhs = (-1) ** (sum(I) + sum(J)) * mat_det([[g[i][j] for i in Jc] for j in Ic][::1]) if False else \
                        (-1) ** (sum(I) + sum(J)) * mat_det([[g[a][b] for b in Ic] for a in Jc])
                    assert lhs == rhs, (I, J)
                    checked += 1
    R["jacobi_checked"] = checked
    # dual shape: kappa'(h) = kappa(n-h), weights negate up to det^-c
    dual_rows = []
    for n_, lam_ in [(2, (3, 0)), (3, (2, 0, 0)), (3, (2, 1, 0)), (3, (3, 1, 0)), (3, (3, 2, 0)), (4, (2, 1, 0, 0)), (4, (2, 2, 1, 0)), (4, (3, 1, 1, 0))]:
        hs = col_heights(lam_)
        kap = Counter(hs)
        assert max(hs) < n_
        kap2 = Counter({n_ - h: v for h, v in kap.items()})
        lam2 = tuple(sum(1 for h, v in kap2.items() for _ in range(v) if h > i) for i in range(n_))
        c = sum(kap.values())
        w1 = kostka_weights(lam_, n_)
        w2 = kostka_weights(lam2, n_)
        assert Counter({tuple(-a for a in w): v for w, v in w1.items()}) == Counter({tuple(a - c for a in w): v for w, v in w2.items()})
        assert weyl_dim(lam_) == weyl_dim(lam2)
        dual_rows.append((n_, lam_, lam2, c, weyl_dim(lam_)))
    R["dual_rows"] = dual_rows
    # Cartan component of V_kp (x) V_km^*: mixed weight kp(i) + km(n-i)
    cart = []
    for n_, kp, km in [(3, (2, 1, 0), (1, 0, 0)), (3, (2, 0, 0), (2, 1, 0)), (3, (1, 1, 0), (1, 1, 0)), (2, (3, 0), (2, 0)), (3, (3, 1, 0), (2, 0, 0))]:
        kpk = Counter(col_heights(kp))
        kmk = Counter(col_heights(km))
        mix = Counter()
        for h in range(1, n_):
            mix[h] = kpk.get(h, 0) + kmk.get(n_ - h, 0)
        lm = tuple(sum(v for h, v in mix.items() if h > i) for i in range(n_))
        # shift: mixed shape = highest weight of V_kp (x) V_km^* plus c*(1,..,1), c = number of columns of km
        c = sum(kmk.values())
        wa = kostka_weights(kp, n_)
        wb = kostka_weights(km, n_)
        prod = Counter()
        for a, va in wa.items():
            for b, vb in wb.items():
                prod[tuple(a[i] - b[i] + c for i in range(n_))] += va * vb          # weights of V_kp (x) V_km^* , times det^c
        dec = peel(prod, n_)
        assert dec.get(lm, 0) == 1 and max(dec) == lm, (kp, km, lm, dec)
        assert weyl_dim(lm) <= weyl_dim(kp) * weyl_dim(km)
        cart.append((n_, kp, km, lm, weyl_dim(kp), weyl_dim(km), weyl_dim(lm), sum(dec.values()), len(dec)))
    R["cartan"] = cart
    # ---------------------------------------------------------------- extra checks used in the text
    # (a) the one linear relation among the 9 products Delta_I * y_{a0} for GL_3, shape (2,1,0): Laplace expansion of a determinant with a repeated column
    ring = Ring(3)
    rel = padd(padd(pmul(ring.var(0, 0), ring.minor((1, 2))), pscale(pmul(ring.var(1, 0), ring.minor((0, 2))), -1)),
               pmul(ring.var(2, 0), ring.minor((0, 1))))
    assert rel == {}
    R["relation_ok"] = True
    # (b) Schur matrix of z = [[1,2],[0,1]] on Sym^2(C^2), basis y00^2, y00 y10, y10^2
    r2 = Ring(2)
    tabs2 = ssyt([2], 2)
    assert tabs2 == [((0, 0),), ((0, 1),), ((1, 1),)]
    cols2 = [tab_columns(t_) for t_ in tabs2]
    basis2 = [r2.tableau_poly(c) for c in cols2]
    S2x2 = [solve_in_basis(basis2, r2.subst_tableau([[1, 2], [0, 1]], c)) for c in cols2]
    assert S2x2 == [[1, 4, 4], [0, 1, 2], [0, 0, 1]]
    R["sym2_schur"] = S2x2
    # (c) the highest vector: coordinates (b_i(identity)) = unit vector at the tableau with column j filled 0..h-1, and G there is 1
    n = 3
    ring = Ring(n)
    tabs = ssyt([2, 1, 0], n)
    cols = [tab_columns(t_) for t_ in tabs]
    ident = [1, 0, 0, 0, 1, 0, 0, 0, 1]
    ev = [evalp(ring.tableau_poly(c), ident) for c in cols]
    assert sorted(ev) == [0] * 7 + [1]
    i0 = ev.index(1)
    assert tabs[i0] == ((0, 0), (1,), ()) and R["gram"]["G"][i0][i0] == 1
    R["highest_index"] = i0
    # (d) hook content formula and symmetric powers
    def hook_content_dim(lam_, n_):
        lam_ = [x for x in lam_ if x > 0]
        conj = col_heights(lam_)
        num, den = 1, 1
        for i, r in enumerate(lam_):
            for j in range(r):
                num *= n_ + j - i
                den *= (r - j - 1) + (conj[j] - i - 1) + 1
        assert num % den == 0
        return num // den
    for n_ in (2, 3, 4):
        for lam_ in itertools.combinations_with_replacement(range(4, -1, -1), n_):
            lam_ = tuple(sorted(lam_, reverse=True))
            assert hook_content_dim(lam_, n_) == weyl_dim(lam_) == len(ssyt(list(lam_), n_))
    R["hookcontent_ok"] = True
    for n_ in (2, 3, 4):
        for a in range(0, 7):
            assert len(ssyt([a], n_)) == math.comb(a + n_ - 1, n_ - 1)
    # (e) the source's weylDimensionPoly (RepresentationDefs.lean) at the Harish-Chandra parameter l_p = 2 lam_p + n - 1 - 2p equals the Weyl dimension
    nw = 0
    for n_ in (2, 3, 4):
        for lam_ in itertools.combinations_with_replacement(range(4, -1, -1), n_):
            lam_ = tuple(sorted(lam_, reverse=True))
            l_ = [2 * lam_[p] + n_ - 1 - 2 * p for p in range(n_)]
            num = Fraction(1)
            for i in range(n_):
                for j in range(n_):
                    if l_[j] < l_[i]:
                        num *= Fraction(l_[i] - l_[j], 2)
            den = 1
            for k in range(n_):
                den *= math.factorial(k)
            assert num / den == weyl_dim(lam_)
            nw += 1
    R["wdp_cases"] = nw
    # (f) the hypothesis `hi` of exists_branching_pairing (New/Seesaw/PairTensorData.lean): #{j | x < l'_j} - #{i | x < l_i} in {0, 1} for all x,
    #     with the Harish-Chandra parameters l_p = 2 lam_p + n - 1 - 2p (no determinant twists), is equivalent to interlacing
    def hc_param(lam_):
        n_ = len(lam_)
        return [2 * lam_[p] + n_ - 1 - 2 * p for p in range(n_)]
    npairs = 0
    for m_ in (2, 3, 4):
        for lam_ in itertools.combinations_with_replacement(range(4, -1, -1), m_):
            lam_ = tuple(sorted(lam_, reverse=True))
            ipset = set(interlacing_patterns(lam_))
            lp = hc_param(lam_)
            for mu_ in itertools.product(range(0, 5), repeat=m_ - 1):
                if any(mu_[i] < mu_[i + 1] for i in range(m_ - 2)):
                    continue
                l_ = hc_param(mu_)
                ok = all(sum(1 for v in lp if x < v) - sum(1 for v in l_ if x < v) in (0, 1) for x in range(-20, 40))
                assert ok == (mu_ in ipset), (lam_, mu_)
                npairs += 1
    R["hi_pairs"] = npairs
    R["sympow"] = [(n_, 5, math.comb(5 + n_ - 1, n_ - 1)) for n_ in (2, 3, 4)]
    assert R["sympow"] == [(2, 5, 6), (3, 5, 21), (4, 5, 56)]
    return R


def scan_source():
    """text search in the pinned source: what imports / names the files of Lib/GLn (a crude search, not a Lean analysis)"""
    src = os.path.join(ROOT, "src")
    files = {}
    for d, _, fs in os.walk(src):
        for f in fs:
            if f.endswith(".lean"):
                p = os.path.join(d, f).replace("\\", "/")
                files[p[len(src) + 1:-5].replace("/", ".")] = p
    text = {m: io.open(p, encoding="utf-8").read() for m, p in files.items()}
    S = {}
    S["nfiles"] = len(files)
    glnmods = sorted(m for m in files if m.startswith("Lib.GLn."))
    S["gln"] = {k: (len([m for m in glnmods if m.startswith("Lib.GLn." + k + ".")]),
                    sum(text[m].count(chr(10)) for m in glnmods if m.startswith("Lib.GLn." + k + "."))) for k in ("SchurModule", "Branching", "Dual")}
    imps = {m: re.findall(r"^import\s+(\S+)", t, flags=re.M) for m, t in text.items()}
    S["direct"] = sorted(m for m, l in imps.items() if not m.startswith("Lib.GLn.") and any(i.startswith("Lib.GLn.") for i in l))
    S["direct_bd"] = sorted(m for m, l in imps.items() if not m.startswith("Lib.GLn.") and any(i.startswith(("Lib.GLn.Branching.", "Lib.GLn.Dual.")) for i in l))
    newmods = sorted(m for m in files if m.startswith("New."))
    S["nnew"] = len(newmods)
    # names declared in Lib/GLn (length >= 6), whole-word, outside comments, in New
    names = set()
    for m in glnmods:
        for mm in re.finditer(r"^(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+)?(?:private\s+)?(?:theorem|lemma|def|abbrev|structure|instance)\s+([A-Za-z_.'0-9]+)", text[m], flags=re.M):
            last = mm.group(1).split(".")[-1]
            if len(last) >= 6:
                names.add(last)
    S["nnames"] = len(names)
    pats = {n: re.compile(r"(?<![A-Za-z0-9_'])" + re.escape(n) + r"(?![A-Za-z0-9_'])") for n in names}
    anyuse = {}
    for m in newmods:
        body = re.sub(r"--[^" + chr(10) + r"]*", "", text[m])
        hit = sorted(n for n, pt in pats.items() if pt.search(body))
        if hit:
            anyuse[m] = hit
    S["anyuse"] = anyuse
    # headline names: where do they occur in New (file, first line numbers)
    heads = ["exists_branching_matrix", "exists_dual_pairing_of_isHCParam", "exists_dual_isometry", "mixedCartan", "cartanProduct",
             "scalar_of_commute_schur", "weylGram_posDef", "hookNumber_le", "highestVector", "schur_one_row_eq_symPowMatrix", "weyl_character",
             "map_classSum", "mul_classSum", "classSum_sum", "weylDimensionPoly", "hookNumber", "weylNormSq"]
    occ = {}
    for h in heads:
        pt = re.compile(r"(?<![A-Za-z0-9_'])" + re.escape(h) + r"(?![A-Za-z0-9_'])")
        lst = []
        for m in newmods:
            for ln, line in enumerate(text[m].split(chr(10)), 1):
                if pt.search(re.sub(r"--.*", "", line)):
                    lst.append((files[m][len(src) + 1:], ln))
        occ[h] = lst
    S["occ"] = occ
    return S

# ====================================================================================== the lessons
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
        assert chr(0x2014) not in t, ("em dash in quoted lines", rel, a, b)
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

    def tab(head, rows):
        h = "".join("<th>%s</th>" % c for c in head)
        r = "".join("<tr>" + "".join("<td>%s</td>" % c for c in row) + "</tr>" for row in rows)
        return '<table class="nice"><tr>%s</tr>%s</table>' % (h, r)

    def tup(t):
        return "(" + ", ".join(str(x) for x in t) + ")"

    def occ_links(S, name, skip=()):
        """links to all occurrences of a name in New/, as 'file, line' links (from the text search)"""
        out = []
        for rel, ln in S["occ"][name]:
            if (rel, ln) in skip:
                continue
            out.append(lnk("src/" + rel, ln))
        return ", ".join(out)

    # ------------------------------------------------------------------ own computations, redone at every build
    R = compute()
    S = scan_source()
    # sizes of the folders (the lesson states them)
    assert S["gln"] == {"SchurModule": (11, 1063), "Branching": (2, 477), "Dual": (3, 200)}
    assert S["nfiles"] == 794 and S["nnew"] == 219
    assert len(S["direct"]) == 11 and len(S["anyuse"]) == 53
    anyfold = Counter(m.split(".")[1] for m in S["anyuse"])
    assert anyfold == Counter({'Rows': 15, 'Exchange': 10, 'Seesaw': 8, 'Columns': 5, 'Filling': 4, 'Selmer': 4, 'Curve': 2, 'TwistedHecke': 2, 'Forms': 1, 'GaloisRep': 1, 'SiegelWeil': 1})
    # import chain of the first eight files of SchurModule
    chain = ["Nabla", "Bordering", "Interlacing", "MinorBasis", "SchurMatrix", "RationalRep", "Hook", "Gram"]
    imp_prev = {"Nabla": "Lib.General.Algebra.ZerosCostDegree"}
    for a, bb in zip(chain, chain[1:]):
        imp_prev[bb] = "Lib.GLn.SchurModule." + a
    for f_, prev in imp_prev.items():
        with io.open(os.path.join(ROOT, "src/Lib/GLn/SchurModule/%s.lean" % f_), encoding="utf-8") as fh:
            assert ("import " + prev) in fh.read(), (f_, prev)
    files_sm = ["Nabla", "Bordering", "Interlacing", "MinorBasis", "SchurMatrix", "RationalRep", "Hook", "Gram", "SchurContinuous", "WeightRepBasic", "SchurOrthogonality"]
    nlines = {}
    for f_ in files_sm:
        with io.open(os.path.join(ROOT, "src/Lib/GLn/SchurModule/%s.lean" % f_), encoding="utf-8") as fh:
            nlines[f_] = fh.read().count("\n")
    assert sum(nlines.values()) == 1063
    # numbers quoted in the text
    rk = {(n, lam): (nprod, ntab, ra, rs, wd) for n, lam, nprod, ntab, ra, rs, wd in R["rank_rows"]}
    assert rk[(3, (2, 1, 0))] == (9, 8, 8, 8, 8) and rk[(3, (3, 1, 0))] == (18, 15, 15, 15, 15) and rk[(3, (2, 1, 1))][4] == 3
    assert R["gram"]["hook"] == 3 and R["gram"]["det_F"] == 2187 and R["gram"]["det_G"] == 3
    assert R["s21_235"] == 280 == (2 + 3 + 5) * (2 * 3 + 2 * 5 + 3 * 5) - 2 * 3 * 5
    assert sorted(R["k31"].values()) == [1] * 9 + [2] * 3 and len(R["k31"]) == 12
    assert R["wdp_cases"] == 120 and R["hookcontent_ok"] and R["relation_ok"]
    assert S["nnames"] == 183
    assert len({f for f, _ in S["occ"]["weylNormSq"] if f.startswith("New/")}) == 12
    assert S["direct_bd"] == ["Lib.Adelic.CuspForms.DeltaForms", "Lib.Adelic.CuspForms.LevelForms", "New.Seesaw.PairTensorData"]


    # ================================================================== 10.1
    b = ""
    b += subject(1, "Polynomen op een matrix, en producten van minoren", "Polynomials on a matrix, and products of minors",
        P("Neem een <i>n</i> × <i>n</i> matrix <i>y</i> van losse variabelen <i>y</i><sub><i>a</i>,<i>i</i></sub> (rij <i>a</i>, kolom <i>i</i>). De groep GL<sub><i>n</i></sub> werkt op polynomen in die variabelen door <i>f</i>(<i>y</i>) ↦ <i>f</i>(<i>zy</i>). Een <b>minor</b> is een determinant van een stuk van de matrix. In de bron is <i>Δ</i><sub><i>I</i></sub> de determinant van de rijen <i>I</i> (dat zijn <i>h</i> rijen) in de eerste <i>h</i> kolommen. Een product van zulke minoren is weer een polynoom, en de substitutie <i>y</i> ↦ <i>zy</i> schudt de minoren van gelijke hoogte onderling dooreen (dat is de formule van Cauchy–Binet, standaard, niet uit de bron). De ruimte die door alle producten van minoren met vaste kolomhoogten wordt opgespannen, wordt dus door GL<sub><i>n</i></sub> in zichzelf geschoven. Dat is een <b>representatie</b>, en de bron noemt haar een <b>Schur-module</b> (ook <i>dual Weyl module</i>, zie de kop hieronder).",
          "Take an <i>n</i> × <i>n</i> matrix <i>y</i> of free variables <i>y</i><sub><i>a</i>,<i>i</i></sub> (row <i>a</i>, column <i>i</i>). The group GL<sub><i>n</i></sub> acts on polynomials in those variables by <i>f</i>(<i>y</i>) ↦ <i>f</i>(<i>zy</i>). A <b>minor</b> is a determinant of a piece of the matrix. In the source <i>Δ</i><sub><i>I</i></sub> is the determinant of the rows <i>I</i> (that is <i>h</i> rows) in the first <i>h</i> columns. A product of such minors is again a polynomial, and the substitution <i>y</i> ↦ <i>zy</i> shuffles the minors of equal height among each other (that is the Cauchy–Binet formula, standard, not from the source). So the space spanned by all products of minors with fixed column heights is carried into itself by GL<sub><i>n</i></sub>. That is a <b>representation</b>, and the source calls it a <b>Schur module</b> (also <i>dual Weyl module</i>, see the header below).")
        + P("De <b>vorm</b> legt men vast met kolomhoogten. De bron schrijft κ(<i>h</i>) voor het aantal kolommen van hoogte <i>h</i>, en het bijbehorende gewicht (de rijlengtes λ<sub><i>i</i></sub> van het Young-diagram, dus het aantal kolommen dat hoger is dan <i>i</i>) heet <code>diagramWeight</code>:",
            "The <b>shape</b> is fixed by column heights. The source writes κ(<i>h</i>) for the number of columns of height <i>h</i>, and the corresponding weight (the row lengths λ<sub><i>i</i></sub> of the Young diagram, that is the number of columns taller than <i>i</i>) is called <code>diagramWeight</code>:")
        + pre("src/Lib/General/Algebra/ZerosCostDegree.lean", 26, 28, "def diagramWeight", nl="de definitie van <code>diagramWeight</code>", en="the definition of <code>diagramWeight</code>")
        + P("<b>Een voorbeeld dat je kunt narekenen.</b> Neem <i>n</i> = 3 en twee kolommen, van hoogte 2 en hoogte 1: κ(2) = 1, κ(1) = 1, dus λ = (2, 1, 0). De producten zijn Δ<sub><i>I</i></sub> · <i>y</i><sub><i>a</i>,1</sub> met <i>I</i> een van de 3 paren rijen en <i>a</i> een van de 3 rijen: <b>9</b> producten. Toch spannen ze maar een ruimte van dimensie <b>8</b> op, want er is een relatie, de ontwikkeling van een 3 × 3 determinant met twee gelijke kolommen: <i>y</i><sub>11</sub>Δ<sub>23</sub> − <i>y</i><sub>21</sub>Δ<sub>13</sub> + <i>y</i><sub>31</sub>Δ<sub>12</sub> = 0 (hier met rijen 1, 2, 3; Lean telt vanaf 0). Welke producten je moet bewaren om precies een basis over te houden, is wat de stelling in het volgende onderwerp regelt.",
            "<b>An example you can recompute.</b> Take <i>n</i> = 3 and two columns, of height 2 and height 1: κ(2) = 1, κ(1) = 1, so λ = (2, 1, 0). The products are Δ<sub><i>I</i></sub> · <i>y</i><sub><i>a</i>,1</sub> with <i>I</i> one of the 3 pairs of rows and <i>a</i> one of the 3 rows: <b>9</b> products. Yet they span only a space of dimension <b>8</b>, because there is a relation, the expansion of a 3 × 3 determinant with two equal columns: <i>y</i><sub>11</sub>Δ<sub>23</sub> − <i>y</i><sub>21</sub>Δ<sub>13</sub> + <i>y</i><sub>31</sub>Δ<sub>12</sub> = 0 (here with rows 1, 2, 3; Lean counts from 0). Which products to keep to be left with exactly a basis is what the theorem in the next subject settles.")
        + P("Een aanpassing in de bron die ik niet verberg: daar loopt <i>h</i> alleen over hoogten kleiner dan <i>n</i> (<code>h : Fin N</code>). Een kolom van volle hoogte <i>n</i> is een macht van de determinant en zit in de bron in een aparte twist <i>e</i> (<code>detPow</code>). In mijn tabel hieronder laat ik twee vormen met een volle kolom toe, om te laten zien dat zo&rsquo;n kolom de dimensie niet verandert.",
            "One adjustment in the source that I do not hide: there <i>h</i> only runs over heights smaller than <i>n</i> (<code>h : Fin N</code>). A column of full height <i>n</i> is a power of the determinant and sits in the source in a separate twist <i>e</i> (<code>detPow</code>). In my table below I allow two shapes with a full column, to show that such a column does not change the dimension.", "caption")
        + src("De bron: " + lnk("src/Lib/General/Algebra/ZerosCostDegree.lean", 51, 53) + " (<code>minor</code>), " + lnk("src/Lib/General/Algebra/ZerosCostDegree.lean", 26, 28) + " (<code>diagramWeight</code>). De relatie en de aantallen 9 en 8 heb ik met exacte rekenkunde in Python gecontroleerd; het voorbeeld is van mij, niet uit de bron.",
              "The source: " + lnk("src/Lib/General/Algebra/ZerosCostDegree.lean", 51, 53) + " (<code>minor</code>), " + lnk("src/Lib/General/Algebra/ZerosCostDegree.lean", 26, 28) + " (<code>diagramWeight</code>). I checked the relation and the numbers 9 and 8 in Python with exact arithmetic; the example is mine, not from the source."))
    rows_sm = [
        ("Nabla", "basis-gereedschap: semi-invariante polynomen, substitutie, Fischer-product, basisverandering", "basic tools: semi-invariant polynomials, substitution, Fischer product, base change"),
        ("Bordering", "kopterm in één rij, bordering van minoren, recursie voor alternanten", "leading term in one row, bordering of minors, recursion for alternants"),
        ("Interlacing", "de kopexponent in een rij interlaced (zie les 10.2)", "the leading exponent in a row interlaces (see lesson 10.2)"),
        ("MinorBasis", "producten van minoren vormen een basis over elke ring, met karakteridentiteit", "products of minors form a basis over every ring, with a character identity"),
        ("SchurMatrix", "universele basis, Schur-matrices met functorialiteit en basisverandering, de Weyl-karakterformule", "universal basis, Schur matrices with functoriality and base change, the Weyl character formula"),
        ("RationalRep", "de rationale representatie van een product van GL<sub>n</sub>, getwist met determinanten", "the rational representation of a product of GL<sub>n</sub>, twisted by determinants"),
        ("Hook", "gewichten majorized door λ, extreme gewichten multipliciteit één, het geval van symmetrische machten, positiviteit en een grove grens voor Fischer-normen", "weights majorised by λ, extremal weights multiplicity one, the symmetric power case, positivity and a crude bound for Fischer norms"),
        ("Gram", "de contravariante vorm: symmetrisch, positief, invariant, invers aan het Fischer-product tot op het hook-getal", "the contravariant form: symmetric, positive, invariant, inverse to the Fischer product up to the hook number"),
        ("SchurContinuous", "continuïteit van de Schur-matrix", "continuity of the Schur matrix"),
        ("WeightRepBasic", "unitaire groepen op Weyl-modulen, invariante metriek, extreme vector, Harish-Chandra-parameter, algebraïsche modulaire vormen op de definiete unitaire groep", "unitary groups on Weyl modules, invariant metric, extremal vector, Harish-Chandra parameter, algebraic modular forms on the definite unitary group"),
        ("SchurOrthogonality", "van algebraïsche vormen naar functies op de adelische groep, Schur-orthogonaliteit, hoogste coëfficiënt als product van hoofdminoren", "from algebraic forms to functions on the adelic group, Schur orthogonality, highest coefficient as a product of principal minors")]
    b += subject(2, "De stelling van de standaardbasis", "The standard basis theorem",
        P("De kop van het bestand waar het om draait, <code>MinorBasis.lean</code>, zegt in de bron zelf wat er bewezen wordt:",
          "The header of the file that everything revolves around, <code>MinorBasis.lean</code>, says in the source itself what is proved:")
        + pre("src/Lib/GLn/SchurModule/MinorBasis.lean", 3, 8, "II.2.16, II.4.11", nl="de kop van <code>MinorBasis.lean</code>", en="the header of <code>MinorBasis.lean</code>")
        + P("Lees het zin voor zin. (1) Het is een <b>bekend resultaat</b>: een stelling uit de literatuur (De Concini–Eisenbud–Procesi 1980, Akin–Buchsbaum–Weyman 1982), die hier in Lean opnieuw is bewezen. (2) De module bestaat uit de polynomen op matrices die <i>semi-invariant</i> zijn onder een driehoeksgroep. Dat is een andere beschrijving van dezelfde ruimte als &lsquo;opgespannen door producten van minoren&rsquo;; dat die twee gelijk zijn, is een deel van wat bewezen wordt, en dat heb ik niet nagelezen. (3) <b>De basis is niet de semistandaard tableaus</b>: de bron neemt een verzameling producten van minoren &lsquo;rij voor rij opgebouwd&rsquo;. Hoe die precies eruitziet, laat de bron onbepaald: de definitie kiest zo&rsquo;n verzameling met een keuzefunctie, op grond van de eigenschappen die ze moet hebben:",
            "Read it sentence by sentence. (1) It is a <b>known result</b>: a theorem from the literature (De Concini–Eisenbud–Procesi 1980, Akin–Buchsbaum–Weyman 1982), proved here again in Lean. (2) The module consists of the polynomials on matrices that are <i>semi-invariant</i> under a triangular group. That is another description of the same space as &lsquo;spanned by products of minors&rsquo;; that the two agree is part of what is proved, and I did not read that part. (3) <b>The basis is not the semistandard tableaux</b>: the source takes a set of products of minors &lsquo;built one row at a time&rsquo;. What exactly it looks like, the source leaves open: the definition picks such a set with a choice function, on the strength of the properties it must have:")
        + pre("src/Lib/General/Algebra/ZerosCostDegree.lean", 69, 76, "LinearIndepOn", nl="de definitie van <code>IsStdTableauSet</code>", en="the definition of <code>IsStdTableauSet</code>")
        + P("Dit zegt twee dingen over een verzameling <i>s</i> van vullingen. <b>Eén:</b> over elke commutatieve ring <i>R</i> zijn de producten van minoren uit <i>s</i> lineair onafhankelijk, en elk product van minoren (van welke vulling ook) ligt in hun opspansel. <b>Twee</b> (de karakteridentiteit): de som van <i>x</i><sup><i>T</i></sup> over <i>T</i> in <i>s</i>, vermenigvuldigd met de alternant <i>a</i><sub>0</sub>(<i>x</i>), is de alternant <i>a</i><sub>λ</sub>(<i>x</i>) (λ<sub><i>j</i></sub> = Σ<sub><i>j</i>&lt;<i>h</i>&lt;<i>N</i></sub> <i>k</i>(<i>h</i>), de rijlengtes). Een <b>alternant</b> is hier de determinant det(<i>x</i><sub><i>i</i></sub><sup>λ(<i>N</i>−1−<i>j</i>)+<i>j</i></sup>); <i>a</i><sub>0</sub> is de Vandermonde-determinant, en het quotiënt is Weyls karakterformule (volgend onderwerp).",
            "This says two things about a set <i>s</i> of fillings. <b>One:</b> over every commutative ring <i>R</i> the products of minors from <i>s</i> are linearly independent, and every product of minors (of any filling) lies in their span. <b>Two</b> (the character identity): the sum of <i>x</i><sup><i>T</i></sup> over <i>T</i> in <i>s</i>, multiplied by the alternant <i>a</i><sub>0</sub>(<i>x</i>), is the alternant <i>a</i><sub>λ</sub>(<i>x</i>) (λ<sub><i>j</i></sub> = Σ<sub><i>j</i>&lt;<i>h</i>&lt;<i>N</i></sub> <i>k</i>(<i>h</i>), the row lengths). An <b>alternant</b> here is the determinant det(<i>x</i><sub><i>i</i></sub><sup>λ(<i>N</i>−1−<i>j</i>)+<i>j</i></sup>); <i>a</i><sub>0</sub> is the Vandermonde determinant, and the quotient is Weyl&rsquo;s character formula (next subject).")
        + P("<b>Het speelgoed.</b> De klassieke keuze voor zo&rsquo;n <i>s</i> zijn de <b>semistandaard tableaus</b>: vul de vakjes van het diagram met getallen 1 tot en met <i>n</i>, rijen niet dalend, kolommen strikt stijgend; elke kolom geeft de rijen van een minor. Ik heb dat voor twaalf vormen uitgerekend, met exacte breuken (rang over ℚ van de polynomen, uitgeschreven in monomen): alle producten van minoren van die kolomhoogten, en de producten bij de semistandaard tableaus. In alle twaalf gevallen zijn vier getallen gelijk: de rang van <i>alle</i> producten, de rang van de semistandaard producten, het aantal semistandaard tableaus (geteld), en de dimensie volgens Weyls formule ∏<sub><i>i</i>&lt;<i>j</i></sub> (λ<sub><i>i</i></sub> − λ<sub><i>j</i></sub> + <i>j</i> − <i>i</i>)/(<i>j</i> − <i>i</i>). Dat de semistandaard producten onafhankelijk zijn en alles opspannen, is dus in deze gevallen waar; het hele bewijs is het niet.",
            "<b>The toy.</b> The classical choice for such an <i>s</i> is the <b>semistandard tableaux</b>: fill the boxes of the diagram with numbers 1 up to <i>n</i>, rows weakly increasing, columns strictly increasing; each column gives the rows of one minor. I computed this for twelve shapes, with exact fractions (rank over ℚ of the polynomials, written out in monomials): all products of minors of those column heights, and the products belonging to the semistandard tableaux. In all twelve cases four numbers agree: the rank of <i>all</i> products, the rank of the semistandard products, the number of semistandard tableaux (counted), and the dimension according to Weyl&rsquo;s formula ∏<sub><i>i</i>&lt;<i>j</i></sub> (λ<sub><i>i</i></sub> − λ<sub><i>j</i></sub> + <i>j</i> − <i>i</i>)/(<i>j</i> − <i>i</i>). So in these cases the semistandard products are independent and span everything; the whole proof is not.")
        + tab([N("<i>n</i>", "<i>n</i>"), N("vorm λ", "shape λ"), N("verschillende producten", "distinct products"), N("tableaus (geteld)", "tableaux (counted)"), N("rang alle", "rank all"), N("rang semistandaard", "rank semistandard"), N("Weyl-dimensie", "Weyl dimension")],
              [(str(n_), tup(lam_), str(npr), str(nt), str(ra), str(rs), str(wd_)) for (n_, lam_, npr, nt, ra, rs, wd_) in R["rank_rows"]])
        + P("Let op de twee kolommen &lsquo;verschillende producten&rsquo; en &lsquo;rang&rsquo;: bij (2, 1, 0) zijn er 9 producten maar rang 8, bij (3, 1, 0) en (3, 2, 0) zijn er 18 en rang 15. De semistandaard tableaus zijn juist een keuze van 8 en 15 producten. De twee vormen met een volle kolom, (2, 1, 1) en (3, 2, 1), hebben dezelfde dimensie als (1, 0, 0) en (2, 1, 0): de volle kolom is een determinant die je afsplitst.",
            "Note the columns &lsquo;distinct products&rsquo; and &lsquo;rank&rsquo;: for (2, 1, 0) there are 9 products but rank 8, for (3, 1, 0) and (3, 2, 0) there are 18 and rank 15. The semistandard tableaux are exactly a choice of 8 and 15 products. The two shapes with a full column, (2, 1, 1) and (3, 2, 1), have the same dimension as (1, 0, 0) and (2, 1, 0): the full column is a determinant that you split off.")
        + src("Het opspansel heb ik alleen over ℚ gecontroleerd (exacte rang); de bewering &lsquo;over elke ring&rsquo; uit de bron is meer, en dat deel heb ik niet nagelezen. Het bewijs in <code>MinorBasis.lean</code> heb ik gezien maar niet gevolgd: het lemma <code>exists_minorProduct_basis</code> staat op regel 20 en gebruikt een monomiale volgorde (<code>columnOrder</code>, zie " + lnk("src/Lib/GLn/SchurModule/Bordering.lean", 19, 21) + ") en een inductie rij voor rij. De drie ingrediënten daarvoor zijn de bestanden <code>Nabla</code>, <code>Bordering</code>, <code>Interlacing</code> hierboven in de keten.",
              "I checked the span only over ℚ (exact rank); the claim &lsquo;over every ring&rsquo; from the source is more, and I did not read that part. I saw the proof in <code>MinorBasis.lean</code> but did not follow it: the lemma <code>exists_minorProduct_basis</code> is at line 20 and uses a monomial order (<code>columnOrder</code>, see " + lnk("src/Lib/GLn/SchurModule/Bordering.lean", 19, 21) + ") and an induction row by row. The three ingredients for that are the files <code>Nabla</code>, <code>Bordering</code>, <code>Interlacing</code> above in the chain.")
        + P("<b>De elf bestanden.</b> De map <code>Lib/GLn/SchurModule</code> heeft 11 bestanden en 1063 regels. De eerste acht (Nabla, Bordering, Interlacing, MinorBasis, SchurMatrix, RationalRep, Hook, Gram) vormen via hun <code>import</code>-regels een keten, het begin ligt in <code>ZerosCostDegree.lean</code> (dat de definities bevat, zoals hierboven). De laatste drie importeren juist uit de kant waar de Schur-modules worden gebruikt (<code>Branching</code>, <code>Adelic</code>, <code>Weil</code>, <code>DiscreteSeries</code>). Wat elk bestand volgens zijn eigen regel &lsquo;This file&rsquo; doet, in mijn eigen woorden:",
            "<b>The eleven files.</b> The folder <code>Lib/GLn/SchurModule</code> has 11 files and 1063 lines. The first eight (Nabla, Bordering, Interlacing, MinorBasis, SchurMatrix, RationalRep, Hook, Gram) form a chain through their <code>import</code> lines; the beginning lies in <code>ZerosCostDegree.lean</code> (which holds the definitions, as above). The last three import instead from the side where the Schur modules are used (<code>Branching</code>, <code>Adelic</code>, <code>Weil</code>, <code>DiscreteSeries</code>). What each file does according to its own &lsquo;This file&rsquo; line, in my own words:")
        + tab([N("bestand", "file"), N("regels", "lines"), N("wat de kop zegt (mijn parafrase)", "what the header says (my paraphrase)")],
              [(lnk("src/Lib/GLn/SchurModule/%s.lean" % f_), str(nlines[f_]), N(nl_, en_)) for (f_, nl_, en_) in rows_sm]))
    b += subject(3, "Gewichten tellen met tableaus", "Counting weights with tableaux",
        P("Een <b>gewicht</b> zegt hoe de diagonale matrices diag(<i>x</i><sub>1</sub>, …, <i>x</i><sub><i>n</i></sub>) op een vector werken. Op een minor met rijen <i>I</i> werkt diag(<i>x</i>) als vermenigvuldigen met het product van de <i>x</i><sub><i>a</i></sub> voor <i>a</i> in <i>I</i>; op een product van minoren dus met <i>x</i><sup>(inhoud)</sup>, waar de inhoud telt hoe vaak elk getal in het tableau voorkomt. De bron zegt het zo:",
          "A <b>weight</b> says how the diagonal matrices diag(<i>x</i><sub>1</sub>, …, <i>x</i><sub><i>n</i></sub>) act on a vector. On a minor with rows <i>I</i>, diag(<i>x</i>) acts as multiplication by the product of the <i>x</i><sub><i>a</i></sub> for <i>a</i> in <i>I</i>; on a product of minors therefore by <i>x</i><sup>(content)</sup>, where the content counts how often each number occurs in the tableau. The source says it like this:")
        + pre("src/Lib/GLn/SchurModule/SchurMatrix.lean", 133, 136, "tableauWeight", nl="<code>schur_diagonal</code>", en="<code>schur_diagonal</code>")
        + P("(<code>schur</code> is de matrix van de werking van <i>z</i> op de basis: zie het volgende onderwerp.) Het aantal tableaus met een gegeven inhoud is het <b>Kostka-getal</b>, dus de <b>multipliciteit van dat gewicht</b>. Voor GL<sub>3</sub> en λ = (2, 1, 0) (dimensie 8): de zes gewichten (2, 1, 0), (2, 0, 1), (1, 2, 0), (0, 2, 1), (1, 0, 2), (0, 1, 2) komen elk één keer voor en het gewicht (1, 1, 1) twee keer, samen 8. Voor (3, 1, 0) (dimensie 15) komen er 12 verschillende gewichten voor: de 6 permutaties van (3, 1, 0) en de 3 van (2, 2, 0) elk één keer, de 3 permutaties van (2, 1, 1) elk twee keer, samen 6 + 3 + 6 = 15. Ik heb nagegaan dat de multipliciteit gelijk blijft als je de volgorde van het gewicht permuteert. Dat is de symmetrie van het karakter onder de Weyl-groep.",
            "(<code>schur</code> is the matrix of the action of <i>z</i> on the basis: see the next subject.) The number of tableaux with a given content is the <b>Kostka number</b>, the <b>multiplicity of that weight</b>. For GL<sub>3</sub> and λ = (2, 1, 0) (dimension 8): the six weights (2, 1, 0), (2, 0, 1), (1, 2, 0), (0, 2, 1), (1, 0, 2), (0, 1, 2) occur once each and the weight (1, 1, 1) twice, 8 in all. For (3, 1, 0) (dimension 15) there are 12 different weights: the 6 permutations of (3, 1, 0) and the 3 of (2, 2, 0) once each, the 3 permutations of (2, 1, 1) twice each, 6 + 3 + 6 = 15 in all. I checked that the number of tableaux per weight is unchanged if you permute the entries of the weight. That is the symmetry of the character under the Weyl group.")
        + P("<b>Het karakter.</b> De som Σ<sub><i>T</i></sub> <i>x</i><sup>inhoud(<i>T</i>)</sup> over de tableaus is het spoor van de matrix van diag(<i>x</i>), en dat is de Schur-veelterm. Weyls formule schrijft haar als een quotiënt van twee determinanten. Zo staat dat in de bron (lemma <code>weyl_character</code>, met een Vandermonde-determinant links en de alternant rechts):",
            "<b>The character.</b> The sum Σ<sub><i>T</i></sub> <i>x</i><sup>content(<i>T</i>)</sup> over the tableaux is the trace of the matrix of diag(<i>x</i>), and that is the Schur polynomial. Weyl&rsquo;s formula writes it as a quotient of two determinants. This is how the source has it (lemma <code>weyl_character</code>, with a Vandermonde determinant on the left and the alternant on the right):")
        + pre("src/Lib/GLn/SchurModule/SchurMatrix.lean", 121, 128, "Weyl's character formula", nl="<code>weyl_character</code> (het bewijs staat in de regels daarna; het gebruikt <code>isStdTableauSet_epsilon</code>)", en="<code>weyl_character</code> (the proof is in the lines after it; it uses <code>isStdTableauSet_epsilon</code>)")
        + P("<b>Narekenen.</b> Voor λ = (2, 1, 0) en <i>x</i> = (2, 3, 5): de som van <i>x</i><sup>inhoud</sup> over de 8 tableaus is <b>280</b>, en het quotiënt van de twee determinanten (met exacte breuken) is ook 280. Het is hier ook (<i>x</i><sub>1</sub> + <i>x</i><sub>2</sub> + <i>x</i><sub>3</sub>)(<i>x</i><sub>1</sub><i>x</i><sub>2</sub> + <i>x</i><sub>1</sub><i>x</i><sub>3</sub> + <i>x</i><sub>2</sub><i>x</i><sub>3</sub>) − <i>x</i><sub>1</sub><i>x</i><sub>2</sub><i>x</i><sub>3</sub> = 10 · 31 − 30 = 280. Hetzelfde heb ik gecontroleerd voor (2, 1, 0), (3, 1, 0), (2, 2, 1) en (4, 2, 0) op elk van de drie punten (2, 3, 5), (1, 4, 9) en (2, −3, 7).",
            "<b>Recomputing.</b> For λ = (2, 1, 0) and <i>x</i> = (2, 3, 5): the sum of <i>x</i><sup>content</sup> over the 8 tableaux is <b>280</b>, and the quotient of the two determinants (with exact fractions) is also 280. Here it is also (<i>x</i><sub>1</sub> + <i>x</i><sub>2</sub> + <i>x</i><sub>3</sub>)(<i>x</i><sub>1</sub><i>x</i><sub>2</sub> + <i>x</i><sub>1</sub><i>x</i><sub>3</sub> + <i>x</i><sub>2</sub><i>x</i><sub>3</sub>) − <i>x</i><sub>1</sub><i>x</i><sub>2</sub><i>x</i><sub>3</sub> = 10 · 31 − 30 = 280. I checked the same for (2, 1, 0), (3, 1, 0), (2, 2, 1) and (4, 2, 0) at each of the three points (2, 3, 5), (1, 4, 9) and (2, −3, 7).")
        + P("<b>Probeer het zelf.</b> Typ een vorm λ (twee tot vier getallen, niet stijgend, elk hoogstens 8) of kies een voorbeeld. De widget telt de semistandaard tableaus (met een recursie), vergelijkt met Weyls dimensieformule en met de &lsquo;hook-content&rsquo;-formule (een derde formule, uit de literatuur: ∏ (<i>n</i> + inhoud van het vakje) / ∏ (hooklengte)), en geeft de multipliciteiten van de dominante gewichten.",
            "<b>Try it yourself.</b> Type a shape λ (two to four numbers, not increasing, each at most 8) or pick an example. The widget counts the semistandard tableaux (by a recursion), compares with Weyl&rsquo;s dimension formula and with the &lsquo;hook content&rsquo; formula (a third formula, from the literature: ∏ (<i>n</i> + content of the box) / ∏ (hook length)), and gives the multiplicities of the dominant weights.")
        + """<div class="figure"><div class="controls">
<label>λ <input id="sl" type="text" value="2,1,0" size="10" oninput="sr()" style="width:8em"></label>
<button onclick="sSet('2,1,0')">(2, 1, 0)</button> <button onclick="sSet('3,1,0')">(3, 1, 0)</button> <button onclick="sSet('3,2,1')">(3, 2, 1)</button> <button onclick="sSet('4,2,0')">(4, 2, 0)</button> <button onclick="sSet('3,0')">(3, 0)</button> <button onclick="sSet('2,1,1,0')">(2, 1, 1, 0)</button></div>
<div id="sout"></div></div>"""
        + src("Elk getal in de widget komt uit een telling in de browser. Dezelfde tellingen, en de gewichtenlijst, heb ik in Python nagerekend en voor acht vormen vergeleken met de uitvoer van de widget (Node). Dat de drie formules overeenstemmen heb ik voor dezelfde 120 vormen (2, 3 of 4 rijen, λ<sub>1</sub> ≤ 4) in Python gecontroleerd; de hook-content-formule is niet uit de bron.",
              "Every number in the widget comes from a count in the browser. I recomputed the same counts, and the weight list, in Python and compared them with the widget output (Node) for eight shapes. That the three formulas agree I checked in Python for the same 120 shapes (2, 3 or 4 rows, λ<sub>1</sub> ≤ 4); the hook content formula is not from the source."))
    # subject 4: group acts, Gram form
    G_ = R["gram"]
    b += subject(4, "De groep werkt, de Gram-vorm en de hoogste vector", "The group acts, the Gram form and the highest vector",
        P("<b>De Schur-matrix.</b> Voor een matrix <i>z</i> schrijft men elk basispolynoom <i>b</i><sub><i>i</i></sub>(<i>zy</i>) als combinatie van de <i>b</i><sub><i>j</i></sub>(<i>y</i>). De coëfficiënten vormen de <b>Schur-matrix</b> <i>S</i>(<i>z</i>). De bron definieert haar zo:",
          "<b>The Schur matrix.</b> For a matrix <i>z</i> one writes each basis polynomial <i>b</i><sub><i>i</i></sub>(<i>zy</i>) as a combination of the <i>b</i><sub><i>j</i></sub>(<i>y</i>). The coefficients form the <b>Schur matrix</b> <i>S</i>(<i>z</i>). The source defines it like this:")
        + pre("src/Lib/General/Algebra/ZerosCostDegree.lean", 177, 180, "def schur", nl="de definitie van <code>schur</code> (de determinantfactor <code>detPow … schurDetExp</code> heeft exponent 0 als <i>z</i> vierkant is; hij telt pas voor rechthoekige <i>z</i>)", en="the definition of <code>schur</code> (the determinant factor <code>detPow … schurDetExp</code> has exponent 0 when <i>z</i> is square; it only counts for rectangular <i>z</i>)")
        + P("De bron bewijst dat <i>S</i> een representatie geeft: <code>schur_mul_left</code> zegt <i>S</i>(<i>gz</i>) = <i>S</i>(<i>g</i>) <i>S</i>(<i>z</i>) (regel 161 tot 163 van <code>SchurMatrix.lean</code>). <b>Klein voorbeeld.</b> Voor GL<sub>2</sub> op de symmetrische kwadraten (basis <i>y</i><sub>11</sub>², <i>y</i><sub>11</sub><i>y</i><sub>21</sub>, <i>y</i><sub>21</sub>²) en <i>z</i> = [[1, 2], [0, 1]] is <i>y</i><sub>11</sub> ↦ <i>y</i><sub>11</sub> + 2<i>y</i><sub>21</sub> en <i>y</i><sub>21</sub> ↦ <i>y</i><sub>21</sub>, dus <i>S</i>(<i>z</i>) = [[1, 4, 4], [0, 1, 2], [0, 0, 1]] (bijvoorbeeld (<i>y</i><sub>11</sub> + 2<i>y</i><sub>21</sub>)² = <i>y</i><sub>11</sub>² + 4<i>y</i><sub>11</sub><i>y</i><sub>21</sub> + 4<i>y</i><sub>21</sub>²). Ik heb dit uitgerekend en daarna voor GL<sub>3</sub> en λ = (2, 1, 0) (een 8 × 8 matrix) met twee matrices <i>z</i><sub>1</sub> = [[1, 2, 0], [0, 1, 3], [2, 0, 1]] en <i>z</i><sub>2</sub> = [[1, 0, 1], [1, 1, 0], [0, 2, 1]] gecontroleerd dat <i>S</i>(<i>z</i><sub>1</sub><i>z</i><sub>2</sub>) = <i>S</i>(<i>z</i><sub>1</sub>)<i>S</i>(<i>z</i><sub>2</sub>), dat dat <b>niet</b> gelijk is aan <i>S</i>(<i>z</i><sub>2</sub>)<i>S</i>(<i>z</i><sub>1</sub>), en dat alle 64 getallen in <i>S</i>(<i>z</i><sub>1</sub>) geheel zijn.",
            "The source proves that <i>S</i> gives a representation: <code>schur_mul_left</code> says <i>S</i>(<i>gz</i>) = <i>S</i>(<i>g</i>) <i>S</i>(<i>z</i>) (lines 161 to 163 of <code>SchurMatrix.lean</code>). <b>A small example.</b> For GL<sub>2</sub> on the symmetric squares (basis <i>y</i><sub>11</sub>², <i>y</i><sub>11</sub><i>y</i><sub>21</sub>, <i>y</i><sub>21</sub>²) and <i>z</i> = [[1, 2], [0, 1]] we have <i>y</i><sub>11</sub> ↦ <i>y</i><sub>11</sub> + 2<i>y</i><sub>21</sub> and <i>y</i><sub>21</sub> ↦ <i>y</i><sub>21</sub>, so <i>S</i>(<i>z</i>) = [[1, 4, 4], [0, 1, 2], [0, 0, 1]] (for example (<i>y</i><sub>11</sub> + 2<i>y</i><sub>21</sub>)² = <i>y</i><sub>11</sub>² + 4<i>y</i><sub>11</sub><i>y</i><sub>21</sub> + 4<i>y</i><sub>21</sub>²). I computed this, and then for GL<sub>3</sub> and λ = (2, 1, 0) (an 8 × 8 matrix) with the two matrices <i>z</i><sub>1</sub> = [[1, 2, 0], [0, 1, 3], [2, 0, 1]] and <i>z</i><sub>2</sub> = [[1, 0, 1], [1, 1, 0], [0, 2, 1]] I checked that <i>S</i>(<i>z</i><sub>1</sub><i>z</i><sub>2</sub>) = <i>S</i>(<i>z</i><sub>1</sub>)<i>S</i>(<i>z</i><sub>2</sub>), that this is <b>not</b> equal to <i>S</i>(<i>z</i><sub>2</sub>)<i>S</i>(<i>z</i><sub>1</sub>), and that all 64 numbers in <i>S</i>(<i>z</i><sub>1</sub>) are integers.")
        + P("<b>De Gram-vorm.</b> Op polynomen is er het <b>Fischer-product</b> ⟨<i>P</i>, <i>Q</i>⟩ = <i>P</i>(∂)<i>Q</i>(0): monomen staan loodrecht op elkaar en ⟨<i>x</i><sup><i>d</i></sup>, <i>x</i><sup><i>d</i></sup>⟩ = <i>d</i>! (het product van de faculteiten van de exponenten). Op de basis levert dat een matrix <i>F</i> = (⟨<i>b</i><sub><i>i</i></sub>, <i>b</i><sub><i>j</i></sub>⟩). De bron werkt liever met de <b>Gram-matrix</b> <i>G</i> van de kern <i>f</i>(<i>y</i><sup>T</sup><i>x</i>) in de basis, waar <i>f</i> het product is van de hoofdminoren (<code>highestPoly</code>), en bewijst onder meer de volgende drie dingen (hieronder aangehaald), die ik nagerekend heb:",
            "<b>The Gram form.</b> On polynomials there is the <b>Fischer product</b> ⟨<i>P</i>, <i>Q</i>⟩ = <i>P</i>(∂)<i>Q</i>(0): monomials are orthogonal to each other and ⟨<i>x</i><sup><i>d</i></sup>, <i>x</i><sup><i>d</i></sup>⟩ = <i>d</i>! (the product of the factorials of the exponents). On the basis this gives a matrix <i>F</i> = (⟨<i>b</i><sub><i>i</i></sub>, <i>b</i><sub><i>j</i></sub>⟩). The source prefers to work with the <b>Gram matrix</b> <i>G</i> of the kernel <i>f</i>(<i>y</i><sup>T</sup><i>x</i>) in the basis, where <i>f</i> is the product of the principal minors (<code>highestPoly</code>), and proves, among other things, the following three things (quoted below), which I recomputed:")
        + pre("src/Lib/GLn/SchurModule/Gram.lean", 158, 164, "hookNumber", nl="<code>weylGram_mul_fockPairing</code>", en="<code>weylGram_mul_fockPairing</code>")
        + pre("src/Lib/General/Algebra/ZerosCostDegree.lean", 121, 123, "def hookNumber", nl="de definitie van <code>hookNumber</code>", en="the definition of <code>hookNumber</code>")
        + pre("src/Lib/GLn/SchurModule/Gram.lean", 176, 179, "PosDef", nl="<code>weylGram_posDef</code>", en="<code>weylGram_posDef</code>")
        + P("In het voorbeeld GL<sub>3</sub>, λ = (2, 1, 0): <i>f</i> = Δ<sub>12</sub> · <i>y</i><sub>11</sub> (de hoofdminor van hoogte 2 maal die van hoogte 1), en het <b>hook-getal</b> ⟨<i>f</i>, <i>f</i>⟩ is <b>3</b>. Ik heb <i>G</i> uit de kern opgelost (90 steekproefpunten, exacte breuken; de oplossing is uniek en alle 64 getallen zijn geheel), <i>F</i> uit de definitie van het Fischer-product, en gecontroleerd: <i>G</i> is symmetrisch, <i>G</i> · <i>F</i> = 3 · <i>I</i>, de hoofdminoren van <i>G</i> zijn allemaal positief (dus <i>G</i> is positief definiet, in dit geval), en de determinanten zijn det <i>F</i> = 2187 = 3<sup>7</sup> en det <i>G</i> = 3. Verder geldt <i>G</i> · <i>S</i>(<i>z</i>) = <i>S</i>(<i>z</i><sup>T</sup>)<sup>T</sup> · <i>G</i> (de bron: <code>weylGram_mul_schur</code>) voor <i>z</i><sub>1</sub> uit het vorige stuk, en het Fischer-product is invariant onder de rotatie [[3/5, −4/5, 0], [4/5, 3/5, 0], [0, 0, 1]] (een orthogonale matrix): ⟨<i>b</i><sub><i>i</i></sub>(<i>zy</i>), <i>b</i><sub><i>j</i></sub>(<i>zy</i>)⟩ = ⟨<i>b</i><sub><i>i</i></sub>, <i>b</i><sub><i>j</i></sub>⟩.",
            "In the example GL<sub>3</sub>, λ = (2, 1, 0): <i>f</i> = Δ<sub>12</sub> · <i>y</i><sub>11</sub> (the principal minor of height 2 times that of height 1), and the <b>hook number</b> ⟨<i>f</i>, <i>f</i>⟩ is <b>3</b>. I solved <i>G</i> from the kernel (90 sample points, exact fractions; the solution is unique and all 64 numbers are integers), <i>F</i> from the definition of the Fischer product, and checked: <i>G</i> is symmetric, <i>G</i> · <i>F</i> = 3 · <i>I</i>, the leading principal minors of <i>G</i> are all positive (so <i>G</i> is positive definite, in this case), and the determinants are det <i>F</i> = 2187 = 3<sup>7</sup> and det <i>G</i> = 3. Further <i>G</i> · <i>S</i>(<i>z</i>) = <i>S</i>(<i>z</i><sup>T</sup>)<sup>T</sup> · <i>G</i> (the source: <code>weylGram_mul_schur</code>) for <i>z</i><sub>1</sub> from the previous piece, and the Fischer product is invariant under the rotation [[3/5, −4/5, 0], [4/5, 3/5, 0], [0, 0, 1]] (an orthogonal matrix): ⟨<i>b</i><sub><i>i</i></sub>(<i>zy</i>), <i>b</i><sub><i>j</i></sub>(<i>zy</i>)⟩ = ⟨<i>b</i><sub><i>i</i></sub>, <i>b</i><sub><i>j</i></sub>⟩.")
        + P("<b>Het hook-getal.</b> Zijn naam doet denken aan het product van de hooklengtes van het diagram, en in mijn voorbeelden is dat ook zo: " + ", ".join("λ = %s geeft %d" % (tup(l_), v_) for (n_, l_, v_) in R["hooks"][:6]) + ", en voor één rij is het <i>k</i>! (<i>k</i> = 1 tot 6: 1, 2, 6, 24, 120, 720). Ik heb dat voor negen vormen nagerekend (de lijst staat in de code), en voor vijf vormen met een volle kolom (daar neem ik de determinant in <i>f</i> mee; de bron laat volle kolommen uit <code>highestPoly</code> weg), maar in de bron heb ik niet gezien dat dit verband wordt bewezen of gebruikt. Wat de bron wel zegt (<code>LValueData.hookNumber_eq_prod_factorial</code>, in een <code>New</code>-bestand, volgend onderwerp) is dat het hook-getal van de gebruikte gewichten een product van faculteiten is, wat past bij het geval van één rij.",
            "<b>The hook number.</b> Its name suggests the product of the hook lengths of the diagram, and in my examples that is what it is: " + ", ".join("λ = %s gives %d" % (tup(l_), v_) for (n_, l_, v_) in R["hooks"][:6]) + ", and for one row it is <i>k</i>! (<i>k</i> = 1 to 6: 1, 2, 6, 24, 120, 720). I checked that for nine shapes (the list is in the code), and for five shapes with a full column (there I include the determinant in <i>f</i>; the source leaves full columns out of <code>highestPoly</code>), but I did not see in the source that this link is proved or used. What the source does say (<code>LValueData.hookNumber_eq_prod_factorial</code>, in a <code>New</code> file, next subject) is that the hook number of the weights used is a product of factorials, which fits the one-row case.")
        + P("<b>De hoogste vector.</b> De vector die de bron <code>highestVector</code> noemt, is de vector van de waarden <i>b</i><sub><i>i</i></sub>(<i>P</i>) van de basis in een permutatiematrix <i>P</i> (<code>WeightRepBasic.lean</code>, regel 31 tot 33). Bij de eenheidsmatrix is dat in het speelgoed <b>één</b> eenheidsvector: alleen het tableau waarvan elke kolom met 1, 2, … begint, geeft een minor die op de eenheidsmatrix niet 0 is. Voor die vector geldt <i>G</i><sub>00</sub> = 1 (gecontroleerd). Dat is wat het lemma <code>gramForm_highestVector_self</code> in het algemeen zegt: de hoogste vector is een eenheidsvector voor de Gram-vorm. Het gewicht van die vector is λ zelf (de inhoud van dat tableau).",
            "<b>The highest vector.</b> The vector that the source calls <code>highestVector</code> is the vector of values <i>b</i><sub><i>i</i></sub>(<i>P</i>) of the basis at a permutation matrix <i>P</i> (<code>WeightRepBasic.lean</code>, lines 31 to 33). At the identity matrix this is, in the toy, <b>one</b> unit vector: only the tableau in which every column starts 1, 2, … gives a minor that is not 0 at the identity. For that vector <i>G</i><sub>00</sub> = 1 (checked). That is what the lemma <code>gramForm_highestVector_self</code> says in general: the highest vector is a unit vector for the Gram form. The weight of that vector is λ itself (the content of that tableau).")
        + pre("src/Lib/GLn/SchurModule/SchurOrthogonality.lean", 104, 105, "unit vector", nl="<code>gramForm_highestVector_self</code> (alleen de uitspraak)", en="<code>gramForm_highestVector_self</code> (the statement only)")
        + src("Niet gevolgd: de bewijzen van <code>weylGram_posDef</code> (via <code>fockPairing_star_self_pos</code>), van <code>weylGram_mul_schur</code> en van de Schur-lemma-stap <code>scalar_of_commute_schur</code>. Ik heb alleen de uitspraken en de koppen gelezen. Het &lsquo;speelgoed&rsquo; controleert de beweringen voor één vorm (λ = (2, 1, 0) in GL<sub>3</sub>) en voor de tweede (GL<sub>2</sub>, symmetrisch kwadraat); het bewijst ze niet.",
              "Not followed: the proofs of <code>weylGram_posDef</code> (via <code>fockPairing_star_self_pos</code>), of <code>weylGram_mul_schur</code> and of the Schur&rsquo;s lemma step <code>scalar_of_commute_schur</code>. I only read the statements and the headers. The &lsquo;toy&rsquo; checks the claims for one shape (λ = (2, 1, 0) in GL<sub>3</sub>) and for the second (GL<sub>2</sub>, symmetric square); it does not prove them."))
    # subject 5: where the proof uses it
    occ = S["occ"]
    assert sorted({f for f, _ in occ["scalar_of_commute_schur"]}) == ["New/Filling/FillingData.lean"]
    assert sorted({f for f, _ in occ["weylGram_posDef"]}) == ["New/Filling/FillingData.lean", "New/Rows/ComparisonForms.lean", "New/Rows/LiftVolumeHeight.lean", "New/Seesaw/PairTensorData.lean"]
    assert sorted({f for f, _ in occ["hookNumber_le"]}) == ["New/Exchange/CrudeRows.lean", "New/Rows/ComparisonForms.lean", "New/Rows/LineCoordinates.lean"]
    assert sorted({f for f, _ in occ["schur_one_row_eq_symPowMatrix"]}) == ["New/Columns/TwistedHeckeType.lean", "New/Filling/DegreeBounds.lean"]
    assert sorted({f for f, _ in occ["weylDimensionPoly"]}) == ["New/DiscreteSeries/BesselExistence.lean", "New/Filling/DegreeBounds.lean", "New/Filling/FillingData.lean"]
    assert sorted({f for f, _ in occ["hookNumber"]}) == ["New/Exchange/AlgebraicPartDefs.lean", "New/Exchange/CharacterLiftNorm.lean", "New/Rows/ComparisonForms.lean", "New/Rows/StackedDeterminants.lean"]
    assert sorted({f for f, _ in occ["highestVector"]}) == ["New/Exchange/CharacterLiftNorm.lean", "New/Filling/FillingData.lean", "New/Forms/AuxiliaryPair.lean", "New/Rows/MemberOrthogonality.lean"]
    assert sorted({f for f, _ in S["occ"]["map_classSum"]}) and len({f for f, _ in occ["map_classSum"]}) == 10
    fillfiles = sorted(m for m in S["anyuse"] if m.startswith("New.Filling."))
    assert fillfiles == ["New.Filling.ColumnCoords", "New.Filling.DegreeBounds", "New.Filling.FillingData", "New.Filling.RowDimension"]
    direct_new = [m for m in S["direct"] if m.startswith("New.")]
    assert direct_new == ["New.Seesaw.PairTensorData"]
    dirfold = Counter(m.rsplit(".", 1)[0] for m in S["direct"] if m.startswith("Lib."))
    assert dirfold == Counter({"Lib.Adelic.CuspForms": 6, "Lib.DiscreteSeries.Character": 1, "Lib.DiscreteSeries.Theta": 1, "Lib.Weil.Construction": 1, "Lib.Weil.Fock": 1})
    b += subject(5, "Waar het bewijs dit gebruikt", "Where the proof uses it",
        P("<b>Wie importeert deze map.</b> Buiten <code>Lib/GLn</code> zelf importeren 11 van de 794 bestanden direct een bestand van <code>Lib/GLn</code>: zes in <code>Lib/Adelic/CuspForms</code> (ClassReps, DeltaForms, FormRepresentation, LevelForms, SmoothFormPairing, WeightParameter), twee in <code>Lib/DiscreteSeries</code> (<code>Character/KTypeMultiplicity</code> en <code>Theta/FischerDecomposition</code>), twee in <code>Lib/Weil</code> (<code>Construction/DataProduct</code> en <code>Fock/FockHarmonicCoeff</code>) en één in <code>New</code>: " + lnk("src/New/Seesaw/PairTensorData.lean") + ". Dat is een tekstzoekopdracht op <code>import</code>-regels, geen Lean-analyse.",
          "<b>Who imports this folder.</b> Outside <code>Lib/GLn</code> itself, 11 of the 794 files import a file of <code>Lib/GLn</code> directly: six in <code>Lib/Adelic/CuspForms</code> (ClassReps, DeltaForms, FormRepresentation, LevelForms, SmoothFormPairing, WeightParameter), two in <code>Lib/DiscreteSeries</code> (<code>Character/KTypeMultiplicity</code> and <code>Theta/FischerDecomposition</code>), two in <code>Lib/Weil</code> (<code>Construction/DataProduct</code> and <code>Fock/FockHarmonicCoeff</code>) and one in <code>New</code>: " + lnk("src/New/Seesaw/PairTensorData.lean") + ". That is a text search on <code>import</code> lines, not a Lean analysis.")
        + P("<b>Wie noemt iets bij naam.</b> Directe imports zeggen weinig, want bijna alles hangt via een lange keten aan alles. Daarom heb ik ook gezocht naar <i>namen</i>: van alle declaraties in de 16 bestanden van <code>Lib/GLn</code> met een naam van minstens 6 tekens (183 namen) heb ik gezocht welke als heel woord (buiten commentaar) in <code>New</code> voorkomen. Resultaat: <b>53 van de 219</b> bestanden in <code>New</code> noemen er minstens één. Per map: Rows 15, Exchange 10, Seesaw 8, Columns 5, Filling 4, Selmer 4, Curve 2, TwistedHecke 2, Forms 1, GaloisRep 1, SiegelWeil 1. Dit is een ruwe telling: een gelijke naam kan een ander ding zijn (<code>interlacing</code> in <code>New/TwistedHecke</code> gaat volgens de koppen over kegels van vlaggen en heb ik niet nagekeken), en een bestand dat alleen een algemene naam als <code>map_classSum</code> gebruikt, telt even zwaar mee.",
            "<b>Who names something.</b> Direct imports say little, because nearly everything hangs on everything through a long chain. So I also searched for <i>names</i>: of all declarations in the 16 files of <code>Lib/GLn</code> with a name of at least 6 characters (183 names) I searched which occur as a whole word (outside comments) in <code>New</code>. Result: <b>53 of the 219</b> files in <code>New</code> name at least one. By folder: Rows 15, Exchange 10, Seesaw 8, Columns 5, Filling 4, Selmer 4, Curve 2, TwistedHecke 2, Forms 1, GaloisRep 1, SiegelWeil 1. This is a rough count: an equal name may be another thing (<code>interlacing</code> in <code>New/TwistedHecke</code> is, according to the headers, about cones of flags and I did not check it), and a file that only uses a general name such as <code>map_classSum</code> counts as much as any other.")
        + P("<b>Wat uit dit onderwerp waar voorkomt</b> (alle plaatsen uit dezelfde zoekopdracht, dus alle plaatsen in <code>New</code>):",
            "<b>What from this lesson occurs where</b> (all places from the same search, so all places in <code>New</code>):")
        + tab([N("naam", "name"), N("wat het is (kort)", "what it is (short)"), N("waar in <code>New</code>", "where in <code>New</code>")],
              [("<code>scalar_of_commute_schur</code>", N("Schur&rsquo;s lemma: wat met alle <i>S</i>(<i>g</i>), <i>g</i> unitair, commuteert, is scalair", "Schur&rsquo;s lemma: what commutes with all <i>S</i>(<i>g</i>), <i>g</i> unitary, is scalar"), occ_links(S, "scalar_of_commute_schur")),
               ("<code>weylGram_posDef</code>", N("de Gram-matrix is positief definiet", "the Gram matrix is positive definite"), occ_links(S, "weylGram_posDef")),
               ("<code>hookNumber_le</code>", N("een grens op het hook-getal", "a bound on the hook number"), occ_links(S, "hookNumber_le")),
               ("<code>highestVector</code>", N("de hoogste vector (zie hierboven)", "the highest vector (see above)"), occ_links(S, "highestVector")),
               ("<code>schur_one_row_eq_symPowMatrix</code>", N("één rij: de Schur-module is een symmetrische macht", "one row: the Schur module is a symmetric power"), occ_links(S, "schur_one_row_eq_symPowMatrix")),
               ("<code>weylDimensionPoly</code>", N("de Weyl-dimensie als product (zie hieronder)", "the Weyl dimension as a product (see below)"), occ_links(S, "weylDimensionPoly"))])
        + P("<b>Wat ik kon volgen in <code>Filling</code>.</b> De map <code>New/Filling</code> hoort volgens <a href=\"l3-6.html\">les 3.6</a> bij stelling B, het deel &lsquo;weinig verschuivingen vullen bijna alles&rsquo; (<a href=\"l7-1.html\">les 7.1</a> volgt het lineaire-algebradeel; het zware deel is dat de beelden &lsquo;gespreid&rsquo; zijn). Vier bestanden daar noemen iets uit deze les. Eén is <code>FillingData.lean</code>; haar kop zegt dat de Bessel-integralen op een reële plaats &lsquo;Petersson&rsquo;s J-Bessel-kern vervangen&rsquo; om te laten zien dat weinig verschuivingen de rijen bijna opspannen:",
            "<b>What I could follow in <code>Filling</code>.</b> The folder <code>New/Filling</code> belongs according to <a href=\"l3-6.html\">lesson 3.6</a> to theorem B, the part &lsquo;few translates fill almost everything&rsquo; (<a href=\"l7-1.html\">lesson 7.1</a> follows the linear algebra part; the heavy part is that the images are &lsquo;spread&rsquo;). Four files there name something from this lesson. One is <code>FillingData.lean</code>; its header says that the Bessel integrals at a real place &lsquo;replace Petersson&rsquo;s J-Bessel kernel&rsquo; in showing that few translates almost span the rows:")
        + pre("src/New/Filling/FillingData.lean", 7, 10, "almost span the rows", nl="de kop van <code>FillingData.lean</code>", en="the header of <code>FillingData.lean</code>")
        + P("Binnen dat bestand staat op regel 79 een commentaarregel, en op regel 98 wordt Schur&rsquo;s lemma toegepast:",
            "Inside that file, line 79 is a comment line, and on line 98 Schur&rsquo;s lemma is applied:")
        + pre("src/New/Filling/FillingData.lean", 79, 79, "orthonormal basis for the Gram form", nl="een commentaarregel in het bewijs van <code>FillingData.lean</code>", en="a comment line inside a proof in <code>FillingData.lean</code>")
        + pre("src/New/Filling/FillingData.lean", 98, 98, "scalar_of_commute_schur", nl="het gebruik van Schur&rsquo;s lemma", en="the use of Schur&rsquo;s lemma")
        + P("Mijn lezing, alleen uit deze regels en de koppen: de representatie die op een reële plaats gebruikt wordt is de symmetrische macht Sym<sup>κ</sup> (een Schur-module van één rij, zie het speelgoed met 6, 21 en 56 hieronder), geschreven in een orthonormale basis voor de Gram-vorm; Schur&rsquo;s lemma levert dat een afbeelding die met de groep commuteert een scalair is. De rest van die constructie heb ik niet gevolgd. In <code>New/DiscreteSeries/BesselExistence.lean</code> staat een structuur die dit samenvat:",
            "My reading, from these lines and the headers only: the representation used at a real place is the symmetric power Sym<sup>κ</sup> (a Schur module of one row, see the toy with 6, 21 and 56 below), written in an orthonormal basis for the Gram form; Schur&rsquo;s lemma gives that a map that commutes with the group is a scalar. The rest of that construction I did not follow. In <code>New/DiscreteSeries/BesselExistence.lean</code> there is a structure that sums this up:")
        + pre("src/New/DiscreteSeries/BesselExistence.lean", 19, 22, "weylDimensionPoly", nl="de structuur <code>Filling.IsBessel</code> (alleen de eerste regels)", en="the structure <code>Filling.IsBessel</code> (the first lines only)")
        + P("Twee van de velden: de <b>graad</b> van het Bessel-systeem is Weyls dimensieformule voor de parameter <i>l</i> (<code>deg_eq</code>), en de functie transformeert onder de Schur-matrix (<code>equiv_schur</code>, regel 23 tot 25: een matrix <i>A</i> met een inverse <i>A</i>′ zodat <i>A</i> · <i>W</i>(<i>g y</i>) = <i>S</i>(<i>g</i><sup>T</sup>)<sup>T</sup> · <i>A</i> · <i>W</i>(<i>y</i>)). De dimensieformule is in de bron <code>weylDimensionPoly</code>:",
            "Two of the fields: the <b>degree</b> of the Bessel system is Weyl&rsquo;s dimension formula for the parameter <i>l</i> (<code>deg_eq</code>), and the function transforms under the Schur matrix (<code>equiv_schur</code>, lines 23 to 25: a matrix <i>A</i> with an inverse <i>A</i>′ such that <i>A</i> · <i>W</i>(<i>g y</i>) = <i>S</i>(<i>g</i><sup>T</sup>)<sup>T</sup> · <i>A</i> · <i>W</i>(<i>y</i>)). The dimension formula is in the source <code>weylDimensionPoly</code>:")
        + pre("src/Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean", 44, 48, "weylDimensionPoly", nl="de definitie van <code>weylDimensionPoly</code>", en="the definition of <code>weylDimensionPoly</code>")
        + P("Dat is ∏<sub><i>i</i>&lt;<i>j</i></sub> (<i>l</i><sub><i>i</i></sub> − <i>l</i><sub><i>j</i></sub>)/2 gedeeld door ∏<sub><i>k</i>&lt;<i>n</i></sub> <i>k</i>!, met <i>l</i> = 2(λ + ρ) de Harish-Chandra-parameter (<code>hcParameter</code>, <code>WeightRepBasic.lean</code> regel 35 tot 37: 2λ<sub><i>p</i></sub> + <i>n</i> − 1 − 2<i>p</i>). Ik heb voor alle 120 vormen met <i>n</i> ∈ {2, 3, 4} rijen (nullen toegestaan: 15 + 35 + 70) en λ<sub>1</sub> ≤ 4 gecontroleerd dat dit gelijk is aan het aantal semistandaard tableaus (exact, met breuken). Zo is de graad van een Bessel-systeem een telling van tableaus. In <code>New/Filling/DegreeBounds.lean</code> wordt de logaritme van die graad, <code>log_filling_besselDegree_mem_Icc</code> (regel 58 tot 60), tussen twee grenzen ingeklemd; het bewijs (regel 61 tot 79) heb ik niet gevolgd.",
            "That is ∏<sub><i>i</i>&lt;<i>j</i></sub> (<i>l</i><sub><i>i</i></sub> − <i>l</i><sub><i>j</i></sub>)/2 divided by ∏<sub><i>k</i>&lt;<i>n</i></sub> <i>k</i>!, with <i>l</i> = 2(λ + ρ) the Harish-Chandra parameter (<code>hcParameter</code>, <code>WeightRepBasic.lean</code> lines 35 to 37: 2λ<sub><i>p</i></sub> + <i>n</i> − 1 − 2<i>p</i>). For all 120 shapes with <i>n</i> ∈ {2, 3, 4} rows (zeros allowed: 15 + 35 + 70) and λ<sub>1</sub> ≤ 4 I checked that this equals the number of semistandard tableaux (exact, with fractions). So the degree of a Bessel system is a count of tableaux. In <code>New/Filling/DegreeBounds.lean</code> the logarithm of that degree, <code>log_filling_besselDegree_mem_Icc</code> (lines 58 to 60), is squeezed between two bounds; I did not follow the proof (lines 61 to 79).")
        + P("<b>Symmetrische machten.</b> In <code>New/Filling/DegreeBounds.lean</code> wordt het aantal Bessel-coördinaten geteld met een lemma uit het bestand <code>Hook.lean</code>:",
            "<b>Symmetric powers.</b> In <code>New/Filling/DegreeBounds.lean</code> the number of Bessel coordinates is counted with a lemma from the file <code>Hook.lean</code>:")
        + pre("src/Lib/GLn/SchurModule/Hook.lean", 76, 79, "symPowMatrix", nl="<code>schur_one_row_eq_symPowMatrix</code> (alleen de uitspraak)", en="<code>schur_one_row_eq_symPowMatrix</code> (the statement only)")
        + P("Voor één rij is de Schur-module de ruimte van de homogene veeltermen van graad <i>a</i> in <i>n</i> variabelen, en het aantal tableaus is C(<i>a</i> + <i>n</i> − 1, <i>n</i> − 1). Gecontroleerd voor <i>n</i> = 2, 3, 4 en <i>a</i> = 0 tot 6 (bijvoorbeeld <i>a</i> = 5: 6, 21 en 56). In <code>DegreeBounds.lean</code> regel 47 tot 49 gebruikt het bewijs dit lemma, daarna <code>card_finsuppAntidiag_nat_eq_choose</code> en <code>choose_le_pow</code>; mijn lezing (uit die namen) is dat het aantal coördinaten een binomiaalcoëfficiënt is die door een macht wordt begrensd. Het bewijs zelf heb ik niet gevolgd.",
            "For one row the Schur module is the space of homogeneous polynomials of degree <i>a</i> in <i>n</i> variables, and the number of tableaux is C(<i>a</i> + <i>n</i> − 1, <i>n</i> − 1). Checked for <i>n</i> = 2, 3, 4 and <i>a</i> = 0 to 6 (for example <i>a</i> = 5: 6, 21 and 56). In <code>DegreeBounds.lean</code> lines 47 to 49 the proof uses this lemma, then <code>card_finsuppAntidiag_nat_eq_choose</code> and <code>choose_le_pow</code>; my reading (from those names) is that the number of coordinates is a binomial coefficient that is bounded by a power. I did not follow the proof itself.")
        + P("<b>Wat ik niet kon zeggen.</b> De andere drie van de vier <code>Filling</code>-bestanden, de bestanden in <code>Rows</code>, <code>Exchange</code> en <code>Seesaw</code> (de meeste namen), horen volgens <a href=\"l5-2.html\">les 5.2</a> bij de rijen, kolommen en de keten van liften van <a href=\"l3-5.html\">les 3.5</a>, of (<code>Exchange</code>) bij een map die nog in geen les staat. Dat <code>hookNumber</code> daar vooral in grenzen (<code>hookNumber_le</code>, drie bestanden) voorkomt, en <code>weylNormSq</code> (het kwadraat van de Gram-norm) in 12 bestanden van <code>New</code>, zegt dat de Gram-vorm vooral als <i>norm</i> wordt gebruikt, om hoogten te schatten (<a href=\"l3-4.html\">les 3.4</a>). Dat is een lezing van namen. Welke van deze gebruiken in welke van de stellingen A, B, C terechtkomen, heb ik niet uitgezocht.",
            "<b>What I could not say.</b> The other three of the four <code>Filling</code> files, and the files in <code>Rows</code>, <code>Exchange</code> and <code>Seesaw</code> (most of the names), belong according to <a href=\"l5-2.html\">lesson 5.2</a> to the rows, columns and chain of lifts of <a href=\"l3-5.html\">lesson 3.5</a>, or (<code>Exchange</code>) to a folder that is in no lesson yet. That <code>hookNumber</code> occurs there mostly in bounds (<code>hookNumber_le</code>, three files), and <code>weylNormSq</code> (the square of the Gram norm) in 12 files of <code>New</code>, says that the Gram form is used mainly as a <i>norm</i>, to estimate heights (<a href=\"l3-4.html\">lesson 3.4</a>). That is a reading of names. Which of these uses end up in which of the theorems A, B, C I did not find out.")
        + src("Gelezen als tekst, met links hierboven: de koppen van alle elf bestanden en de uitspraken van de genoemde lemma&rsquo;s; de aantallen komen uit een tekstzoekopdracht die bij elke bouw opnieuw loopt (zie de code), niet uit een Lean-analyse. Wat je vooraf nodig hebt: representaties (<a href=\"p4-4.html\">P4.4</a>), het unitaire-groepen-deel van <a href=\"p4-6.html\">P4.6</a> en de Weil-representatie en class sums uit <a href=\"l9-1.html\">les 9.1</a> en <a href=\"l9-4.html\">9.4</a>. De volgende les gaat over de twee andere mappen, <code>Branching</code> en <code>Dual</code>.",
              "Read as text, with links above: the headers of all eleven files and the statements of the lemmas named; the counts come from a text search that is redone at every build (see the code), not from a Lean analysis. What you need beforehand: representations (<a href=\"p4-4.html\">P4.4</a>), the unitary groups part of <a href=\"p4-6.html\">P4.6</a> and the Weil representation and class sums of <a href=\"l9-1.html\">lesson 9.1</a> and <a href=\"l9-4.html\">9.4</a>. The next lesson is about the two other folders, <code>Branching</code> and <code>Dual</code>."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Hoeveel producten van minoren heb je in het voorbeeld GL₃, λ = (2, 1, 0), en wat is de dimensie van de ruimte die ze opspannen?", "How many products of minors are there in the example GL₃, λ = (2, 1, 0), and what is the dimension of the space they span?", "c",
         [("8 producten, dimensie 8", "8 products, dimension 8"), ("3 producten, dimensie 3", "3 products, dimension 3"), ("9 producten, dimensie 8", "9 products, dimension 8")]),
        ("Wat is de multipliciteit van een gewicht in een Schur-module?", "What is the multiplicity of a weight in a Schur module?", "a",
         [("het aantal semistandaard tableaus met die inhoud (het Kostka-getal)", "the number of semistandard tableaux with that content (the Kostka number)"), ("de som van de rijlengtes", "the sum of the row lengths"), ("altijd 1", "always 1")]),
        ("Waar wordt in <code>MinorBasis.lean</code> opgemerkt dat de basis niet de semistandaard tableaus is?", "What does <code>MinorBasis.lean</code> say about the basis and the semistandard tableaux?", "b",
         [("de basis is precies de semistandaard tableaus", "the basis is exactly the semistandard tableaux"), ("de basis is een verzameling producten van minoren, rij voor rij opgebouwd, niet de semistandaard tableaus", "the basis is a set of products of minors built one row at a time, not the semistandard tableaux"), ("er is geen basis over ringen als ℤ", "there is no basis over rings such as ℤ")])]))
    js1 = r"""function B(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
function lamParse(s){var p=s.split(/[ ,;()]+/).filter(function(x){return x!=='';}),a=[],i;for(i=0;i<p.length;i++)a.push(Number(p[i]));return a;}
function lamOk(a){var i;if(a.length<2||a.length>4)return false;for(i=0;i<a.length;i++){if(!isFinite(a[i])||a[i]!==Math.floor(a[i])||a[i]<0||a[i]>8)return false;if(i>0&&a[i]>a[i-1])return false;}return true;}
function weylDim(l){var n=l.length,num=1,den=1,i,j;for(i=0;i<n;i++)for(j=i+1;j<n;j++){num*=l[i]-l[j]+j-i;den*=j-i;}return Math.round(num/den);}
function conj(l){var c=[],i,j,k;for(j=0;j<l[0];j++){k=0;for(i=0;i<l.length;i++)if(l[i]>j)k++;c.push(k);}return c;}
function hookProd(l){var i,j,p=1,c=conj(l);for(i=0;i<l.length;i++)for(j=0;j<l[i];j++)p*=(l[i]-j-1)+(c[j]-i-1)+1;return p;}
function hookContent(l){var n=l.length,i,j,num=1,c=conj(l),den=1;for(i=0;i<n;i++)for(j=0;j<l[i];j++){num*=n+j-i;den*=(l[i]-j-1)+(c[j]-i-1)+1;}return Math.round(num/den);}
function enumSSYT(l,n,cb){var cells=[],i,j,T={};for(i=0;i<l.length;i++)for(j=0;j<l[i];j++)cells.push([i,j]);
function rec(k){if(k===cells.length){cb(T);return;}var a=cells[k][0],c=cells[k][1],lo=0,v;if(c>0)lo=Math.max(lo,T[a+','+(c-1)]);if(a>0)lo=Math.max(lo,T[(a-1)+','+c]+1);for(v=lo;v<n;v++){T[a+','+c]=v;rec(k+1);}}rec(0);}
function sdata(l){var n=l.length,cnt={},tot=0,rows=[],res={n:n,weyl:weylDim(l),hook:hookProd(l),hc:hookContent(l),dim:null,dom:[],nw:0,shown:[],sym:true,big:false};
if(res.weyl>6000){res.big=true;return res;}
enumSSYT(l,n,function(T){var c=[],i,j,r,s=[];for(i=0;i<n;i++)c.push(0);for(i=0;i<l.length;i++){r=[];for(j=0;j<l[i];j++){c[T[i+','+j]]++;r.push(T[i+','+j]+1);}s.push(r.join(' '));}
var key=c.join(',');cnt[key]=(cnt[key]||0)+1;tot++;if(rows.length<8)rows.push(s.join(' / '));});
res.dim=tot;res.shown=rows;var keys=Object.keys(cnt);res.nw=keys.length;
keys.forEach(function(k){var c=k.split(',').map(Number),d=c.slice().sort(function(a,b){return b-a;}),dom=true,i;for(i=1;i<c.length;i++)if(c[i]>c[i-1])dom=false;if(cnt[d.join(',')]!==cnt[k])res.sym=false;if(dom)res.dom.push([c,cnt[k]]);});
res.dom.sort(function(a,b){var i;for(i=0;i<a[0].length;i++){if(a[0][i]!==b[0][i])return b[0][i]-a[0][i];}return 0;});return res;}
function sSet(s){document.getElementById('sl').value=s;sr();}
function sr(){var l=lamParse(document.getElementById('sl').value),o=document.getElementById('sout'),h,d,i;
if(!lamOk(l)){o.innerHTML='<p class="caption">'+B('Geef 2 tot 4 niet-stijgende gehele getallen tussen 0 en 8, bijvoorbeeld 3,1,0.','Give 2 to 4 non-increasing integers between 0 and 8, for example 3,1,0.')+'</p>';return;}
d=sdata(l);
if(d.big){o.innerHTML='<p class="caption">'+B('Deze vorm heeft dimensie '+d.weyl+' (Weyl): te groot om hier alle tableaus te tellen (grens 6000).','This shape has dimension '+d.weyl+' (Weyl): too large to count all tableaux here (limit 6000).')+'</p>';return;}
var ok=(d.dim===d.weyl&&d.weyl===d.hc);
h='<table class="nice"><tr><th>'+B('geteld: semistandaard tableaus','counted: semistandard tableaux')+'</th><th>'+B('Weyl-formule','Weyl formula')+'</th><th>'+B('hook-content-formule','hook content formula')+'</th><th>'+B('hook-getal ⟨f, f⟩ (product van hooklengtes)','hook number ⟨f, f⟩ (product of hook lengths)')+'</th></tr><tr><td><b>'+d.dim+'</b></td><td>'+d.weyl+'</td><td>'+d.hc+'</td><td>'+d.hook+'</td></tr></table>';
h+='<p class="caption">'+(ok?B('De drie dimensies stemmen overeen.','The three dimensions agree.'):B('Let op: de dimensies stemmen niet overeen.','Note: the dimensions do not agree.'))+' '+B('Aantal verschillende gewichten: ','Number of different weights: ')+d.nw+'. '+(d.sym?B('De multipliciteit blijft gelijk als je het gewicht permuteert.','The multiplicity is unchanged when you permute the weight.'):B('Let op: de multipliciteiten zijn niet symmetrisch.','Note: the multiplicities are not symmetric.'))+'</p>';
h+='<table class="nice"><tr><th>'+B('dominant gewicht (inhoud)','dominant weight (content)')+'</th><th>'+B('multipliciteit (Kostka-getal)','multiplicity (Kostka number)')+'</th></tr>';
for(i=0;i<d.dom.length;i++)h+='<tr><td>('+d.dom[i][0].join(', ')+')</td><td>'+d.dom[i][1]+'</td></tr>';
h+='</table><p class="caption">'+B('De eerste tableaus (rijen gescheiden door /, getallen vanaf 1): ','The first tableaux (rows separated by /, numbers from 1): ')+d.shown.join(' ; ')+(d.dim>d.shown.length?' …':'')+'</p>';
o.innerHTML=h;}
document.addEventListener('DOMContentLoaded',sr);"""
    L["l10-1"] = page("10.1", "l9-6.html", "l10-2.html",
        ("Schur-modules en gewichten", "Schur modules and weights"),
        ("Polynomen op een matrix die door producten van minoren worden opgespannen: een basis, gewichten tellen met tableaus, een Gram-vorm met een hoogste vector, en waar het bewijs deze bouwstenen gebruikt.",
         "Polynomials on a matrix spanned by products of minors: a basis, weights counted with tableaux, a Gram form with a highest vector, and where the proof uses these building blocks."),
        b, js1,
        status=status("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Het bewijs waar dit bij hoort is een door Lean gecontroleerd beweerd bewijs, niet door referenten beoordeeld. Deze les is door AI geschreven op niveau C: alleen het idee. De wiskunde is standaard (Schur-modulen, de standaardbasisstelling, Weyls karakter- en dimensieformule) en ik heb haar niet zelf bewezen. Ik las de koppen en de uitspraken van de 11 bestanden van <code>Lib/GLn/SchurModule</code> als tekst en volgde geen enkel bewijs. De getallen in het speelgoed heb ik zelf met exacte rekenkunde nagerekend; de Lean-regels zijn letterlijk geknipt, hun uitleg is mijn lezing, en de artikelen uit de koppen heb ik niet gelezen. De aantallen over &lsquo;wie gebruikt dit&rsquo; komen uit een tekstzoekopdracht, niet uit een Lean-analyse. Waar ik iets niet heb gevolgd, staat dat erbij.",
                      "Not a proof of the Riemann hypothesis, and not checked by a human. The proof this belongs to is a Lean-checked claimed proof, not refereed. This lesson was written by AI at level C: the idea only. The mathematics is standard (Schur modules, the standard basis theorem, Weyl&rsquo;s character and dimension formulas) and I did not prove it myself. I read the headers and statements of the 11 files of <code>Lib/GLn/SchurModule</code> as text and followed no proof. I recomputed the numbers in the toy myself with exact arithmetic; the Lean lines are quoted verbatim, their explanation is my reading, and I have not read the papers named in the headers. The counts about &lsquo;who uses this&rsquo; come from a text search, not a Lean analysis. Where I did not follow something, it says so."))

    # ================================================================== 10.2
    assert R["branch_cases"] == 98 and dict(R["branch_per_m"]) == {2: 28, 3: 35, 4: 35}
    assert R["hi_pairs"] == 3050
    assert R["jacobi_checked"] == 204
    g2 = [[1, 2], [3, 4]]
    gi2 = [[Fraction(-2), Fraction(1)], [Fraction(3, 2), Fraction(-1, 2)]]
    assert mat_det(g2) == -2 and mat_mul(g2, gi2) == [[1, 0], [0, 1]]
    assert mat_det(g2) * gi2[0][0] == 4 == (-1) ** (1 + 1) * g2[1][1]            # I = J = {1}: rows J^c = {2}, columns I^c = {2}
    assert mat_det(g2) * gi2[0][1] == -2 == (-1) ** (1 + 2) * g2[0][1]           # I = {1}, J = {2}: rows J^c = {1}, columns I^c = {2}
    ip310 = R["ip310"]
    b = ""
    b += subject(1, "Een kleinere groep: beperken", "A smaller group: restricting",
        P("De groep GL<sub><i>n</i>+1</sub> bevat GL<sub><i>n</i></sub> als de matrices diag(<i>g</i>, 1): een <i>n</i> × <i>n</i> blok <i>g</i> met een 1 in de hoek. Een representatie van de grote groep is daarmee ook een representatie van de kleine, en meestal valt ze daar <b>uiteen in stukken</b>. Dat heet <b>beperken</b> (restrictie). Het gaat in deze les om één vraag: in welke stukken valt een Schur-module (<a href=\"l10-1.html\">les 10.1</a>) van GL<sub><i>n</i>+1</sub> uiteen, en hoe vaak komt elk stuk voor?",
          "The group GL<sub><i>n</i>+1</sub> contains GL<sub><i>n</i></sub> as the matrices diag(<i>g</i>, 1): an <i>n</i> × <i>n</i> block <i>g</i> with a 1 in the corner. A representation of the big group is thereby also a representation of the small one, and usually it <b>falls apart into pieces</b> there. That is called <b>restricting</b>. This lesson is about one question: into which pieces does a Schur module (<a href=\"l10-1.html\">lesson 10.1</a>) of GL<sub><i>n</i>+1</sub> fall apart, and how often does each piece occur?")
        + P("<b>Het kleinste geval, met de hand.</b> GL<sub>2</sub> naar GL<sub>1</sub>, vorm λ = (3, 1), dimensie 3. De semistandaard tableaus met getallen 1 en 2 hebben (zie 10.1) <i>c</i><sub>1</sub> enen en 4 − <i>c</i><sub>1</sub> tweeën. Het tweede vakje van de eerste kolom moet groter zijn dan het eerste, dus de eerste rij begint met een 1, en <i>c</i><sub>1</sub> loopt van 1 tot 3. Een element diag(<i>t</i>, 1) vermenigvuldigt zo&rsquo;n tableau met <i>t</i><sup><i>c</i><sub>1</sub></sup>. Beperkt tot GL<sub>1</sub> is de module dus de som van de drie karakters <i>t</i>, <i>t</i><sup>2</sup>, <i>t</i><sup>3</sup>, elk één keer. In het algemeen: voor λ = (<i>a</i>, <i>b</i>) komen precies de karakters <i>t</i><sup><i>m</i></sup> met <i>b</i> ≤ <i>m</i> ≤ <i>a</i> voor, elk één keer, samen <i>a</i> − <i>b</i> + 1 = dim <i>V</i><sub>λ</sub> stukken (Weyls formule uit 10.1 geeft precies dat). Dat <i>m</i> tussen <i>b</i> en <i>a</i> ligt, is het eenvoudigste geval van wat hieronder <b>interlacing</b> heet.",
            "<b>The smallest case, by hand.</b> GL<sub>2</sub> to GL<sub>1</sub>, shape λ = (3, 1), dimension 3. The semistandard tableaux with numbers 1 and 2 have (see 10.1) <i>c</i><sub>1</sub> ones and 4 − <i>c</i><sub>1</sub> twos. The second box of the first column must be larger than the first, so the first row begins with a 1, and <i>c</i><sub>1</sub> runs from 1 to 3. An element diag(<i>t</i>, 1) multiplies such a tableau by <i>t</i><sup><i>c</i><sub>1</sub></sup>. Restricted to GL<sub>1</sub> the module is therefore the sum of the three characters <i>t</i>, <i>t</i><sup>2</sup>, <i>t</i><sup>3</sup>, each once. In general: for λ = (<i>a</i>, <i>b</i>) exactly the characters <i>t</i><sup><i>m</i></sup> with <i>b</i> ≤ <i>m</i> ≤ <i>a</i> occur, each once, <i>a</i> − <i>b</i> + 1 = dim <i>V</i><sub>λ</sub> pieces in all (Weyl&rsquo;s formula from 10.1 gives exactly that). That <i>m</i> lies between <i>b</i> and <i>a</i> is the simplest case of what is called <b>interlacing</b> below.")
        + src("Dit is mijn eigen voorbeeld (de tellingen heb ik in Python gecontroleerd, het patroon <i>b</i> ≤ <i>m</i> ≤ <i>a</i> voor alle 28 vormen (<i>a</i>, <i>b</i>) met <i>a</i> ≤ 6, via ontbinden van het karakter, zie onderwerp 2); niet uit de bron.",
              "This is my own example (I checked the counts in Python, and the pattern <i>b</i> ≤ <i>m</i> ≤ <i>a</i> for all 28 shapes (<i>a</i>, <i>b</i>) with <i>a</i> ≤ 6, by decomposing the character, see subject 2); not from the source."))
    b += subject(2, "Interlacing en multipliciteit één", "Interlacing and multiplicity one",
        P("<b>De stelling</b> (standaard, de bron noemt haar &lsquo;Known result&rsquo; met Goodman–Wallach 2009, Theorem 8.1.1 en andere bronnen): de beperking van <i>V</i><sub>λ</sub> van GL<sub><i>n</i>+1</sub> tot GL<sub><i>n</i></sub> is de directe som van alle <i>V</i><sub>μ</sub> met λ<sub>1</sub> ≥ μ<sub>1</sub> ≥ λ<sub>2</sub> ≥ μ<sub>2</sub> ≥ … ≥ μ<sub><i>n</i></sub> ≥ λ<sub><i>n</i>+1</sub>, <b>elk precies één keer</b>. Zo&rsquo;n μ heet <b>verweven</b> (<i>interlacing</i>) met λ. Voor λ = (3, 1, 0) van GL<sub>3</sub> naar GL<sub>2</sub> zijn dat de zes paren μ = (μ<sub>1</sub>, μ<sub>2</sub>) met 3 ≥ μ<sub>1</sub> ≥ 1 ≥ μ<sub>2</sub> ≥ 0:",
          "<b>The theorem</b> (standard, the source calls it &lsquo;Known result&rsquo; with Goodman–Wallach 2009, Theorem 8.1.1 and other sources): the restriction of <i>V</i><sub>λ</sub> of GL<sub><i>n</i>+1</sub> to GL<sub><i>n</i></sub> is the direct sum of all <i>V</i><sub>μ</sub> with λ<sub>1</sub> ≥ μ<sub>1</sub> ≥ λ<sub>2</sub> ≥ μ<sub>2</sub> ≥ … ≥ μ<sub><i>n</i></sub> ≥ λ<sub><i>n</i>+1</sub>, <b>each exactly once</b>. Such a μ is called <b>interlacing</b> with λ. For λ = (3, 1, 0) from GL<sub>3</sub> to GL<sub>2</sub> these are the six pairs μ = (μ<sub>1</sub>, μ<sub>2</sub>) with 3 ≥ μ<sub>1</sub> ≥ 1 ≥ μ<sub>2</sub> ≥ 0:")
        + tab([N("μ", "μ"), N("dim <i>V</i><sub>μ</sub> (GL<sub>2</sub>)", "dim <i>V</i><sub>μ</sub> (GL<sub>2</sub>)")], [(tup(mu), str(d)) for mu, d in sorted(ip310, reverse=True)])
        + P("De dimensies 3 + 4 + 2 + 3 + 1 + 2 tellen op tot <b>15</b> = dim <i>V</i><sub>(3,1,0)</sub> van GL<sub>3</sub>: de dimensietelling klopt. <b>Meer controle.</b> Dimensies tellen kan toevallig kloppen, en zegt niets over &lsquo;elk één keer&rsquo;. Daarom heb ik het karakter van <i>V</i><sub>λ</sub> beperkt (van elk tableau het gewicht zonder de laatste coördinaat) en <b>ontbonden</b>: herhaald het lexicografisch grootste gewicht nemen, dat is de hoogste gewichtvector van een stuk <i>V</i><sub>μ</sub>, en het karakter van dat stuk (uit tableaus) aftrekken. Zo vind je welke μ voorkomen en hoe vaak, zonder de interlacingregel te gebruiken. Voor alle <b>98</b> vormen (GL<sub>2</sub> met λ<sub>1</sub> ≤ 6: 28, GL<sub>3</sub> met λ<sub>1</sub> ≤ 4: 35, GL<sub>4</sub> met λ<sub>1</sub> ≤ 3: 35) was de uitkomst: precies de verweven μ, elk met multipliciteit 1, en de som van de dimensies is dim <i>V</i><sub>λ</sub>. Ook heb ik de karakteridentiteit <i>s</i><sub>λ</sub>(<i>x</i>, <i>s</i>) = Σ<sub>μ</sub> <i>s</i><sup>|λ| − |μ|</sup> <i>s</i><sub>μ</sub>(<i>x</i>) met Weyls quotiënt van determinanten voor (3, 1, 0), (4, 2, 1, 0) en (5, 3, 3, 0) en <i>s</i> = 11 en 13 exact nagerekend.",
            "The dimensions 3 + 4 + 2 + 3 + 1 + 2 add up to <b>15</b> = dim <i>V</i><sub>(3,1,0)</sub> of GL<sub>3</sub>: the dimension count works. <b>More checking.</b> Dimensions can add up by accident, and say nothing about &lsquo;each once&rsquo;. So I restricted the character of <i>V</i><sub>λ</sub> (from each tableau the weight without its last coordinate) and <b>decomposed</b> it: repeatedly take the lexicographically largest weight, which is the highest weight vector of a piece <i>V</i><sub>μ</sub>, and subtract the character of that piece (from tableaux). That finds which μ occur and how often, without using the interlacing rule. For all <b>98</b> shapes (GL<sub>2</sub> with λ<sub>1</sub> ≤ 6: 28, GL<sub>3</sub> with λ<sub>1</sub> ≤ 4: 35, GL<sub>4</sub> with λ<sub>1</sub> ≤ 3: 35) the outcome was: exactly the interlacing μ, each with multiplicity 1, and the sum of the dimensions is dim <i>V</i><sub>λ</sub>. I also checked the character identity <i>s</i><sub>λ</sub>(<i>x</i>, <i>s</i>) = Σ<sub>μ</sub> <i>s</i><sup>|λ| − |μ|</sup> <i>s</i><sub>μ</sub>(<i>x</i>) with Weyl&rsquo;s quotient of determinants for (3, 1, 0), (4, 2, 1, 0) and (5, 3, 3, 0) and <i>s</i> = 11 and 13, exactly.")
        + P("<b>Probeer het zelf.</b> Typ een vorm λ (twee tot vier getallen, niet stijgend, elk hoogstens 6). De widget lijst de verweven μ met hun dimensies, ontbindt de beperking van het karakter zoals hierboven (in de browser, uit tableaus) en vergelijkt.",
            "<b>Try it yourself.</b> Type a shape λ (two to four numbers, not increasing, each at most 6). The widget lists the interlacing μ with their dimensions, decomposes the restriction of the character as above (in the browser, from tableaux) and compares.")
        + """<div class="figure"><div class="controls">
<label>λ <input id="bl" type="text" value="3,1,0" size="10" oninput="br()" style="width:8em"></label>
<button onclick="bSet('3,1,0')">(3, 1, 0)</button> <button onclick="bSet('2,2,1')">(2, 2, 1)</button> <button onclick="bSet('4,2,1,0')">(4, 2, 1, 0)</button> <button onclick="bSet('3,3,0')">(3, 3, 0)</button> <button onclick="bSet('3,1')">(3, 1)</button></div>
<div id="bout"></div></div>"""
        + P("<b>Waar interlacing in de bron vandaan komt.</b> In <code>Bordering.lean</code> is het een gewone definitie, en in <code>Interlacing.lean</code> een lemma over de polynomen uit 10.1:",
            "<b>Where interlacing comes from in the source.</b> In <code>Bordering.lean</code> it is an ordinary definition, and in <code>Interlacing.lean</code> a lemma about the polynomials from 10.1:")
        + pre("src/Lib/GLn/SchurModule/Bordering.lean", 52, 54, "def interlacing", nl="de definitie van <code>interlacing</code>", en="the definition of <code>interlacing</code>")
        + pre("src/Lib/GLn/SchurModule/Interlacing.lean", 18, 22, "γ(i) ≤ l(c x, i)", nl="<code>degree_rowExpansion_mem_interlacing</code>", en="<code>degree_rowExpansion_mem_interlacing</code>")
        + P("Mijn lezing: schrijf een polynoom in de variabelen van de nieuwe rij (<i>x</i>) met coëfficiënten in de andere rijen; de hoogste exponent γ<sub><i>i</i></sub> van de variabele in kolom <i>i</i> mag hoogstens het verschil λ<sub><i>i</i></sub> − λ<sub><i>i</i>+1</sub> zijn. Met μ<sub><i>i</i></sub> = λ<sub><i>i</i>+1</sub> + γ<sub><i>i</i></sub> is dat precies λ<sub><i>i</i>+1</sub> ≤ μ<sub><i>i</i></sub> ≤ λ<sub><i>i</i></sub>. Dat het bewijs zo loopt, is mijn interpretatie van de kop &lsquo;Leading exponent in a row interlaces&rsquo; en deze uitspraak; het bewijs (regel 23 en verder) heb ik niet gevolgd.",
            "My reading: write a polynomial in the variables of the new row (<i>x</i>) with coefficients in the other rows; the highest exponent γ<sub><i>i</i></sub> of the variable in column <i>i</i> may be at most the difference λ<sub><i>i</i></sub> − λ<sub><i>i</i>+1</sub>. With μ<sub><i>i</i></sub> = λ<sub><i>i</i>+1</sub> + γ<sub><i>i</i></sub> that is exactly λ<sub><i>i</i>+1</sub> ≤ μ<sub><i>i</i></sub> ≤ λ<sub><i>i</i></sub>. That the proof runs like this is my interpretation of the header &lsquo;Leading exponent in a row interlaces&rsquo; and this statement; I did not follow the proof (line 23 onwards).")
        + src("Het ontbinden van het karakter is mijn eigen controle (en gebruikt dat een polynomiale representatie van GL<sub><i>n</i></sub> door haar karakter wordt bepaald, standaard, niet uit de bron). De widget geeft dezelfde getallen als mijn Python-code; ik heb ze voor acht vormen vergeleken (Node). De vormen met λ<sub>1</sub> hoger dan hier genoemd heb ik niet gecontroleerd.",
              "Decomposing the character is my own check (and uses that a polynomial representation of GL<sub><i>n</i></sub> is determined by its character, standard, not from the source). The widget gives the same numbers as my Python code; I compared them for eight shapes (Node). Shapes with λ<sub>1</sub> higher than named here I did not check."))
    b += subject(3, "Wat de bron zegt: een geheeltallige matrix, en alle andere zijn een veelvoud", "What the source says: an integer matrix, and every other one is a multiple",
        P("In de bron staat de stelling niet als &lsquo;som van stukken&rsquo; maar als <b>een afbeelding met drie eigenschappen</b>. De kop van <code>Branching.lean</code> zegt wat er in het bestand staat (de regels 4 tot 20 bevatten ook de kop over het duale, zie onderwerp 4):",
          "In the source the theorem is not stated as &lsquo;a sum of pieces&rsquo; but as <b>a map with three properties</b>. The header of <code>Branching.lean</code> says what is in the file (lines 4 to 20 also contain the header about the dual, see subject 4):")
        + pre("src/Lib/GLn/Branching/Branching.lean", 4, 20, "Multiplicity-one branching GL(n+1)", nl="de kop van <code>Branching.lean</code>", en="the header of <code>Branching.lean</code>")
        + P("En het lemma zelf (de uitspraak; het bewijs is zo&rsquo;n 40 regels compacte tactiek (regel 238 tot 276) die ik niet gevolgd heb):",
            "And the lemma itself (the statement; the proof is about 40 lines of compact tactics (lines 238 to 276) that I did not follow):")
        + pre("src/Lib/GLn/Branching/Branching.lean", 224, 229, "Known result: Branching from GL(n+1)", nl="de beschrijving van <code>exists_branching_matrix</code>", en="the description of <code>exists_branching_matrix</code>")
        + pre("src/Lib/GLn/Branching/Branching.lean", 230, 237, "SpansBranchingMaps", nl="de uitspraak van <code>exists_branching_matrix</code> (alleen die)", en="the statement of <code>exists_branching_matrix</code> (the statement only)")
        + P("Lees de drie delen. <b>(1) Geheeltallig en gelijkvormig:</b> er is een <i>gehele</i> matrix <code>br</code> met <code>br · ρ(diag(g, s)) = (macht van s) · ρ₀(g) · br</code> over elk lichaam van karakteristiek 0. Zo&rsquo;n matrix is een <b>intertwiner</b>: hij schuift de werking van de grote groep (beperkt tot diag(<i>g</i>, <i>s</i>)) naar de werking van GL<sub><i>n</i></sub>. Dat de matrix geheeltallig is, is wat het bewijs nodig heeft om noemers (en dus hoogten, <a href=\"l3-4.html\">les 3.4</a>) te beheersen. <b>(2) Een norm-grens:</b> de middelste regel zegt dat de norm van <code>br</code> in de Gram-norm uit 10.1 hoogstens (<i>L</i><sup><i>L</i></sup>)<sup>3</sup> is voor <i>L</i> ≥ Σ <i>h</i>κ₀(<i>h</i>) (de bron schrijft <i>L</i><sup>3<i>L</i></sup>). Een grote maar uitgeschreven grens: <i>L</i> = 2, 3, 4 geven 64, 19683 en 16777216. <b>(3) <code>SpansBranchingMaps</code>:</b> dit is <i>multipliciteit één</i>, in de definitie hieronder.",
            "Read the three parts. <b>(1) Integral and equivariant:</b> there is an <i>integer</i> matrix <code>br</code> with <code>br · ρ(diag(g, s)) = (power of s) · ρ₀(g) · br</code> over every field of characteristic 0. Such a matrix is an <b>intertwiner</b>: it carries the action of the big group (restricted to diag(<i>g</i>, <i>s</i>)) to the action of GL<sub><i>n</i></sub>. That the matrix is integral is what the proof needs to control denominators (and so heights, <a href=\"l3-4.html\">lesson 3.4</a>). <b>(2) A norm bound:</b> the middle line says that the norm of <code>br</code> in the Gram norm of 10.1 is at most (<i>L</i><sup><i>L</i></sup>)<sup>3</sup> for <i>L</i> ≥ Σ <i>h</i>κ₀(<i>h</i>) (the source writes <i>L</i><sup>3<i>L</i></sup>). A big but explicit bound: <i>L</i> = 2, 3, 4 give 64, 19683 and 16777216. <b>(3) <code>SpansBranchingMaps</code>:</b> this is <i>multiplicity one</i>, in the definition below.")
        + pre("src/Lib/GLn/Branching/Branching.lean", 137, 141, "∃ a : ℂ, T = a • A", nl="de definitie van <code>SpansBranchingMaps</code>", en="the definition of <code>SpansBranchingMaps</code>")
        + P("In woorden: elke matrix <i>T</i> die voor alle <b>unitaire</b> <i>g</i> hetzelfde doet als <code>br</code> (<i>T</i>ρ(diag(<i>g</i>, 1)) = ρ₀(<i>g</i>)<i>T</i>) is een scalair veelvoud van <code>br</code>. De ruimte van zulke afbeeldingen is dus <b>één-dimensionaal</b>: dat is multipliciteit één, uitgedrukt als &lsquo;de ruimte van intertwiners wordt door <code>br</code> opgespannen&rsquo;. In het speelgoed is dit precies wat de ontbinding liet zien: het stuk <i>V</i><sub>μ</sub> komt één keer voor, dus Hom(<i>V</i><sub>μ</sub>, <i>V</i><sub>λ</sub>) heeft dimensie 1. (Het speelgoed werkt met karakters; de bron met de matrices zelf, en alleen voor één verweven paar tegelijk.) De bestandskop zegt ook dat de matrix &lsquo;alleen binnen het bewijs&rsquo; als niet-nul wordt aangetoond; dat is het stuk dat ik niet zelf heb gecontroleerd.",
            "In words: every matrix <i>T</i> that does for all <b>unitary</b> <i>g</i> the same as <code>br</code> (<i>T</i>ρ(diag(<i>g</i>, 1)) = ρ₀(<i>g</i>)<i>T</i>) is a scalar multiple of <code>br</code>. So the space of such maps is <b>one-dimensional</b>: that is multiplicity one, expressed as &lsquo;the space of intertwiners is spanned by <code>br</code>&rsquo;. In the toy this is exactly what the decomposition showed: the piece <i>V</i><sub>μ</sub> occurs once, so Hom(<i>V</i><sub>μ</sub>, <i>V</i><sub>λ</sub>) has dimension 1. (The toy works with characters; the source with the matrices themselves, and only for one interlacing pair at a time.) The file header also says that the matrix is shown to be non-zero &lsquo;only inside the proof&rsquo;; that is the piece I did not check myself.")
        + P("<b>Waarom met unitaire matrices?</b> Multipliciteit één is in de bron alleen voor <i>unitaire</i> <i>g</i> geformuleerd (<code>SpansBranchingMaps</code>), de gelijkvormigheid in (1) voor alle <i>g</i>. Mijn lezing van de kop van <code>BranchingVector.lean</code> (&lsquo;Zariski density of U(<i>n</i>)&rsquo;) is dat de brug de <i>Zariski-dichtheid</i> van de unitaire groep is: een polynoom dat op alle unitaire matrices 0 is, is overal 0. De bron heeft dat als lemma:",
            "<b>Why with unitary matrices?</b> Multiplicity one is formulated in the source only for <i>unitary</i> <i>g</i> (<code>SpansBranchingMaps</code>), the equivariance in (1) for all <i>g</i>. My reading of the header of <code>BranchingVector.lean</code> (&lsquo;Zariski density of U(<i>n</i>)&rsquo;) is that the bridge is the <i>Zariski density</i> of the unitary group: a polynomial that is 0 on all unitary matrices is 0 everywhere. The source has that as a lemma:")
        + pre("src/Lib/GLn/Branching/BranchingVector.lean", 39, 41, "Zariski density", nl="<code>zariski_dense_unitary</code> (kop en begin van de uitspraak)", en="<code>zariski_dense_unitary</code> (doc and start of the statement)")
        + P("En het lemma van Schur voor de unitaire groep (<i>wat met de hele werking commuteert, is een scalair</i>):",
            "And Schur&rsquo;s lemma for the unitary group (<i>what commutes with the whole action is a scalar</i>):")
        + pre("src/Lib/GLn/Branching/Branching.lean", 36, 41, "scalar_of_commute_schur", nl="<code>scalar_of_commute_schur</code> (de uitspraak)", en="<code>scalar_of_commute_schur</code> (the statement)")
        + P("De ingrediënten die de koppen noemen zijn: een <b>cyclische vector</b> (<code>exists_cyclic_lower_triangular</code>, regel 145 tot 149: er is een vector waarvan de beelden onder de ondertriangulaire matrices de hele ruimte opspannen), het lemma van Schur, en het hook-getal dat noemers weghaalt (de kop van <code>BranchingVector.lean</code>, regel 11: &lsquo;hook number clears denominators&rsquo;). Hoe ze samen multipliciteit één bewijzen, heb ik niet gevolgd.",
            "The ingredients the headers name are: a <b>cyclic vector</b> (<code>exists_cyclic_lower_triangular</code>, lines 145 to 149: there is a vector whose images under the lower triangular matrices span the whole space), Schur&rsquo;s lemma, and the hook number that clears denominators (the header of <code>BranchingVector.lean</code>, line 11: &lsquo;hook number clears denominators&rsquo;). How they together prove multiplicity one I did not follow.")
        + P("<b>Dezelfde stelling in de taal van kolommen.</b> De bron beschrijft de vormen niet met rijlengtes maar met aantallen kolommen: κ = γ + κ′ en κ₀(<i>h</i>) = κ′(<i>h</i>) + γ(<i>h</i> + 1) voor 0 &lt; <i>h</i> &lt; <i>n</i> (zie de beschrijving hierboven). Mijn lezing: van γ(<i>h</i> + 1) van de kolommen van hoogte <i>h</i> + 1 wordt het onderste vakje weggehaald; de andere kolommen blijven. Voor λ = (3, 1, 0) (kolomhoogten 2, 1, 1, dus κ(1) = 2 en κ(2) = 1) zijn er (2 + 1)(1 + 1) = 6 keuzes, en ze geven μ = (3 − <i>d</i><sub>1</sub>, 1 − <i>d</i><sub>2</sub>) met <i>d</i><sub>1</sub> ∈ {0, 1, 2} en <i>d</i><sub>2</sub> ∈ {0, 1}: precies de zes verweven paren van hierboven.",
            "<b>The same theorem in the language of columns.</b> The source describes the shapes not with row lengths but with numbers of columns: κ = γ + κ′ and κ₀(<i>h</i>) = κ′(<i>h</i>) + γ(<i>h</i> + 1) for 0 &lt; <i>h</i> &lt; <i>n</i> (see the description above). My reading: from γ(<i>h</i> + 1) of the columns of height <i>h</i> + 1 the bottom box is removed; the other columns stay. For λ = (3, 1, 0) (column heights 2, 1, 1, so κ(1) = 2 and κ(2) = 1) there are (2 + 1)(1 + 1) = 6 choices, and they give μ = (3 − <i>d</i><sub>1</sub>, 1 − <i>d</i><sub>2</sub>) with <i>d</i><sub>1</sub> ∈ {0, 1, 2} and <i>d</i><sub>2</sub> ∈ {0, 1}: exactly the six interlacing pairs above.")
        + src("Niet gevolgd: alle bewijzen in <code>Branching.lean</code> en <code>BranchingVector.lean</code>. Gelezen: de koppen, de uitspraken van <code>exists_branching_matrix</code>, <code>SpansBranchingMaps</code>, <code>scalar_of_commute_schur</code> en <code>exists_cyclic_lower_triangular</code>. De artikelen in de kop (Goodman–Wallach, Zhelobenko, Molev) heb ik niet gelezen.",
              "Not followed: all proofs in <code>Branching.lean</code> and <code>BranchingVector.lean</code>. Read: the headers, the statements of <code>exists_branching_matrix</code>, <code>SpansBranchingMaps</code>, <code>scalar_of_commute_schur</code> and <code>exists_cyclic_lower_triangular</code>. I did not read the papers in the header (Goodman–Wallach, Zhelobenko, Molev)."))
    b += subject(4, "Het duale en Jacobi", "The dual and Jacobi",
        P("De <b>duale</b> representatie <i>V</i><sup>*</sup> van <i>V</i> is de werking op de lineaire afbeeldingen <i>V</i> → ℂ: <i>g</i> werkt als (<i>g</i><sup>−1</sup>)<sup>T</sup>. Voor een Schur-module is de duale weer een Schur-module, getwist met een macht van de determinant. In termen van kolommen (zie het commentaar van het lemma hieronder) gaat een kolom van hoogte <i>h</i> over in een kolom van hoogte <i>n</i> − <i>h</i>: κ′(<i>h</i>) = κ(<i>n</i> − <i>h</i>). De reden is een oude identiteit van Jacobi voor <b>complementaire minoren</b>: een minor van de inverse is, op een teken en de determinant na, een minor van de matrix zelf met de <i>overige</i> rijen en kolommen.",
          "The <b>dual</b> representation <i>V</i><sup>*</sup> of <i>V</i> is the action on the linear maps <i>V</i> → ℂ: <i>g</i> acts as (<i>g</i><sup>−1</sup>)<sup>T</sup>. For a Schur module the dual is again a Schur module, twisted by a power of the determinant. In terms of columns (see the comment of the lemma below) a column of height <i>h</i> becomes a column of height <i>n</i> − <i>h</i>: κ′(<i>h</i>) = κ(<i>n</i> − <i>h</i>). The reason is an old identity of Jacobi on <b>complementary minors</b>: a minor of the inverse is, up to a sign and the determinant, a minor of the matrix itself with the <i>remaining</i> rows and columns.")
        + P("<b>Jacobi, met de hand.</b> <i>g</i> = [[1, 2], [3, 4]], det <i>g</i> = −2, <i>g</i><sup>−1</sup> = [[−2, 1], [3/2, −1/2]]. Dan is det(<i>g</i>) · (<i>g</i><sup>−1</sup>)<sub>11</sub> = (−2)(−2) = 4 = (+1) · <i>g</i><sub>22</sub> (rij 1 en kolom 1 weg), en det(<i>g</i>) · (<i>g</i><sup>−1</sup>)<sub>12</sub> = (−2)(1) = −2 = (−1) · <i>g</i><sub>12</sub> (met het teken (−1)<sup>1+2</sup>). Voor <i>I</i> en <i>J</i> van gelijke grootte: det(<i>g</i>) · minor<sub><i>I</i>,<i>J</i></sub>(<i>g</i><sup>−1</sup>) = (−1)<sup>Σ<i>I</i> + Σ<i>J</i></sup> · minor<sub><i>J</i><sup>c</sup>,<i>I</i><sup>c</sup></sub>(<i>g</i>). Ik heb dat voor drie willekeurige gehele 4 × 4 matrices met determinant ≠ 0 en <b>alle</b> 204 paren (<i>I</i>, <i>J</i>) van gelijke grootte 1 tot 3 exact nagerekend (68 paren per matrix).",
            "<b>Jacobi, by hand.</b> <i>g</i> = [[1, 2], [3, 4]], det <i>g</i> = −2, <i>g</i><sup>−1</sup> = [[−2, 1], [3/2, −1/2]]. Then det(<i>g</i>) · (<i>g</i><sup>−1</sup>)<sub>11</sub> = (−2)(−2) = 4 = (+1) · <i>g</i><sub>22</sub> (row 1 and column 1 removed), and det(<i>g</i>) · (<i>g</i><sup>−1</sup>)<sub>12</sub> = (−2)(1) = −2 = (−1) · <i>g</i><sub>12</sub> (with the sign (−1)<sup>1+2</sup>). For <i>I</i> and <i>J</i> of equal size: det(<i>g</i>) · minor<sub><i>I</i>,<i>J</i></sub>(<i>g</i><sup>−1</sup>) = (−1)<sup>Σ<i>I</i> + Σ<i>J</i></sup> · minor<sub><i>J</i><sup>c</sup>,<i>I</i><sup>c</sup></sub>(<i>g</i>). I checked that, exactly, for three random integer 4 × 4 matrices with determinant ≠ 0 and <b>all</b> 204 pairs (<i>I</i>, <i>J</i>) of equal size 1 to 3 (68 pairs per matrix).")
        + P("Zo staat het in de bron (de beschrijving van het lemma <code>exists_dual_isometry</code> en zijn uitspraak; de kop in <code>Branching.lean</code> regel 11 tot 16 noemt Jacobi en Grinberg, Thm 6.4.48):",
            "This is how the source has it (the description of the lemma <code>exists_dual_isometry</code> and its statement; the header in <code>Branching.lean</code> lines 11 to 16 names Jacobi and Grinberg, Thm 6.4.48):")
        + pre("src/Lib/GLn/Branching/Branching.lean", 97, 106, "unimodular integer matrix J", nl="<code>exists_dual_isometry</code>", en="<code>exists_dual_isometry</code>")
        + P("Drie dingen in één: <i>J</i> is een gehele matrix met een gehele inverse (<i>unimodulair</i>, <i>J</i><i>J</i>′ = 1), een <b>isometrie</b> voor de Gram-matrices van 10.1 (<i>J</i><sup>T</sup><i>G</i><sub>κ</sub><i>J</i> = <i>G</i><sub>κ′</sub>), en een <b>intertwiner</b> tussen de duale werking en de werking op κ′ (met de determinant-twist). Dat de duale van <i>V</i><sub>κ</sub> dus <i>V</i><sub>κ′</sub> is, tot op de twist.",
            "Three things in one: <i>J</i> is an integer matrix with an integer inverse (<i>unimodular</i>, <i>J</i><i>J</i>′ = 1), an <b>isometry</b> for the Gram matrices of 10.1 (<i>J</i><sup>T</sup><i>G</i><sub>κ</sub><i>J</i> = <i>G</i><sub>κ′</sub>), and an <b>intertwiner</b> between the dual action and the action on κ′ (with the determinant twist). So the dual of <i>V</i><sub>κ</sub> is <i>V</i><sub>κ′</sub>, up to the twist.")
        + P("<b>Narekenen op gewichten.</b> Het bronlemma zegt dat <i>S</i><sub>κ</sub>(<i>g</i><sup>−T</sup>) overeenkomt met det(<i>g</i>)<sup>−Σ<sub>1≤<i>i</i>&lt;<i>n</i></sub> κ(<i>i</i>)</sup> <i>S</i><sub>κ′</sub>(<i>g</i>). Op diagonale <i>g</i> = diag(<i>x</i>) betekent dat: de gewichten van <i>V</i><sub>κ</sub><sup>*</sup> zijn de negatieven van de gewichten van <i>V</i><sub>κ</sub>, en die zijn die van <i>V</i><sub>κ′</sub> min <i>c</i> · (1, …, 1), met <i>c</i> = Σκ(<i>i</i>) het aantal kolommen. Gecontroleerd voor acht vormen (multiverzameling van gewichten, exact), samen met de gelijkheid van de dimensies:",
            "<b>Recomputing on weights.</b> The source lemma says that <i>S</i><sub>κ</sub>(<i>g</i><sup>−T</sup>) corresponds to det(<i>g</i>)<sup>−Σ<sub>1≤<i>i</i>&lt;<i>n</i></sub> κ(<i>i</i>)</sup> <i>S</i><sub>κ′</sub>(<i>g</i>). On diagonal <i>g</i> = diag(<i>x</i>) that means: the weights of <i>V</i><sub>κ</sub><sup>*</sup> are the negatives of the weights of <i>V</i><sub>κ</sub>, and those are the weights of <i>V</i><sub>κ′</sub> minus <i>c</i> · (1, …, 1), with <i>c</i> = Σκ(<i>i</i>) the number of columns. Checked for eight shapes (multiset of weights, exact), together with the equality of the dimensions:")
        + tab([N("<i>n</i>", "<i>n</i>"), N("vorm λ (κ)", "shape λ (κ)"), N("duale vorm λ′ (κ′(<i>h</i>) = κ(<i>n</i> − <i>h</i>))", "dual shape λ′ (κ′(<i>h</i>) = κ(<i>n</i> − <i>h</i>))"), N("<i>c</i> = aantal kolommen", "<i>c</i> = number of columns"), N("dimensie", "dimension")],
              [(str(n_), tup(l1), tup(l2), str(c_), str(d_)) for (n_, l1, l2, c_, d_) in R["dual_rows"]])
        + P("Een rij om te lezen: <i>n</i> = 3, λ = (2, 0, 0) (twee kolommen van hoogte 1, κ(1) = 2) heeft als duale κ′(2) = 2, dus twee kolommen van hoogte 2, dus λ′ = (2, 2, 0): de duale van Sym<sup>2</sup> is Λ<sup>2</sup>⊗Λ<sup>2</sup>-achtig, dimensie 6 in beide gevallen, met de twist det<sup>−2</sup>. Bij λ = (2, 1, 0) is λ′ = λ: de adjungeerde module (dimensie 8) is tot op de twist zelfduaal.",
            "A row to read: <i>n</i> = 3, λ = (2, 0, 0) (two columns of height 1, κ(1) = 2) has as dual κ′(2) = 2, so two columns of height 2, so λ′ = (2, 2, 0): same dimension 6 in both cases, with the twist det<sup>−2</sup>. For λ = (2, 1, 0) we get λ′ = λ: the module of dimension 8 is self-dual up to the twist.")
        + src("Niet gevolgd: het bewijs van <code>exists_int_duality_matrix</code> en <code>exists_dual_isometry</code> (regel 70 tot 122, compacte tactiek over matrices en Jacobi). Het speelgoed controleert de gewichten, de dimensies en Jacobi&rsquo;s identiteit; het controleert niet dat de matrix <i>J</i> bestaat of gehele inverse heeft. De identiteit van Jacobi is standaard (Grinberg wordt in de kop genoemd; ik heb dat boek niet gelezen).",
              "Not followed: the proof of <code>exists_int_duality_matrix</code> and <code>exists_dual_isometry</code> (lines 70 to 122, compact tactics about matrices and Jacobi). The toy checks the weights, the dimensions and Jacobi&rsquo;s identity; it does not check that the matrix <i>J</i> exists or has an integer inverse. Jacobi&rsquo;s identity is standard (Grinberg is named in the header; I did not read that book)."))
    cart = R["cartan"]
    assert cart[0][:4] == (3, (2, 1, 0), (1, 0, 0), (3, 2, 0)) and cart[0][4:7] == (8, 3, 15)
    b += subject(5, "De Cartan-component, en waar het bewijs dit gebruikt", "The Cartan component, and where the proof uses it",
        P("<b>De Cartan-component.</b> Het tensorproduct <i>V</i><sub>λ</sub> ⊗ <i>V</i><sub>μ</sub><sup>*</sup> valt uiteen in vele stukken. Het stuk met het <i>grootste</i> hoogste gewicht (de som van de twee hoogste gewichten) heet de <b>Cartan-component</b>; het komt altijd precies één keer voor. In kolomtaal telt de bron de kolommen zo bij elkaar:",
          "<b>The Cartan component.</b> The tensor product <i>V</i><sub>λ</sub> ⊗ <i>V</i><sub>μ</sub><sup>*</sup> falls apart into many pieces. The piece with the <i>largest</i> highest weight (the sum of the two highest weights) is called the <b>Cartan component</b>; it always occurs exactly once. In the language of columns the source adds the columns like this:")
        + pre("src/Lib/GLn/Dual/MixedCartan.lean", 13, 15, "abbrev mixedWeight", nl="<code>mixedWeight</code>", en="<code>mixedWeight</code>")
        + pre("src/Lib/GLn/Dual/MixedCartan.lean", 31, 35, "nonempty_mixedCartanEmbedding", nl="<code>nonempty_mixedCartanEmbedding</code> (alleen de uitspraak)", en="<code>nonempty_mixedCartanEmbedding</code> (the statement only)")
        + P("Dus: kolommen van hoogte <i>i</i> in κ<sub>+</sub> en kolommen van hoogte <i>n</i> − <i>i</i> in κ<sub>−</sub> (de duale van κ<sub>−</sub> heeft kolommen <i>n</i> − <i>i</i>, dus dit is &lsquo;κ<sub>+</sub> samen met de duale van κ<sub>−</sub>&rsquo;) vormen samen één vorm, en er is een <b>gehele</b> afbeelding van die module naar het tensorproduct, een isometrie, met een gehele linkerinverse (en dus ook de component zelf terug: het stuk wordt als deelruimte ingebed). Mijn controle op vijf paren (λ, μ) voor GL<sub>2</sub> en GL<sub>3</sub>: ontbind het karakter van <i>V</i><sub>λ</sub> ⊗ <i>V</i><sub>μ</sub><sup>*</sup> (met een determinantfactor zodat alles polynomiaal is) zoals in onderwerp 2; de gemengde vorm komt <b>één keer</b> voor en heeft het lexicografisch grootste gewicht. De dimensie van die vorm is kleiner dan het product van de twee dimensies:",
            "So: columns of height <i>i</i> in κ<sub>+</sub> and columns of height <i>n</i> − <i>i</i> in κ<sub>−</sub> (the dual of κ<sub>−</sub> has columns <i>n</i> − <i>i</i>, so this is &lsquo;κ<sub>+</sub> together with the dual of κ<sub>−</sub>&rsquo;) form one shape together, and there is an <b>integral</b> map from that module to the tensor product, an isometry, with an integral left inverse (so the piece is embedded as a subspace). My check on five pairs (λ, μ) for GL<sub>2</sub> and GL<sub>3</sub>: decompose the character of <i>V</i><sub>λ</sub> ⊗ <i>V</i><sub>μ</sub><sup>*</sup> (with a determinant factor so that everything is polynomial) as in subject 2; the mixed shape occurs <b>once</b> and has the lexicographically largest weight. The dimension of that shape is smaller than the product of the two dimensions:")
        + tab([N("<i>n</i>", "<i>n</i>"), N("κ<sub>+</sub> (λ)", "κ<sub>+</sub> (λ)"), N("κ<sub>−</sub> (μ)", "κ<sub>−</sub> (μ)"), N("gemengde vorm", "mixed shape"), N("dim λ · dim μ", "dim λ · dim μ"), N("dim gemengde vorm", "dim mixed shape")],
              [(str(n_), tup(kp), tup(km), tup(lm), "%d · %d = %d" % (da, db, da * db), str(dm)) for (n_, kp, km, lm, da, db, dm, _, _) in cart])
        + P("Eerste rij gelezen: GL<sub>3</sub>, λ = (2, 1, 0) (dimensie 8) en μ = (1, 0, 0) (dimensie 3): de kolommen van λ zijn 2 en 1, die van μ is 1, en κ<sub>−</sub>(1) = 1 wordt een kolom van hoogte 3 − 1 = 2. De gemengde kolommen zijn dus 2, 2, 1: de vorm (3, 2, 0), dimensie 15 van de 24.",
            "First row read: GL<sub>3</sub>, λ = (2, 1, 0) (dimension 8) and μ = (1, 0, 0) (dimension 3): the columns of λ are 2 and 1, that of μ is 1, and κ<sub>−</sub>(1) = 1 becomes a column of height 3 − 1 = 2. So the mixed columns are 2, 2, 1: the shape (3, 2, 0), dimension 15 of the 24.")
        + P("<b>Waar het bewijs dit gebruikt.</b> Eén ding eerst. Buiten <code>Lib/GLn</code> importeren maar <b>drie</b> van de 794 bestanden direct een bestand uit <code>Branching</code> of <code>Dual</code>: <code>DeltaForms</code> en <code>LevelForms</code> in <code>Lib/Adelic/CuspForms</code>, en <code>New/Seesaw/PairTensorData.lean</code> (<code>BranchingPeriod.lean</code>, dat <code>SpansBranchingMaps</code> noemt, importeert ze niet direct). De rest gaat via namen. Per hoofdlemma, uit dezelfde tekstzoekopdracht als in 10.1 (alle plaatsen in <code>New</code>):",
            "<b>Where the proof uses it.</b> One thing first. Outside <code>Lib/GLn</code> only <b>three</b> of the 794 files import a file from <code>Branching</code> or <code>Dual</code> directly: <code>DeltaForms</code> and <code>LevelForms</code> in <code>Lib/Adelic/CuspForms</code>, and <code>New/Seesaw/PairTensorData.lean</code> (<code>BranchingPeriod.lean</code>, which names <code>SpansBranchingMaps</code>, does not import them directly). The rest goes via names. Per main lemma, from the same text search as in 10.1 (all places in <code>New</code>):")
        + tab([N("naam", "name"), N("wat het is (kort)", "what it is (short)"), N("waar in <code>New</code>", "where in <code>New</code>")],
              [("<code>exists_branching_matrix</code>", N("beperken GL(<i>n</i>+1) → GL(<i>n</i>), multipliciteit één", "branching GL(<i>n</i>+1) → GL(<i>n</i>), multiplicity one"), occ_links(S, "exists_branching_matrix")),
               ("<code>exists_dual_pairing_of_isHCParam</code>", N("een gehele paring tussen gewichten <i>l</i> en −<i>l</i>", "an integer pairing between weights <i>l</i> and −<i>l</i>"), occ_links(S, "exists_dual_pairing_of_isHCParam")),
               ("<code>exists_dual_isometry</code>", N("het duale via Jacobi (hierboven)", "the dual via Jacobi (above)"), occ_links(S, "exists_dual_isometry")),
               ("<code>mixedCartan</code>", N("de Cartan-component (hierboven)", "the Cartan component (above)"), occ_links(S, "mixedCartan")),
               ("<code>cartanProduct</code>", N("het product van twee vormen, gevolgd door de linkerinverse van <code>mixedCartan</code>", "the product of two forms, followed by the left inverse of <code>mixedCartan</code>"), occ_links(S, "cartanProduct")),
               ("<code>map_classSum</code>, <code>mul_classSum</code>", N("klassensommen (<code>Dual/ClassSum.lean</code>, tweede helft)", "class sums (<code>Dual/ClassSum.lean</code>, second half)"), N("10 resp. 8 bestanden in <code>New</code>, vooral <code>Rows</code> (zie de koppen: &lsquo;Linearity, Fubini and integrality of class sums&rsquo;)", "10 resp. 8 files in <code>New</code>, mostly <code>Rows</code> (see the header: &lsquo;Linearity, Fubini and integrality of class sums&rsquo;)"))])
        + P("<b>Het sleutelspoor: de laatste stap van de seesaw.</b> In <code>New/Columns/ColumnDefs.lean</code> wordt uit het bestaan een <i>gekozen</i> matrix gehaald:",
            "<b>The key trail: the last step of the seesaw.</b> In <code>New/Columns/ColumnDefs.lean</code> a <i>chosen</i> matrix is taken from the existence statement:")
        + pre("src/New/Columns/ColumnDefs.lean", 56, 58, "def branching", nl="<code>Data.branching</code> (kop en begin van de definitie)", en="<code>Data.branching</code> (doc and start of the definition)")
        + P("En in <code>New/Filling/DegreeBounds.lean</code> (de kop zegt: &lsquo;<i>Part of</i>: Seesaw identity for a chain of theta lifts&rsquo;) staat de laatste stap van die seesaw:",
            "And in <code>New/Filling/DegreeBounds.lean</code> (the header says: &lsquo;<i>Part of</i>: Seesaw identity for a chain of theta lifts&rsquo;) the last step of that seesaw stands:")
        + pre("src/New/Filling/DegreeBounds.lean", 7, 8, "branching restriction", nl="de kop van <code>DegreeBounds.lean</code>", en="the header of <code>DegreeBounds.lean</code>")
        + pre("src/New/Filling/DegreeBounds.lean", 24, 25, "D.branching.2.2.2", nl="het gebruik van het derde deel van <code>branching</code>", en="the use of the third part of <code>branching</code>")
        + P("Mijn lezing: <code>D.branching</code> is een paar (matrix, bewijs), het bewijs is het drietal van <code>exists_branching_matrix</code>, en <code>.2.2.2</code> is het derde deel, <code>SpansBranchingMaps</code>, dus <b>multipliciteit één</b>. Dat wordt gevoerd aan <code>integral_algFormCoeff_blockEmb</code> in <code>Lib/Weil/CompactLift/BranchingPeriod.lean</code>, waarvan de kop zegt dat het gaat over &lsquo;Restriction period of algebraic forms as class sum through the unique branching map&rsquo;; het woord <i>unique</i> is multipliciteit één. De uitspraak met <code>SpansBranchingMaps</code> als hypothese:",
            "My reading: <code>D.branching</code> is a pair (matrix, proof), the proof is the triple of <code>exists_branching_matrix</code>, and <code>.2.2.2</code> is the third part, <code>SpansBranchingMaps</code>, so <b>multiplicity one</b>. That is fed to <code>integral_algFormCoeff_blockEmb</code> in <code>Lib/Weil/CompactLift/BranchingPeriod.lean</code>, whose header says it is about &lsquo;Restriction period of algebraic forms as class sum through the unique branching map&rsquo;; the word <i>unique</i> is multiplicity one. The statement with <code>SpansBranchingMaps</code> as a hypothesis:")
        + pre("src/Lib/Weil/CompactLift/BranchingPeriod.lean", 148, 152, "SpansBranchingMaps", nl="<code>integral_algFormCoeff_blockEmb</code> (alleen de uitspraak)", en="<code>integral_algFormCoeff_blockEmb</code> (the statement only)")
        + P("Wat daar staat in gewone taal, voor zover ik het volg: een periode over de kleinere groep (het integreren van een automorfe vorm tegen een vorm op de grotere groep, beperkt tot diag(<i>h</i>, <i>u</i>)) is een constante maal een klassensom van <code>A</code> toegepast op de waarde van de vorm; en omdat elke andere toegestane afbeelding een veelvoud van <code>A</code> is, hangt de uitkomst niet af van keuzes. Klassensommen zijn die van <a href=\"l9-4.html\">les 9.4</a>. Dit is dezelfde gedachte als in de kop van <code>CrudeRows.lean</code> (&lsquo;periods along U(<i>n</i>+1) ⊃ U(<i>n</i>)&rsquo;), en de beschrijving van <code>PairTensorData.lean</code>:",
            "What that says in plain language, as far as I follow: a period over the smaller group (integrating an automorphic form against a form on the larger group, restricted to diag(<i>h</i>, <i>u</i>)) is a constant times a class sum of <code>A</code> applied to the value of the form; and because every other allowed map is a multiple of <code>A</code>, the result does not depend on choices. Class sums are those of <a href=\"l9-4.html\">lesson 9.4</a>. This is the same thought as in the header of <code>CrudeRows.lean</code> (&lsquo;periods along U(<i>n</i>+1) ⊃ U(<i>n</i>)&rsquo;), and the description of <code>PairTensorData.lean</code>:")
        + pre("src/New/Seesaw/PairTensorData.lean", 19, 24, "interlacing", nl="<code>exists_branching_pairing</code>, de beschrijving en de hypothese <code>hi</code>", en="<code>exists_branching_pairing</code>, the description and the hypothesis <code>hi</code>")
        + P("De hypothese <code>hi</code> zegt: voor elk getal <i>x</i> verschilt het aantal parameters van <i>l</i>′ boven <i>x</i> met dat van <i>l</i> boven <i>x</i> met 0 of 1. Dat is interlacing in de taal van Harish-Chandra-parameters. Ik heb gecontroleerd dat voor de parameters 2λ<sub><i>p</i></sub> + <i>n</i> − 1 − 2<i>p</i> (zonder determinant-twists, die in de bron als extra parameters <i>e</i>, <i>e</i>′ meekomen) deze voorwaarde precies gelijk is aan de interlacingregel van onderwerp 2, voor alle 3050 paren (λ, μ) met λ<sub>1</sub> ≤ 4 en 2, 3 of 4 rijen en μ met één rij minder en met <i>x</i> getest van −20 tot 40.",
            "The hypothesis <code>hi</code> says: for every number <i>x</i> the number of parameters of <i>l</i>′ above <i>x</i> differs from that of <i>l</i> above <i>x</i> by 0 or 1. That is interlacing in the language of Harish-Chandra parameters. I checked that for the parameters 2λ<sub><i>p</i></sub> + <i>n</i> − 1 − 2<i>p</i> (without determinant twists, which in the source come along as extra parameters <i>e</i>, <i>e</i>′) this condition is exactly equal to the interlacing rule of subject 2, for all 3050 pairs (λ, μ) with λ<sub>1</sub> ≤ 4 and 2, 3 or 4 rows and μ with one row fewer, testing <i>x</i> from −20 to 40.")
        + P("<b>Wat ik niet kon zeggen.</b> Voor de mappen <code>Columns</code>, <code>Seesaw</code>, <code>Rows</code> volgt uit <a href=\"l5-2.html\">les 5.2</a> en <a href=\"l3-5.html\">les 3.5</a> dat ze bij de rijen, kolommen en de keten van liften horen; <code>DegreeBounds.lean</code> staat in de map <code>Filling</code>, die volgens <a href=\"l3-6.html\">les 3.6</a> bij stelling B hoort, maar haar kop zegt dat het stuk bij de seesaw hoort. Of dit bestand aan de A-, B- of C-kant wordt gebruikt, heb ik niet nagegaan. Wel volgt uit de plek (de seesaw-identiteit voor de keten van liften van les 3.5) dat multipliciteit één bij het <i>laatste</i> stuk van de keten hoort.",
            "<b>What I could not say.</b> For the folders <code>Columns</code>, <code>Seesaw</code>, <code>Rows</code> it follows from <a href=\"l5-2.html\">lesson 5.2</a> and <a href=\"l3-5.html\">lesson 3.5</a> that they belong to the rows, columns and the chain of lifts; <code>DegreeBounds.lean</code> is in the folder <code>Filling</code>, which according to <a href=\"l3-6.html\">lesson 3.6</a> belongs to theorem B, but its header says that the piece belongs to the seesaw. Whether this file is used on the A, B or C side I did not check. What does follow from its place (the seesaw identity for the chain of lifts of lesson 3.5) is that multiplicity one belongs to the <i>last</i> piece of the chain.")
        + src("Gelezen als tekst, met links hierboven. Niet gevolgd: alle bewijzen van de aangehaalde lemma&rsquo;s. De plaatsen in <code>New</code> komen uit een tekstzoekopdracht die bij elke bouw opnieuw loopt (zie de code), niet uit een Lean-analyse; de lezing van <code>.2.2.2</code> is mijn interpretatie van de structuur van de uitspraak. Wat je vooraf nodig hebt: <a href=\"l10-1.html\">les 10.1</a>, representaties (<a href=\"p4-4.html\">P4.4</a>) en klassensommen (<a href=\"l9-4.html\">9.4</a>).",
              "Read as text, with links above. Not followed: all proofs of the lemmas quoted. The places in <code>New</code> come from a text search that is redone at every build (see the code), not from a Lean analysis; the reading of <code>.2.2.2</code> is my interpretation of the structure of the statement. What you need beforehand: <a href=\"l10-1.html\">lesson 10.1</a>, representations (<a href=\"p4-4.html\">P4.4</a>) and class sums (<a href=\"l9-4.html\">9.4</a>)."))
    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Welke μ zijn verweven met λ = (3, 1, 0) en wat is de som van hun dimensies?", "Which μ interlace λ = (3, 1, 0) and what is the sum of their dimensions?", "b",
         [("alle μ met μ₁ ≤ 3, dimensiesom 8", "all μ with μ₁ ≤ 3, dimension sum 8"), ("de zes μ met 3 ≥ μ₁ ≥ 1 ≥ μ₂ ≥ 0, dimensiesom 15", "the six μ with 3 ≥ μ₁ ≥ 1 ≥ μ₂ ≥ 0, dimension sum 15"), ("alleen μ = (3, 1), dimensie 3", "only μ = (3, 1), dimension 3")]),
        ("Wat zegt <code>SpansBranchingMaps</code>?", "What does <code>SpansBranchingMaps</code> say?", "a",
         [("elke intertwiner tussen de twee werkingen is een scalair veelvoud van <code>br</code> (multipliciteit één)", "every intertwiner between the two actions is a scalar multiple of <code>br</code> (multiplicity one)"), ("de matrix <code>br</code> is de eenheidsmatrix", "the matrix <code>br</code> is the identity matrix"), ("elke μ komt precies twee keer voor", "every μ occurs exactly twice")]),
        ("Hoe gaat een kolom van hoogte <i>h</i> over bij het nemen van de duale (in GL<sub><i>n</i></sub>)?", "What happens to a column of height <i>h</i> when you take the dual (in GL<sub><i>n</i></sub>)?", "c",
         [("hij wordt hoogte <i>h</i> + 1", "it becomes height <i>h</i> + 1"), ("hij verdwijnt", "it disappears"), ("hij wordt hoogte <i>n</i> − <i>h</i>", "it becomes height <i>n</i> − <i>h</i>")])]))
    js2 = r"""function B(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
function lamParse(s){var p=s.split(/[ ,;()]+/).filter(function(x){return x!=='';}),a=[],i;for(i=0;i<p.length;i++)a.push(Number(p[i]));return a;}
function lamOk(a){var i;if(a.length<2||a.length>4)return false;for(i=0;i<a.length;i++){if(!isFinite(a[i])||a[i]!==Math.floor(a[i])||a[i]<0||a[i]>6)return false;if(i>0&&a[i]>a[i-1])return false;}return true;}
function weylDim(l){var n=l.length,num=1,den=1,i,j;for(i=0;i<n;i++)for(j=i+1;j<n;j++){num*=l[i]-l[j]+j-i;den*=j-i;}return Math.round(num/den);}
function enumSSYT(l,n,cb){var cells=[],i,j,T={};for(i=0;i<l.length;i++)for(j=0;j<l[i];j++)cells.push([i,j]);
function rec(k){if(k===cells.length){cb(T);return;}var a=cells[k][0],c=cells[k][1],lo=0,v;if(c>0)lo=Math.max(lo,T[a+','+(c-1)]);if(a>0)lo=Math.max(lo,T[(a-1)+','+c]+1);for(v=lo;v<n;v++){T[a+','+c]=v;rec(k+1);}}rec(0);}
function kostka(l,n){var cnt={};enumSSYT(l,n,function(T){var c=[],i,j;for(i=0;i<n;i++)c.push(0);for(i=0;i<l.length;i++)for(j=0;j<l[i];j++)c[T[i+','+j]]++;var k=c.join(',');cnt[k]=(cnt[k]||0)+1;});return cnt;}
function lexMax(keys){var best=null,i,j,a,b;for(i=0;i<keys.length;i++){a=keys[i].split(',').map(Number);if(best===null){best=a;continue;}for(j=0;j<a.length;j++){if(a[j]!==best[j]){if(a[j]>best[j])best=a;break;}}}return best;}
function interl(l){var out=[[]],i,k,nxt,v;for(i=0;i<l.length-1;i++){nxt=[];for(k=0;k<out.length;k++)for(v=l[i+1];v<=l[i];v++)nxt.push(out[k].concat([v]));out=nxt;}return out;}
function branch(l){var m=l.length,n=m-1,full=kostka(l,m),ch={},k,w,peeled={},res={m:m,dim:weylDim(l),pat:interl(l),ok:true,neg:false};
for(k in full){w=k.split(',').slice(0,n).join(',');ch[w]=(ch[w]||0)+full[k];}
var guard=0,keys,hw,mult,kk,ks,sub;
while(true){keys=Object.keys(ch).filter(function(x){return ch[x]!==0;});if(keys.length===0)break;if(++guard>2000){res.ok=false;break;}
hw=lexMax(keys);mult=ch[hw.join(',')];if(mult<0){res.neg=true;res.ok=false;break;}
sub=kostka(hw,n);for(kk in sub){ch[kk]=(ch[kk]||0)-mult*sub[kk];}peeled[hw.join(',')]=mult;}
res.peeled=peeled;return res;}
function bSet(s){document.getElementById('bl').value=s;br();}
function br(){var l=lamParse(document.getElementById('bl').value),o=document.getElementById('bout'),h,i,r,pat,sum=0,same=true,all1=true,pk;
if(!lamOk(l)){o.innerHTML='<p class="caption">'+B('Geef 2 tot 4 niet-stijgende gehele getallen tussen 0 en 6, bijvoorbeeld 3,1,0.','Give 2 to 4 non-increasing integers between 0 and 6, for example 3,1,0.')+'</p>';return;}
if(weylDim(l)>3000){o.innerHTML='<p class="caption">'+B('Deze vorm heeft dimensie '+weylDim(l)+': te groot voor de widget (grens 3000).','This shape has dimension '+weylDim(l)+': too large for the widget (limit 3000).')+'</p>';return;}
r=branch(l);pat=r.pat.slice().sort(function(a,b){var j;for(j=0;j<a.length;j++){if(a[j]!==b[j])return b[j]-a[j];}return 0;});
h='<table class="nice"><tr><th>μ</th><th>'+B('dimensie <i>V</i><sub>μ</sub>','dimension <i>V</i><sub>μ</sub>')+'</th><th>'+B('multipliciteit gevonden door ontbinden','multiplicity found by decomposing')+'</th></tr>';
for(i=0;i<pat.length;i++){pk=pat[i].join(',');var d=weylDim(pat[i]),mm=r.peeled[pk]||0;sum+=d;if(mm!==1)all1=false;h+='<tr><td>('+pat[i].join(', ')+')</td><td>'+d+'</td><td>'+mm+'</td></tr>';}
h+='</table>';
if(Object.keys(r.peeled).length!==pat.length)same=false;
h+='<p class="caption">'+B('Aantal verweven μ: ','Number of interlacing μ: ')+pat.length+'. '+B('Som van de dimensies: ','Sum of the dimensions: ')+sum+' ; dim <i>V</i><sub>λ</sub> = '+r.dim+'. '+(sum===r.dim?B('Dat klopt.','That agrees.'):B('Let op: dat klopt niet.','Note: that does not agree.'))+'</p>';
h+='<p class="caption">'+((r.ok&&same&&all1)?B('Het ontbinden van het beperkte karakter geeft precies deze μ, elk één keer: multipliciteit één.','Decomposing the restricted character gives exactly these μ, each once: multiplicity one.'):B('Let op: de ontbinding stemt niet overeen met de interlacingregel.','Note: the decomposition does not agree with the interlacing rule.'))+'</p>';
o.innerHTML=h;}
document.addEventListener('DOMContentLoaded',br);"""
    L["l10-2"] = page("10.2", "l10-1.html", "l10-3.html",
        ("Van GL(n+1) naar GL(n): vertakking en duaal", "From GL(n+1) to GL(n): branching and the dual"),
        ("Hoe een Schur-module uiteenvalt als je de groep kleiner maakt (verweven patronen, elk stuk één keer), wat het duale en de Cartan-component doen, en waar de laatste stap van de seesaw dit gebruikt.",
         "How a Schur module falls apart when you make the group smaller (interlacing patterns, each piece once), what the dual and the Cartan component do, and where the last step of the seesaw uses this."),
        b, js2,
        status=status("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Het bewijs waar dit bij hoort is een door Lean gecontroleerd beweerd bewijs, niet door referenten beoordeeld. Deze les is door AI geschreven op niveau C: alleen het idee. De wiskunde is standaard (vertakking van GL(<i>n</i>+1) naar GL(<i>n</i>), de identiteit van Jacobi, de Cartan-component) en ik heb haar niet zelf bewezen. Ik las de koppen en de uitspraken van de 5 bestanden in <code>Lib/GLn/Branching</code> en <code>Lib/GLn/Dual</code> als tekst en volgde geen enkel bewijs. De getallen in het speelgoed heb ik zelf met exacte rekenkunde nagerekend; de Lean-regels zijn letterlijk geknipt, hun uitleg is mijn lezing, en de artikelen uit de koppen heb ik niet gelezen. De plaatsen waar het bewijs dit gebruikt komen uit een tekstzoekopdracht, niet uit een Lean-analyse. Waar ik iets niet heb gevolgd, staat dat erbij.",
                      "Not a proof of the Riemann hypothesis, and not checked by a human. The proof this belongs to is a Lean-checked claimed proof, not refereed. This lesson was written by AI at level C: the idea only. The mathematics is standard (branching from GL(<i>n</i>+1) to GL(<i>n</i>), Jacobi&rsquo;s identity, the Cartan component) and I did not prove it myself. I read the headers and statements of the 5 files in <code>Lib/GLn/Branching</code> and <code>Lib/GLn/Dual</code> as text and followed no proof. I recomputed the numbers in the toy myself with exact arithmetic; the Lean lines are quoted verbatim, their explanation is my reading, and I have not read the papers named in the headers. The places where the proof uses this come from a text search, not a Lean analysis. Where I did not follow something, it says so."))
    return L


if __name__ == "__main__":
    import time
    t0 = time.time()
    r = compute()
    for k, v in r.items():
        print(k, v if k not in ("gram",) else {kk: (vv if kk not in ("F", "G") else "...") for kk, vv in v.items()})
    s = scan_source()
    for k, v in s.items():
        print(k, v if k != "anyuse" else (len(v), Counter(m.split(".")[1] for m in v)))
    print("seconds", time.time() - t0)
