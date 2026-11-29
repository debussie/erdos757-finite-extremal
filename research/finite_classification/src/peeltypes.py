"""
peeltypes.py -- which "peel types" are numerically possible for a linear 3-graph with n vertices,
m edges and transversal number t.

Peeling (REPORT section 2): repeatedly delete a vertex of maximum degree while the maximum degree is
>= 3.  Deleted vertices w_1..w_a have degrees d_1 >= ... >= d_a >= 3 at the time of deletion, D = sum.
The remainder B has maximum degree <= 2, m_b = m - D edges, and tau(B) = m_b - nu(L) where L is the
intersection graph of B (a simple graph with maximum degree <= 3 on m_b vertices, one edge per vertex of
degree 2 of B).  Since deleting a vertex lowers tau by at most one, tau(B) >= t - a, i.e.
       nu(L) <= m_b - t + a,
and B has 3 m_b - |E(L)| <= n - a non-isolated vertices, i.e.
       |E(L)| >= 3 m_b - n + a.
ghat(M, nu0) is a rigorous upper bound (Tutte-Berge) for the number of edges of a subcubic graph on M
vertices with matching number <= nu0.  A type (d_1..d_a) is discarded when even that bound is too small.
"""
from functools import lru_cache
import sys

def e_int(c):
    return min(c * (c - 1) // 2, (3 * c) // 2)

@lru_cache(maxsize=None)
def best_split(k, maxpart, odd_needed):
    """max sum of e_int over partitions of k into parts <= maxpart with at least odd_needed odd parts"""
    if k == 0:
        return 0 if odd_needed <= 0 else -10 ** 9
    best = -10 ** 9
    for p in range(min(k, maxpart), 0, -1):
        v = e_int(p) + best_split(k - p, p, max(0, odd_needed - (p % 2)))
        best = max(best, v)
    return best

@lru_cache(maxsize=None)
def ghat(M, nu0):
    """upper bound on |E| for subcubic simple graphs on M vertices with matching number <= nu0"""
    if nu0 < 0:
        return -1
    if 2 * nu0 >= M - (M % 2):          # no restriction beyond degrees (nu <= floor(M/2) always)
        return min((3 * M) // 2, M * (M - 1) // 2)
    best = -1
    for s in range(0, M + 1):
        need_odd = M - 2 * nu0 + s       # Tutte-Berge: odd(G-S) - |S| >= M - 2 nu
        if need_odd > M - s:
            continue
        v = best_split(M - s, M - s, max(0, need_odd))
        if v < 0:
            continue
        best = max(best, min((3 * M) // 2, 3 * s + v))
    return best

def degree_sequences(a, dmax, total_max):
    """non-increasing sequences of length a with entries in [3, dmax] and sum <= total_max"""
    out = []
    def rec(prefix, last, left):
        if len(prefix) == a:
            out.append(tuple(prefix)); return
        for d in range(min(last, left - 3 * (a - len(prefix) - 1)), 2, -1):
            rec(prefix + [d], d, left - d)
    rec([], dmax, total_max)
    return out

def types(n, m, t, dmax=None):
    res = []
    for a in range(0, m // 3 + 1):          # every peeled vertex removes at least 3 edges
        for ds in degree_sequences(a, dmax or m, m):
            D = sum(ds)
            mb = m - D
            if mb < 0 or mb < t - a:
                continue
            nub = mb - t + a                      # nu(L) <= nub
            if nub < 0:
                continue
            lbE = 3 * mb - n + a                  # |E(L)| >= lbE
            ub = ghat(mb, min(nub, mb // 2))
            if max(lbE, 0) > ub:
                continue
            res.append({"degs": ds, "mb": mb, "nu_max": min(nub, mb // 2), "E_min": max(lbE, 0), "E_max": ub,
                        "extra_at_Emin": max(lbE, 0) - lbE})
    return res

if __name__ == "__main__":
    n, m, t = (int(x) for x in sys.argv[1:4])
    dmax = int(sys.argv[4]) if len(sys.argv) > 4 else None
    print(f"target n={n} m={m} tau={t} (alpha={n-t}); peel types that survive the counting bound:")
    for r in types(n, m, t, dmax):
        print(f"  degrees {r['degs']}: bottom has {r['mb']} edges, L has {r['mb']} vertices, "
              f"{r['E_min']}..{r['E_max']} edges, nu(L) <= {r['nu_max']}; vertices outside all bottom edges: "
              f"{r['extra_at_Emin']}+(|E(L)|-{r['E_min']})")
