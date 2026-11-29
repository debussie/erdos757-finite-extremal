"""
census_verify.py -- independent verification of the forbidden-configuration census.
(a) every configuration reported realisable gets an explicit certificate: an integer set that is a
    (4,5)-set by the literal definition and contains all edges as 3-term progressions;
(b) every configuration with <= 6 edges, and every MINIMAL forbidden configuration (<= 8 edges), is
    re-decided by a separate exact program (Fractions, plain loop over all midpoint labellings).
Non-minimal forbidden configurations contain a minimal one, so (a) + (b) confirm the whole census.
usage: python3 src/census_verify.py data/connected_le8.txt outfile_certificates
"""
import sys, os, subprocess, random
from fractions import Fraction
from itertools import product, combinations
from math import lcm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hyp_tools import HERE
from realize import nullspace
from core import is45_definition, aps

def exact_sub_realisable(n, E):
    """plain exact decision: some labelling with distinct midpoints whose solution space contains a (4,5)-set"""
    for mids in product(range(3), repeat=len(E)):
        ms = [e[k] for e, k in zip(E, mids)]
        if len(set(ms)) < len(E): continue
        edges = [tuple([v for v in e if v != b][:1] + [b] + [v for v in e if v != b][1:]) for e, b in zip(E, ms)]
        B = nullspace(n, edges)
        col = [tuple(b[i] for b in B) for i in range(n)]
        if len(set(col)) < n: continue
        sums = {}; bad = False
        for i, j in combinations(range(n), 2):
            s = tuple(x + y for x, y in zip(col[i], col[j]))
            if s in sums: bad = True; break
            sums[s] = (i, j)
        if bad: continue
        forced = [frozenset((k,) + sums[tuple(2 * x for x in col[k])]) for k in range(n) if tuple(2 * x for x in col[k]) in sums]
        if any(len(p & q) >= 2 for p, q in combinations(forced, 2)): continue
        return True
    return False

graphs = []
for line in open(sys.argv[1]):
    v = list(map(int, line.split())); graphs.append((v[0], [tuple(v[i:i+3]) for i in range(1, len(v), 3)]))
inp = "".join(f"{n} " + " ".join(f"{a} {b} {c}" for a, b, c in E) + "\n" for n, E in graphs)
r = subprocess.run([os.path.join(HERE, "..", "bin_realize_lab"), "1", "1"], input=inp, capture_output=True, text=True, check=True)
labs = []; cur = None
for line in r.stdout.splitlines():
    p = line.split()
    if p[0] == "G": cur = None
    elif p[0] == "R": cur = list(map(int, p[2:]))
    elif p[0] == "SUMMARY": labs.append(cur)
assert len(labs) == len(graphs)
rng = random.Random(757); ncert = 0
with open(sys.argv[2], "w") as out:
    for (n, E), mids in zip(graphs, labs):
        if mids is None: continue
        edges = [tuple([v for v in e if v != b][:1] + [b] + [v for v in e if v != b][1:]) for e, b in zip(E, mids)]
        B = nullspace(n, edges)
        while True:
            w = [rng.randint(-10**4, 10**4) for _ in B]
            x = [sum(wi * b[i] for wi, b in zip(w, B)) for i in range(n)]
            den = 1
            for v in x: den = lcm(den, v.denominator)
            X = [int(v * den) for v in x]
            if len(set(X)) < n or not is45_definition(X)[0]: continue
            P = {frozenset(t) for t in aps(X)}
            assert all(frozenset(X[v] for v in e) in P for e in E)
            break
        ncert += 1
        out.write(" ".join(f"{a} {b} {c}" for a, b, c in E) + " | " + " ".join(map(str, X)) + "\n")
print(f"(a) realisable configurations: {ncert}, each certified by an explicit (4,5)-set (written to {sys.argv[2]})")
small = [(n, E, m is not None) for (n, E), m in zip(graphs, labs) if len(E) <= 6]
agree = sum(1 for n, E, r0 in small if exact_sub_realisable(n, E) == r0)
print(f"(b1) configurations with <= 6 edges re-decided by the exact Python program: {len(small)}, agreement {agree}")
mins = set()
for line in open(os.path.join(HERE, "..", "logs", "forbidden_census.log")):
    if line.strip().startswith("m=") and ":" in line:
        mins.add(tuple(sorted(tuple(sorted(ord(c) - 97 for c in w)) for w in line.split(":")[1].split())))
chk = [(n, E) for (n, E), m in zip(graphs, labs) if tuple(sorted(tuple(sorted(e)) for e in E)) in mins]
res = [exact_sub_realisable(n, E) for n, E in chk]
print(f"(b2) minimal forbidden configurations re-decided by the exact Python program: {len(chk)}, found realisable: {sum(res)}")
print("CENSUS VERIFIED" if agree == len(small) and len(chk) == len(mins) and not any(res) else "CENSUS CHECK FAILED")
