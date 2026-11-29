"""
peel_drive.py -- driver for the "bottom + stars" classification of linear 3-uniform hypergraphs with
n vertices, m edges and transversal number t  (REPORT sections 2 and 3).

For every peel type that survives the counting bound (peeltypes.py) it
  1. generates, up to isomorphism, every admissible intersection graph L of the bottom
     (simple, maximum degree <= 3, mb vertices, matching number <= nu_max, E edges),
  2. builds the bottom hypergraph B (one hyperedge per vertex of L, one shared vertex per edge of L,
     private vertices to fill each hyperedge to size 3, isolated vertices up to n - a),
  3. calls bin_peel_enum, which adds the peeled vertices back in every possible way and prints the
     canonical form of every resulting hypergraph with transversal number t.

usage: python3 src/peel_drive.py n m t f7flag [outfile]
   m is the exact number of edges.   f7flag = 1: discard hypergraphs containing F7 during the search.
"""
import sys, subprocess, itertools, time, os
from peeltypes import types

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, "..", "bin_peel_enum")


# ---------------- graphs L: generation up to isomorphism (independent small canonical form) ----------------
def gcanon(M, edges):
    """canonical form of a simple graph on M vertices: minimum over colour-refinement-compatible labellings"""
    adj = [set() for _ in range(M)]
    for u, v in edges:
        adj[u].add(v); adj[v].add(u)

    def refine(col):
        while True:
            sig = [(col[v], tuple(sorted(col[u] for u in adj[v]))) for v in range(M)]
            rk = {s: i for i, s in enumerate(sorted(set(sig)))}
            new = [rk[s] for s in sig]
            if len(rk) == len(set(col)):
                return new
            col = new

    best = [None]

    def rec(col):
        col = refine(col)
        cells = {}
        for v, c in enumerate(col):
            cells.setdefault(c, []).append(v)
        if len(cells) == M:
            f = tuple(sorted(tuple(sorted((col[u], col[v]))) for u, v in edges))
            if best[0] is None or f < best[0]:
                best[0] = f
            return
        c = min((c for c in cells if len(cells[c]) > 1), key=lambda c: (len(cells[c]), c))
        reps = []
        for v in cells[c]:
            if any(adj[u] - {v} == adj[v] - {u} for u in reps):
                continue
            reps.append(v)
        for v in reps:
            c2 = [2 * x + 1 for x in col]
            c2[v] = 2 * col[v]
            rec(c2)

    rec([0] * M)
    return best[0]


def matching_number(M, edges):
    adj = [0] * M
    for u, v in edges:
        adj[u] |= 1 << v; adj[v] |= 1 << u
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def f(mask):
        if mask == 0:
            return 0
        v = (mask & -mask).bit_length() - 1
        rest = mask & ~(1 << v)
        best = f(rest)
        nb = adj[v] & rest
        while nb:
            u = (nb & -nb).bit_length() - 1
            nb &= nb - 1
            best = max(best, 1 + f(rest & ~(1 << u)))
        return best
    return f((1 << M) - 1)


_graph_cache = {}


def subcubic_graphs(M, nu_max, E):
    """all simple graphs on M vertices, max degree <= 3, matching number <= nu_max, exactly E edges, up to iso.
    Level-wise generation (the property is closed under deleting edges)."""
    key = (M, nu_max)
    if key not in _graph_cache:
        _graph_cache[key] = [{(): []}]
    levels = _graph_cache[key]
    while len(levels) <= E:
        nxt = {}
        for edges in levels[-1].values():
            deg = [0] * M
            es = set(edges)
            for u, v in edges:
                deg[u] += 1; deg[v] += 1
            for u in range(M):
                if deg[u] >= 3:
                    continue
                for v in range(u + 1, M):
                    if deg[v] >= 3 or (u, v) in es:
                        continue
                    e2 = edges + [(u, v)]
                    if matching_number(M, e2) > nu_max:
                        continue
                    c = gcanon(M, e2)
                    if c not in nxt:
                        nxt[c] = e2
        levels.append(nxt)
    return list(levels[E].values())


def bottom_from_L(M, Ledges, extras):
    he = [[] for _ in range(M)]
    vid = 0
    for u, v in Ledges:
        he[u].append(vid); he[v].append(vid); vid += 1
    for i in range(M):
        while len(he[i]) < 3:
            he[i].append(vid); vid += 1
    return [tuple(h) for h in he], vid + extras


def run_enum(n, t, f7, bedges, nvb, stars, timeout=None):
    inp = f"{n} {t} {f7}\n{len(bedges)}\n" + "".join(f"{a} {b} {c}\n" for a, b, c in bedges) + f"{nvb}\n{len(stars)} " + " ".join(map(str, stars)) + "\n"
    r = subprocess.run([BIN], input=inp, capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    sols = []
    for line in r.stdout.splitlines():
        if line.startswith("H"):
            v = list(map(int, line.split()[1:]))
            sols.append(tuple(tuple(v[i:i + 3]) for i in range(0, len(v), 3)))
    return sols, r.stderr.strip()


def classify(n, m, t, f7, log=print, dmax=None):
    found = {}
    for ty in types(n, m, t, dmax):
        degs = ty["degs"]; a = len(degs); mb = ty["mb"]
        stars = list(reversed(degs))
        tot_b = 0; tot_s = 0; t0 = time.time()
        for E in range(ty["E_min"], ty["E_max"] + 1):
            extras = (n - a) - (3 * mb - E)
            if extras < 0:
                continue
            Ls = subcubic_graphs(mb, ty["nu_max"], E)
            log(f"type {degs}, m={m}: |E(L)|={E}: {len(Ls)} bottom graphs (extras {extras})")
            for Ledges in Ls:
                bedges, nvb = bottom_from_L(mb, Ledges, extras)
                assert nvb == n - a
                sols, err = run_enum(n, t, f7, bedges, nvb, stars)
                tot_b += 1; tot_s += len(sols)
                log(f"    L={Ledges}: {err.splitlines()[-1] if err else ''}")
                for s in sols:
                    found.setdefault(s, (degs, tuple(Ledges)))
        log(f"type {degs}, m={m}: {tot_b} bottoms, {tot_s} classes (per bottom, summed), {time.time()-t0:.1f}s")
    return found


if __name__ == "__main__":
    n, m, t, f7 = (int(x) for x in sys.argv[1:5])
    out = sys.argv[5] if len(sys.argv) > 5 else None
    found = classify(n, m, t, f7)
    print(f"RESULT n={n} m={m} tau={t} f7flag={f7}: {len(found)} isomorphism classes")
    if out:
        with open(out, "w") as f:
            for s, (degs, L) in sorted(found.items()):
                f.write("H " + " ".join(f"{a} {b} {c}" for a, b, c in s) + f"   # type {degs}\n")
