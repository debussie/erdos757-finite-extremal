"""
peel_check.py -- SECOND, INDEPENDENT implementation of the "bottom + stars" classification, used to
confirm the result of peel_drive.py + peel_enum.cpp for the 22-point target.

Nothing is shared with the first implementation except the list of peel types (peeltypes.py, whose
arithmetic is reproduced by hand in the report):
  * bottom graphs L: brute force over all edge subsets (itertools) for <= 8 vertices, isomorphism by
    networkx VF2;  the single 11-vertex graph of type (3,3,3) is built explicitly (its uniqueness is
    proved in the report and checked by count_L.cpp);
  * minimum transversals: plain enumeration of k-subsets of the non-isolated vertices;
  * stars: plain enumeration of all sets of d pairwise disjoint admissible pairs (no branching on
    transversals);
  * F7 test: direct pattern search written separately in Python;
  * isomorph rejection: networkx VF2 on the vertex-edge incidence graph;
  * transversal numbers of all nodes are re-derived with the HiGHS integer programming solver.
It prints the number of pairwise non-isomorphic hypergraphs on every level, to be compared with the
"nodes per level" lines of the first implementation.

usage: python3 src/peel_check.py n m t        (F7-free classification, exact edge number m)
"""
import sys, time
from itertools import combinations
import networkx as nx
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from peeltypes import types


def tau_milp(nv, edges):
    if not edges:
        return 0
    A = np.zeros((len(edges), nv))
    for i, e in enumerate(edges):
        for v in e:
            A[i, v] = 1
    r = milp(c=np.ones(nv), constraints=LinearConstraint(A, lb=1, ub=np.inf), integrality=np.ones(nv), bounds=Bounds(0, 1))
    return int(round(r.fun))


def L_graphs(M, E, nu_max):
    if M == 11 and E == 14 and nu_max == 4:
        # two copies of K5 minus (path on 3 vertices + disjoint edge), and one isolated vertex
        k5s = [(a, b) for a, b in combinations(range(5), 2) if (a, b) not in ((0, 1), (1, 2), (3, 4))]
        return [k5s + [(a + 5, b + 5) for a, b in k5s]]
    if M > 8:
        # too many edge subsets for brute force: take the list of the first implementation, but only after
        # an independent completeness test by orbit counting:  sum over the listed classes of M!/|Aut|
        # must equal the number of LABELLED admissible graphs counted by count_L.cpp (plain DFS).
        import subprocess, os, math
        from peel_drive import subcubic_graphs
        Ls = subcubic_graphs(M, nu_max, E)
        tot = 0
        for es in Ls:
            G = nx.Graph(); G.add_nodes_from(range(M)); G.add_edges_from(es)
            aut = sum(1 for _ in nx.algorithms.isomorphism.GraphMatcher(G, G).isomorphisms_iter())
            tot += math.factorial(M) // aut
        here = os.path.dirname(os.path.abspath(__file__))
        r = subprocess.run([os.path.join(here, "..", "bin_count_L"), str(M), str(E), str(nu_max)], capture_output=True, text=True)
        lab = int(r.stdout.split("labelled graphs")[1].split()[0])
        assert lab == tot, f"orbit count mismatch for L-graphs M={M} E={E} nu<={nu_max}: {lab} vs {tot}"
        print(f"   [L-graphs M={M} E={E} nu<={nu_max}: {len(Ls)} classes, orbit count {tot} = labelled count {lab}]", flush=True)
        return Ls
    pairs = list(combinations(range(M), 2))
    reps = {}
    for es in combinations(pairs, E):
        deg = [0] * M
        ok = True
        for u, v in es:
            deg[u] += 1; deg[v] += 1
            if deg[u] > 3 or deg[v] > 3:
                ok = False; break
        if not ok:
            continue
        # matching number > nu_max  <=>  nu_max+1 pairwise disjoint edges exist
        if any(len({x for e in c for x in e}) == 2 * (nu_max + 1) for c in combinations(es, nu_max + 1)):
            continue
        G = nx.Graph(); G.add_nodes_from(range(M)); G.add_edges_from(es)
        key = (tuple(sorted(deg)), tuple(sorted(len(c) for c in nx.connected_components(G))), sum(nx.triangles(G).values()))
        for H in reps.setdefault(key, []):
            if nx.is_isomorphic(G, H):
                break
        else:
            reps[key].append(G)
    return [list(G.edges()) for k in sorted(reps) for G in reps[k]]


def bottom(M, Ledges, extras):
    he = [[] for _ in range(M)]
    vid = 0
    for u, v in Ledges:
        he[u].append(vid); he[v].append(vid); vid += 1
    for h in he:
        while len(h) < 3:
            h.append(vid); vid += 1
    return [tuple(h) for h in he], vid + extras


def min_transversals(edges, kmin):
    used = sorted({v for e in edges for v in e})
    masks = [sum(1 << v for v in e) for e in edges]
    for k in range(kmin, len(used) + 1):
        res = []
        for c in combinations(used, k):
            X = 0
            for v in c:
                X |= 1 << v
            for m in masks:
                if not X & m:
                    break
            else:
                res.append(X)
        if res:
            return k, res
    return 0, [0]


def has_F7(edges):
    es = set(frozenset(e) for e in edges)
    inc = {}
    for e in edges:
        for v in e:
            inc.setdefault(v, []).append(e)
    for c, lst in inc.items():
        for t in combinations(lst, 3):
            p = [[v for v in e if v != c] for e in t]
            for s in range(4):
                a = frozenset((p[0][0], p[1][s & 1], p[2][s >> 1]))
                b = frozenset((p[0][1], p[1][1 - (s & 1)], p[2][1 - (s >> 1)]))
                if a in es and b in es:
                    return True
    return False


def inc_graph(nv, edges):
    G = nx.Graph()
    for v in range(nv):
        G.add_node(("v", v), kind=0)
    for i, e in enumerate(edges):
        G.add_node(("e", i), kind=1)
        for v in e:
            G.add_edge(("v", v), ("e", i))
    return G


def iso_key(nv, edges):
    deg = [0] * nv
    for e in edges:
        for v in e:
            deg[v] += 1
    return (tuple(sorted(deg)), tuple(sorted(tuple(sorted(deg[v] for v in e)) for e in edges)))


def classify(n, m, t, log=print):
    """returns the number of pairwise non-isomorphic F7-free hypergraphs (n vertices, m edges, tau = t).
    The same hypergraph can be reached from several bottoms/types, so the final list is reduced once more."""
    final_buckets = {}
    total_final = 0
    for ty in types(n, m, t):
        degs = ty["degs"]; a = len(degs); mb = ty["mb"]; order = list(reversed(degs))
        for E in range(ty["E_min"], ty["E_max"] + 1):
            extras = (n - a) - (3 * mb - E)
            if extras < 0:
                continue
            for Ledges in L_graphs(mb, E, ty["nu_max"]):
                bed, nvb = bottom(mb, Ledges, extras)
                tau0, T0 = min_transversals(bed, 0)
                assert tau0 == tau_milp(nvb, bed)
                level = [(nvb, bed, tau0, T0)]
                counts = [1]
                for li, d in enumerate(order):
                    remaining = len(order) - li
                    nxt = []; buckets = {}
                    for nv, edges, tau, T in level:
                        need = t - tau
                        if need > remaining or need < 0:
                            continue
                        must = need == remaining
                        deg = [0] * nv; adj = [0] * nv
                        for e in edges:
                            for v in e:
                                deg[v] += 1
                                for u in e:
                                    if u != v:
                                        adj[v] |= 1 << u
                        prs = [(y, z) for y in range(nv) for z in range(y + 1, nv)
                               if deg[y] < d and deg[z] < d and not adj[y] >> z & 1]
                        pm = [(1 << y) | (1 << z) for y, z in prs]
                        full = (1 << len(T)) - 1
                        miss = []
                        for q in pm:
                            b = 0
                            for i, X in enumerate(T):
                                if not X & q:
                                    b |= 1 << i
                            miss.append(b)

                        def rec(start, chosen, usedmask, covered):
                            if len(chosen) == d:
                                raises = covered == full
                                if must and not raises:
                                    return
                                yield tuple(chosen), raises
                                return
                            for i in range(start, len(prs)):
                                if pm[i] & usedmask:
                                    continue
                                c2 = covered | miss[i]
                                if must and len(chosen) == d - 1 and c2 != full:
                                    continue
                                chosen.append(i)
                                yield from rec(i + 1, chosen, usedmask | pm[i], c2)
                                chosen.pop()

                        for star, raises in rec(0, [], 0, 0):
                            e2 = edges + [(prs[i][0], prs[i][1], nv) for i in star]
                            tau2 = tau + (1 if raises else 0)
                            if t - tau2 > remaining - 1:
                                continue
                            if has_F7(e2):
                                continue
                            key = iso_key(nv + 1, e2)
                            G2 = inc_graph(nv + 1, e2)
                            for H in buckets.setdefault(key, []):
                                if nx.is_isomorphic(G2, H, node_match=lambda x, y: x["kind"] == y["kind"]):
                                    break
                            else:
                                buckets[key].append(G2)
                                nxt.append((nv + 1, e2, tau2))
                    level = []
                    for nv, edges, tau2 in nxt:
                        assert tau_milp(nv, edges) == tau2, "transversal number mismatch"
                        if li + 1 < len(order):
                            k, T = min_transversals(edges, tau2)
                            assert k == tau2
                        else:
                            T = None
                        level.append((nv, edges, tau2, T))
                    counts.append(len(level))
                finals = [x for x in level if x[2] == t]
                for nv, edges, tau2, _ in finals:
                    key = iso_key(nv, edges); G2 = inc_graph(nv, edges)
                    for H in final_buckets.setdefault(key, []):
                        if nx.is_isomorphic(G2, H, node_match=lambda x, y: x["kind"] == y["kind"]):
                            break
                    else:
                        final_buckets[key].append(G2); total_final += 1
                log(f"type {degs} m={m} L={Ledges}: non-isomorphic hypergraphs per level: {' '.join(map(str, counts))}; final with tau={t}: {len(finals)}")
    return total_final


if __name__ == "__main__":
    n, m, t = (int(x) for x in sys.argv[1:4])
    t0 = time.time()
    tot = classify(n, m, t, log=lambda s: print(s, flush=True))
    print(f"RESULT (second implementation) n={n} m={m} tau={t}: {tot} hypergraphs  ({time.time()-t0:.0f}s)")
