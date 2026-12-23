# -*- coding: utf-8 -*-
"""Block 10, lessons 10.5 and 10.6: discrete series on unitary groups, and how the proof uses the New files about them.
Level C everywhere: the idea only. Source: the pinned compact edition (commit 72fead1), read by me as text; nothing was built.
Every Lean quotation in a <pre> block is CUT from the pinned files by line range at build time and asserted against an expected
snippet (function cut/pre), then compared again by tools/check_quotes.py. Short header phrases quoted inline are located in the
file at build time (function hq), so their line links cannot drift. 'Used in' chains are found at build time: a lemma name must
occur inside the text of the declaration that is said to call it (functions span/calls), else the build fails.
10.5 Own computations (all redone at every build, with asserts, in the body of build()): the number of invertible matrices over
     F_p whose leading minors are all non-zero (n = 2, 3, 4), and the uniqueness of L D U; the exact Jacobian of the Bruhat
     coordinates (real and complex, by exact differences of multilinear maps); the Jacobian 1 of translations and conjugations on
     unitriangular entries; Weyl's dimension formula against a Gelfand-Tsetlin pattern count for all dominant weights with
     entries 0..4 (n = 2, 3, 4), the alternant identity at one point, the weight multiplicities of (2,1,0); a Monte Carlo check of
     the mean of |m_Lambda|^2 over Haar measure of U(n) (fixed seed); Schur orthogonality, the idempotent kernel e = deg * conj(psi)
     and the vanishing on the other irreducibles for S_3.
10.6 Own computations: the identity cos^(2a) <= exp(-a sin^2) on a grid (the compact shadow of norm_weightMinors_sq_le_exp), the
     Gaussian shape at scale 1/sqrt(a), the Wallis integral against sqrt(pi/a), and a Gaussian with and without a leftover
     phase (closed form against Simpson). The import graph (regex over 'import' lines) and the by-name chains are computed by
     me: text searches, not a Lean dependency analysis.
Nothing here is a proof of the Riemann hypothesis. Written by AI, read by no human."""
import html
import io
import itertools
import math
import os
import random
import re
from fractions import Fraction as Fr
from collections import Counter

ROOT = os.environ.get("GRH_COMPACT", "F:/projects/gleaner-ext/src/grh-lean/grh-compact")


def build(N, P, subject, quiz, page, PIN, GH, RR):
    L = {}
    esc = lambda s: html.escape(s, quote=False)
    SRC = os.path.join(ROOT, "src")

    # ------------------------------------------------------------------ source access (paths relative to src/)
    _txt = {}

    def text_of(rel):
        if rel not in _txt:
            with io.open(os.path.join(SRC, rel), encoding="utf-8") as f:
                _txt[rel] = f.read().replace("\r", "")
        return _txt[rel]

    def lines_of(rel):
        return [x.rstrip() for x in text_of(rel).split("\n")]

    def cut(rel, a, b=None, expect=None):
        b = b or a
        t = "\n".join(lines_of(rel)[a - 1:b])
        assert "\u2014" not in t, ("em dash in quoted lines", rel, a, b)
        if expect:
            assert expect in t, ("line drift", rel, a, b, expect)
        return t

    def locate(rel, snippet):
        """(first line, last line) of the smallest window that holds the snippet and starts in its first line"""
        ls = lines_of(rel)
        col = lambda x: re.sub(r"\s+", " ", " ".join(x))
        for a in range(len(ls)):
            for b in range(a, min(a + 10, len(ls))):
                if snippet in col(ls[a:b + 1]) and snippet not in col(ls[a + 1:b + 1]):
                    return a + 1, b + 1
        raise AssertionError(("snippet not found", rel, snippet))

    def lnk(rel, a=None, b=None):
        u = GH + rel + ("#L%d-L%d" % (a, b) if b and b != a else ("#L%d" % a if a else ""))
        if not a:
            return '<a href="%s">%s</a>' % (u, rel)
        if b and b != a:
            return '<a href="%s">%s</a>' % (u, N("%s, regels %d tot %d" % (rel, a, b), "%s, lines %d to %d" % (rel, a, b)))
        return '<a href="%s">%s</a>' % (u, N("%s, regel %d" % (rel, a), "%s, line %d" % (rel, a)))

    def hq(rel, snippet, shown=None):
        """a short verbatim phrase from a file header or docstring, with a link to the lines that hold it"""
        a, b = locate(rel, snippet)
        assert "\u2014" not in snippet
        return '“%s” (%s)' % (esc(shown or snippet), lnk(rel, a, b))

    def pre(rel, a, b=None, expect=None):
        return ("<pre>" + esc(cut(rel, a, b, expect)) + "</pre>"
                + '<p class="src">%s · %s</p>' % (lnk(rel, a, b), N("letterlijk aangehaald, met een script uit het bestand geknipt", "quoted verbatim, cut from the file by a script")))

    def src(nl, en):
        return '<p class="src">' + N(nl, en) + '</p>'

    def status(nl, en):
        return '<div class="callout warn"><div class="title">' + N("Eerlijk vooraf", "Honest up front") + '</div>' + P(nl, en) + '</div>'

    def dn(x):
        """a decimal number: comma in Dutch, point in English"""
        return N(x.replace(".", ","), x)

    def tab(head, rows):
        h = "".join("<th>%s</th>" % c for c in head)
        r = "".join("<tr>" + "".join("<td>%s</td>" % c for c in row) + "</tr>" for row in rows)
        return '<div style="overflow-x:auto"><table class="nice"><tr>%s</tr>%s</table></div>' % (h, r)

    # ------------------------------------------------------------------ the whole source tree: import graph, by-name search
    ALL = {}
    for d, _, fs in os.walk(SRC):
        for f in fs:
            if f.endswith(".lean"):
                rel = os.path.relpath(os.path.join(d, f), SRC).replace("\\", "/")
                ALL[rel] = None
    assert len(ALL) == 794, len(ALL)
    modname = lambda rel: rel[:-5].replace("/", ".")
    relname = lambda m: m.replace(".", "/") + ".lean"
    IMP = {modname(r): re.findall(r"^import\s+(\S+)", text_of(r), re.M) for r in ALL}
    REV = {}
    for m, l in IMP.items():
        for x in l:
            REV.setdefault(x, set()).add(m)

    def reach(start):
        seen, st = {start}, [start]
        while st:
            a = st.pop()
            for b in IMP.get(a, []):
                if b in IMP and b not in seen:
                    seen.add(b)
                    st.append(b)
        return seen

    def nlines(rel):
        t = text_of(rel)
        return t.count("\n") + (0 if t.endswith("\n") or not t else 1)

    DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+|nonrec\s+)*(lemma|theorem|def|instance|structure|class|abbrev|inductive)\s+(\S+)")
    STOP = re.compile(r"^(/--|/-!|@\[|open\s|variable|section|end\b|namespace|attribute|omit|include|seal|set_option|universe|export|lemma|theorem|def\s|instance|structure|class|abbrev|noncomputable|private|protected|inductive)")

    def span(rel, name):
        """(first line, last line), 1-based, of the declaration called name (or ending in .name) in the file"""
        ls = lines_of(rel)
        for i, x in enumerate(ls):
            m = DECL.match(x)
            if m and (m.group(2) == name or m.group(2).endswith("." + name)):
                j = i + 1
                while j < len(ls) and not STOP.match(ls[j]):
                    j += 1
                return i + 1, j
        raise AssertionError(("declaration not found", rel, name))

    def word(name):
        return re.compile(r"(?<![\w'])" + re.escape(name) + r"(?![\w'])")

    def calls(rel, decl, called):
        """first line inside the declaration `decl` (not its first line) on which `called` occurs; asserts it exists"""
        a, b = span(rel, decl)
        ls = lines_of(rel)
        w = word(called)
        for k in range(a, b):                  # 0-based index k is 1-based line k + 1; skip the first line a
            code = ls[k].split(" --")[0]
            if code.lstrip().startswith("--"):
                continue
            if w.search(code):
                return k + 1
        raise AssertionError(("not called inside", rel, decl, called))

    def uses_outside(name, prefix="Lib/DiscreteSeries/"):
        w = word(name)
        out = []
        for rel in sorted(ALL):
            if rel.startswith(prefix):
                continue
            for k, x in enumerate(lines_of(rel)):
                if w.search(x):
                    out.append((rel, k + 1))
                    break
        return out

    def anywhere(name):
        w = word(name)
        return [rel for rel in sorted(ALL) if any(w.search(x) for x in lines_of(rel))]

    def decl_line(rel, name):
        return span(rel, name)[0]

    # ------------------------------------------------------------------ own computations, 10.5
    # (a) the folders of Lib/DiscreteSeries
    FOLDERS = ["Bruhat", "Bessel", "Character", "CuspKernel", "FlenstedJensen", "Haar", "Holomorphic", "Rigidity", "Theta"]
    folder_files = {f: sorted(r for r in ALL if r.startswith("Lib/DiscreteSeries/%s/" % f)) for f in FOLDERS}
    folder_lines = {f: sum(nlines(r) for r in folder_files[f]) for f in FOLDERS}
    tot_files = sum(len(v) for v in folder_files.values())
    tot_lines = sum(folder_lines.values())
    assert [len(folder_files[f]) for f in FOLDERS] == [5, 3, 5, 4, 9, 8, 5, 5, 6] and tot_files == 50
    assert sum(1 for r in ALL if r.startswith("Lib/DiscreteSeries/")) == 50
    outside_imp = {}
    for f in FOLDERS:
        s = set()
        for r in folder_files[f]:
            for imp in REV.get(modname(r), ()):
                if not imp.startswith("Lib.DiscreteSeries."):
                    s.add(imp)
        outside_imp[f] = s
    all_outside = set().union(*outside_imp.values())
    assert len(all_outside) == 32, len(all_outside)

    # (b) the big cell over F_p: invertible matrices with all leading minors non-zero, against |N-| |T| |N+|
    def leading_ok(M, n, p):
        for k in range(1, n + 1):
            d = 0
            for perm in itertools.permutations(range(k)):
                s = 1
                for i in range(k):
                    for j in range(i + 1, k):
                        if perm[i] > perm[j]:
                            s = -s
                pr = s
                for i in range(k):
                    pr *= M[i][perm[i]]
                d += pr
            if d % p == 0:
                return False
        return True

    def cell_count(n, p):
        c = 0
        for ent in itertools.product(range(p), repeat=n * n):
            if leading_ok([ent[i * n:(i + 1) * n] for i in range(n)], n, p):
                c += 1
        return c

    def ldu_triples(n, p):
        low = [(i, j) for i in range(n) for j in range(i)]
        S, cnt = set(), 0
        for lo in itertools.product(range(p), repeat=len(low)):
            Lm = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
            for (i, j), v in zip(low, lo):
                Lm[i][j] = v
            for d in itertools.product(range(1, p), repeat=n):
                LD = [[Lm[i][j] * d[j] for j in range(n)] for i in range(n)]
                for up in itertools.product(range(p), repeat=len(low)):
                    U = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
                    for (i, j), v in zip(low, up):
                        U[j][i] = v
                    S.add(tuple(tuple(sum(LD[i][k] * U[k][j] for k in range(n)) % p for j in range(n)) for i in range(n)))
                    cnt += 1
        return len(S), cnt

    def gl_order(n, p):
        o = 1
        for k in range(n):
            o *= p ** n - p ** k
        return o

    cell_rows = []
    for n, p, check_ldu in [(2, 2, True), (2, 3, True), (2, 5, False), (3, 2, True), (3, 3, True), (4, 2, False)]:
        c = cell_count(n, p)
        pred = p ** (n * (n - 1)) * (p - 1) ** n
        assert c == pred, (n, p, c, pred)
        tri = None
        if check_ldu:
            dist, cnt = ldu_triples(n, p)
            assert dist == cnt == pred, (n, p, dist, cnt)      # different triples give different matrices
            tri = cnt
        cell_rows.append((n, p, c, pred, gl_order(n, p), tri))
    assert [r[2] for r in cell_rows] == [4, 36, 400, 64, 5832, 4096]
    assert [r[4] for r in cell_rows] == [6, 48, 480, 168, 11232, 20160]
    assert [round(r[2] / r[4], 3) for r in cell_rows if r[1] == 2] == [0.667, 0.381, 0.203]

    # (c) Jacobians of Bruhat coordinates, exact (every map below is affine in each coordinate separately, so a difference
    #     quotient with step 1 is the exact partial derivative)
    def det(M):
        n = len(M)
        M = [r[:] for r in M]
        d = Fr(1)
        for c in range(n):
            piv = next((r for r in range(c, n) if M[r][c] != 0), None)
            if piv is None:
                return Fr(0)
            if piv != c:
                M[c], M[piv] = M[piv], M[c]
                d = -d
            d *= M[c][c]
            for r in range(c + 1, n):
                f = M[r][c] / M[c][c]
                for k in range(c, n):
                    M[r][k] -= f * M[c][k]
        return d

    def jacobian(f, x):
        base = f(x)
        cols = []
        for k in range(len(x)):
            y = list(x)
            y[k] = y[k] + 1
            g = f(y)
            cols.append([g[i] - base[i] for i in range(len(base))])
        return det([[cols[j][i] for j in range(len(x))] for i in range(len(base))])

    def ldu_real(n):
        m = n * (n - 1) // 2

        def f(x):
            lo, dg, up = x[:m], x[m:m + n], x[m + n:]
            Lm = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
            U = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
            k = 0
            for i in range(n):
                for j in range(i):
                    Lm[i][j] = lo[k]
                    k += 1
            k = 0
            for i in range(n):
                for j in range(i + 1, n):
                    U[i][j] = up[k]
                    k += 1
            Z = [[sum(Lm[i][k2] * dg[k2] * U[k2][j] for k2 in range(n)) for j in range(n)] for i in range(n)]
            return [Z[i][j] for i in range(n) for j in range(n)]
        return f

    def ldu_complex(n):
        m = n * (n - 1) // 2

        def f(x):                                  # x: real and imaginary parts, pairwise
            z = [(x[2 * k], x[2 * k + 1]) for k in range(len(x) // 2)]
            mul = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
            lo, dg, up = z[:m], z[m:m + n], z[m + n:]
            zero, one = (Fr(0), Fr(0)), (Fr(1), Fr(0))
            Lm = [[one if i == j else zero for j in range(n)] for i in range(n)]
            U = [[one if i == j else zero for j in range(n)] for i in range(n)]
            k = 0
            for i in range(n):
                for j in range(i):
                    Lm[i][j] = lo[k]
                    k += 1
            k = 0
            for i in range(n):
                for j in range(i + 1, n):
                    U[i][j] = up[k]
                    k += 1
            out = []
            for i in range(n):
                for j in range(n):
                    s = (Fr(0), Fr(0))
                    for k2 in range(n):
                        t = mul(mul(Lm[i][k2], dg[k2]), U[k2][j])
                        s = (s[0] + t[0], s[1] + t[1])
                    out += [s[0], s[1]]
            return out
        return f

    jac_rows = []
    # complex: c = diagonal entries, other entries two arbitrary fixed choices; weight prod |c_a|^(4(n-1-a)) = prod (|c_a|^2)^(2(n-1-a))
    for n, cs in [(2, [(3, 4), (1, 1)]), (3, [(1, 1), (2, 0), (3, 1)])]:
        m = n * (n - 1) // 2
        vals = []
        for shift in (0, 1):
            x = [Fr(2 + (3 * k + shift) % 5, 1 + (k + shift) % 3) for k in range(2 * m)]
            for c in cs:
                x += [Fr(c[0]), Fr(c[1])]
            x += [Fr(1 + (5 * k + 2 * shift) % 7, 2 + (k + shift) % 2) for k in range(2 * m)]
            vals.append(abs(jacobian(ldu_complex(n), x)))
        pred = Fr(1)
        for a, c in enumerate(cs):
            pred *= (Fr(c[0] ** 2 + c[1] ** 2)) ** (2 * (n - 1 - a))
        assert vals[0] == vals[1] == pred, (n, vals, pred)
        jac_rows.append(("complex", n, cs, int(pred)))
    for n, ds in [(2, [3, 5]), (3, [2, 3, 7]), (4, [2, 1, 3, 5])]:
        m = n * (n - 1) // 2
        vals = []
        for shift in (0, 1):
            x = [Fr(2 + (3 * k + shift) % 5, 1 + (k + shift) % 3) for k in range(m)] + [Fr(d) for d in ds] + \
                [Fr(1 + (5 * k + 2 * shift) % 7, 2 + (k + shift) % 2) for k in range(m)]
            vals.append(abs(jacobian(ldu_real(n), x)))
        pred = Fr(1)
        for a, d in enumerate(ds):
            pred *= Fr(d) ** (2 * (n - 1 - a))
        assert vals[0] == vals[1] == pred, (n, vals, pred)
        jac_rows.append(("real", n, ds, int(pred)))
    assert [r[3] for r in jac_rows] == [625, 256, 9, 144, 576], [r[3] for r in jac_rows]

    # unitriangular entries: left and right translation and conjugation are affine with Jacobian 1
    def unitri_maps(n):
        pos = [(i, j) for i in range(n) for j in range(i + 1, n)]
        u = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
        for k, (i, j) in enumerate(pos):
            u[i][j] = Fr(2 + k, 3)
        # inverse of u by back substitution (unitriangular)
        ui = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
        for j in range(n):
            for i in range(j - 1, -1, -1):
                ui[i][j] = -sum(u[i][k] * ui[k][j] for k in range(i + 1, j + 1))
        mm = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
        assert mm(u, ui) == [[Fr(int(i == j)) for j in range(n)] for i in range(n)]

        def mat(x):
            X = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
            for k, (i, j) in enumerate(pos):
                X[i][j] = x[k]
            return X

        ent = lambda X: [X[i][j] for (i, j) in pos]
        return pos, (lambda x: ent(mm(u, mat(x)))), (lambda x: ent(mm(mat(x), u))), (lambda x: ent(mm(mm(u, mat(x)), ui)))

    unitri_rows = []
    for n in (3, 4):
        pos, fl, fr, fc = unitri_maps(n)
        x0 = [Fr(1 + k, 2) for k in range(len(pos))]
        js = [jacobian(g, x0) for g in (fl, fr, fc)]
        assert js == [1, 1, 1], js
        unitri_rows.append((n, len(pos), js))

    # (d) Weyl dimension formula against Gelfand-Tsetlin pattern counts
    def gt_patterns(lam):
        def rec(row):
            if len(row) == 1:
                yield [row]
                return
            for nxt in itertools.product(*[range(row[i + 1], row[i] + 1) for i in range(len(row) - 1)]):
                for rest in rec(list(nxt)):
                    yield [row] + rest
        return rec(list(lam))

    def gt_weight(pat):
        n = len(pat[0])
        sums = [sum(r) for r in reversed(pat)]
        return tuple([sums[0]] + [sums[k] - sums[k - 1] for k in range(1, n)])

    def weyl_dim(lam):
        n = len(lam)
        v = Fr(1)
        for i in range(n):
            for j in range(i + 1, n):
                v *= Fr(lam[i] - lam[j] + j - i, j - i)
        return v

    def weyl_poly_source(lam):
        """weylDimensionPoly for l = 2(Lambda + rho): prod over l_j < l_i of (l_i - l_j)/2, divided by prod_{k<n} k!"""
        n = len(lam)
        l = [2 * lam[i] + n - 1 - 2 * i for i in range(n)]
        v = Fr(1)
        for i in range(n):
            for j in range(n):
                if l[j] < l[i]:
                    v *= Fr(l[i] - l[j], 2)
        den = 1
        for k in range(n):
            den *= math.factorial(k)
        return v / den, l

    n_checked = 0
    for n in (2, 3, 4):
        for lam in itertools.product(range(0, 5), repeat=n):
            if all(lam[i] >= lam[i + 1] for i in range(n - 1)):
                cnt = sum(1 for _ in gt_patterns(lam))
                assert weyl_dim(lam) == cnt == weyl_poly_source(lam)[0], lam
                n_checked += 1
    assert n_checked == 15 + 35 + 70
    weyl_rows = []
    for lam, want in [((3, 0), 4), ((1, 0, 0), 3), ((1, 1, 0), 3), ((2, 0, 0), 6), ((2, 1, 0), 8), ((3, 1, 0), 15), ((1, 0, 0, 0), 4), ((1, 1, 0, 0), 6)]:
        cnt = sum(1 for _ in gt_patterns(lam))
        v, l = weyl_poly_source(lam)
        assert cnt == want and weyl_dim(lam) == want and v == want
        weyl_rows.append((lam, l, want, cnt))
    # weights of (2,1,0)
    wm = Counter(gt_weight(p) for p in gt_patterns((2, 1, 0)))
    assert sum(wm.values()) == 8 and wm[(1, 1, 1)] == 2 and len(wm) == 7 and all(v == 1 for k, v in wm.items() if k != (1, 1, 1))
    for k, v in wm.items():
        assert all(wm[tuple(k[i] for i in perm)] == v for perm in itertools.permutations(range(3)))     # Weyl-group symmetric
    # alternant identity at x = (2, 3, 5), Lambda = (3, 1, 0)
    xs, lam3, n3 = [Fr(2), Fr(3), Fr(5)], (3, 1, 0), 3
    s_x = Fr(0)
    for p in gt_patterns(lam3):
        t = Fr(1)
        for xi, wi in zip(xs, gt_weight(p)):
            t *= xi ** wi
        s_x += t
    vdm = Fr(1)
    for i in range(n3):
        for j in range(i + 1, n3):
            vdm *= xs[i] - xs[j]
    alt = det([[xs[i] ** (lam3[j] + n3 - 1 - j) for j in range(n3)] for i in range(n3)])
    alt0 = det([[xs[i] ** (n3 - 1 - j) for j in range(n3)] for i in range(n3)])
    assert s_x == 1839 and vdm == -6 and alt == -11034 and alt0 == vdm and s_x * vdm == alt

    # Monte Carlo: the mean of |m_Lambda|^2 over Haar measure on U(n) is 1/dim (m_Lambda = product of leading principal minors)
    def haar(n, rng):
        cols = []
        for _ in range(n):
            v = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n)]
            for c in cols:
                ip = sum(c[i].conjugate() * v[i] for i in range(n))
                v = [v[i] - ip * c[i] for i in range(n)]
            nr = math.sqrt(sum(abs(a) ** 2 for a in v))
            cols.append([a / nr for a in v])
        return [[cols[j][i] for j in range(n)] for i in range(n)]

    def minor(g, k):
        if k == 1:
            return g[0][0]
        if k == 2:
            return g[0][0] * g[1][1] - g[0][1] * g[1][0]
        return (g[0][0] * (g[1][1] * g[2][2] - g[1][2] * g[2][1]) - g[0][1] * (g[1][0] * g[2][2] - g[1][2] * g[2][0])
                + g[0][2] * (g[1][0] * g[2][1] - g[1][1] * g[2][0]))

    def m_lambda(g, lam):
        v = 1
        for t in range(1, lam[0] + 1):
            v *= minor(g, sum(1 for x in lam if x >= t))
        return v

    mc_rows = []
    NS = 30000
    for lam in [(1, 0), (3, 0), (1, 0, 0), (2, 0, 0), (1, 1, 0), (2, 1, 0)]:
        rng = random.Random(20261223)
        S1 = S2 = 0.0
        for _ in range(NS):
            v = abs(m_lambda(haar(len(lam), rng), lam)) ** 2
            S1 += v
            S2 += v * v
        mean = S1 / NS
        sd = math.sqrt((S2 / NS - mean * mean) / NS)
        want = 1.0 / float(weyl_dim(lam))
        assert abs(mean - want) < 4 * sd, (lam, mean, want, sd)
        mc_rows.append((lam, int(weyl_dim(lam)), mean, want, sd))
    # exact for U(2): |g11|^2 is uniform on [0,1], so the mean of |g11|^(2a) is 1/(a+1) (the MC rows above test this for a = 1, 3)
    assert [int(weyl_dim((a, 0))) for a in range(1, 6)] == [2, 3, 4, 5, 6]

    # (e) S_3: Schur orthogonality, the idempotent kernel, vanishing on the other irreducibles
    els = []
    for k in range(3):
        th = 2 * math.pi * k / 3
        c, s = math.cos(th), math.sin(th)
        els.append(("rot", k, ((c, -s), (s, c))))
        els.append(("ref", k, ((c, s), (s, -c))))
    mmul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    minv = lambda A: ((A[0][0], A[1][0]), (A[0][1], A[1][1]))          # orthogonal: inverse = transpose
    close = lambda A, B: all(abs(A[i][j] - B[i][j]) < 1e-12 for i in range(2) for j in range(2))
    sign = {("rot", 0): 1, ("rot", 1): 1, ("rot", 2): 1, ("ref", 0): -1, ("ref", 1): -1, ("ref", 2): -1}
    G = [(nm, k, M, sign[(nm, k)]) for (nm, k, M) in els]
    nG = len(G)
    assert nG == 6
    psi = lambda M: M[0][0]
    mean_sq = sum(psi(g[2]) ** 2 for g in G) / nG
    assert abs(mean_sq - 0.5) < 1e-12
    deg = 1 / mean_sq
    assert abs(deg - 2) < 1e-12
    other = [sum(g[2][0][1] ** 2 for g in G) / nG, sum(g[2][1][1] ** 2 for g in G) / nG]           # other coefficients: also 1/2
    cross = sum(g[2][0][0] * g[2][1][1] for g in G) / nG                                          # different coefficients: orthogonal
    assert all(abs(x - 0.5) < 1e-12 for x in other) and abs(cross) < 1e-12
    e = [deg * psi(g[2]) for g in G]                 # e(g) = deg * conj psi(g), psi real here
    for h in G:                                       # e * e = e : (e*e)(h) = (1/|G|) sum_g e(g) e(g^-1 h)
        tot = 0.0
        for gi, g in enumerate(G):
            ginv_h = mmul(minv(g[2]), h[2])
            j = next(jj for jj, gg in enumerate(G) if close(gg[2], ginv_h))
            tot += e[gi] * e[j]
        assert abs(tot / nG - deg * psi(h[2])) < 1e-12
    kill_triv = sum(e) / nG                            # acting on the trivial irreducible: the average of e
    kill_sign = sum(e[i] * G[i][3] for i in range(nG)) / nG
    assert abs(kill_triv) < 1e-12 and abs(kill_sign) < 1e-12
    acts_self = [[sum(e[i] * G[i][2][a][b] for i in range(nG)) / nG for b in range(2)] for a in range(2)]   # on the 2-dim irreducible
    assert abs(acts_self[0][0] - 1) < 1e-12 and all(abs(acts_self[a][b] - (1 if (a, b) == (0, 0) else 0)) < 1e-12 for a in range(2) for b in range(2))

    # ------------------------------------------------------------------ own computations, 10.6
    thetas = [i * 0.01 for i in range(0, 158)]
    for a in (1, 2, 4, 10, 40, 100, 400, 1000, 10000):
        for t in thetas:
            lhs = math.cos(t) ** (2 * a)
            assert lhs <= math.exp(-a * math.sin(t) ** 2) + 1e-15, (a, t)              # the compact shadow of norm_weightMinors_sq_le_exp
    gauss_rows = []
    for a in (10, 100, 1000, 10000):
        row = []
        for tt in (0.5, 1, 2, 3):
            t = tt / math.sqrt(a)
            row.append(math.cos(t) ** (2 * a) / math.exp(-a * t * t))
        gauss_rows.append((a, row))
        assert all(0.0 < r <= 1.0000001 for r in row), (a, row)
    assert abs(gauss_rows[3][1][3] - 1) < 2e-3 and abs(gauss_rows[3][1][0] - 1) < 1e-4
    assert gauss_rows[1][1][0] > gauss_rows[0][1][0]                                   # closer to 1 for larger a, same t
    # Wallis: integral of cos^(2a) over (-pi/2, pi/2) is pi * C(2a, a) / 4^a; against sqrt(pi / a)
    def wallis_ratio(a):
        c = Fr(math.comb(2 * a, a), 4 ** a)
        return float(c) * math.sqrt(math.pi * a)                       # = (pi C/4^a) / sqrt(pi / a)

    def simpson(f, lo, hi, n=4000):
        h = (hi - lo) / n
        s = f(lo) + f(hi)
        for k in range(1, n):
            s += (4 if k % 2 else 2) * f(lo + k * h)
        return s * h / 3
    wal_rows = []
    for a in (1, 4, 10, 100, 1000):
        num = simpson(lambda t: math.cos(t) ** (2 * a), -math.pi / 2, math.pi / 2)
        ex = math.pi * float(Fr(math.comb(2 * a, a), 4 ** a))
        assert abs(num - ex) < 1e-9 * max(1, ex) and abs(num - ex) < 1e-7, (a, num, ex)
        r = num / math.sqrt(math.pi / a)
        assert abs(r - wallis_ratio(a)) < 1e-6
        wal_rows.append((a, ex, r))
    assert 0.99 < wal_rows[-1][2] < 1.0 and 0.9 < wal_rows[2][2] < 1.0 and wal_rows[0][2] < wal_rows[2][2] < wal_rows[3][2] < wal_rows[4][2]
    # a Gaussian with a leftover phase c*x: closed form sqrt(2 pi / a) exp(-c^2 / (2 a)) against Simpson
    ph_rows = []
    for c in (0, 5, 10, 20, 40):
        a = 100
        re_ = simpson(lambda x: math.exp(-a * x * x / 2) * math.cos(c * x), -1, 1, 6000)
        im_ = simpson(lambda x: math.exp(-a * x * x / 2) * math.sin(c * x), -1, 1, 6000)
        cf = math.sqrt(2 * math.pi / a) * math.exp(-c * c / (2.0 * a))
        assert abs(re_ - cf) < 1e-9 and abs(im_) < 1e-9, (c, re_, cf)
        ph_rows.append((c, re_, cf))
    assert abs(ph_rows[0][1] - math.sqrt(2 * math.pi / 100)) < 1e-9 and ph_rows[4][1] < 1e-3 * ph_rows[0][1]

    # ------------------------------------------------------------------ names of the files
    RM = "Lib/DiscreteSeries/Bessel/RealMeasures.lean"
    UC = "Lib/DiscreteSeries/Bessel/UnipotentCoords.lean"
    BC = "Lib/DiscreteSeries/Bruhat/BigCell.lean"
    CP = "Lib/DiscreteSeries/Bruhat/ComplexPlace.lean"
    FD = "Lib/DiscreteSeries/Character/FormalDegree.lean"
    KM = "Lib/DiscreteSeries/Character/KTypeMultiplicity.lean"
    SB = "Lib/DiscreteSeries/Character/SectorBound.lean"
    CM = "Lib/DiscreteSeries/CuspKernel/CircleMean.lean"
    RD = "Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean"
    KP = "Lib/DiscreteSeries/FlenstedJensen/KTypeProjection.lean"
    BE = "New/DiscreteSeries/BesselExistence.lean"
    GS = "New/DiscreteSeries/GaussianShape.lean"
    ME = "New/DiscreteSeries/MinorExpansion.lean"
    RL = "New/DiscreteSeries/RestrictionLemma.lean"
    TF = "New/DiscreteSeries/TwoFactorSetup.lean"
    FDATA = "New/Filling/FillingData.lean"
    BG = "New/Seesaw/BesselGeneric.lean"
    FT = "New/Filling/FillingTheorem.lean"
    SE = "New/Endgame/ShortAndEnough.lean"
    LF = "New/Endgame/LongForms.lean"
    MAIN = "New/Main.lean"
    ST = "New/Seesaw/SeesawTheorem.lean"
    RR_ = "New/Exchange/RowsReached.lean"
    CR = "New/Exchange/CrudeRows.lean"
    new5 = [BE, GS, ME, RL, TF]
    _s = lambda rel, nm: span(rel, nm)[1] - span(rel, nm)[0] + 1
    HC_LEN, KM_LEN, LM_LEN = _s(FD, "harish_chandra_degree_and_orbital"), _s(KM, "exists_kType_multiplicity"), _s(RL, "laplace_method")
    reach_main = reach("New.Main")
    assert all(modname(r) in reach_main for r in ALL if r.startswith("Lib/DiscreteSeries/"))      # all 50 files reached from New.Main
    new5_lines = [nlines(r) for r in new5]
    assert new5_lines == [225, 99, 109, 243, 148] and sum(new5_lines) == 824

    # ================================================================== 10.5
    b = ""
    fold_hq = {
        "Bruhat": (CP, "Isotropic flags in unitary groups (Heisenberg radicals, big Bruhat cell, Haar measure)"),
        "Bessel": (RM, "Bessel subgroup of a real unitary group, with coordinates, Haar measure and Bessel functions"),
        "Character": (FD, "Discrete series character on the compact Cartan by orbital integrals, and the formal degree"),
        "CuspKernel": (CM, "Schur orthogonality, and coefficients of integrable discrete series are cusp forms"),
        "FlenstedJensen": (KP, "Flensted-Jensen's function, the coefficient of the lowest K-type of a discrete series"),
        "Haar": ("Lib/DiscreteSeries/Haar/RegularRepL2.lean", "Haar measure of U(J) in Cayley coordinates, volume of U(n), polynomial volume growth"),
        "Holomorphic": ("Lib/DiscreteSeries/Holomorphic/HolomorphicExtension.lean", "Highest coefficient and reproducing property of the holomorphic discrete series"),
        "Rigidity": ("Lib/DiscreteSeries/Rigidity/CasimirGrowth.lean", "Lowest K-type and Casimir value determine a discrete series coefficient; analytic vectors"),
        "Theta": ("Lib/DiscreteSeries/Theta/LocalThetaCorrespondence.lean", "Theta correspondence of discrete series for real unitary dual pairs, and joint harmonics"),
    }
    frows = []
    for f in FOLDERS:
        frows.append(["<code>%s</code>" % f, str(len(folder_files[f])), str(folder_lines[f]), str(len(outside_imp[f])), hq(*fold_hq[f])])
    b += subject(1, "De map in één blik", "The folder at a glance",
        P("In de lessen 9.1 tot 9.4 werkten thetaliften tussen unitaire groepen. Aan de reële kant van zo'n groep staat <b>U(<i>p</i>, <i>q</i>)</b>: de complexe <i>n</i> × <i>n</i> matrices (<i>n</i> = <i>p</i> + <i>q</i>) die een hermitische vorm met <i>p</i> plussen en <i>q</i> minnen bewaren; voor <i>q</i> = 0 is dat de compacte groep U(<i>n</i>) uit <a href=\"p4-4.html\">P4.4</a>. In les 9.1 kwam het woord &lsquo;type&rsquo; langs: een pijl vraagt dat vormen aan de reële kant een bepaald gedrag hebben, en de koppen spraken van <i>discrete series types</i>. Deze les gaat over de map die dat gedrag beschrijft.",
          "In lessons 9.1 to 9.4 theta lifts went between unitary groups. On the real side of such a group sits <b>U(<i>p</i>, <i>q</i>)</b>: the complex <i>n</i> × <i>n</i> matrices (<i>n</i> = <i>p</i> + <i>q</i>) that preserve a hermitian form with <i>p</i> pluses and <i>q</i> minuses; for <i>q</i> = 0 that is the compact group U(<i>n</i>) of <a href=\"p4-4.html\">P4.4</a>. In lesson 9.1 the word 'type' came up: an arrow asks that forms have a certain behaviour on the real side, and the headers spoke of <i>discrete series types</i>. This lesson is about the folder that describes that behaviour.")
        + P("Wat een discrete reeks is, in één alinea en als standaardstof (niet uit de bron en niet door mij bewezen): een onherleidbare unitaire representatie van <i>G</i> = U(<i>p</i>, <i>q</i>) die als deelruimte voorkomt in de regelmatige representatie op L²(<i>G</i>). Voor een <b>compacte</b> groep is elke onherleidbare representatie zo; daar is alles eindig en reken ik straks mee. Voor niet-compacte <i>G</i> is het een bijzondere klasse, die je kunt kenmerken door één <b>matrixcoëfficiënt</b> ψ(<i>g</i>) = ⟨π(<i>g</i>)<i>v</i>, <i>v</i>⟩ die in L² ligt. Dat is ook de manier van de bron: ze werkt met die ene functie ψ<sub>λ</sub> en niet met de representatie. De kop van <code>KTypeProjection.lean</code> zegt het uitdrukkelijk: " + hq(KP, "Existence of the discrete series is not assumed") + ".",
            "What a discrete series is, in one paragraph and as standard material (not from the source and not proved by me): an irreducible unitary representation of <i>G</i> = U(<i>p</i>, <i>q</i>) that occurs as a subspace of the regular representation on L²(<i>G</i>). For a <b>compact</b> group every irreducible representation is like that; there everything is finite and I compute along below. For non-compact <i>G</i> it is a special class, which you can characterise by one <b>matrix coefficient</b> ψ(<i>g</i>) = ⟨π(<i>g</i>)<i>v</i>, <i>v</i>⟩ that lies in L². That is also the source's way: it works with that one function ψ<sub>λ</sub> and not with the representation. The header of <code>KTypeProjection.lean</code> says so explicitly: " + hq(KP, "Existence of the discrete series is not assumed") + ".")
        + P("De map <code>Lib/DiscreteSeries</code> heeft negen submappen, samen " + str(tot_files) + " bestanden en " + str(tot_lines) + " regels (door mij geteld). De tabel geeft per map het aantal bestanden, de regels, het aantal bestanden buiten de map dat er iets uit importeert, en wat de kop van het leidende bestand zegt (letterlijk).",
            "The folder <code>Lib/DiscreteSeries</code> has nine subfolders, " + str(tot_files) + " files and " + str(tot_lines) + " lines together (counted by me). The table gives per folder the number of files, the lines, the number of files outside the folder that import something from it, and what the header of the leading file says (verbatim).")
        + tab([N("map", "folder"), N("bestanden", "files"), N("regels", "lines"), N("importeurs buiten de map", "importers outside"), N("kop van het leidende bestand", "header of the leading file")], frows)
        + P("In deze les kijk ik naar vier van de negen: <code>Bruhat</code>, <code>Bessel</code>, <code>Character</code> en <code>CuspKernel</code>. Van de andere vijf heb ik alleen de koppen van één of twee bestanden gelezen; wat erin staat is dan ook niet meer dan de zin in de tabel. De koppen die ik gezien heb noemen zich <i>Known result</i> of <i>Part of</i> een bekend resultaat, met bronnen zoals Harish-Chandra, Knapp, Weyl en Godement; die artikelen en boeken heb ik niet gelezen. De koppen in de map <code>Bruhat</code> verwijzen naar <code>Lib.DiscreteSeries.Bruhat.ComplexPlace</code> als ankerbestand.",
            "In this lesson I look at four of the nine: <code>Bruhat</code>, <code>Bessel</code>, <code>Character</code> and <code>CuspKernel</code>. Of the other five I only read the headers of one or two files; what I say about them is no more than the sentence in the table. The headers I saw call themselves <i>Known result</i> or <i>Part of</i> a known result, with sources such as Harish-Chandra, Knapp, Weyl and Godement; I have not read those papers and books. The headers in the folder <code>Bruhat</code> refer to <code>Lib.DiscreteSeries.Bruhat.ComplexPlace</code> as their anchor file.")
        + src("Zelf gedaan: de bestanden en regels geteld (en de importen met een regex over alle " + str(len(ALL)) + " bestanden onder <code>src/</code> gezocht: " + str(len(all_outside)) + " bestanden buiten <code>Lib/DiscreteSeries</code> importeren er iets uit). Dat is een tekstzoektocht, geen Lean-analyse.",
              "Done by me: counted the files and lines (and searched the imports with a regex over all " + str(len(ALL)) + " files under <code>src/</code>: " + str(len(all_outside)) + " files outside <code>Lib/DiscreteSeries</code> import something from it). That is a text search, not a Lean analysis."))

    b += subject(2, "De grote Bruhat-cel", "The big Bruhat cell",
        P("Eerst de vraag zelf, in het kleinste geval. Neem een inverteerbare matrix <i>Z</i>. Als alle <b>leidende minoren</b> (de determinanten van de linkerbovenhoeken van grootte 1, 2, …, <i>n</i>) ongelijk aan 0 zijn, dan kun je <i>Z</i> op één manier schrijven als <i>Z</i> = <i>L D U</i> met <i>L</i> onder-driehoekig met enen op de diagonaal, <i>D</i> diagonaal en <i>U</i> boven-driehoekig met enen op de diagonaal. Dat is standaardstof (de LU-ontbinding); de &lsquo;grote cel&rsquo; is de verzameling van zulke <i>Z</i>, en ze is &lsquo;groot&rsquo; omdat ze bijna alles bevat. Ik tel het over een eindig lichaam 𝔽<sub><i>p</i></sub>, met brute kracht over alle matrices:",
          "First the question itself, in the smallest case. Take an invertible matrix <i>Z</i>. If all <b>leading minors</b> (the determinants of the top-left corners of size 1, 2, …, <i>n</i>) are non-zero, you can write <i>Z</i> in exactly one way as <i>Z</i> = <i>L D U</i> with <i>L</i> lower triangular with ones on the diagonal, <i>D</i> diagonal and <i>U</i> upper triangular with ones on the diagonal. That is standard material (the LU decomposition); the 'big cell' is the set of such <i>Z</i>, and it is 'big' because it contains almost everything. I count it over a finite field 𝔽<sub><i>p</i></sub>, by brute force over all matrices:")
        + tab(["<i>n</i>", "<i>p</i>", N("alle leidende minoren ≠ 0", "all leading minors ≠ 0"), "<i>p</i><sup><i>n</i>(<i>n</i>−1)</sup> (<i>p</i>−1)<sup><i>n</i></sup>", "|GL<sub><i>n</i></sub>(𝔽<sub><i>p</i></sub>)|", N("deel van GL", "share of GL"), N("verschillende (<i>L</i>, <i>D</i>, <i>U</i>)", "different (<i>L</i>, <i>D</i>, <i>U</i>)")],
              [[str(r[0]), str(r[1]), str(r[2]), str(r[3]), str(r[4]), dn("%.3f" % (r[2] / r[4])), (str(r[5]) if r[5] else "·")] for r in cell_rows])
        + P("Twee dingen. <b>Eén:</b> het aantal matrices met alle leidende minoren ongelijk aan 0 is precies |<i>N</i><sup>−</sup>| · |<i>T</i>| · |<i>N</i><sup>+</sup>| = <i>p</i><sup><i>n</i>(<i>n</i>−1)/2</sup> · (<i>p</i>−1)<sup><i>n</i></sup> · <i>p</i><sup><i>n</i>(<i>n</i>−1)/2</sup>: de cel is een product van een onder-driehoekige groep, de diagonaal en een boven-driehoekige groep. <b>Twee:</b> waar ik de drietallen (<i>L</i>, <i>D</i>, <i>U</i>) heb uitgeschreven (de laatste kolom) zijn het evenveel verschillende matrices als drietallen: de ontbinding is <b>uniek</b>. Het deel van GL dat in de cel ligt, valt voor grotere <i>n</i> en vaste <i>p</i> (0,667, 0,381, 0,203 voor <i>p</i> = 2 en <i>n</i> = 2, 3, 4), want de eis heeft <i>n</i> voorwaarden; over een groot lichaam is het bijna alles. Dat laatste is een observatie uit de tabel, geen stelling.",
            "Two things. <b>One:</b> the number of matrices with all leading minors non-zero is exactly |<i>N</i><sup>−</sup>| · |<i>T</i>| · |<i>N</i><sup>+</sup>| = <i>p</i><sup><i>n</i>(<i>n</i>−1)/2</sup> · (<i>p</i>−1)<sup><i>n</i></sup> · <i>p</i><sup><i>n</i>(<i>n</i>−1)/2</sup>: the cell is a product of a lower triangular group, the diagonal and an upper triangular group. <b>Two:</b> where I wrote out the triples (<i>L</i>, <i>D</i>, <i>U</i>) (the last column) there are as many different matrices as triples: the decomposition is <b>unique</b>. The share of GL that lies in the cell drops for larger <i>n</i> and fixed <i>p</i> (0.667, 0.381, 0.203 for <i>p</i> = 2 and <i>n</i> = 2, 3, 4), because the requirement has <i>n</i> conditions; over a large field it is almost everything. That last remark is an observation from the table, not a theorem.")
        + P("Nu de bron. De kop van <code>ComplexPlace.lean</code> zegt dat &ldquo;" + esc("the open cell is obtained from non-zero leading minors, with uniqueness") + "&rdquo; (" + lnk(CP, *locate(CP, "the open cell is obtained from non-zero leading minors, with uniqueness")) + "). De twee uitspraken staan in <code>BigCell.lean</code>:",
            "Now the source. The header of <code>ComplexPlace.lean</code> says that &ldquo;" + esc("the open cell is obtained from non-zero leading minors, with uniqueness") + "&rdquo; (" + lnk(CP, *locate(CP, "the open cell is obtained from non-zero leading minors, with uniqueness")) + "). The two statements are in <code>BigCell.lean</code>:")
        + pre(BC, 511, 520, "leading")
        + pre(BC, 545, 546, "big_cell_unique")
        + P("Mijn lezing, uitdrukkelijk een <b>lezing</b>: de eerste is het bestaan (alle leidende minoren van <i>Z</i>(γ), de matrix die uit γ en het gegeven vlaggetje wordt gemaakt, zijn niet nul ⟹ γ = <i>u</i>⁻¹ <i>w</i><sub><i>p</i></sub> σ <i>u</i>′), de tweede de uniciteit (twee zulke schrijfwijzen hebben dezelfde <i>p</i> en dezelfde (<i>u</i>, <i>u</i>′)). Het verschil met mijn speelgoed is dat het <b>middenstuk</b> hier <i>w</i><sub><i>p</i></sub> σ is, een Weyl-element maal een element van een kleinere unitaire groep, in plaats van een diagonaalmatrix <i>D</i>, dat <i>u</i>, <i>u</i>′ in de Bessel-groep 𝖴 liggen en niet in alle driehoekige matrices, en dat het over een willekeurig lichaam met involutie gaat (met een element van spoor 1). Wat ik <b>niet</b> heb gevolgd: de bewijzen, de definitie van <code>weylElem</code>, en waarom de leidende minoren van <code>frameGram</code> de juiste zijn. Gebruik (met grep gevonden): <code>exists_big_cell_decomp</code> en <code>big_cell_unique</code> worden bij naam aangeroepen in " + lnk("New/Filling/GlobalToLocal.lean", *[uses_outside("exists_big_cell_decomp")[0][1]]) + ".",
            "My reading, explicitly a <b>reading</b>: the first is existence (all leading minors of <i>Z</i>(γ), the matrix made from γ and the given flag, are non-zero ⟹ γ = <i>u</i>⁻¹ <i>w</i><sub><i>p</i></sub> σ <i>u</i>′), the second uniqueness (two such expressions have the same <i>p</i> and the same (<i>u</i>, <i>u</i>′)). The difference with my toy is that the <b>middle piece</b> here is <i>w</i><sub><i>p</i></sub> σ, a Weyl element times an element of a smaller unitary group, instead of a diagonal matrix <i>D</i>, that <i>u</i>, <i>u</i>′ lie in the Bessel group 𝖴 and not in all triangular matrices, and that it is over an arbitrary field with involution (with an element of trace 1). What I did <b>not</b> follow: the proofs, the definition of <code>weylElem</code>, and why the leading minors of <code>frameGram</code> are the right ones. Use (found with grep): <code>exists_big_cell_decomp</code> and <code>big_cell_unique</code> are called by name in " + lnk("New/Filling/GlobalToLocal.lean", *[uses_outside("exists_big_cell_decomp")[0][1]]) + ".")
        + src("Zelf geteld: alle matrices over 𝔽<sub>2</sub>, 𝔽<sub>3</sub>, 𝔽<sub>5</sub> voor <i>n</i> = 2, 𝔽<sub>2</sub> en 𝔽<sub>3</sub> voor <i>n</i> = 3 en 𝔽<sub>2</sub> voor <i>n</i> = 4 (de leidende minoren met de permutatieformule), en waar aangegeven alle drietallen. Dit is GL<sub><i>n</i></sub>, niet een unitaire groep over een CM-lichaam; het is een denkmodel voor wat &lsquo;uit niet-nul minoren volgt een unieke ontbinding&rsquo; betekent.",
              "Counted by me: all matrices over 𝔽<sub>2</sub>, 𝔽<sub>3</sub>, 𝔽<sub>5</sub> for <i>n</i> = 2, 𝔽<sub>2</sub> and 𝔽<sub>3</sub> for <i>n</i> = 3 and 𝔽<sub>2</sub> for <i>n</i> = 4 (the leading minors with the permutation formula), and where indicated all triples. This is GL<sub><i>n</i></sub>, not a unitary group over a CM field; it is a mental model of what 'non-zero minors give a unique decomposition' means."))

    jr_c = [r for r in jac_rows if r[0] == "complex"]
    jr_r = [r for r in jac_rows if r[0] == "real"]
    jtab = []
    for r in jr_c:
        n = r[1]
        cs = ", ".join("%d%+di" % (c[0], c[1]) for c in r[2])
        jtab.append([N("complex", "complex"), str(n), cs, "∏ |<i>c</i><sub><i>a</i></sub>|<sup>4(<i>n</i>−1−<i>a</i>)</sup>", str(r[3])])
    for r in jr_r:
        n = r[1]
        jtab.append([N("reëel", "real"), str(n), ", ".join(str(d) for d in r[2]), "∏ <i>d</i><sub><i>a</i></sub><sup>2(<i>n</i>−1−<i>a</i>)</sup>", str(r[3])])
    b += subject(3, "De Bessel-ondergroep en haar maat", "The Bessel subgroup and its measure",
        P("De Bessel-groep 𝖴 is het stuk van de unitaire groep dat in de vorige sectie als <i>u</i>, <i>u</i>′ verscheen: driehoekige matrices met enen op de diagonaal, plus een compacte groep U(κ) die ertegenaan zit (mijn lezing van de koppen). Waarom heeft het bewijs er een <b>maat</b> op nodig? Omdat in les 10.6 de grootte van een Bessel-functie wordt uitgedrukt met een integraal over een groep van dit soort (de hypothese <code>La</code> is zo'n integraal), en een integraal heeft een maat nodig. De kop van <code>RealMeasures.lean</code> is hier opvallend eerlijk over wat er wel en niet staat:",
          "The Bessel group 𝖴 is the piece of the unitary group that appeared in the previous section as <i>u</i>, <i>u</i>′: triangular matrices with ones on the diagonal, plus a compact group U(κ) next to it (my reading of the headers). Why does the proof need a <b>measure</b> on it? Because in lesson 10.6 the size of a Bessel function is expressed with an integral over a group of this kind (the hypothesis <code>La</code> is such an integral), and an integral needs a measure. The header of <code>RealMeasures.lean</code> is remarkably frank about what is and is not there:")
        + pre(RM, 4, 9, "No Bessel model is constructed")
        + P("Dus: <b>geen Bessel-model</b>, alleen coördinaten, de Lebesgue-Haar-maat op de unipotente stralende groep, een maat op de Bessel-groep en Bessel-functies voor een compacte kleine groep. (Een Bessel-model is een ruimte van functies met een bepaalde transformatieregel; wat dat precies is, heb ik niet nagelezen.) De kernzin van het volgende bestand, <code>RealMeasures.lean</code> zelf: " + hq(RM, "Haar measure on unipotent subgroups is Lebesgue in free entries, bi-invariant, conjugation-invariant.") + ".",
            "So: <b>no Bessel model</b>, only coordinates, the Lebesgue-Haar measure on the unipotent radical, a measure on the Bessel group and Bessel functions for a compact small group. (A Bessel model is a space of functions with a certain transformation rule; what exactly that is I did not look up.) The key sentence of the file <code>RealMeasures.lean</code> itself: " + hq(RM, "Haar measure on unipotent subgroups is Lebesgue in free entries, bi-invariant, conjugation-invariant.") + ".")
        + P("<b>Haar = Lebesgue in de vrije ingangen.</b> Neem de boven-driehoekige matrices met enen op de diagonaal; hun vrije ingangen zijn de getallen boven de diagonaal. Links vermenigvuldigen, rechts vermenigvuldigen en conjugeren met een vast element zijn dan afbeeldingen van de vrije ingangen die allemaal <i>affien</i> zijn, en de bewering &lsquo;bi-invariant en conjugatie-invariant&rsquo; komt neer op: hun Jacobiaan is 1. Ik reken dat exact na (differentiequotiënten van affiene afbeeldingen zijn exact), met breuken: voor <i>n</i> = " + str(unitri_rows[0][0]) + " (" + str(unitri_rows[0][1]) + " vrije ingangen) en <i>n</i> = " + str(unitri_rows[1][0]) + " (" + str(unitri_rows[1][1]) + " vrije ingangen) is de determinant van de Jacobiaan van <i>x</i> ↦ <i>u x</i>, <i>x</i> ↦ <i>x u</i> en <i>x</i> ↦ <i>u x u</i><sup>−1</sup> steeds <b>1</b>, voor een vaste <i>u</i> met ingangen 2/3, 1, 4/3, … (alle 3 × 2 uitkomsten).",
            "<b>Haar = Lebesgue in the free entries.</b> Take the upper triangular matrices with ones on the diagonal; their free entries are the numbers above the diagonal. Multiplying on the left, multiplying on the right and conjugating by a fixed element are then maps of the free entries that are all <i>affine</i>, and the claim 'bi-invariant and conjugation-invariant' comes down to: their Jacobian is 1. I verify that exactly (difference quotients of affine maps are exact), with fractions: for <i>n</i> = " + str(unitri_rows[0][0]) + " (" + str(unitri_rows[0][1]) + " free entries) and <i>n</i> = " + str(unitri_rows[1][0]) + " (" + str(unitri_rows[1][1]) + " free entries) the determinant of the Jacobian of <i>x</i> ↦ <i>u x</i>, <i>x</i> ↦ <i>x u</i> and <i>x</i> ↦ <i>u x u</i><sup>−1</sup> is always <b>1</b>, for a fixed <i>u</i> with entries 2/3, 1, 4/3, … (all 3 × 2 outcomes).")
        + P("<b>De Bruhat-coördinaten.</b> Tweede kernstuk van dit bestand: Lebesgue-maat op alle matrices <i>Z</i> = <i>x</i><sup>−</sup> diag(<i>c</i>) <i>x</i><sup>+</sup>, opgeschreven in de ingangen van <i>x</i><sup>−</sup>, <i>c</i> en <i>x</i><sup>+</sup>. De bron zegt (complexe matrices):",
            "<b>The Bruhat coordinates.</b> Second core piece of this file: Lebesgue measure on all matrices <i>Z</i> = <i>x</i><sup>−</sup> diag(<i>c</i>) <i>x</i><sup>+</sup>, written in the entries of <i>x</i><sup>−</sup>, <i>c</i> and <i>x</i><sup>+</sup>. The source says (complex matrices):")
        + pre(UC, 113, 118, "Integration in Bruhat coordinates")
        + P("De factor ∏ |<i>c</i><sub><i>a</i></sub>|<sup>4(<i>n</i>−1−<i>a</i>)</sup> is de <b>Jacobiaan</b>: hoeveel volume het coördinatenwisseling vervormt. Ik reken hem exact na, voor reële matrices (dan wordt de exponent 2(<i>n</i>−1−<i>a</i>)) en voor complexe (daar gaat het om 2<i>n</i>² reële coördinaten en komt precies de exponent van de bron eruit), met breuken, op twee verschillende keuzes van de overige ingangen (steeds hetzelfde getal):",
            "The factor ∏ |<i>c</i><sub><i>a</i></sub>|<sup>4(<i>n</i>−1−<i>a</i>)</sup> is the <b>Jacobian</b>: how much volume the change of coordinates distorts. I verify it exactly, for real matrices (then the exponent becomes 2(<i>n</i>−1−<i>a</i>)) and for complex ones (there 2<i>n</i>² real coordinates are involved and exactly the exponent of the source comes out), with fractions, on two different choices of the other entries (the same number each time):")
        + tab([N("soort", "kind"), "<i>n</i>", N("diagonaal <i>c</i> (of <i>d</i>)", "diagonal <i>c</i> (or <i>d</i>)"), N("verwachte factor", "expected factor"), N("|Jacobiaan|, exact", "|Jacobian|, exact")], jtab)
        + P("De complexe rij met <i>n</i> = 2: <i>c</i> = (3 + 4<i>i</i>, 1 + <i>i</i>) geeft |3 + 4<i>i</i>|<sup>4</sup> · |1 + <i>i</i>|<sup>0</sup> = 625; de ingangen van <i>x</i><sup>±</sup> doen er niet toe. De complexe Jacobiaan is hier de holomorfe determinant ∏ <i>c</i><sub><i>a</i></sub><sup>2(<i>n</i>−1−<i>a</i>)</sup>; de reële Jacobiaan is zijn modulus in het kwadraat. Dat verklaart waarom de bron 4 heeft waar mijn reële geval 2 heeft. De bron schrijft (<i>x</i><sup>−</sup>)<sup>ᴴ</sup> in plaats van een vrije onder-driehoekige matrix; dat verandert alleen de tekens van de coördinaten en niet de Jacobiaan (mijn lezing).",
            "The complex row with <i>n</i> = 2: <i>c</i> = (3 + 4<i>i</i>, 1 + <i>i</i>) gives |3 + 4<i>i</i>|<sup>4</sup> · |1 + <i>i</i>|<sup>0</sup> = 625; the entries of <i>x</i><sup>±</sup> do not matter. The complex Jacobian here is the holomorphic determinant ∏ <i>c</i><sub><i>a</i></sub><sup>2(<i>n</i>−1−<i>a</i>)</sup>; the real Jacobian is its modulus squared. That explains why the source has 4 where my real case has 2. The source writes (<i>x</i><sup>−</sup>)<sup>ᴴ</sup> instead of a free lower triangular matrix; that only changes the signs of the coordinates and not the Jacobian (my reading).")
        + src("Wat ik gerekend heb: de Jacobianen (exacte breuken, differentiequotiënten van afbeeldingen die per coördinaat affien zijn) in de tabel, en de translatie- en conjugatietest op de vrije ingangen. Bron: " + lnk(RM, 4, 12) + ", " + lnk(UC, 113, 118) + ". Gebruik, bij naam gevonden: <code>lintegral_bruhat_coords</code> in " + lnk("New/RealPlace/ComplexGauge.lean", uses_outside("lintegral_bruhat_coords")[0][1]) + " en <code>measurePreserving_freeEntries_besselHaar</code> in " + lnk("New/Filling/UnipotentCovolume.lean", uses_outside("measurePreserving_freeEntries_besselHaar")[0][1]) + ". De bewijzen in de bron (het bewijs van de eerste, over Bruhat-coördinaten, lijkt een inductie over <i>n</i> met Fubini; ik volg het niet) heb ik niet gevolgd.",
              "What I computed: the Jacobians (exact fractions, difference quotients of maps that are affine per coordinate) in the table, and the translation and conjugation test on the free entries. Source: " + lnk(RM, 4, 12) + ", " + lnk(UC, 113, 118) + ". Use, found by name: <code>lintegral_bruhat_coords</code> in " + lnk("New/RealPlace/ComplexGauge.lean", uses_outside("lintegral_bruhat_coords")[0][1]) + " and <code>measurePreserving_freeEntries_besselHaar</code> in " + lnk("New/Filling/UnipotentCovolume.lean", uses_outside("measurePreserving_freeEntries_besselHaar")[0][1]) + ". The proofs in the source (the proof of the first, about Bruhat coordinates, looks like an induction on <i>n</i> with Fubini; I do not follow it) I did not follow."))

    wt = []
    for lam, l, want, cnt in weyl_rows:
        wt.append(["(" + ", ".join(map(str, lam)) + ")", "(" + ", ".join(map(str, l)) + ")", str(want), str(cnt)])
    mct = []
    for lam, dim_, mean, want, sd in mc_rows:
        mct.append(["(" + ", ".join(map(str, lam)) + ")", str(dim_), dn("%.4f" % want), dn("%.4f" % mean), dn("%.4f" % sd), dn("%.1f" % (abs(mean - want) / sd))])
    b += subject(4, "Dimensie, formele graad en de formule van Weyl", "Dimension, formal degree and Weyl's formula",
        P("Het hart van de map <code>Character</code> is één getal dat bij een discrete reeks hoort: de <b>formele graad</b>. In de bron staat hij als een gewone definitie (<code>RepresentationDefs.lean</code>):",
          "The heart of the folder <code>Character</code> is one number that belongs to a discrete series: the <b>formal degree</b>. In the source it is an ordinary definition (<code>RepresentationDefs.lean</code>):")
        + pre(RD, 117, 118, "formalDegree")
        + P("Dus: de formele graad is de <b>inverse</b> van de integraal van |ψ<sub>λ</sub>|² over de compacte groep U(diag ε) (met Haar-maat van massa 1). Voor een compacte groep is dit bekende stof (Schur-orthogonaliteit): voor een onherleidbare representatie van dimensie <i>d</i> en een genormeerde vector <i>v</i> is ∫|⟨π(<i>g</i>)<i>v</i>, <i>v</i>⟩|² d<i>g</i> = 1/<i>d</i>, dus de formele graad is gewoon de <b>dimensie</b>. In sectie 5 reken ik dat voor S<sub>3</sub>; hier voor U(<i>n</i>) zelf.",
            "So: the formal degree is the <b>inverse</b> of the integral of |ψ<sub>λ</sub>|² over the compact group U(diag ε) (with Haar measure of mass 1). For a compact group this is well-known material (Schur orthogonality): for an irreducible representation of dimension <i>d</i> and a unit vector <i>v</i> one has ∫|⟨π(<i>g</i>)<i>v</i>, <i>v</i>⟩|² d<i>g</i> = 1/<i>d</i>, so the formal degree is simply the <b>dimension</b>. In section 5 I compute that for S<sub>3</sub>; here for U(<i>n</i>) itself.")
        + P("<b>De formule van Weyl.</b> De irreducibele representaties van U(<i>n</i>) worden bepaald door een <i>hoogste gewicht</i> Λ = (Λ<sub>1</sub> ≥ … ≥ Λ<sub><i>n</i></sub>) van gehele getallen, en hun dimensie is (standaard, Weyl) ∏<sub><i>i</i>&lt;<i>j</i></sub> (Λ<sub><i>i</i></sub> − Λ<sub><i>j</i></sub> + <i>j</i> − <i>i</i>)/(<i>j</i> − <i>i</i>). De bron heeft dezelfde getallen als een gewone definitie (de parameter is <i>l</i> = 2λ, met λ = Λ + ρ):",
            "<b>Weyl's formula.</b> The irreducible representations of U(<i>n</i>) are determined by a <i>highest weight</i> Λ = (Λ<sub>1</sub> ≥ … ≥ Λ<sub><i>n</i></sub>) of integers, and their dimension is (standard, Weyl) ∏<sub><i>i</i>&lt;<i>j</i></sub> (Λ<sub><i>i</i></sub> − Λ<sub><i>j</i></sub> + <i>j</i> − <i>i</i>)/(<i>j</i> − <i>i</i>). The source has the same numbers as an ordinary definition (the parameter is <i>l</i> = 2λ, with λ = Λ + ρ):")
        + pre(RD, 46, 49, "weylDimensionPoly")
        + P("Het verband staat in <code>SectorBound.lean</code>. De eerste regels zeggen dat het inverse van de norm van de hoogste-gewichtsfunctie <i>m</i><sub>Λ</sub> (een product van leidende minoren van <i>g</i>) in L² van U(<i>n</i>) gelijk is aan die dimensie:",
            "The link is in <code>SectorBound.lean</code>. The first lines say that the inverse of the norm of the highest-weight function <i>m</i><sub>Λ</sub> (a product of leading minors of <i>g</i>) in L² of U(<i>n</i>) equals that dimension:")
        + pre(SB, 113, 116, "weyl_dimension_formula")
        + P("En voor de echte groep U(<i>p</i>, <i>q</i>), bij een grote kloof tussen de getallen van de parameter, zegt <code>FormalDegree.lean</code> dat de formele graad van de discrete reeks <b>hetzelfde polynoom</b> is:",
            "And for the real group U(<i>p</i>, <i>q</i>), with a large gap between the numbers of the parameter, <code>FormalDegree.lean</code> says that the formal degree of the discrete series is <b>the same polynomial</b>:")
        + pre(FD, 258, 266, "l.formalDegree = weylDimensionPoly l")
        + P("Mijn lezing van de eerste regel: voor een parameter met kloof 500<i>n</i>³ + 10<i>n</i>⁵ is deg<sub>λ</sub> = ∏(λ<sub><i>i</i></sub> − λ<sub><i>j</i></sub>)/∏ <i>i</i>!, het polynoom hierboven, en dat is precies de dimensie van de onherleidbare representatie van de compacte groep U(<i>n</i>) met hoogste gewicht λ − ρ. De bron noemt als bron Harish-Chandra, Acta Math. 116 (1966); dat artikel heb ik niet gelezen. De maatnormalisatie op U(<i>p</i>, <i>q</i>) (&lsquo;exact in the compact dual measure&rsquo;, volgens de kop) heb ik niet nagegaan.",
            "My reading of the first line: for a parameter with gap 500<i>n</i>³ + 10<i>n</i>⁵ one has deg<sub>λ</sub> = ∏(λ<sub><i>i</i></sub> − λ<sub><i>j</i></sub>)/∏ <i>i</i>!, the polynomial above, and that is exactly the dimension of the irreducible representation of the compact group U(<i>n</i>) with highest weight λ − ρ. The source names Harish-Chandra, Acta Math. 116 (1966), as the source; I have not read that paper. The measure normalisation on U(<i>p</i>, <i>q</i>) ('exact in the compact dual measure', according to the header) I did not check.")
        + P("<b>Mijn eigen controles.</b> (1) Voor alle " + str(n_checked) + " dominante gewichten met ingangen 0 tot en met 4 en <i>n</i> = 2, 3, 4 is de Weyl-dimensie gelijk aan het aantal <b>Gelfand-Tsetlin-patronen</b> met bovenste rij Λ (driehoekige schema's van gehele getallen waarvan elke rij de rij erboven &lsquo;verweeft&rsquo;; dit aantal is de dimensie, standaard) en gelijk aan het getal dat de definitie van de bron geeft, met <i>l</i><sub><i>i</i></sub> = 2Λ<sub><i>i</i></sub> + <i>n</i> − 1 − 2<i>i</i>. De tabel geeft acht gevallen.",
            "<b>My own checks.</b> (1) For all " + str(n_checked) + " dominant weights with entries 0 to 4 and <i>n</i> = 2, 3, 4 the Weyl dimension equals the number of <b>Gelfand-Tsetlin patterns</b> with top row Λ (triangular arrays of integers in which each row 'interlaces' the row above; that number is the dimension, standard) and equals the number given by the definition of the source, with <i>l</i><sub><i>i</i></sub> = 2Λ<sub><i>i</i></sub> + <i>n</i> − 1 − 2<i>i</i>. The table gives eight cases.")
        + tab([N("hoogste gewicht Λ", "highest weight Λ"), N("parameter <i>l</i> = 2(Λ+ρ)", "parameter <i>l</i> = 2(Λ+ρ)"), N("<code>weylDimensionPoly</code> = Weyl-dimensie", "<code>weylDimensionPoly</code> = Weyl dimension"), N("aantal GT-patronen", "number of GT patterns")], wt)
        + P("(2) Elk patroon geeft een <b>gewicht</b> (de rijsommen); het aantal patronen per gewicht is de multipliciteit. Voor Λ = (2, 1, 0), dimensie 8, zijn er zeven verschillende gewichten: de zes herschikkingen van (2, 1, 0) met multipliciteit 1 en het gewicht (1, 1, 1) met multipliciteit <b>2</b>. De multipliciteiten zijn onder permutaties van het gewicht onveranderd, zoals de karakterformule van Weyl vraagt. (3) De karakterformule zelf: voor Λ = (3, 1, 0) en <i>x</i> = (2, 3, 5) is de som van <i>x</i><sup>gewicht</sup> over de 15 patronen 1839, het product ∏<sub><i>a</i>&lt;<i>b</i></sub>(<i>x</i><sub><i>a</i></sub> − <i>x</i><sub><i>b</i></sub>) = −6 en det(<i>x</i><sub><i>a</i></sub><sup>Λ<sub><i>b</i></sub>+<i>n</i>−1−<i>b</i></sup>) = −11034 = −6 · 1839; voor Λ = 0 geeft dezelfde determinant het product −6 (de noemerformule). Dat is de vorm van <code>weyl_character_kTypeChar</code> (&lsquo;∏(<i>x</i><sub><i>a</i></sub>−<i>x</i><sub><i>b</i></sub>)·χ<sub>ν</sub>(<i>x</i>) = Σ sgn(<i>w</i>) <i>x</i><sup>(ν+δ)∘<i>w</i></sup>&rsquo;, " + lnk(KM, *locate(KM, "Weyl's character formula for K.")) + ") en van <code>weyl_denominator</code>.",
            "(2) Each pattern gives a <b>weight</b> (the row sums); the number of patterns per weight is the multiplicity. For Λ = (2, 1, 0), dimension 8, there are seven different weights: the six rearrangements of (2, 1, 0) with multiplicity 1 and the weight (1, 1, 1) with multiplicity <b>2</b>. The multiplicities are unchanged under permuting the weight, as Weyl's character formula requires. (3) The character formula itself: for Λ = (3, 1, 0) and <i>x</i> = (2, 3, 5) the sum of <i>x</i><sup>weight</sup> over the 15 patterns is 1839, the product ∏<sub><i>a</i>&lt;<i>b</i></sub>(<i>x</i><sub><i>a</i></sub> − <i>x</i><sub><i>b</i></sub>) = −6 and det(<i>x</i><sub><i>a</i></sub><sup>Λ<sub><i>b</i></sub>+<i>n</i>−1−<i>b</i></sup>) = −11034 = −6 · 1839; for Λ = 0 the same determinant gives the product −6 (the denominator formula). That is the shape of <code>weyl_character_kTypeChar</code> ('∏(<i>x</i><sub><i>a</i></sub>−<i>x</i><sub><i>b</i></sub>)·χ<sub>ν</sub>(<i>x</i>) = Σ sgn(<i>w</i>) <i>x</i><sup>(ν+δ)∘<i>w</i></sup>', " + lnk(KM, *locate(KM, "Weyl's character formula for K.")) + ") and of <code>weyl_denominator</code>.")
        + P("(4) <b>De L²-vorm van de formule</b>, numeriek. Met <i>m</i><sub>Λ</sub>(<i>g</i>) = het product van de leidende minoren van <i>g</i> (voor elke <i>t</i> = 1, …, Λ<sub>1</sub> de leidende minor van grootte <i>k</i><sub><i>t</i></sub> = aantal ingangen van Λ dat minstens <i>t</i> is; die minoren worden vermenigvuldigd) is het gemiddelde van |<i>m</i><sub>Λ</sub>|² over Haar-maat op U(<i>n</i>) gelijk aan 1/dim. Voor U(2) is dat exact, want |<i>g</i><sub>11</sub>|² is gelijkverdeeld op [0, 1] (standaard) en ∫<sub>0</sub><sup>1</sup> <i>s</i><sup><i>a</i></sup> d<i>s</i> = 1/(<i>a</i> + 1). Ik heb het getest met " + str(NS) + " Haar-getrokken matrices per gewicht (Gram-Schmidt van complexe Gauss-vectoren, vast zaad), dus met een Monte-Carlo-fout:",
            "(4) <b>The L² form of the formula</b>, numerically. With <i>m</i><sub>Λ</sub>(<i>g</i>) = the product of the leading minors of <i>g</i> (for each <i>t</i> = 1, …, Λ<sub>1</sub> the leading minor of size <i>k</i><sub><i>t</i></sub> = the number of entries of Λ that are at least <i>t</i>; these minors are multiplied) the mean of |<i>m</i><sub>Λ</sub>|² over Haar measure on U(<i>n</i>) equals 1/dim. For U(2) that is exact, since |<i>g</i><sub>11</sub>|² is uniform on [0, 1] (standard) and ∫<sub>0</sub><sup>1</sup> <i>s</i><sup><i>a</i></sup> d<i>s</i> = 1/(<i>a</i> + 1). I tested it with " + str(NS) + " Haar-drawn matrices per weight (Gram-Schmidt of complex Gaussian vectors, fixed seed), so with a Monte Carlo error:")
        + tab([N("Λ", "Λ"), N("dimensie", "dimension"), "1/dim", N("gemiddelde van |<i>m</i><sub>Λ</sub>|²", "mean of |<i>m</i><sub>Λ</sub>|²"), N("standaardfout", "standard error"), N("afwijking in fouten", "deviation in errors")], mct)
        + P("Alle zes liggen binnen vier standaardfouten (mijn eigen toets; een numerieke controle, geen bewijs). Dat de definitie van <code>weightMinors</code> in de bron hetzelfde product van leidende minoren is, is mijn lezing van zijn docstring (&lsquo;the product over t of the principal minor of g on {i : l<sub>i</sub> ≥ t}&rsquo;, " + lnk(RD, *locate(RD, "The function m_l(g): the product over t ∈ ℤ of the principal minor of g on {i : l_i ≥ t},")) + ").",
            "All six lie within four standard errors (my own test; a numerical check, not a proof). That the definition of <code>weightMinors</code> in the source is the same product of leading minors is my reading of its docstring ('the product over t of the principal minor of g on {i : l<sub>i</sub> ≥ t}', " + lnk(RD, *locate(RD, "The function m_l(g): the product over t ∈ ℤ of the principal minor of g on {i : l_i ≥ t},")) + ").")
        + P("Probeer zelf: kies een gewicht Λ (aflopend, 2 tot 4 getallen van 0 tot 6) en kijk naar de dimensie, het aantal patronen, de gewichten met hun multipliciteit en de getallen van de bron.",
            "Try it yourself: pick a weight Λ (decreasing, 2 to 4 numbers from 0 to 6) and look at the dimension, the number of patterns, the weights with their multiplicity and the numbers of the source.")
        + """<div class="figure"><div class="controls">
<label>Λ <input id="wdlam" type="text" value="2,1,0" style="width:9em" oninput="wd()"></label>
<button onclick="wdSet('2,1,0')">(2,1,0)</button> <button onclick="wdSet('3,1,0')">(3,1,0)</button> <button onclick="wdSet('3,0')">(3,0)</button> <button onclick="wdSet('2,1,1,0')">(2,1,1,0)</button> <button onclick="wdSet('6,4,2,0')">(6,4,2,0)</button></div>
<div id="wdout"></div></div>"""
        + src("Gerekend: de tabel, de hele reeks van " + str(n_checked) + " gewichten, de gewichtsmultipliciteiten, de identiteit bij <i>x</i> = (2, 3, 5), en de Monte-Carlo-tabel (Python, exacte breuken voor alles behalve de laatste). De widget telt dezelfde patronen in JavaScript; ik heb hem met Node tegen dezelfde getallen in Python vergeleken. Bron: " + lnk(RD, 46, 49) + ", " + lnk(SB, 113, 116) + ", " + lnk(FD, 258, 266) + ". Gebruik, bij naam: <code>harish_chandra_degree_and_orbital</code> in " + " en ".join(lnk(r, ln) for r, ln in uses_outside("harish_chandra_degree_and_orbital")) + "; <code>weylDimensionPoly</code> in " + ", ".join(lnk(r, ln) for r, ln in uses_outside("weylDimensionPoly")) + ". Het bewijs van <code>weyl_dimension_formula</code> (een limiet van de karakterformule) en van de Harish-Chandra-stelling (" + str(HC_LEN) + " regels compacte tactiek) heb ik niet gevolgd.",
              "Computed: the table, the whole series of " + str(n_checked) + " weights, the weight multiplicities, the identity at <i>x</i> = (2, 3, 5), and the Monte Carlo table (Python, exact fractions for everything but the last). The widget counts the same patterns in JavaScript; I compared it with Node against the same numbers in Python. Source: " + lnk(RD, 46, 49) + ", " + lnk(SB, 113, 116) + ", " + lnk(FD, 258, 266) + ". Use, by name: <code>harish_chandra_degree_and_orbital</code> in " + " and ".join(lnk(r, ln) for r, ln in uses_outside("harish_chandra_degree_and_orbital")) + "; <code>weylDimensionPoly</code> in " + ", ".join(lnk(r, ln) for r, ln in uses_outside("weylDimensionPoly")) + ". The proof of <code>weyl_dimension_formula</code> (a limit of the character formula) and of the Harish-Chandra statement (" + str(HC_LEN) + " lines of compact tactics) I did not follow."))

    kt = anywhere("exists_kType_multiplicity")
    assert set(kt) == {KM, FD}
    KT_LINE = next(k + 1 for k, x in enumerate(lines_of(FD)) if word("exists_kType_multiplicity").search(x))
    b += subject(5, "De projector: Schur-orthogonaliteit en de kern", "The projector: Schur orthogonality and the kernel",
        P("Eén stap verder: de bron gebruikt de functie <i>e</i><sub>λ</sub>(<i>g</i>) = deg<sub>λ</sub> · conj(ψ<sub>λ</sub>(<i>g</i>)), de <b>kern</b> van de discrete reeks:",
          "One step further: the source uses the function <i>e</i><sub>λ</sub>(<i>g</i>) = deg<sub>λ</sub> · conj(ψ<sub>λ</sub>(<i>g</i>)), the <b>kernel</b> of the discrete series:")
        + pre(RD, 120, 122, "dsKernel")
        + P("Het idee (standaard voor compacte groepen, <i>analogie</i> voor de bron): integreren tegen zo'n kern is een <b>projector</b>. De kop van <code>KernelFixes.lean</code> zegt het zo: &ldquo;" + esc("Discrete series projector on representations: idempotent, fixes highest vectors, positivity, kills other K-types") + "&rdquo; (" + lnk("Lib/DiscreteSeries/Rigidity/KernelFixes.lean", *locate("Lib/DiscreteSeries/Rigidity/KernelFixes.lean", "Discrete series projector on representations: idempotent, fixes highest vectors, positivity, kills other K-types.")) + ").",
            "The idea (standard for compact groups, an <i>analogy</i> for the source): integrating against such a kernel is a <b>projector</b>. The header of <code>KernelFixes.lean</code> puts it like this: &ldquo;" + esc("Discrete series projector on representations: idempotent, fixes highest vectors, positivity, kills other K-types") + "&rdquo; (" + lnk("Lib/DiscreteSeries/Rigidity/KernelFixes.lean", *locate("Lib/DiscreteSeries/Rigidity/KernelFixes.lean", "Discrete series projector on representations: idempotent, fixes highest vectors, positivity, kills other K-types.")) + ").")
        + P("<b>Het kleinste voorbeeld: S<sub>3</sub>.</b> De groep van de zes symmetrieën van een driehoek werkt op het vlak door rotaties en spiegelingen; de matrices zijn orthogonaal. Neem ψ(<i>g</i>) = <i>g</i><sub>11</sub>, de linkerbovenhoek. Dan: (a) het gemiddelde van ψ² over de zes elementen is 1/2, dus de formele graad (de inverse) is 2, de dimensie van het vlak; ook de andere ingangen hebben gemiddelde kwadraat 1/2 (" + dn("%.1f" % other[0]) + ", " + dn("%.1f" % other[1]) + ") en het gemiddelde van <i>g</i><sub>11</sub><i>g</i><sub>22</sub> is " + dn("%.1f" % cross) + ": verschillende ingangen zijn orthogonaal. (b) Met <i>e</i> = 2ψ geldt <i>e</i> ∗ <i>e</i> = <i>e</i>, waar (<i>e</i> ∗ <i>e</i>)(<i>h</i>) = (1/6) Σ<sub><i>g</i></sub> <i>e</i>(<i>g</i>) <i>e</i>(<i>g</i><sup>−1</sup><i>h</i>): <b>idempotent</b>, op alle zes elementen gecontroleerd (tot 10<sup>−12</sup>). (c) De werking van <i>e</i> (het gemiddelde van <i>e</i>(<i>g</i>)·(<i>g</i> werkend)) op de triviale representatie en op de tekenrepresentatie is " + dn("%.1f" % abs(kill_triv)) + ": hij <b>doodt</b> de andere onherleidbare representaties; op het vlak zelf is het de projector op de eerste basisvector (matrix [[1, 0], [0, 0]]).",
            "<b>The smallest example: S<sub>3</sub>.</b> The group of the six symmetries of a triangle acts on the plane by rotations and reflections; the matrices are orthogonal. Take ψ(<i>g</i>) = <i>g</i><sub>11</sub>, the top-left corner. Then: (a) the mean of ψ² over the six elements is 1/2, so the formal degree (the inverse) is 2, the dimension of the plane; the other entries also have mean square 1/2 (" + dn("%.1f" % other[0]) + ", " + dn("%.1f" % other[1]) + ") and the mean of <i>g</i><sub>11</sub><i>g</i><sub>22</sub> is " + dn("%.1f" % cross) + ": different entries are orthogonal. (b) With <i>e</i> = 2ψ one has <i>e</i> ∗ <i>e</i> = <i>e</i>, where (<i>e</i> ∗ <i>e</i>)(<i>h</i>) = (1/6) Σ<sub><i>g</i></sub> <i>e</i>(<i>g</i>) <i>e</i>(<i>g</i><sup>−1</sup><i>h</i>): <b>idempotent</b>, checked on all six elements (to 10<sup>−12</sup>). (c) The action of <i>e</i> (the mean of <i>e</i>(<i>g</i>) times the action of <i>g</i>) on the trivial representation and on the sign representation is " + dn("%.1f" % abs(kill_triv)) + ": it <b>kills</b> the other irreducible representations; on the plane itself it is the projector onto the first basis vector (matrix [[1, 0], [0, 0]]).")
        + P("De bron doet dit niet voor een eindige groep maar voor U(<i>p</i>, <i>q</i>), waar de integraal over een niet-compacte groep gaat; daarom is er werk nodig. Twee uitspraken laten de vorm zien. De eerste (<code>exists_kType_multiplicity</code>) telt hoe vaak een K-type (een onherleidbare representatie van de compacte deelgroep <i>K</i> = U(<i>p</i>) × U(<i>q</i>)) in de discrete reeks voorkomt:",
            "The source does not do this for a finite group but for U(<i>p</i>, <i>q</i>), where the integral is over a non-compact group; that is why work is needed. Two statements show the shape. The first (<code>exists_kType_multiplicity</code>) counts how often a K-type (an irreducible representation of the compact subgroup <i>K</i> = U(<i>p</i>) × U(<i>q</i>)) occurs in the discrete series:")
        + pre(KM, 125, 127, "Multiplicity of a K-type")
        + P("In woorden (mijn lezing): voor een parameter met grote kloof is de integraal van χ̄<sub>ν</sub>ψ<sub>λ</sub> (geconjugeerd en gemiddeld over <i>K</i>) integreerbaar, en deg<sub>λ</sub> maal zijn integraal is een <b>natuurlijk getal</b> <i>m</i>: de multipliciteit van het K-type ν. Voor het laagste K-type Λ is <i>m</i> = 1 (het laagste K-type komt één keer voor) en <i>m</i> ≠ 0 dwingt ν − Λ in een kegel (<code>rootCone</code>). In mijn S<sub>3</sub>-speelgoed is er maar één groep en geen K, dus ik kan alleen de &lsquo;gehele&rsquo; kant laten zien: deg · ∫ is een geheel getal omdat het een dimensie is. Ik heb deze uitspraak <b>niet</b> gevolgd (het bewijs is " + str(KM_LEN) + " regels). Bij naam gevonden in andere bestanden: alleen " + lnk(FD, KT_LINE) + " (in dezelfde map), nergens buiten <code>Lib/DiscreteSeries</code>.",
            "In words (my reading): for a parameter with a large gap the integral of χ̄<sub>ν</sub>ψ<sub>λ</sub> (conjugated and averaged over <i>K</i>) is integrable, and deg<sub>λ</sub> times its integral is a <b>natural number</b> <i>m</i>: the multiplicity of the K-type ν. For the lowest K-type Λ one has <i>m</i> = 1 (the lowest K-type occurs once) and <i>m</i> ≠ 0 forces ν − Λ into a cone (<code>rootCone</code>). In my S<sub>3</sub> toy there is only one group and no K, so I can only show the 'integer' side: deg · ∫ is an integer because it is a dimension. I did <b>not</b> follow this statement (the proof is " + str(KM_LEN) + " lines). Found by name in other files: only " + lnk(FD, KT_LINE) + " (in the same folder), nowhere outside <code>Lib/DiscreteSeries</code>.")
        + P("De tweede is de kop van <code>CircleMean.lean</code>, de map <code>CuspKernel</code>:",
            "The second is the header of <code>CircleMean.lean</code>, folder <code>CuspKernel</code>:")
        + pre(CM, 3, 9, "coefficients of integrable discrete series are cusp")
        + P("&lsquo;Cusp form&rsquo; in dit citaat is de <b>spitsvorm</b> van de modulaire vormen in <a href=\"p4-1.html\">P4.1</a>, in de taal van groepen: een functie waarvan alle constante termen (de integralen over de unipotente stralende groep) verdwijnen. De bewering is dus: een matrixcoëfficiënt van een <i>integreerbare</i> discrete reeks (|ψ| is integreerbaar, niet alleen |ψ|²) is cuspidaal. Dat is wat de reële kant van een thetalift moet zijn om met de rijen van het bewijs (spitsvormen op een indefiniete groep, <a href=\"l3-5.html\">3.5</a>) te kunnen worden gepaard. Het hele bewijs (de bestanden <code>CircleMean</code>, <code>BumpConvolution</code>, <code>BesselSchurBound</code>, <code>SchurOrthogonality</code>, samen " + str(sum(nlines("Lib/DiscreteSeries/CuspKernel/%s.lean" % x) for x in ["CircleMean", "BumpConvolution", "BesselSchurBound", "SchurOrthogonality"])) + " regels) heb ik niet gevolgd; ik heb alleen de kop gelezen. Of &lsquo;spitsvorm&rsquo; hier in precies de zin van P4.1 bedoeld wordt, is mijn koppeling.",
            "'Cusp form' in this quote is the <b>cusp form</b> of the modular forms in <a href=\"p4-1.html\">P4.1</a>, in the language of groups: a function whose constant terms (the integrals over the unipotent radical) all vanish. So the claim is: a matrix coefficient of an <i>integrable</i> discrete series (|ψ| is integrable, not just |ψ|²) is cuspidal. That is what the real side of a theta lift must be to be paired with the rows of the proof (cusp forms on an indefinite group, <a href=\"l3-5.html\">3.5</a>). I did not follow the whole proof (the files <code>CircleMean</code>, <code>BumpConvolution</code>, <code>BesselSchurBound</code>, <code>SchurOrthogonality</code>, " + str(sum(nlines("Lib/DiscreteSeries/CuspKernel/%s.lean" % x) for x in ["CircleMean", "BumpConvolution", "BesselSchurBound", "SchurOrthogonality"])) + " lines together); I only read the header. Whether 'cusp form' here is meant in exactly the sense of P4.1 is my own link.")
        + P("<b>Waar dit in het bewijs zit.</b> Dit is de basis voor les 10.6: de vijf bestanden daar gebruiken de formele graad (<code>deg_eq : B.deg = weylDimensionPoly l</code>) en de functie ψ<sub>λ</sub> om Bessel-functies te maken die op een punt groot zijn. Het spoor van die bestanden naar de stellingen A, B en C wordt in les 10.6 bij naam gevolgd; deze map zelf is vanuit alle drie bereikbaar via imports (alle " + str(tot_files) + " bestanden worden bereikt vanaf <code>New.Main</code>), wat weinig zegt. Eerder: de thetaliften in <a href=\"l9-1.html\">9.1</a>, de telling van <a href=\"l9-5.html\">9.5</a> en de bestanden onder <code>New</code> van <a href=\"l9-6.html\">9.6</a>.",
            "<b>Where this sits in the proof.</b> This is the basis for lesson 10.6: the five files there use the formal degree (<code>deg_eq : B.deg = weylDimensionPoly l</code>) and the function ψ<sub>λ</sub> to make Bessel functions that are large at a point. The trail of those files to theorems A, B and C is followed by name in lesson 10.6; this folder itself is reachable from all three via imports (all " + str(tot_files) + " files are reached from <code>New.Main</code>), which says little. Earlier: the theta lifts of <a href=\"l9-1.html\">9.1</a>, the counting of <a href=\"l9-5.html\">9.5</a> and the files under <code>New</code> of <a href=\"l9-6.html\">9.6</a>.")
        + src("Zelf gerekend: de S<sub>3</sub>-controles (floats, tot 10<sup>−12</sup>). Standaard en door mij niet nagerekend: Schur-orthogonaliteit voor U(<i>n</i>), dat de matrixcoëfficiënt van het hoogste gewicht <i>m</i><sub>Λ</sub> is, en alles wat over &lsquo;K-types&rsquo; en de kegel gaat. Wat ik niet gevolgd heb: alle bewijzen in <code>Character</code> en <code>CuspKernel</code>, en de negen andere mappen op de koppen na. Ook de artikelen die de koppen noemen (Harish-Chandra, Knapp, Godement, Wallach, Barnes, Valette) heb ik niet gelezen.",
              "Computed by me: the S<sub>3</sub> checks (floats, to 10<sup>−12</sup>). Standard and not recomputed by me: Schur orthogonality for U(<i>n</i>), that the matrix coefficient of the highest weight is <i>m</i><sub>Λ</sub>, and everything about 'K-types' and the cone. What I did not follow: all proofs in <code>Character</code> and <code>CuspKernel</code>, and the other five folders beyond the headers. I also did not read the papers the headers name (Harish-Chandra, Knapp, Godement, Wallach, Barnes, Valette)."))

    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Hoeveel inverteerbare 2 × 2 matrices over 𝔽<sub>3</sub> hebben alle leidende minoren (de ingang linksboven en de determinant) ongelijk aan 0?", "How many invertible 2 × 2 matrices over 𝔽<sub>3</sub> have all leading minors (the top-left entry and the determinant) non-zero?", "a",
         [("36 (= 3<sup>2</sup> · 2<sup>2</sup>), van de 48", "36 (= 3<sup>2</sup> · 2<sup>2</sup>), out of 48"), ("48, alle", "48, all of them"), ("24", "24")]),
        ("Hoe is de formele graad deg<sub>λ</sub> in de bron gedefinieerd?", "How is the formal degree deg<sub>λ</sub> defined in the source?", "b",
         [("als het aantal K-types in de discrete reeks", "as the number of K-types in the discrete series"), ("als de inverse van de integraal van |ψ<sub>λ</sub>|² over de compacte groep U(diag ε)", "as the inverse of the integral of |ψ<sub>λ</sub>|² over the compact group U(diag ε)"), ("als de dimensie van L²(<i>G</i>)", "as the dimension of L²(<i>G</i>)")]),
        ("Wat is de dimensie van de onherleidbare representatie van U(3) met hoogste gewicht (2, 1, 0)?", "What is the dimension of the irreducible representation of U(3) with highest weight (2, 1, 0)?", "c",
         [("6", "6"), ("15", "15"), ("8", "8")])]))

    js = r"""function wdParse(s){return s.split(/[ ,;]+/).filter(function(x){return x.length>0;}).map(function(x){return parseInt(x,10);});}
function wdDim(lam){var n=lam.length,num=1,den=1,i,j;for(i=0;i<n;i++)for(j=i+1;j<n;j++){num*=(lam[i]-lam[j]+j-i);den*=(j-i);}return num/den;}
function wdSrc(lam){var n=lam.length,l=[],i,j,num=1,den=1,k;for(i=0;i<n;i++)l.push(2*lam[i]+n-1-2*i);
for(i=0;i<n;i++)for(j=0;j<n;j++)if(l[j]<l[i])num*=(l[i]-l[j]);num=num/Math.pow(2,(n*(n-1))/2);
for(k=0;k<n;k++){var f=1,t;for(t=2;t<=k;t++)f*=t;den*=f;}return {l:l,val:num/den};}
function wdGT(lam){var n=lam.length,counts={},total=0;
function rec(row,rs){var len,i,j,idx,next,k,w,key,cur,prev;
if(row.length===1){var s=rs.slice();s.push(row[0]);w=[];for(k=1;k<=n;k++){cur=s[n-k];prev=(k===1)?0:s[n-k+1];w.push(cur-prev);}
key=w.join(',');counts[key]=(counts[key]||0)+1;total++;return;}
len=row.length-1;next=[];for(i=0;i<len;i++)next.push(row[i+1]);
(function go(pos){var sm,v;if(pos===len){sm=0;for(v=0;v<len;v++)sm+=next[v];rec(next.slice(),rs.concat([sm]));return;}
for(v=row[pos+1];v<=row[pos];v++){next[pos]=v;go(pos+1);}})(0);}
var top=0,q;for(q=0;q<n;q++)top+=lam[q];rec(lam.slice(),[top]);return {counts:counts,total:total};}
function wdSet(s){document.getElementById('wdlam').value=s;wd();}
function wdCompute(lam){var r=wdGT(lam),keys=Object.keys(r.counts),mx=0,i,sym=true,byS={};
for(i=0;i<keys.length;i++){var c=r.counts[keys[i]];if(c>mx)mx=c;var sk=keys[i].split(',').map(Number).sort(function(a,b){return a-b;}).join(',');
if(byS[sk]===undefined)byS[sk]=c;else if(byS[sk]!==c)sym=false;}
return {dim:wdDim(lam),src:wdSrc(lam),gt:r.total,distinct:keys.length,max:mx,sym:sym,counts:r.counts};}
function wd(){var out=document.getElementById('wdout'),lam=wdParse(document.getElementById('wdlam').value),i,ok=true;
function B(a,b){return '<span class="nl">'+a+'</span><span class="en">'+b+'</span>';}
if(lam.length<2||lam.length>4)ok=false;for(i=0;i<lam.length;i++){if(isNaN(lam[i])||lam[i]<0||lam[i]>6)ok=false;if(i>0&&lam[i]>lam[i-1])ok=false;}
if(!ok){out.innerHTML='<p class="caption">'+B('Geef 2 tot 4 gehele getallen van 0 tot 6, aflopend (bijvoorbeeld 2,1,0).','Give 2 to 4 integers from 0 to 6, decreasing (for example 2,1,0).')+'</p>';return;}
var r=wdCompute(lam),h='<table class="nice">';
h+='<tr><td>'+B('dimensie (formule van Weyl)','dimension (Weyl formula)')+'</td><td><b>'+r.dim+'</b></td></tr>';
h+='<tr><td>'+B('parameter l = 2(\u039b+\u03c1)','parameter l = 2(\u039b+\u03c1)')+'</td><td>('+r.src.l.join(', ')+')</td></tr>';
h+='<tr><td>'+B('weylDimensionPoly van de bron','weylDimensionPoly of the source')+'</td><td><b>'+r.src.val+'</b></td></tr>';
h+='<tr><td>'+B('aantal Gelfand-Tsetlin-patronen','number of Gelfand-Tsetlin patterns')+'</td><td><b>'+r.gt+'</b></td></tr>';
h+='<tr><td>'+B('aantal verschillende gewichten, grootste multipliciteit','number of different weights, largest multiplicity')+'</td><td>'+r.distinct+', '+r.max+'</td></tr>';
h+='<tr><td>'+B('multipliciteit gelijk onder permutaties van het gewicht','multiplicity equal under permuting the weight')+'</td><td>'+(r.sym?B('ja','yes'):B('nee','no'))+'</td></tr></table>';
var keys=Object.keys(r.counts).sort().reverse();
if(keys.length<=40){h+='<table class="nice"><tr><th>'+B('gewicht','weight')+'</th><th>'+B('multipliciteit','multiplicity')+'</th></tr>';
for(i=0;i<keys.length;i++)h+='<tr><td>('+keys[i].split(',').join(', ')+')</td><td>'+r.counts[keys[i]]+'</td></tr>';h+='</table>';}
else h+='<p class="caption">'+B('Meer dan 40 gewichten: de lijst laat ik weg.','More than 40 weights: I leave out the list.')+'</p>';
h+='<p class="caption">'+((r.dim===r.gt&&r.src.val===r.dim)?B('De drie getallen zijn gelijk.','The three numbers agree.'):B('Let op: de getallen verschillen.','Note: the numbers differ.'))+'</p>';
out.innerHTML=h;}
document.addEventListener('DOMContentLoaded',wd);"""

    L["l10-5"] = page("10.5", "l10-4.html", "l10-6.html",
        ("Discrete reeks op unitaire groepen", "Discrete series on unitary groups"),
        ("Wat de map Lib/DiscreteSeries bevat (50 bestanden, ruim 6000 regels) en vijf kleine rekenvoorbeelden die laten zien wat de grote uitspraken betekenen: de grote Bruhat-cel, de Jacobiaan van de coördinaten, de dimensie van Weyl als formele graad, en de projector van Schur.",
         "What the folder Lib/DiscreteSeries contains (50 files, over 6000 lines) and small worked examples that show what the big statements mean: the big Bruhat cell, the Jacobian of the coordinates, Weyl's dimension as formal degree, and Schur's projector."),
        b, js,
        status=status("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Het bewijs waar dit bij hoort is een door Lean gecontroleerd beweerd bewijs, niet door referenten beoordeeld. Deze les is door AI geschreven op niveau C: alleen het idee. De wiskunde is standaard en diep; ik heb haar niet zelf bewezen. Ik heb van de bestanden de koppen en de uitspraken gelezen, van de vier mappen Bruhat, Bessel, Character en CuspKernel; van de andere vijf mappen alleen de kop van één of twee bestanden. Geen enkel bewijs in de 50 bestanden heb ik gevolgd, en de artikelen en boeken die de koppen noemen heb ik niet gelezen. De getallen in de tabellen zijn door mij nagerekend; de Lean-regels zijn letterlijk geknipt, hun uitleg is mijn lezing, en de widget is met Node tegen Python vergeleken.",
                      "Not a proof of the Riemann hypothesis, and not checked by a human. The proof this belongs to is a Lean-checked claimed proof, not refereed. This lesson was written by AI at level C: the idea only. The mathematics is standard and deep; I did not prove it myself. Of the files I read the headers and the statements, in the four folders Bruhat, Bessel, Character and CuspKernel; of the other five folders only the header of one or two files. I followed no proof in the 50 files, and I did not read the papers and books the headers name. The numbers in the tables I recomputed myself; the Lean lines are quoted verbatim, their explanation is my reading, and the widget was compared with Node against Python."))

    # ================================================================== 10.6
    b = ""
    imp_rows = []
    for rel in new5:
        m = modname(rel)
        imps = sorted(x for x in REV.get(m, ()))
        imp_rows.append((rel, imps))
    # direct importers, asserted
    imp_of = {rel: imps for rel, imps in imp_rows}
    assert imp_of[BE] == ["New.Filling.PoincareSeries", "New.RealPlace.BesselCut"]
    assert imp_of[GS] == ["New.DiscreteSeries.TwoFactorSetup"] and imp_of[ME] == ["New.DiscreteSeries.GaussianShape"]
    assert imp_of[RL] == ["New.Exchange.SteepParameters"]
    assert imp_of[TF] == ["New.DiscreteSeries.BesselExistence", "New.DiscreteSeries.RestrictionLemma"]
    reach_sets = {"New.Main": reach_main, "New.Endgame.ShortAndEnough": reach("New.Endgame.ShortAndEnough"),
                  "New.Seesaw.SeesawTheorem": reach("New.Seesaw.SeesawTheorem"), "New.Endgame.LongForms": reach("New.Endgame.LongForms")}
    for k, v in reach_sets.items():
        assert all(modname(r) in v for r in new5), k                          # each of the five is reachable from each top file
    n_main = len(reach_main)
    assert n_main == 793 and len(IMP) == 794
    others = sorted(set(IMP) - reach_main)
    assert len(others) == 1, others

    KQ = locate(GS, "let q := gapWeightedNormSq")[0]
    hdr_title = hq(RL, "Discrete series coefficients near 1 and explicitly large Bessel functions")
    frows = []
    heads = {
        ME: hq(ME, "Second-order expansion of log principal minors near 1 with absolute error constants."),
        GS: hq(GS, "Near 1 the coefficient is explicit phase times real factor, uniform error."),
        TF: hq(TF, "Steep parameters, phase cancellation; integrand is large only near diagonal U(X)."),
        RL: hq(RL, "Period of deep-level Poincaré series equals main term up to explicit error."),
        BE: hq(BE, "A discrete series Bessel function explicitly large at a point where phases cancel."),
    }
    for rel in [ME, GS, TF, RL, BE]:
        mi = [x.replace("New.", "").replace("DiscreteSeries.", "DS.") for x in imp_of[rel]]
        frows.append([lnk(rel), str(nlines(rel)), heads[rel], ", ".join("<code>%s</code>" % x for x in mi)])
    b += subject(1, "Vijf bestanden, 824 regels", "Five files, 824 lines",
        P("Deze les leest de map <code>New/DiscreteSeries</code>: vijf bestanden, " + str(sum(new5_lines)) + " regels. Anders dan de map <code>Lib/DiscreteSeries</code> van les 10.5 (die zich &lsquo;known result&rsquo; noemt) is dit de bovenbouw: de koppen noemen de map &ldquo;" + esc("Discrete series coefficients near 1 and explicitly large Bessel functions") + "&rdquo; (" + lnk(RL, *locate(RL, "Discrete series coefficients near 1 and explicitly large Bessel functions")) + "). De titel van de map is het verhaal: <b>dicht bij 1</b> (de eenheid van de groep) is een matrixcoëfficiënt van een discrete reeks expliciet te beschrijven als een fase maal een reële factor; daaruit volgen, met de methode van Laplace, <b>Bessel-functies</b> en <b>restrictieperioden</b> die op een punt van gecontroleerde grootte expliciet groot zijn. Wat dat ‘nodig’ maakt, zie sectie 5.",
          "This lesson reads the folder <code>New/DiscreteSeries</code>: five files, " + str(sum(new5_lines)) + " lines. Unlike the folder <code>Lib/DiscreteSeries</code> of lesson 10.5 (which calls itself 'known result') this is the upper structure: the headers call the folder &ldquo;" + esc("Discrete series coefficients near 1 and explicitly large Bessel functions") + "&rdquo; (" + lnk(RL, *locate(RL, "Discrete series coefficients near 1 and explicitly large Bessel functions")) + "). The title of the folder is the story: <b>near 1</b> (the identity of the group) a matrix coefficient of a discrete series can be described explicitly as a phase times a real factor; from that follow, with Laplace's method, <b>Bessel functions</b> and <b>restriction periods</b> that are explicitly large at a point of controlled size. What makes that 'needed' is in section 5.")
        + tab([N("bestand", "file"), N("regels", "lines"), N("&lsquo;This file:&rsquo; (letterlijk)", "'This file:' (verbatim)"), N("direct geïmporteerd door", "directly imported by")], frows)
        + P("De importen binnen de map vormen een lijn: <code>MinorExpansion</code> › <code>GaussianShape</code> › <code>TwoFactorSetup</code> › {<code>RestrictionLemma</code>, <code>BesselExistence</code>}, waar › betekent &lsquo;wordt geïmporteerd door&rsquo;. Buiten de map importeert alleen <code>New.Filling.PoincareSeries</code> en <code>New.RealPlace.BesselCut</code> het bestand <code>BesselExistence</code>, en alleen <code>New.Exchange.SteepParameters</code> het bestand <code>RestrictionLemma</code> (mijn regex over alle " + str(len(IMP)) + " bestanden). De drie andere bestanden worden buiten de map nergens rechtstreeks geïmporteerd. Alle vijf zijn wel bereikbaar vanuit <code>New.Main</code>, en ook vanuit <code>ShortAndEnough</code>, <code>SeesawTheorem</code> en <code>LongForms</code>; maar <code>New.Main</code> bereikt " + str(n_main) + " van de " + str(len(IMP)) + " bestanden, dus <b>bereikbaarheid via imports zegt hier niets</b>. Het bewijs dat een lemma echt gebruikt wordt, is dat zijn naam in de tekst van een ander lemma staat; dat volg ik in sectie 5.",
            "The imports inside the folder form a line: <code>MinorExpansion</code> › <code>GaussianShape</code> › <code>TwoFactorSetup</code> › {<code>RestrictionLemma</code>, <code>BesselExistence</code>}, where › means 'is imported by'. Outside the folder only <code>New.Filling.PoincareSeries</code> and <code>New.RealPlace.BesselCut</code> import the file <code>BesselExistence</code>, and only <code>New.Exchange.SteepParameters</code> the file <code>RestrictionLemma</code> (my regex over all " + str(len(IMP)) + " files). The three other files are imported directly nowhere outside the folder. All five are reachable from <code>New.Main</code>, and also from <code>ShortAndEnough</code>, <code>SeesawTheorem</code> and <code>LongForms</code>; but <code>New.Main</code> reaches " + str(n_main) + " of the " + str(len(IMP)) + " files, so <b>reachability through imports says nothing here</b>. The evidence that a lemma is really used is that its name occurs in the text of another lemma; I follow that in section 5.")
        + src("Zelf gedaan: de importgraaf (regex op <code>import</code>-regels, alle " + str(len(IMP)) + " bestanden), de regels en de bereikbaarheid. De ‘This file’-zinnen zijn letterlijk uit de koppen. Dit is een tekstzoektocht, geen Lean-analyse.",
              "Done by me: the import graph (regex on <code>import</code> lines, all " + str(len(IMP)) + " files), the lines and the reachability. The 'This file' sentences are verbatim from the headers. This is a text search, not a Lean analysis."))

    gtab = []
    for a, row in gauss_rows:
        gtab.append([str(a)] + [dn("%.4f" % r) for r in row])
    b += subject(2, "Dicht bij 1: een fase maal een reële factor", "Near 1: a phase times a real factor",
        P("De kop van <code>RestrictionLemma.lean</code> zegt waar het om gaat: &ldquo;" + esc("Near 1 a discrete series coefficient of U(p,q) is an explicit phase times a real factor in [0,1], with uniform error") + "&rdquo; (" + lnk(RL, *locate(RL, "Near 1 a discrete series coefficient of U(p,q) is an explicit phase times a real factor in [0,1], with uniform error")) + "). De uitspraak zelf staat in <code>GaussianShape.lean</code>:",
          "The header of <code>RestrictionLemma.lean</code> says what it is about: &ldquo;" + esc("Near 1 a discrete series coefficient of U(p,q) is an explicit phase times a real factor in [0,1], with uniform error") + "&rdquo; (" + lnk(RL, *locate(RL, "Near 1 a discrete series coefficient of U(p,q) is an explicit phase times a real factor in [0,1], with uniform error")) + "). The statement itself is in <code>GaussianShape.lean</code>:")
        + pre(GS, 43, 47, "Gaussian shape")
        + P("Mijn lezing, stuk voor stuk: <i>g</i> ligt dicht bij 1 (‖<i>g</i> − 1‖ ≤ δ, met δ zo klein dat 10¹²δ<i>T</i> ≤ 1); log <i>g</i> is de logaritme (de reeks log(1 + <i>X</i>) met <i>X</i> = <i>g</i> − 1); Λ is het laagste K-type uit les 10.5; de <b>fase</b> is exp tr(diag(Λ) log <i>g</i>), een complex getal van modulus 1 (mijn lezing: log <i>g</i> ligt in de Lie-algebra van U(<i>p</i>, <i>q</i>) en daar zijn de diagonaalingangen zuiver imaginair); en ψ<sub>λ</sub>(<i>g</i>) deelt door die fase is een getal dat op een <b>reële factor</b> κ ∈ [0, 1] na minder dan κ/10 + e<sup>−100<i>T</i></sup> verschilt. Hoe κ er precies uitziet staat in het bewijs: op regel " + str(KQ) + " definieert het bestand <code>q := gapWeightedNormSq (-paramAddRho l) (g - 1) / 4</code> en neemt κ = e<sup>−<i>q</i></sup>, een Gauss-functie in de ingangen van <i>g</i> − 1 (zie de definitie van <code>gapWeightedNormSq</code> hieronder).",
            "My reading, piece by piece: <i>g</i> is close to 1 (‖<i>g</i> − 1‖ ≤ δ, with δ so small that 10¹²δ<i>T</i> ≤ 1); log <i>g</i> is the logarithm (the series log(1 + <i>X</i>) with <i>X</i> = <i>g</i> − 1); Λ is the lowest K-type of lesson 10.5; the <b>phase</b> is exp tr(diag(Λ) log <i>g</i>), a complex number of modulus 1 (my reading: log <i>g</i> lies in the Lie algebra of U(<i>p</i>, <i>q</i>) and there the diagonal entries are purely imaginary); and ψ<sub>λ</sub>(<i>g</i>) divided by that phase differs from a <b>real factor</b> κ ∈ [0, 1] by less than κ/10 + e<sup>−100<i>T</i></sup>. What κ looks like exactly is in the proof: on line " + str(KQ) + " the file defines <code>q := gapWeightedNormSq (-paramAddRho l) (g - 1) / 4</code> and takes κ = e<sup>−<i>q</i></sup>, a Gaussian in the entries of <i>g</i> − 1 (see the definition of <code>gapWeightedNormSq</code> below).")
        + P("Het bewijs gebruikt een tweede-orde-ontwikkeling uit het bestand <code>MinorExpansion.lean</code>, over de determinant van 1 + <i>P X</i> voor een orthogonale projector <i>P</i>:",
            "The proof uses a second-order expansion from the file <code>MinorExpansion.lean</code>, about the determinant of 1 + <i>P X</i> for an orthogonal projection <i>P</i>:")
        + pre(ME, 15, 17, "det(1+PX) = exp")
        + P("In woorden (mijn lezing): de determinant van een kleine verstoring van een hoofdminor is e tot de macht van een lineaire term (tr(<i>Q</i> · log(1 + <i>X</i>))) min een kwadratische term (¼ tr <i>Y</i>²) plus een rest van hooguit 100δ<i>c</i>², met expliciete constanten. De &lsquo;minor&rsquo; is een hoofdminor van <i>g</i> (zo is <i>m</i><sub>Λ</sub> in 10.5 gemaakt); de <b>lineaire term</b> levert de fase, de <b>kwadratische term</b> de Gauss-functie. Het bewijs gebruikt een interval-integraal over een parameter <i>s</i> (de namen <code>intervalIntegral</code> en <code>trace_mul_logOneAdd</code> staan in de tekst); ik heb het niet gevolgd.",
            "In words (my reading): the determinant of a small perturbation of a principal minor is e to the power of a linear term (tr(<i>Q</i> · log(1 + <i>X</i>))) minus a quadratic term (¼ tr <i>Y</i>²) plus a remainder of at most 100δ<i>c</i>², with explicit constants. The 'minor' is a principal minor of <i>g</i> (that is how <i>m</i><sub>Λ</sub> was made in 10.5); the <b>linear term</b> gives the phase, the <b>quadratic term</b> the Gaussian. The proof uses an interval integral over a parameter <i>s</i> (the names <code>intervalIntegral</code> and <code>trace_mul_logOneAdd</code> occur in the text); I did not follow it.")
        + P("<b>Het speelgoed (het compacte schaduwbeeld).</b> Voor het compacte geval kan ik de reële factor in het klein laten zien. Neem U(2) en Λ = (<i>a</i>, 0): dan is <i>m</i><sub>Λ</sub>(<i>g</i>) = <i>g</i><sub>11</sub><sup><i>a</i></sup>, en voor <i>g</i> = [[cos θ, −sin θ], [sin θ, cos θ]] is |<i>m</i><sub>Λ</sub>|² = cos<sup>2<i>a</i></sup> θ. De bron bewijst voor elke unitaire <i>k</i> (in <code>GaussianShape.lean</code>) een bovengrens: <code>norm_weightMinors_sq_le_exp</code>, ‖<i>m</i><sub>Λ</sub>(<i>k</i>)‖² ≤ exp(−gapWeightedNormSq(Λ, <i>k</i>)/2), met gapWeightedNormSq(<i>w</i>, <i>X</i>) = Σ |<i>w</i><sub><i>i</i></sub> − <i>w</i><sub><i>j</i></sub>| · |<i>X</i><sub><i>ij</i></sub>|². Hier is dat: cos<sup>2<i>a</i></sup> θ ≤ exp(−<i>a</i> sin² θ), want de som is <i>a</i>(|<i>k</i><sub>12</sub>|² + |<i>k</i><sub>21</sub>|²) = 2<i>a</i> sin² θ. Dat is eenvoudig na te rekenen (cos² θ = 1 − sin² θ ≤ e<sup>−sin² θ</sup>) en ik heb het op een rooster van 158 hoeken voor negen waarden van <i>a</i> gecontroleerd. De Gauss-vorm op schaal 1/√<i>a</i>: cos<sup>2<i>a</i></sup> θ / e<sup>−<i>a</i>θ²</sup> met θ = <i>t</i>/√<i>a</i>:",
            "<b>The toy (the compact shadow).</b> For the compact case I can show the real factor in miniature. Take U(2) and Λ = (<i>a</i>, 0): then <i>m</i><sub>Λ</sub>(<i>g</i>) = <i>g</i><sub>11</sub><sup><i>a</i></sup>, and for <i>g</i> = [[cos θ, −sin θ], [sin θ, cos θ]] one has |<i>m</i><sub>Λ</sub>|² = cos<sup>2<i>a</i></sup> θ. The source proves for every unitary <i>k</i> (in <code>GaussianShape.lean</code>) an upper bound: <code>norm_weightMinors_sq_le_exp</code>, ‖<i>m</i><sub>Λ</sub>(<i>k</i>)‖² ≤ exp(−gapWeightedNormSq(Λ, <i>k</i>)/2), with gapWeightedNormSq(<i>w</i>, <i>X</i>) = Σ |<i>w</i><sub><i>i</i></sub> − <i>w</i><sub><i>j</i></sub>| · |<i>X</i><sub><i>ij</i></sub>|². Here that is: cos<sup>2<i>a</i></sup> θ ≤ exp(−<i>a</i> sin² θ), since the sum is <i>a</i>(|<i>k</i><sub>12</sub>|² + |<i>k</i><sub>21</sub>|²) = 2<i>a</i> sin² θ. That is easy to verify by hand (cos² θ = 1 − sin² θ ≤ e<sup>−sin² θ</sup>) and I checked it on a grid of 158 angles for nine values of <i>a</i>. The Gaussian shape at scale 1/√<i>a</i>: cos<sup>2<i>a</i></sup> θ / e<sup>−<i>a</i>θ²</sup> with θ = <i>t</i>/√<i>a</i>:")
        + pre(GS, 15, 16, "gapWeightedNormSq")
        + pre(GS, 27, 28, "norm_weightMinors_sq_le_exp")
        + tab([N("<i>a</i>", "<i>a</i>"), N("<i>t</i> = 0,5", "<i>t</i> = 0.5"), "<i>t</i> = 1", "<i>t</i> = 2", "<i>t</i> = 3"], gtab)
        + P("Bij vaste <i>t</i> gaat de verhouding naar 1 als <i>a</i> groeit (bij <i>a</i> = 10 000 en <i>t</i> = 0,5 is hij op vijf cijfers 1): de reële factor is op schaal 1/√<i>a</i> een Gauss-functie. Dit is het compacte schaduwbeeld van wat de bron voor U(<i>p</i>, <i>q</i>) bewijst; de bron heeft het over een discrete-reeks-coëfficiënt, een fase en een fout, niets daarvan zit in dit speelgoed. Probeer zelf:",
            "At fixed <i>t</i> the ratio goes to 1 as <i>a</i> grows (at <i>a</i> = 10,000 and <i>t</i> = 0.5 it is 1 to five digits): on scale 1/√<i>a</i> the real factor is a Gaussian. This is the compact shadow of what the source proves for U(<i>p</i>, <i>q</i>); the source is about a discrete series coefficient, a phase and an error, none of which is in this toy. Try it yourself:")
        + """<div class="figure"><div class="controls">
<label>a <select id="gsa" onchange="gsw()"><option>4</option><option>10</option><option selected>40</option><option>100</option><option>400</option><option>1000</option><option>10000</option></select></label>
<label>θ <input id="gst" type="number" value="0.1" min="0" max="1.5" step="0.01" style="width:5em" oninput="gsw()"></label></div>
<div id="gsout"></div></div>"""
        + src("Gerekend: de ongelijkheid op een rooster (158 hoeken, negen waarden van <i>a</i>), de verhoudingstabel, en de getallen in de widget (met Node tegen Python vergeleken). Bron: " + lnk(GS, 15, 16) + ", " + lnk(GS, 27, 28) + ", " + lnk(GS, 43, 47) + ", " + lnk(ME, 15, 17) + ". Dat de reële factor κ = e<sup>−<i>q</i></sup> is (regel " + str(KQ) + ") is mijn lezing van het bewijs; de bewijzen heb ik niet gevolgd. De ontwikkeling van de determinant en de keuze van de constanten (10¹², 100) heb ik niet nagerekend.",
              "Computed: the inequality on a grid (158 angles, nine values of <i>a</i>), the ratio table, and the numbers in the widget (compared with Node against Python). Source: " + lnk(GS, 15, 16) + ", " + lnk(GS, 27, 28) + ", " + lnk(GS, 43, 47) + ", " + lnk(ME, 15, 17) + ". That the real factor is κ = e<sup>−<i>q</i></sup> (line " + str(KQ) + ") is my reading of the proof; I did not follow the proofs. The expansion of the determinant and the choice of constants (10¹², 100) I did not verify."))

    wtab = [[str(a), dn("%.4f" % (ex / math.pi)), dn("%.5f" % r)] for (a, ex, r) in wal_rows]
    ptab = [[str(c), dn("%.5f" % v), dn("%.5f" % cf), dn("%.3f" % (v / ph_rows[0][1]))] for (c, v, cf) in ph_rows]
    b += subject(3, "Laplace, steile parameters en fasen die wegvallen", "Laplace, steep parameters and phases that cancel",
        P("Wat doe je met zo'n Gauss-functie? Je integreert. Het idee van Laplace: een integraal van e<sup>−<i>a</i> <i>f</i>(<i>x</i>)</sup> wordt bepaald door de omgeving van het minimum van <i>f</i>, en daar is hij ongeveer een Gauss-integraal. Een controlegeval voor mijn speelgoed: ∫ cos<sup>2<i>a</i></sup> θ dθ over (−π/2, π/2) is π · C(2<i>a</i>, <i>a</i>)/4<sup><i>a</i></sup> (Wallis, standaard; ik heb het met Simpson nagerekend) en moet naar √(π/<i>a</i>) gaan:",
          "What do you do with such a Gaussian? You integrate. Laplace's idea: an integral of e<sup>−<i>a</i> <i>f</i>(<i>x</i>)</sup> is determined by the neighbourhood of the minimum of <i>f</i>, where it is approximately a Gaussian integral. A test case for my toy: ∫ cos<sup>2<i>a</i></sup> θ dθ over (−π/2, π/2) is π · C(2<i>a</i>, <i>a</i>)/4<sup><i>a</i></sup> (Wallis, standard; I checked it with Simpson) and should go to √(π/<i>a</i>):")
        + tab([N("<i>a</i>", "<i>a</i>"), N("integraal / π", "integral / π"), N("integraal / √(π/<i>a</i>)", "integral / √(π/<i>a</i>)")], wtab)
        + P("Het moeilijkere deel van zo'n integraal is de <b>fase</b>. In de bron is de integrand θ(<i>s</i>) = ψ<sub>λ</sub>(<i>g</i>) · conj ψ<sub>λ′</sub>(<i>g</i>′) · e<sup>−φ(<i>s</i>)</sup> (<code>HCParam.laplaceIntegrand</code>), met een extra fase e<sup>−φ</sup> die ervoor zorgt dat, dicht bij 1, de twee fases van de twee coëfficiënten tegen elkaar wegvallen. Als ze niet wegvallen is de integraal veel kleiner. Mijn speelgoed: ∫ e<sup>−<i>a</i><i>x</i>²/2</sup> e<sup><i>i</i><i>c</i><i>x</i></sup> d<i>x</i> = √(2π/<i>a</i>) e<sup>−<i>c</i>²/(2<i>a</i>)</sup>, met <i>a</i> = 100: voor <i>c</i> = 0 (de fases vallen weg) is de integraal maximaal, voor een restfase <i>c</i> ≠ 0 daalt hij als een Gauss-functie:",
            "The harder part of such an integral is the <b>phase</b>. In the source the integrand is θ(<i>s</i>) = ψ<sub>λ</sub>(<i>g</i>) · conj ψ<sub>λ′</sub>(<i>g</i>′) · e<sup>−φ(<i>s</i>)</sup> (<code>HCParam.laplaceIntegrand</code>), with an extra phase e<sup>−φ</sup> that makes the two phases of the two coefficients cancel near 1. If they do not cancel the integral is much smaller. My toy: ∫ e<sup>−<i>a</i><i>x</i>²/2</sup> e<sup><i>i</i><i>c</i><i>x</i></sup> d<i>x</i> = √(2π/<i>a</i>) e<sup>−<i>c</i>²/(2<i>a</i>)</sup>, with <i>a</i> = 100: for <i>c</i> = 0 (the phases cancel) the integral is maximal, for a leftover phase <i>c</i> ≠ 0 it drops like a Gaussian:")
        + tab([N("restfase <i>c</i>", "leftover phase <i>c</i>"), N("integraal (Simpson)", "integral (Simpson)"), N("formule √(2π/<i>a</i>) e<sup>−<i>c</i>²/(2<i>a</i>)</sup>", "formula √(2π/<i>a</i>) e<sup>−<i>c</i>²/(2<i>a</i>)</sup>"), N("deel van het maximum", "share of the maximum")], ptab)
        + P("Zo staan de drie definities in <code>TwoFactorSetup.lean</code>. De integrand en het &lsquo;twee-factor&rsquo;-geval (twee groepen, twee coëfficiënten, een homomorfisme <i>j</i>) zijn:",
            "This is how the three definitions in <code>TwoFactorSetup.lean</code> look. The integrand and the 'two-factor' case (two groups, two coefficients, a homomorphism <i>j</i>) are:")
        + pre(TF, 35, 37, "laplaceIntegrand")
        + pre(TF, 39, 50, "exists_diagonal")
        + P("Mijn lezing van <code>IsTwoFactor</code>: de som van de fases φ is additief (<code>phase_mul</code>) en zuiver imaginair (<code>re_phase</code>), de sporen van <i>g</i> − 1 en <i>g</i>′ − 1 zijn gelijk (<code>trace_eq</code>), en het beeld van <i>j</i> bevat de unitaire groep U(<i>X</i>) &lsquo;diagonaal&rsquo; (<code>exists_diagonal</code>): dát is de plek waar de integrand groot is en de fases wegvallen. De voorwaarde <code>IsSteep</code> (&lsquo;steil&rsquo;) die erboven staat, zegt dat de gewichten Λ op een deel van de indices 0 zijn (daar zitten de gewone tekens +) en op de rest strikt dalend binnen [−3<i>B</i>, −<i>B</i>] liggen, met tekens (−1)<sup><i>i</i></sup>:",
            "My reading of <code>IsTwoFactor</code>: the sum of the phases φ is additive (<code>phase_mul</code>) and purely imaginary (<code>re_phase</code>), the traces of <i>g</i> − 1 and <i>g</i>′ − 1 are equal (<code>trace_eq</code>), and the image of <i>j</i> contains the unitary group U(<i>X</i>) 'diagonally' (<code>exists_diagonal</code>): that is the place where the integrand is large and the phases cancel. The condition <code>IsSteep</code> ('steep') above it says that the weights Λ are 0 on a part of the indices (where the plain signs + sit) and strictly decreasing within [−3<i>B</i>, −<i>B</i>] on the rest, with signs (−1)<sup><i>i</i></sup>:")
        + pre(TF, 22, 29, "weight_strictAnti")
        + P("De uitkomst staat in <code>RestrictionLemma.lean</code>, als het lemma van Laplace:",
            "The outcome is in <code>RestrictionLemma.lean</code>, as Laplace's lemma:")
        + pre(RL, 128, 131, "Laplace's method")
        + P("In woorden (mijn lezing): onder <code>IsTwoFactor</code>, grote kloven en de genoemde grenzen is de maat van de verzameling {‖<i>j</i><sub>1</sub>(<i>s</i>) − 1‖ ≤ 1} hooguit β<sup>20(<i>n</i>+<i>m</i>)²</sup> maal de modulus van de integraal ∫ θ dν. Met andere woorden: de integraal is niet veel kleiner dan het volume van de buurt van 1; de fases laten hem niet verdwijnen. Dit is de ondergrens die mijn speelgoed met e<sup>−<i>c</i>²/(2<i>a</i>)</sup> naäpt. Het bewijs gebruikt <code>IsTwoFactor.exists_near_one</code> (regel " + str(calls(RL, "laplace_method", "exists_near_one")) + "), <code>dsCoeff_gaussian_shape</code> (regel " + str(calls(RL, "laplace_method", "dsCoeff_gaussian_shape")) + ") en <code>norm_dsCoeff_pow_four_le</code> (regel " + str(calls(RL, "laplace_method", "norm_dsCoeff_pow_four_le")) + "); dat de Gauss-vorm uit sectie 2 hier wordt gebruikt, heb ik zo bij naam gevonden (die drie namen staan in de tekst van het bewijs). Het bewijs zelf (" + str(LM_LEN) + " regels) heb ik niet gevolgd.",
            "In words (my reading): under <code>IsTwoFactor</code>, large gaps and the stated bounds the measure of the set {‖<i>j</i><sub>1</sub>(<i>s</i>) − 1‖ ≤ 1} is at most β<sup>20(<i>n</i>+<i>m</i>)²</sup> times the modulus of the integral ∫ θ dν. In other words: the integral is not much smaller than the volume of the neighbourhood of 1; the phases do not make it vanish. This is the lower bound that my toy imitates with e<sup>−<i>c</i>²/(2<i>a</i>)</sup>. The proof uses <code>IsTwoFactor.exists_near_one</code> (line " + str(calls(RL, "laplace_method", "exists_near_one")) + "), <code>dsCoeff_gaussian_shape</code> (line " + str(calls(RL, "laplace_method", "dsCoeff_gaussian_shape")) + ") and <code>norm_dsCoeff_pow_four_le</code> (line " + str(calls(RL, "laplace_method", "norm_dsCoeff_pow_four_le")) + "); that the Gaussian shape of section 2 is used here I found by name in this way (the three names occur in the text of the proof). The proof itself (" + str(LM_LEN) + " lines) I did not follow.")
        + src("Gerekend: de Wallis-tabel (exacte breuk C(2<i>a</i>, <i>a</i>)/4<sup><i>a</i></sup> en Simpson met 4000 punten, verschil kleiner dan 10<sup>−7</sup>) en de fasetabel (Simpson met 6000 punten tegen de formule, verschil kleiner dan 10<sup>−9</sup>). Dit is een analogie voor wat <code>laplace_method</code> bewijst, geen geval ervan: de bron heeft het over matrixgroepen, grote kloven en een expliciete constante. Bron: " + lnk(TF, 22, 29) + ", " + lnk(TF, 35, 37) + ", " + lnk(TF, 39, 50) + ", " + lnk(RL, 128, 131) + ".",
              "Computed: the Wallis table (the exact fraction C(2<i>a</i>, <i>a</i>)/4<sup><i>a</i></sup> and Simpson with 4000 points, difference below 10<sup>−7</sup>) and the phase table (Simpson with 6000 points against the formula, difference below 10<sup>−9</sup>). This is an analogy for what <code>laplace_method</code> proves, not a case of it: the source is about matrix groups, large gaps and an explicit constant. Source: " + lnk(TF, 22, 29) + ", " + lnk(TF, 35, 37) + ", " + lnk(TF, 39, 50) + ", " + lnk(RL, 128, 131) + "."))

    l_conj = calls(BE, "Shape.besselGraphMeasure_isMulRightInvariant", "measurePreserving_conj_bessel")
    assert word("measurePreserving_conj_bessel").search(text_of(RM))
    b += subject(4, "Bessel-functies die groot zijn, en restrictieperioden", "Bessel functions that are large, and restriction periods",
        P("Twee toepassingen van het lemma van Laplace. De eerste is <code>BesselExistence.lean</code>: de kop zegt &ldquo;" + esc("A discrete series Bessel function explicitly large at a point where phases cancel") + "&rdquo; (" + lnk(BE, *locate(BE, "A discrete series Bessel function explicitly large at a point where phases cancel.")) + "). Een <b>Bessel-systeem</b> is een rijtje functies op de groep met een transformatieregel (de bron noemt het <code>BesselSystem</code>; zijn definitie staat niet in dit bestand en heb ik niet gelezen). Het bestand legt vast wanneer zo'n systeem van het type (<i>l</i>, <i>kw</i>) is:",
          "Two applications of Laplace's lemma. The first is <code>BesselExistence.lean</code>: the header says &ldquo;" + esc("A discrete series Bessel function explicitly large at a point where phases cancel") + "&rdquo; (" + lnk(BE, *locate(BE, "A discrete series Bessel function explicitly large at a point where phases cancel.")) + "). A <b>Bessel system</b> is a list of functions on the group with a transformation rule (the source calls it <code>BesselSystem</code>; its definition is not in this file and I did not read it). The file fixes when such a system has type (<i>l</i>, <i>kw</i>):")
        + pre(BE, 19, 26, "deg_eq : B.deg = weylDimensionPoly l")
        + P("Lees de eerste regel: <code>deg_eq : B.deg = weylDimensionPoly l</code>. Dat is het polynoom uit les 10.5 (sectie 4): de <b>graad</b> van het Bessel-systeem is de Weyl-dimensie van de parameter, zoals voor een discrete reeks de formele graad dat is. De derde regel, <code>kernel_fix</code>, zegt dat het systeem vastgelaten wordt door integreren tegen de kern <code>dsKernel</code> (de projector uit 10.5, sectie 5). De tweede (<code>equiv_schur</code>) zegt dat de vector van functies zich onder U(κ) gedraagt als een Schur-module; dat heb ik niet uitgezocht.",
            "Read the first line: <code>deg_eq : B.deg = weylDimensionPoly l</code>. That is the polynomial of lesson 10.5 (section 4): the <b>degree</b> of the Bessel system is the Weyl dimension of the parameter, as the formal degree is for a discrete series. The third line, <code>kernel_fix</code>, says the system is fixed by integrating against the kernel <code>dsKernel</code> (the projector of 10.5, section 5). The second (<code>equiv_schur</code>) says that the vector of functions behaves under U(κ) like a Schur module; I did not look into that.")
        + P("De hoofdstelling van het bestand maakt zo'n functie, met een punt <i>x</i> waar hij niet nul en groot is:",
            "The main statement of the file makes such a function, with a point <i>x</i> where it is non-zero and large:")
        + pre(BE, 181, 190, "exists_isBesselFunction")
        + P("De maat waarover in de hypothese <code>La</code> wordt geïntegreerd, wordt in hetzelfde bestand zo gedefinieerd:", "The measure over which the hypothesis <code>La</code> integrates is defined in the same file like this:")
        + pre(BE, 49, 51, "besselGraphMeasure")
        + P("Mijn lezing: als de integraal ∫ θ dν van sectie 3 (hier over de grafiek-groep <code>besselGraph</code> met haar maat) niet te klein is (hypothese <code>La</code>, van dezelfde vorm als de uitkomst van <code>laplace_method</code>), dan bestaat er een Bessel-functie <i>W</i> = <i>W</i> ∗ (deg · ψ) met <i>W</i>(<i>x</i>) ≠ 0, en met een bovengrens ∫(2/‖…‖)<sup><i>N</i></sup> dν ≤ <i>b</i><sup><i>N</i>+<i>n</i></sup> ‖<i>W</i>(<i>x</i>)‖ die zegt dat <i>W</i> overal niet veel groter is dan in <i>x</i>; de structuur <code>HasPeakAt</code> (&lsquo;heeft een piek in <i>x</i>&rsquo;, regel " + str(decl_line(BE, "HasPeakAt")) + ") legt dat vast. De maat <code>besselGraphMeasure</code> wordt in dit bestand zelf gemaakt (hieronder) en het bestand zegt dat ze rechts-invariant is (<code>besselGraphMeasure_isMulRightInvariant</code>, regel " + str(decl_line(BE, "besselGraphMeasure_isMulRightInvariant")) + "); het bewijs roept <code>measurePreserving_conj_bessel</code> aan (regel " + str(l_conj) + "), de conjugatie-invariantie van Haar-maat uit <code>RealMeasures.lean</code> (les 10.5, sectie 3). Hoe dat bewijs verder gaat, heb ik niet gevolgd. Dat het lemma hier als ‘hypothese + uitkomst’ staat (de hypothese <code>La</code> wordt elders geleverd) is wat ik uit de vorm lees; hoe de hypothese wordt geleverd staat in sectie 5.",
            "My reading: if the integral ∫ θ dν of section 3 (here over the graph group <code>besselGraph</code> with its measure) is not too small (hypothesis <code>La</code>, of the same shape as the outcome of <code>laplace_method</code>), then there is a Bessel function <i>W</i> = <i>W</i> ∗ (deg · ψ) with <i>W</i>(<i>x</i>) ≠ 0, and with an upper bound ∫(2/‖…‖)<sup><i>N</i></sup> dν ≤ <i>b</i><sup><i>N</i>+<i>n</i></sup> ‖<i>W</i>(<i>x</i>)‖ saying that <i>W</i> is nowhere much larger than at <i>x</i>; the structure <code>HasPeakAt</code> ('has a peak at <i>x</i>', line " + str(decl_line(BE, "HasPeakAt")) + ") fixes that. The measure <code>besselGraphMeasure</code> is made in this file itself (below) and the file says it is right invariant (<code>besselGraphMeasure_isMulRightInvariant</code>, line " + str(decl_line(BE, "besselGraphMeasure_isMulRightInvariant")) + "); the proof calls <code>measurePreserving_conj_bessel</code> (line " + str(l_conj) + "), the conjugation invariance of Haar measure from <code>RealMeasures.lean</code> (lesson 10.5, section 3). How that proof goes on I did not follow. That the lemma stands here as 'hypothesis + outcome' (the hypothesis <code>La</code> is supplied elsewhere) is what I read from the form; how the hypothesis is supplied is in section 5.")
        + P("De tweede toepassing is <code>RestrictionLemma.lean</code> zelf. Haar kop: &ldquo;" + esc("Period of deep-level Poincaré series equals main term up to explicit error") + "&rdquo; (" + lnk(RL, *locate(RL, "Period of deep-level Poincaré series equals main term up to explicit error.")) + "), &ldquo;" + esc("Explicit lower bound for oscillating integral of two coefficients over a subgroup") + "&rdquo; (" + lnk(RL, *locate(RL, "Explicit lower bound for oscillating integral of two coefficients over a subgroup.")) + ") en &ldquo;" + esc("Cauchy matrix of controlled size at which the phases of a restriction period cancel") + "&rdquo; (" + lnk(RL, *locate(RL, "Cauchy matrix of controlled size at which the phases of a restriction period cancel.")) + "). De drie lemma's: <code>norm_poincare_period_sub_le</code> (regel " + str(decl_line(RL, "norm_poincare_period_sub_le")) + "), <code>IsTwoFactor.laplace_method</code> (regel " + str(decl_line(RL, "laplace_method")) + ") en <code>IsSteep.exists_isTwoFactor_restriction</code> (regel " + str(decl_line(RL, "exists_isTwoFactor_restriction")) + "). Het laatste, in zijn docstring:",
            "The second application is <code>RestrictionLemma.lean</code> itself. Its header: &ldquo;" + esc("Period of deep-level Poincaré series equals main term up to explicit error") + "&rdquo; (" + lnk(RL, *locate(RL, "Period of deep-level Poincaré series equals main term up to explicit error.")) + "), &ldquo;" + esc("Explicit lower bound for oscillating integral of two coefficients over a subgroup") + "&rdquo; (" + lnk(RL, *locate(RL, "Explicit lower bound for oscillating integral of two coefficients over a subgroup.")) + ") and &ldquo;" + esc("Cauchy matrix of controlled size at which the phases of a restriction period cancel") + "&rdquo; (" + lnk(RL, *locate(RL, "Cauchy matrix of controlled size at which the phases of a restriction period cancel.")) + "). The three lemmas: <code>norm_poincare_period_sub_le</code> (line " + str(decl_line(RL, "norm_poincare_period_sub_le")) + "), <code>IsTwoFactor.laplace_method</code> (line " + str(decl_line(RL, "laplace_method")) + ") and <code>IsSteep.exists_isTwoFactor_restriction</code> (line " + str(decl_line(RL, "exists_isTwoFactor_restriction")) + "). The last, in its docstring:")
        + pre(RL, 196, 199, "`IsTwoFactor` for l")
        + P("Dat is de brug: uit een steile parameter <i>l</i> (op de rijen) en een steile <i>l</i>′ (met één rang meer) maakt het lemma een element ω van een grotere unitaire groep zodat het paar (<i>r</i>, ω⁻¹(<i>r</i> ⊕ 1)ω) een <code>IsTwoFactor</code> is, met fase 0: de fases vallen weg. Dan kan <code>laplace_method</code> worden toegepast op de restrictie van een rij-vorm naar een groep van één rang minder. De kop zegt waarom: &ldquo;" + esc("Every row pairs with a restriction of explicit level") + "&rdquo; (" + lnk(RL, *locate(RL, "Every row pairs with a restriction of explicit level")) + ", ‘Part of’, met <code>New.Exchange.RowsReached</code>). De eerste uitspraak, <code>norm_poincare_period_sub_le</code>, schat in woorden (mijn lezing) het verschil tussen de periode van een diepe Poincaré-reeks en een hoofdterm <i>v</i> · R(φ) · <i>F</i>(<i>x</i>) af door 10<i>v</i><i>L</i><i>S</i>/<i>d</i>. Hoe de drie samenhangen, heb ik niet gevolgd.",
            "That is the bridge: from a steep parameter <i>l</i> (on the rows) and a steep <i>l</i>′ (with one more rank) the lemma makes an element ω of a larger unitary group such that the pair (<i>r</i>, ω⁻¹(<i>r</i> ⊕ 1)ω) is an <code>IsTwoFactor</code>, with phase 0: the phases cancel. Then <code>laplace_method</code> can be applied to the restriction of a row form to a group of one rank less. The header says why: &ldquo;" + esc("Every row pairs with a restriction of explicit level") + "&rdquo; (" + lnk(RL, *locate(RL, "Every row pairs with a restriction of explicit level")) + ", 'Part of', with <code>New.Exchange.RowsReached</code>). The first statement, <code>norm_poincare_period_sub_le</code>, bounds (in words, my reading) the difference between the period of a deep Poincaré series and a main term <i>v</i> · R(φ) · <i>F</i>(<i>x</i>) by 10<i>v</i><i>L</i><i>S</i>/<i>d</i>. How the three fit together I did not follow.")
        + src("Gelezen als tekst: de koppen en uitspraken, geen bewijs. Bron: " + lnk(BE, 19, 26) + ", " + lnk(BE, 181, 190) + ", " + lnk(RL, 196, 199) + ", " + lnk(RL, 21, 24) + ". De artikelen die de kop van <code>RestrictionLemma</code> noemt (Nelson-Venkatesh, He, Sun) heb ik niet gelezen. De definitie van <code>BesselSystem</code> en <code>IsBesselFunction</code> staat in andere bestanden; die heb ik niet gelezen.",
              "Read as text: the headers and statements, no proof. Source: " + lnk(BE, 19, 26) + ", " + lnk(BE, 181, 190) + ", " + lnk(RL, 196, 199) + ", " + lnk(RL, 21, 24) + ". The papers the header of <code>RestrictionLemma</code> names (Nelson-Venkatesh, He, Sun) I did not read. The definition of <code>BesselSystem</code> and <code>IsBesselFunction</code> is in other files; I did not read those."))

    # ---- the chains (asserted: every step's name occurs inside the declaration it is said to be called from)
    def chain(steps):
        """steps: list of (rel, decl). Returns table rows (n, decl, defined, called_at) and asserts every call"""
        rows = []
        for k, (rel, decl) in enumerate(steps):
            d0 = decl_line(rel, decl)
            if k == 0:
                rows.append((k + 1, decl, lnk(rel, d0), "·"))
            else:
                prel, pdecl = steps[k - 1]
                ln = calls(rel, decl, pdecl.split(".")[-1])
                rows.append((k + 1, decl, lnk(rel, d0), lnk(rel, ln)))
        return rows

    CHB = [(BE, "exists_isBesselFunction"), (FDATA, "Data.exists_besselSystem"), (BG, "Data.filling_fits"),
           (FT, "Data.ramifiedColumns_fill_rows"), (SE, "Data.enough_forms"), (LF, "Data.exists_family_covolumeSq_le"),
           (MAIN, "star_inequality"), (MAIN, "eventually_primeError_le_rpow"), (MAIN, "New.grh")]
    CHA = [(BG, "Data.filling_fits"), (ST, "exists_stage_cut"), (ST, "exists_isAdmissibleComb_unfolding"), (ST, "seesaw"),
           (SE, "Data.short_forms"), (LF, "Data.exists_family_covolumeSq_le")]
    CHC = [(RL, "norm_poincare_period_sub_le"), (RR_, "eq_zero_of_petersson_restrict_eq_zero"), (RR_, "Data.eq_zero_of_orthogonal_gridLevelForms"),
           (CR, "Data.exists_isTidy_integral_eq_gridPeriod"), (CR, "Data.crude_rows"), (LF, "Data.heightLe_volume_rows"),
           (LF, "Data.integral_forms_long"), (MAIN, "star_inequality")]
    rb, ra, rc = chain(CHB), chain(CHA), chain(CHC)
    # direct extra calls of the other two Laplace/restriction lemmas and of the other BesselExistence lemma
    l_lap1 = calls(RR_, "Data.eq_zero_of_orthogonal_gridLevelForms", "laplace_method")
    l_lap2 = calls(RR_, "Data.eq_zero_of_orthogonal_gridLevelForms", "exists_isTwoFactor_restriction")
    l_lap3 = calls(FDATA, "Data.exists_besselSystem", "laplace_method")
    l_bp = calls(FDATA, "Data.exists_besselSystem", "exists_isTwoFactor_besselPairHom")
    l_steep = [x for x in uses_outside("IsSteep") if x[0] == "New/Exchange/SteepParameters.lean"]
    assert l_steep
    # BesselCut uses the graph measure and HasPeakAt; Data.exists_besselSystem uses exists_cut_isCutPair of BesselCut
    l_peak = uses_outside("HasPeakAt")
    assert any(r == "New/RealPlace/BesselCut.lean" for r, _ in l_peak)
    l_cut = calls(FDATA, "Data.exists_besselSystem", "exists_cut_isCutPair")
    # chain inside the folder: MinorExpansion -> GaussianShape -> RestrictionLemma
    in1 = calls(ME, "exists_principalMinor_eq_exp", "exists_det_compress_eq_exp_logOneAdd")
    in2 = calls(GS, "dsCoeff_gaussian_shape", "exists_principalMinor_eq_exp")
    in3 = calls(RL, "laplace_method", "dsCoeff_gaussian_shape")
    in4 = calls(RL, "laplace_method", "exists_near_one")
    # BesselExistence does not use the Gaussian-shape lemmas by name
    for nm in ["dsCoeff_gaussian_shape", "exists_principalMinor_eq_exp", "exists_det_compress_eq_exp_logOneAdd", "norm_weightMinors_sq_le_exp", "laplace_method"]:
        assert not word(nm).search(text_of(BE)), nm
    assert uses_outside("dsCoeff_gaussian_shape", "New/DiscreteSeries/") == [] and uses_outside("exists_principalMinor_eq_exp", "New/DiscreteSeries/") == []

    def crow(rows, nlh, enh):
        out = []
        for (k, decl, d, c) in rows:
            out.append([str(k), "<code>%s</code>" % decl, d, c])
        return tab(["#", "lemma", N("staat in", "defined in"), N("wordt aangeroepen in het lemma hierboven", "is called inside the lemma above")], out)

    b += subject(5, "Waar het bewijs het gebruikt: de sporen naar A, B en C", "Where the proof uses it: the trails to A, B and C",
        P("Nu de vraag van les 10.6, zoals in <a href=\"l9-6.html\">les 9.6</a>: <b>waar in de stellingen A, B en C</b> zitten deze vijf bestanden? Ik houd twee soorten zoekresultaten uit elkaar: wie noemt een lemma <i>bij naam</i> (en dat controleert mijn build door te eisen dat de naam in de tekst van het genoemde lemma staat), en wie kan het via <code>import</code> bereiken (daar zei sectie 1 al dat dat niets zegt). Het eerste is sterker bewijs, maar geen van beide is een volledige afhankelijkheidsanalyse: een naam die ik niet vind kan nog via <code>simp</code>-sets, instanties of notatie gebruikt worden.",
          "Now the question of lesson 10.6, as in <a href=\"l9-6.html\">lesson 9.6</a>: <b>where in theorems A, B and C</b> do these five files sit? I keep two kinds of search results apart: who mentions a lemma <i>by name</i> (and my build checks that by requiring the name to occur in the text of the said lemma), and who can reach it through <code>import</code> (section 1 already said that tells nothing). The first is stronger evidence, but neither is a full dependency analysis: a name I do not find can still be used through <code>simp</code> sets, instances or notation.")
        + P("<b>Spoor B: BesselExistence › Filling › Stelling B.</b> Het lemma <code>exists_isBesselFunction</code> wordt aangeroepen in <code>Data.exists_besselSystem</code> (" + lnk(FDATA, calls(FDATA, "Data.exists_besselSystem", "exists_isBesselFunction")) + "), dat bij elke oneindige plaats een Bessel-systeem van de juiste graad en het juiste type maakt (in zijn docstring: &ldquo;" + esc("there is a Bessel system on G₁ with the formal degree and the reproducing property of the parameter") + "&rdquo;, " + lnk(FDATA, *locate(FDATA, "there is a Bessel system on G₁ with the formal degree and the reproducing property of the parameter")) + "). Datzelfde lemma <code>exists_besselSystem</code> roept ook <code>IsSteep.exists_isTwoFactor_besselPairHom</code> (regel " + str(l_bp) + "), <code>IsTwoFactor.laplace_method</code> (regel " + str(l_lap3) + ") en, uit <code>New/RealPlace/BesselCut</code>, <code>exists_cut_isCutPair</code> (regel " + str(l_cut) + ") aan. Dat past bij de hypothese <code>La</code> van sectie 4, die dezelfde vorm heeft als de uitkomst van <code>laplace_method</code>; of ze precies zo wordt geleverd, heb ik niet gevolgd. De keten tot de eindstelling:",
            "<b>Trail B: BesselExistence › Filling › Theorem B.</b> The lemma <code>exists_isBesselFunction</code> is called in <code>Data.exists_besselSystem</code> (" + lnk(FDATA, calls(FDATA, "Data.exists_besselSystem", "exists_isBesselFunction")) + "), which makes at every infinite place a Bessel system of the right degree and type (in its docstring: &ldquo;" + esc("there is a Bessel system on G₁ with the formal degree and the reproducing property of the parameter") + "&rdquo;, " + lnk(FDATA, *locate(FDATA, "there is a Bessel system on G₁ with the formal degree and the reproducing property of the parameter")) + "). That same lemma <code>exists_besselSystem</code> also calls <code>IsSteep.exists_isTwoFactor_besselPairHom</code> (line " + str(l_bp) + "), <code>IsTwoFactor.laplace_method</code> (line " + str(l_lap3) + ") and, from <code>New/RealPlace/BesselCut</code>, <code>exists_cut_isCutPair</code> (line " + str(l_cut) + "). That fits the hypothesis <code>La</code> of section 4, which has the same shape as the outcome of <code>laplace_method</code>; whether it is supplied exactly like that I did not follow. The chain to the final theorem:")
        + crow(rb, "", "")
        + P("Rij 5 is <b>Stelling B</b> (<code>Data.enough_forms</code>: &lsquo;few translates nearly span&rsquo;, volgens de kop van <code>ShortAndEnough</code>, <a href=\"l7-1.html\">les 7.1</a>) en rij 9 is de slotstelling <code>New.grh</code>. Rij 6 is waar A en B samenkomen (<a href=\"l7-3.html\">7.3</a>).",
            "Row 5 is <b>Theorem B</b> (<code>Data.enough_forms</code>: 'few translates nearly span', according to the header of <code>ShortAndEnough</code>, <a href=\"l7-1.html\">lesson 7.1</a>) and row 9 is the final theorem <code>New.grh</code>. Row 6 is where A and B meet (<a href=\"l7-3.html\">7.3</a>).")
        + P("<b>Spoor A.</b> Het zelfde lemma <code>Data.filling_fits</code> (rij 3 hierboven) wordt ook aangeroepen in <code>SeesawTheorem</code>, in <code>exists_stage_cut</code> (regel " + str(ra[1][3].split("#L")[1].split('"')[0]) + "):",
            "<b>Trail A.</b> The same lemma <code>Data.filling_fits</code> (row 3 above) is also called in <code>SeesawTheorem</code>, in <code>exists_stage_cut</code> (line " + str(ra[1][3].split("#L")[1].split('"')[0]) + "):")
        + crow(ra, "", "")
        + P("Rij 5 is <b>Stelling A</b> (<code>Data.short_forms</code>, volgens de kop van <code>ShortAndEnough</code>: &lsquo;projected Poincaré series of integral forms have small lifts and small index&rsquo;, <a href=\"l7-3.html\">les 7.3</a>, <a href=\"l7-4.html\">7.4</a>). Dus: via <code>Data.filling_fits</code> hangen zowel A als B <b>bij naam</b> af van het Bessel-systeem, en dus van <code>exists_isBesselFunction</code>. Het is wel een spoor door één lemma (<code>filling_fits</code>); of A en B het nodig hebben voor hun eigenlijke inhoud of alleen voor een voorwaarde (het niveau <code>chosenLevel</code>), heb ik niet gevolgd.",
            "Row 5 is <b>Theorem A</b> (<code>Data.short_forms</code>, according to the header of <code>ShortAndEnough</code>: 'projected Poincaré series of integral forms have small lifts and small index', <a href=\"l7-3.html\">lesson 7.3</a>, <a href=\"l7-4.html\">7.4</a>). So: through <code>Data.filling_fits</code> both A and B depend <b>by name</b> on the Bessel system, and so on <code>exists_isBesselFunction</code>. It is a trail through one lemma (<code>filling_fits</code>), though; whether A and B need it for their actual content or only for a condition (the level <code>chosenLevel</code>), I did not follow.")
        + P("<b>Spoor C: RestrictionLemma › Rijen › Stelling C.</b> Het lemma <code>norm_poincare_period_sub_le</code> wordt aangeroepen in <code>eq_zero_of_petersson_restrict_eq_zero</code>, en dat (met <code>laplace_method</code> op regel " + str(l_lap1) + " en <code>exists_isTwoFactor_restriction</code> op regel " + str(l_lap2) + ") in <code>Data.eq_zero_of_orthogonal_gridLevelForms</code>: de uitspraak dat een vorm die orthogonaal is op alle restricties nul is, ‘elke rij wordt bereikt’ (de kop van <code>RowsReached</code>: &ldquo;" + esc("Every nonzero form of level g on the indefinite U(Y_0) pairs nontrivially with the restriction of a real translate of a form on a unitary group of rank one more") + "&rdquo;, " + lnk(RR_, *locate(RR_, "Every nonzero form of level g on the indefinite U(Y_0) pairs nontrivially with the restriction of a real translate of a form on a unitary group of rank one more")) + "). Verder:",
            "<b>Trail C: RestrictionLemma › Rows › Theorem C.</b> The lemma <code>norm_poincare_period_sub_le</code> is called in <code>eq_zero_of_petersson_restrict_eq_zero</code>, and that (with <code>laplace_method</code> on line " + str(l_lap1) + " and <code>exists_isTwoFactor_restriction</code> on line " + str(l_lap2) + ") in <code>Data.eq_zero_of_orthogonal_gridLevelForms</code>: the statement that a form orthogonal to all restrictions is zero, 'every row is reached' (the header of <code>RowsReached</code>: &ldquo;" + esc("Every nonzero form of level g on the indefinite U(Y_0) pairs nontrivially with the restriction of a real translate of a form on a unitary group of rank one more") + "&rdquo;, " + lnk(RR_, *locate(RR_, "Every nonzero form of level g on the indefinite U(Y_0) pairs nontrivially with the restriction of a real translate of a form on a unitary group of rank one more")) + "). Further:")
        + crow(rc, "", "")
        + P("Rij 7 is <b>Stelling C</b> (<code>Data.integral_forms_long</code>, volgens de kop van <code>LongForms</code>; <a href=\"l7-2.html\">les 7.2</a>, <a href=\"l7-5.html\">7.5</a>), en rij 8 de ongelijkheid (⋆) van <code>New.Main</code> (<a href=\"l3-9.html\">3.9</a>). Rij 6 is de hoogte van 𝔷(θ)/𝔷(1), waar <code>New.Main</code> in zijn kop bij zegt dat ze <code>crude_rows</code> gebruikt; de rijen 4 en 5 staan in <code>CrudeRows.lean</code>, met de kop &ldquo;" + esc("Crude rows, with integral twisted lifts and bounded conjugates") + "&rdquo; (" + lnk(CR, *locate(CR, "Crude rows, with integral twisted lifts and bounded conjugates")) + "; <a href=\"l4-1.html\">les 4.1</a>).",
            "Row 7 is <b>Theorem C</b> (<code>Data.integral_forms_long</code>, according to the header of <code>LongForms</code>; <a href=\"l7-2.html\">lesson 7.2</a>, <a href=\"l7-5.html\">7.5</a>), and row 8 the inequality (⋆) of <code>New.Main</code> (<a href=\"l3-9.html\">3.9</a>). Row 6 is the height of 𝔷(θ)/𝔷(1), for which the header of <code>New.Main</code> says it uses <code>crude_rows</code>; rows 4 and 5 are in <code>CrudeRows.lean</code>, with the header &ldquo;" + esc("Crude rows, with integral twisted lifts and bounded conjugates") + "&rdquo; (" + lnk(CR, *locate(CR, "Crude rows, with integral twisted lifts and bounded conjugates")) + "; <a href=\"l4-1.html\">lesson 4.1</a>).")
        + P("<b>Binnen de map.</b> De rest hangt aan elkaar met dezelfde methode: <code>exists_principalMinor_eq_exp</code> (MinorExpansion) roept <code>exists_det_compress_eq_exp_logOneAdd</code> aan (regel " + str(in1) + "), <code>dsCoeff_gaussian_shape</code> (GaussianShape) roept <code>exists_principalMinor_eq_exp</code> aan (regel " + str(in2) + "), en <code>laplace_method</code> (RestrictionLemma) roept <code>dsCoeff_gaussian_shape</code> en <code>exists_near_one</code> aan (regels " + str(in3) + " en " + str(in4) + "). Dus de vijf bestanden vormen één keten: tweede-orde-ontwikkeling › Gauss-vorm › Laplace › (restrictieperioden, en via <code>FillingData</code> Bessel-functies). <code>BesselExistence</code> zelf noemt de Gauss-lemma's <b>niet</b>; die komen bij het Bessel-spoor via <code>laplace_method</code> in <code>exists_besselSystem</code> (regel " + str(l_lap3) + "). De lemma's <code>dsCoeff_gaussian_shape</code> en <code>exists_principalMinor_eq_exp</code> worden buiten de map nergens bij naam aangeroepen.",
            "<b>Inside the folder.</b> The rest hangs together by the same method: <code>exists_principalMinor_eq_exp</code> (MinorExpansion) calls <code>exists_det_compress_eq_exp_logOneAdd</code> (line " + str(in1) + "), <code>dsCoeff_gaussian_shape</code> (GaussianShape) calls <code>exists_principalMinor_eq_exp</code> (line " + str(in2) + "), and <code>laplace_method</code> (RestrictionLemma) calls <code>dsCoeff_gaussian_shape</code> and <code>exists_near_one</code> (lines " + str(in3) + " and " + str(in4) + "). So the five files form one chain: second-order expansion › Gaussian shape › Laplace › (restriction periods, and via <code>FillingData</code> Bessel functions). <code>BesselExistence</code> itself does <b>not</b> name the Gaussian lemmas; those reach the Bessel trail through <code>laplace_method</code> in <code>exists_besselSystem</code> (line " + str(l_lap3) + "). The lemmas <code>dsCoeff_gaussian_shape</code> and <code>exists_principalMinor_eq_exp</code> are called by name nowhere outside the folder.")
        + P("<b>Wat ik niet kon volgen</b>, zonder omwegen:",
            "<b>What I could not follow</b>, without detours:")
        + '<ul><li>' + N("Geen bewijs in de vijf bestanden (" + str(sum(new5_lines)) + " regels Lean, grotendeels compacte tactiek): ik heb koppen, uitspraken en namen gelezen. Dat <code>norm_weightMinors_sq_le_exp</code> in het compacte U(2)-speelgoed klopt, volgt uit een eenvoudige ongelijkheid; dat het lemma van de bron <i>dezelfde</i> bewering is voor elke unitaire <i>k</i> en elk Λ, is mijn lezing van zijn docstring.", "No proof in the five files (" + str(sum(new5_lines)) + " lines of Lean, mostly compact tactics): I read headers, statements and names. That <code>norm_weightMinors_sq_le_exp</code> holds in the compact U(2) toy follows from a simple inequality; that the lemma of the source is <i>the same</i> claim for every unitary <i>k</i> and every Λ is my reading of its docstring.") + '</li><li>'
        + N("Of de sporen A en B het Bessel-systeem voor hun inhoud nodig hebben of alleen via één lemma (<code>filling_fits</code>) aan elkaar hangen; en hoe <code>enough_forms</code> uit de Bessel-functie van grote waarde de uitspraak ‘weinig verschuivingen volstaan’ haalt (les 7.1 beschrijft het idee).", "Whether trails A and B need the Bessel system for their content or are connected only through one lemma (<code>filling_fits</code>); and how <code>enough_forms</code> gets the claim 'few translates suffice' out of the Bessel function of large value (lesson 7.1 describes the idea).") + '</li><li>'
        + N("De definities van <code>BesselSystem</code>, <code>IsBesselFunction</code>, <code>IsCutPair</code> en <code>psiInFrame</code>; ik heb ze niet gelezen.", "The definitions of <code>BesselSystem</code>, <code>IsBesselFunction</code>, <code>IsCutPair</code> and <code>psiInFrame</code>; I did not read them.") + '</li><li>'
        + N("Of de sporen compleet zijn: ik heb alleen lemma's gevolgd waarvan de naam in een ander lemma staat. Een gebruik via <code>simp</code>, een instantie of notatie heb ik niet gezocht.", "Whether the trails are complete: I only followed lemmas whose name occurs in another lemma. Use through <code>simp</code>, an instance or notation I did not look for.") + '</li><li>'
        + N("De artikelen die de koppen noemen (Nelson-Venkatesh 2021, He 2017, Sun 2007, Xue 2023, Beuzart-Plessis 2020): niet gelezen. ‘De kop noemt deze bron’ is alles wat ik erover zeg.", "The papers the headers name (Nelson-Venkatesh 2021, He 2017, Sun 2007, Xue 2023, Beuzart-Plessis 2020): not read. 'The header names this source' is all I say about them.") + '</li></ul>'
        + P("<b>Waar dit past.</b> De stellingen A, B en C en hun rollen in de sandwich staan in <a href=\"l1-4.html\">1.4</a> en <a href=\"l3-3.html\">3.3</a>; de pijlen (de reële kant van de liften) in <a href=\"l6-6.html\">6.6</a> en <a href=\"l9-1.html\">9.1</a>. Deze map levert aan beide kanten wat die nodig hebben om concreet te worden: aan de kant van B en A een Bessel-functie met een expliciet grote waarde, en aan de kant van C de zekerheid dat elke rij een restrictie heeft die niet nul is. Dat laatste is mijn samenvatting van de sporen hierboven, niet een uitspraak van de bron.",
            "<b>Where this fits.</b> Theorems A, B and C and their roles in the sandwich are in <a href=\"l1-4.html\">1.4</a> and <a href=\"l3-3.html\">3.3</a>; the arrows (the real side of the lifts) in <a href=\"l6-6.html\">6.6</a> and <a href=\"l9-1.html\">9.1</a>. This folder supplies on both sides what is needed to make them concrete: on the side of B and A a Bessel function with an explicitly large value, and on the side of C the certainty that every row has a restriction that is not zero. That last sentence is my summary of the trails above, not a statement of the source.")
        + src("Zelf gedaan: de importgraaf van alle " + str(len(IMP)) + " bestanden, de bereikbaarheid, en de ‘aangeroepen in’-sporen (bij elk lemma controleert mijn build dat de naam van het vorige lemma in de tekst staat). Letterlijk uit de bron: de aangehaalde regels en koppen. De rest is mijn lezing. Een zoekopdracht op naam mist gebruik via <code>simp</code>-sets, instanties of notatie; ‘niet gevonden’ betekent ‘niet gevonden’, niet ‘niet gebruikt’.",
              "Done by me: the import graph of all " + str(len(IMP)) + " files, the reachability, and the 'called in' trails (for every lemma my build checks that the name of the previous lemma occurs in the text). Verbatim from the source: the quoted lines and headers. The rest is my reading. A search by name misses use through <code>simp</code> sets, instances or notation; 'not found' means 'not found', not 'not used'."))

    b += subject("✓", "Controleer jezelf", "Check yourself", quiz([
        ("Welke bestanden onder <code>New</code> importeren <code>BesselExistence.lean</code> rechtstreeks?", "Which files under <code>New</code> import <code>BesselExistence.lean</code> directly?", "a",
         [("<code>New.Filling.PoincareSeries</code> en <code>New.RealPlace.BesselCut</code>", "<code>New.Filling.PoincareSeries</code> and <code>New.RealPlace.BesselCut</code>"), ("<code>New.Main</code>", "<code>New.Main</code>"), ("alleen <code>New.Endgame.LongForms</code>", "only <code>New.Endgame.LongForms</code>")]),
        ("Wat zegt <code>dsCoeff_gaussian_shape</code> over de coëfficiënt ψ<sub>λ</sub>(<i>g</i>) dicht bij 1?", "What does <code>dsCoeff_gaussian_shape</code> say about the coefficient ψ<sub>λ</sub>(<i>g</i>) near 1?", "c",
         [("dat hij gelijk is aan 1", "that it equals 1"), ("dat hij reëel is", "that it is real"), ("dat hij een fase maal een reële factor κ ∈ [0, 1] is, met kleine fout", "that it is a phase times a real factor κ ∈ [0, 1], with a small error")]),
        ("Waarom zegt het feit dat <code>New.Main</code> via imports elk van de vijf bestanden bereikt weinig?", "Why does the fact that <code>New.Main</code> reaches each of the five files via imports say little?", "b",
         [("omdat de bestanden niet door Lean worden gecontroleerd", "because the files are not checked by Lean"), ("omdat <code>New.Main</code> via imports bijna alle 794 bestanden bereikt (793)", "because <code>New.Main</code> reaches almost all 794 files via imports (793)"), ("omdat de bestanden leeg zijn", "because the files are empty")])]))

    js = r"""function gsQ(a,th){var c=Math.cos(th),s=Math.sin(th),ex=(c===0)?0:Math.exp(2*a*Math.log(Math.abs(c))),ga=Math.exp(-a*th*th),bd=Math.exp(-a*s*s);return {exact:ex,gauss:ga,bound:bd};}
function gsWallis(a){var p=1,k;for(k=1;k<=a;k++)p*=(2*k-1)/(2*k);return p*Math.sqrt(Math.PI*a);}
function gsw(){var a=parseInt(document.getElementById('gsa').value,10),th=parseFloat(document.getElementById('gst').value),out=document.getElementById('gsout'),i;
function B(x,y){return '<span class="nl">'+x+'</span><span class="en">'+y+'</span>';}
function f(x,d){var s=x.toFixed(d);return B(s.replace('.',','),s);}
if(isNaN(th)||th<0||th>1.5){out.innerHTML='<p class="caption">'+B('Kies \u03b8 tussen 0 en 1,5.','Pick \u03b8 between 0 and 1.5.')+'</p>';return;}
var q=gsQ(a,th),h='<table class="nice"><tr><td>cos<sup>2a</sup> \u03b8 = |m<sub>\u039b</sub>|\u00b2</td><td><b>'+q.exact.toExponential(5)+'</b></td></tr>';
h+='<tr><td>exp(\u2212a sin\u00b2 \u03b8) '+B('(grens van de bron, compact geval)','(bound of the source, compact case)')+'</td><td>'+q.bound.toExponential(5)+'</td></tr>';
h+='<tr><td>exp(\u2212a \u03b8\u00b2) '+B('(Gauss-functie)','(Gaussian)')+'</td><td>'+q.gauss.toExponential(5)+'</td></tr>';
h+='<tr><td>'+B('grens geldt?','bound holds?')+'</td><td>'+((q.exact<=q.bound*(1+1e-12))?B('ja','yes'):B('nee','no'))+'</td></tr>';
h+='<tr><td>cos<sup>2a</sup> \u03b8 / exp(\u2212a \u03b8\u00b2)</td><td>'+(q.gauss>0?f(q.exact/q.gauss,5):'\u2013')+'</td></tr>';
h+='<tr><td>'+B('\u03b8 \u00b7 \u221aa (schaal 1/\u221aa)','\u03b8 \u00b7 \u221aa (scale 1/\u221aa)')+'</td><td>'+f(th*Math.sqrt(a),3)+'</td></tr>';
h+='<tr><td>'+B('Wallis: \u222b cos<sup>2a</sup> / \u221a(\u03c0/a)','Wallis: \u222b cos<sup>2a</sup> / \u221a(\u03c0/a)')+'</td><td>'+f(gsWallis(a),5)+'</td></tr></table>';
var ts=[0,0.5,1,2,3,4];h+='<table class="nice"><tr><th>t</th>';for(i=0;i<ts.length;i++)h+='<th>'+ts[i]+'</th>';h+='</tr><tr><td>cos<sup>2a</sup>(t/\u221aa) / exp(\u2212t\u00b2)</td>';
for(i=0;i<ts.length;i++){var u=gsQ(a,ts[i]/Math.sqrt(a));h+='<td>'+f(u.exact/u.gauss,4)+'</td>';}h+='</tr></table>';
out.innerHTML=h;}
document.addEventListener('DOMContentLoaded',gsw);"""

    L["l10-6"] = page("10.6", "l10-5.html", "l11-1.html",
        ("Hoe het bewijs het gebruikt: de New-bestanden over discrete reeks", "How the proof uses it: the New files on discrete series"),
        ("Vijf bestanden onder New/DiscreteSeries: een coëfficiënt dicht bij 1 als fase maal een reële factor, de methode van Laplace, en Bessel-functies en restrictieperioden die expliciet groot zijn; en het spoor, bij naam gevolgd, naar de stellingen A, B en C.",
         "Five files under New/DiscreteSeries: a coefficient near 1 as a phase times a real factor, Laplace's method, and Bessel functions and restriction periods that are explicitly large; and the trail, followed by name, to theorems A, B and C."),
        b, js, end=("Einde van blok 10", "End of block 10"),
        status=status("Geen bewijs van de Riemann-hypothese, en niet door een mens nagekeken. Het bewijs waar dit bij hoort is een door Lean gecontroleerd beweerd bewijs, niet door referenten beoordeeld. Deze les is door AI geschreven op niveau C: alleen het idee. Ik heb de vijf bestanden als tekst gelezen (koppen, uitspraken, namen), de bewijzen niet gevolgd en de artikelen uit de koppen niet gelezen. De importgraaf en de ‘aangeroepen in’-sporen komen uit mijn eigen tekstzoektocht (regex en zoeken op naam), geen Lean-analyse; wat ik niet kon volgen staat in sectie 5. De speelgoedvoorbeelden (compacte U(2), Wallis, een Gauss-functie met restfase) zijn analogieën die ik zelf heb nagerekend, geen gevallen van de stellingen uit de bron. De widget is met Node tegen Python vergeleken.",
                      "Not a proof of the Riemann hypothesis, and not checked by a human. The proof this belongs to is a Lean-checked claimed proof, not refereed. This lesson was written by AI at level C: the idea only. I read the five files as text (headers, statements, names), did not follow the proofs and did not read the papers named in the headers. The import graph and the 'called in' trails come from my own text search (regex and search by name), not a Lean analysis; what I could not follow is in section 5. The toy examples (compact U(2), Wallis, a Gaussian with a leftover phase) are analogies that I recomputed myself, not cases of the theorems of the source. The widget was compared with Node against Python."))
    return L
