"""
core.py -- exact-arithmetic primitives for Erdos problem #757.

Definitions (A = finite set of distinct integers / rationals):
  (4,5)-set : every 4-subset determines >= 5 distinct positive pairwise distances.
  Sidon     : all positive pairwise distances distinct.
  h(A)      : size of the largest Sidon subset of A.

Structural facts used (proved in REPORT.md, Section 2, and re-checked numerically
by cross-validating is45_definition against is45_structural on random sets):
  A is a (4,5)-set  <=>  (i) A is weak Sidon (x+y=z+w with {x,y}!={z,w}, x!=y, z!=w impossible)
                         (ii) two distinct 3-APs of A share at most one point.
  For a (4,5)-set, S subset of A is Sidon <=> S contains no 3-AP of A,
  hence h(A) = alpha(H(A)), H(A) = 3-uniform hypergraph of 3-APs.

Everything here is exact (Python ints / Fractions).  Two independent alpha solvers:
  alpha_bb    : own branch-and-bound on bitmasks
  alpha_milp  : HiGHS MILP through scipy (independent code path)
"""
from itertools import combinations
import sys

sys.setrecursionlimit(100000)


# ----------------------------------------------------------------------------
# (4,5) property
# ----------------------------------------------------------------------------
def is45_definition(A):
    """Literal definition: all 4-subsets, >= 5 distinct distances.  O(n^4)."""
    A = sorted(A)
    assert len(set(A)) == len(A)
    for q in combinations(A, 4):
        d = {abs(x - y) for x, y in combinations(q, 2)}
        if len(d) < 5:
            return False, q
    return True, None


def aps(A):
    """All 3-term APs (a, mid, c), a < mid < c, of A.  Works for ints and Fractions."""
    A = sorted(A)
    S = set(A)
    out = []
    for i, a in enumerate(A):
        for c in A[i + 1:]:
            s = a + c
            m = s / 2 if not isinstance(s, int) else (s // 2 if s % 2 == 0 else None)
            if m is not None and m in S:
                out.append((a, m, c))
    return out


def is45_structural(A):
    """Equivalent structural test: weak Sidon + linear AP hypergraph.  O(n^2)."""
    A = sorted(A)
    seen = {}
    for x, y in combinations(A, 2):
        s = x + y
        if s in seen:
            return False, ("sum", seen[s], (x, y))
        seen[s] = (x, y)
    E = aps(A)
    pair = {}
    for e in E:
        for p in combinations(e, 2):
            if p in pair:
                return False, ("nonlinear", pair[p], e)
            pair[p] = e
    return True, None


def hypergraph(A):
    """Return (sorted A, edges as index triples (i, mid, k))."""
    A = sorted(A)
    idx = {a: i for i, a in enumerate(A)}
    return A, [(idx[a], idx[b], idx[c]) for a, b, c in aps(A)]


# ----------------------------------------------------------------------------
# independence number of a 3-uniform hypergraph (vertices 0..n-1)
# ----------------------------------------------------------------------------
def alpha_bb(n, edges, want_set=False):
    """Exact max independent set (no edge fully inside) by branch and bound."""
    edges = [tuple(e) for e in edges]
    emask = [sum(1 << v for v in e) for e in edges]
    inc = [[] for _ in range(n)]
    for j, e in enumerate(edges):
        for v in e:
            inc[v].append(j)
    best = [0, 0]
    # greedy initial solution
    order = sorted(range(n), key=lambda v: len(inc[v]))
    cur = 0
    for v in order:
        c2 = cur | (1 << v)
        if all((emask[j] & c2) != emask[j] for j in inc[v]):
            cur = c2
    best[0] = bin(cur).count("1")
    best[1] = cur
    full = (1 << n) - 1

    def ub(chosen, cand):
        # greedy disjoint-edge bound: among edges inside chosen|cand with >=1 cand vertex,
        # every pairwise-disjoint (on cand part) family costs one vertex each.
        avail = cand
        tot = bin(chosen).count("1") + bin(cand).count("1")
        both = chosen | cand
        for m in emask:
            if (m & both) == m:
                c = m & cand
                if c and (c & avail) == c:
                    avail &= ~c
                    tot -= 1
        return tot

    def rec(chosen, cand):
        # propagate: remove candidates that would complete an edge
        # (bug fixed 2026-11-28: `both` must be refreshed after every removal, otherwise an edge
        #  that has already lost a vertex is still treated as live and a further vertex is
        #  removed wrongly -> alpha was underestimated on some inputs; found by the MILP cross-check)
        changed = True
        while changed:
            changed = False
            for m in emask:
                if (m & (chosen | cand)) == m:
                    c = m & cand
                    if c and (c & (c - 1)) == 0:  # exactly one candidate left, rest chosen
                        cand &= ~c
                        changed = True
        if cand == 0:
            k = bin(chosen).count("1")
            if k > best[0]:
                best[0] = k
                best[1] = chosen
            return
        if ub(chosen, cand) <= best[0]:
            return
        # pick candidate in most live edges
        both = chosen | cand
        cnt = {}
        for m in emask:
            if (m & both) == m:
                c = m & cand
                while c:
                    b = c & (-c)
                    cnt[b] = cnt.get(b, 0) + 1
                    c ^= b
        if not cnt:
            k = bin(chosen | cand).count("1")
            if k > best[0]:
                best[0] = k
                best[1] = chosen | cand
            return
        b = max(cnt, key=cnt.get)
        # branch: exclude b first (it is the most constrained), then include
        rec(chosen | b, cand & ~b)
        rec(chosen, cand & ~b)

    rec(0, full)
    if want_set:
        return best[0], [v for v in range(n) if best[1] >> v & 1]
    return best[0]


def alpha_milp(n, edges, want_set=False):
    """Independent check through HiGHS (scipy.optimize.milp)."""
    import numpy as np
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import lil_matrix

    if not edges:
        return (n, list(range(n))) if want_set else n
    M = lil_matrix((len(edges), n))
    for j, e in enumerate(edges):
        for v in e:
            M[j, v] = 1
    res = milp(c=-np.ones(n), constraints=LinearConstraint(M.tocsr(), -np.inf, 2),
               integrality=np.ones(n), bounds=Bounds(0, 1),
               options={"mip_rel_gap": 0.0})
    assert res.status == 0, res.message
    x = [int(round(v)) for v in res.x]
    # exact re-validation of the returned set
    for e in edges:
        assert sum(x[v] for v in e) <= 2
    val = sum(x)
    # optimality is certified by HiGHS (gap 0); objective is integral
    assert abs(-res.fun - val) < 1e-6
    if want_set:
        return val, [v for v in range(n) if x[v]]
    return val


def alpha_split(n, edges):
    """Third exact solver: branching with connected-component splitting and memoisation.
    Works on set systems with blocks of size 2 or 3 (blocks shrink when a vertex is taken).
    Fast on chain-like hypergraphs (small separators); independent of alpha_bb and alpha_milp."""
    from functools import lru_cache

    def comps(E):
        par = {}
        def find(v):
            while par[v] != v:
                par[v] = par[par[v]]; v = par[v]
            return v
        for e in E:
            for v in e:
                par.setdefault(v, v)
        for e in E:
            vs = list(e)
            for a, b in zip(vs, vs[1:]):
                ra, rb = find(a), find(b)
                if ra != rb:
                    par[ra] = rb
        groups = {}
        for e in E:
            groups.setdefault(find(next(iter(e))), []).append(e)
        return [frozenset(g) for g in groups.values()]

    @lru_cache(maxsize=None)
    def solve(E):
        """E: frozenset of frozensets (blocks), connected; returns max #vertices of V(E) taken with no block full."""
        V = set()
        deg = {}
        for e in E:
            for v in e:
                V.add(v); deg[v] = deg.get(v, 0) + 1
        if len(E) == 1:
            return len(V) - 1
        v = max(deg, key=lambda w: (deg[w], -w))
        # branch 1: v excluded
        E1 = frozenset(e for e in E if v not in e)
        V1 = set(w for e in E1 for w in e)
        best = (len(V) - 1 - len(V1)) + sum(solve(c) for c in comps(E1))
        # branch 2: v taken -> blocks through v shrink; singleton blocks force exclusions
        blocks = set()
        forced_out = set()
        for e in E:
            if v in e:
                f = e - {v}
                if len(f) == 1:
                    forced_out |= f
                else:
                    blocks.add(f)
            else:
                blocks.add(e)
        blocks = {e for e in blocks if not (e & forced_out)}
        # remove blocks that contain another block (dominated)
        bl = sorted(blocks, key=len)
        keep = []
        for e in bl:
            if not any(k < e for k in keep):
                keep.append(e)
        E2 = frozenset(keep)
        V2 = set(w for e in E2 for w in e)
        val = 1 + (len(V) - 1 - len(forced_out) - len(V2)) + sum(solve(c) for c in comps(E2))
        return max(best, val)

    E0 = frozenset(frozenset(e) for e in edges)
    used = set(v for e in E0 for v in e)
    return (n - len(used)) + sum(solve(c) for c in comps(E0))


def h_of(A, method="bb"):
    A, E = hypergraph(A)
    if method == "bb":
        return alpha_bb(len(A), E)
    return alpha_milp(len(A), E)


def is_sidon(S):
    S = sorted(S)
    d = set()
    for x, y in combinations(S, 2):
        if y - x in d:
            return False
        d.add(y - x)
    return True


def h_definition(A):
    """Literal definition of h by exhausting subsets (small n only)."""
    A = sorted(A)
    n = len(A)
    for k in range(n, 0, -1):
        for S in combinations(A, k):
            if is_sidon(S):
                return k
    return 0
