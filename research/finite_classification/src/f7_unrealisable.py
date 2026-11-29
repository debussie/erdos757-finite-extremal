"""
f7_unrealisable.py -- exact, self-contained check that F7 = {012, 034, 056, 135, 246} is not a
sub-hypergraph of the progression hypergraph of a (4,5)-set.   (Known: Gyarfas-Lehel; used by Ma-Tang.)

A (4,5)-set is the same as a set that is weak Sidon (no a+b=c+d with a,b,c,d distinct) and in which two
3-term progressions share at most one point.  In a weak Sidon set every point is the midpoint of at most
one progression, so only labellings with five distinct midpoints matter.  For such a labelling the
equations x_a + x_c = 2 x_b cut out a rational subspace W of R^7.  Every forbidden coincidence is the
vanishing of a rational linear form (or of two forms at once), so W contains a (4,5)-set if and only if
  (i)   no form x_i - x_j vanishes identically on W,
  (ii)  no form x_i + x_j - x_k - x_l (indices distinct) vanishes identically on W,
  (iii) the triples whose progression relation vanishes identically on W form a linear hypergraph.
("if": a real subspace is not a finite union of proper subspaces.)  All arithmetic uses Fractions.
Also prints, for information, the labellings (with repeated midpoints allowed) that merely admit 7
distinct reals: F7 IS realisable by progressions in general sets; it is the (4,5) property that kills it.
"""
from fractions import Fraction
from itertools import product, combinations, permutations
F7 = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (2, 4, 6)]

def nullspace(rows, n):
    M = [list(map(Fraction, r)) for r in rows]
    piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        inv = 1 / M[r][c]; M[r] = [v * inv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = [Fraction(0)] * n; v[f] = Fraction(1)
        for i, c in enumerate(piv): v[c] = -M[i][f]
        basis.append(v)
    return basis

def vanishes(form, B):
    return all(sum(c * b[i] for i, c in form.items()) == 0 for b in B)

n_inj = n_dm = n_ok = 0
for mids in product(range(3), repeat=5):
    rows = []
    for e, k in zip(F7, mids):
        row = [0] * 7
        for j, v in enumerate(e): row[v] = -2 if j == k else 1
        rows.append(row)
    B = nullspace(rows, 7)
    inj = not any(vanishes({i: 1, j: -1}, B) for i, j in combinations(range(7), 2))
    n_inj += inj
    if len({e[k] for e, k in zip(F7, mids)}) < 5:
        continue
    n_dm += 1
    if not inj:
        continue
    sidon = not any(vanishes({i: 1, j: 1, k: -1, l: -1}, B)
                    for i, j, k, l in permutations(range(7), 4) if i < j and k < l and i < k)
    aps = [frozenset((a, b, c)) for a, c in combinations(range(7), 2) for b in range(7)
           if b not in (a, c) and vanishes({a: 1, c: 1, b: -2}, B)]
    linear = all(len(p & q) <= 1 for p, q in combinations(set(aps), 2))
    if sidon and linear:
        n_ok += 1; print("REALISABLE AS A (4,5)-SET:", mids)
print(f"labellings: 243; admitting 7 distinct reals: {n_inj}; with five distinct midpoints: {n_dm}; "
      f"of these admitting a (4,5)-set: {n_ok}")
print("F7 cannot occur in the progression hypergraph of a (4,5)-set" if n_ok == 0 else "F7 CAN OCCUR -- investigate")
