"""
realize.py -- generic realisability of a midpoint-labelled 3-graph (exact, over Q).

Input: n vertices, edges (a, m, c) meaning x_a + x_c = 2 x_m.  The solution space L of the linear
system always contains (1,...,1) and has dimension >= n - #edges.  A "generic" point of L is a
(4,5)-set with AP hypergraph exactly the given one iff no relation of the following kinds holds
identically on L:  x_i = x_j (i != j);  x_i + x_j = x_k + x_l ({i,j} != {k,l});  x_i + x_j = 2 x_k
for a triple that is not a given edge.  A linear functional vanishes identically on L iff it vanishes
on a basis, so we test on a basis of L computed exactly (Fractions); no randomness is involved in the
decision.  If realisable, an explicit integer point is produced by a random integer combination of the
basis and re-checked from the definition.
"""
from fractions import Fraction
from itertools import combinations
import random
from core import is45_definition, aps

def nullspace(n, edges):
    rows = []
    for (a, m, c) in edges:
        r = [Fraction(0)] * n
        r[a] += 1; r[c] += 1; r[m] -= 2
        rows.append(r)
    piv = []
    rk = 0
    for col in range(n):
        p = next((i for i in range(rk, len(rows)) if rows[i][col] != 0), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        inv = 1 / rows[rk][col]
        rows[rk] = [v * inv for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][col] != 0:
                f = rows[i][col]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[rk])]
        piv.append(col); rk += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = [Fraction(0)] * n
        v[f] = Fraction(1)
        for i, pc in enumerate(piv):
            v[pc] = -rows[i][f]
        basis.append(v)
    return basis

def realisable(n, edges, want_point=False, seed=0):
    basis = nullspace(n, edges)
    d = len(basis)
    col = [tuple(b[i] for b in basis) for i in range(n)]      # coordinates of x_i as a linear form
    if len(set(col)) < n:
        return (False, "two points coincide identically") if not want_point else (False, "coincide", None)
    sums = {}
    for i, j in combinations(range(n), 2):
        s = tuple(x + y for x, y in zip(col[i], col[j]))
        if s in sums:
            return (False, f"forced x{i}+x{j} = x{sums[s][0]}+x{sums[s][1]}") if not want_point else (False, "sum", None)
        sums[s] = (i, j)
    given = {(m, frozenset((a, c))) for (a, m, c) in edges}
    for k in range(n):
        s = tuple(2 * x for x in col[k])
        if s in sums and (k, frozenset(sums[s])) not in given:
            return (False, f"forced extra AP with midpoint {k}") if not want_point else (False, "extraAP", None)
    pairs = set()
    for (a, m, c) in edges:
        for p in (frozenset((a, m)), frozenset((m, c)), frozenset((a, c))):
            if p in pairs:
                return (False, "two given edges share two vertices") if not want_point else (False, "nonlinear", None)
            pairs.add(p)
    if not want_point:
        return True, f"realisable, dim {d}"
    rng = random.Random(seed)
    while True:
        w = [rng.randint(-10 ** 6, 10 ** 6) for _ in range(d)]
        x = [sum(wi * b[i] for wi, b in zip(w, basis)) for i in range(n)]
        from math import lcm
        den = 1
        for v in x:
            den = lcm(den, v.denominator)
        X = [int(v * den) for v in x]
        if len(set(X)) == n and is45_definition(X)[0] and len(aps(X)) == len(edges):
            return True, f"realisable, dim {d}", X

if __name__ == "__main__":
    import itertools
    # the Gyarfas-Lehel / Henning-Yeo exceptional configuration "F7" as quoted from Ma-Tang
    F7 = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (2, 4, 6)]
    tot = good = 0
    for mids in itertools.product(range(3), repeat=5):
        ms = [F7[i][mids[i]] for i in range(5)]
        if len(set(ms)) < 5:
            continue                      # midpoints must be distinct (Lemma C)
        edges = []
        for i, e in enumerate(F7):
            m = e[mids[i]]
            a, c = [v for v in e if v != m]
            edges.append((a, m, c))
        tot += 1
        ok, why = realisable(7, edges)
        good += ok
    print(f"F7 = {F7}: midpoint labellings with distinct midpoints: {tot}; generically realisable: {good}")
    # sanity: the hypergraph of O with its true midpoints is realisable and rigid
    O = [0, 49, 75, 83, 98, 101, 117, 119, 121, 159, 269]
    idx = {v: i for i, v in enumerate(O)}
    E = [(idx[a], idx[m], idx[c]) for a, m, c in aps(O)]
    print("O:", realisable(11, E))
