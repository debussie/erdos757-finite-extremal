"""
forbidden_census.py -- minimal forbidden configurations for progression hypergraphs of (4,5)-sets.
Input: data/connected_le8.txt (all connected linear 3-graphs with <= 8 edges, from gen_connected) and
data/connected_le8_sub.txt (output of "bin_realize_lab 1 1": does some (4,5)-set contain it as a
sub-hypergraph of its progression hypergraph?).  A configuration is MINIMAL forbidden if it is not
realisable but every hypergraph obtained by deleting one edge is (componentwise).
Since realisability is closed under sub-hypergraphs and disjoint unions, a linear 3-graph with at most 8
edges occurs in some (4,5)-set iff it contains none of the minimal forbidden configurations listed.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hyp_tools import canon_many
from peel_check import has_F7
graphs = []
for line in open(sys.argv[1]):
    v = list(map(int, line.split())); graphs.append((v[0], tuple(tuple(v[i:i+3]) for i in range(1, len(v), 3))))
real = [int(line.split()[-1]) > 0 for line in open(sys.argv[2]) if line.startswith("SUMMARY")]
assert len(real) == len(graphs)
table = {E: r for (n, E), r in zip(graphs, real)}
def components(E):
    comps = []
    for e in E:
        hit = [c for c in comps if any(set(e) & set(f) for f in c)]
        new = [e] + [f for c in hit for f in c]
        comps = [c for c in comps if c not in hit] + [new]
    return comps
def relabel(E):
    vs = sorted({v for e in E for v in e}); ix = {v: i for i, v in enumerate(vs)}
    return len(vs), [tuple(ix[v] for v in e) for e in E]
def sparse(E):
    m = len(E)
    for s in range(1, 1 << m):
        vs = set()
        for i in range(m):
            if s >> i & 1: vs |= set(E[i])
        if len(vs) < bin(s).count("1") + 2: return False
    return True
minimal = []
for (n, E), r in zip(graphs, real):
    if r: continue
    ok = True
    for i in range(len(E)):
        rest = E[:i] + E[i+1:]
        items = [relabel(c) for c in components(rest)]
        for (cE, _) in canon_many(items):
            if not table[cE]: ok = False
        if not ok: break
    if ok: minimal.append((n, E))
print("edges: connected classes / not realisable / minimal forbidden")
for m in range(1, 9):
    print(f"  {m}: {sum(1 for n, E in graphs if len(E) == m)} / {sum(1 for (n, E), r in zip(graphs, real) if len(E) == m and not r)} / {sum(1 for n, E in minimal if len(E) == m)}")
print("minimal forbidden configurations (n vertices; edges; F7?; sparse = every k edges span >= k+2 vertices?):")
for n, E in minimal:
    print(f"  m={len(E)} n={n} F7={'yes' if has_F7(E) else 'no'} sparse={'yes' if sparse(E) else 'no'} : " + " ".join("".join(chr(97 + v) for v in e) for e in E))
