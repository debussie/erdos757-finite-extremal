"""
realize_all.py -- exact realisability of abstract hypergraphs as progression hypergraphs of (4,5)-sets.

usage: python3 src/realize_all.py n t infile outfile
  infile : lines "H <edges>" (output of classify_n.py);   t = transversal number (h = n - t)
For every hypergraph: bin_realize_lab lists all admissible midpoint labellings (exact, see its header);
every labelling is then re-confirmed here with exact rational arithmetic (realize.realisable), an explicit
integer point is produced, and that point is verified from the definitions:
   (4,5) property on all 4-subsets, number of progressions, isomorphism type of the progression
   hypergraph, and h by two independent solvers.
Rigid labellings (solution space of dimension 2) give one set up to affine maps; these are collected up to
affine equivalence.  Non-rigid labellings are reported with one sample point and their dimension.
"""
import sys, subprocess, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hyp_tools import read_H, canon_many, HERE
from realize import realisable
from structs import canon
from core import is45_definition, aps, hypergraph, alpha_bb, alpha_milp

def main():
    n, t, infile, outfile = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
    Hs = read_H(infile)
    flags = canon_many([(n, list(E)) for E in Hs])
    inp = "".join(f"{n} " + " ".join(f"{a} {b} {c}" for a, b, c in E) + "\n" for E in Hs)
    t0 = time.time()
    r = subprocess.run([os.path.join(HERE, "..", "bin_realize_lab")], input=inp, capture_output=True, text=True, check=True)
    labs = {}; cur = None; summ = {}
    for line in r.stdout.splitlines():
        p = line.split()
        if p[0] == "G": cur = int(p[1]); labs[cur] = []
        elif p[0] == "R": labs[cur].append((int(p[1]), list(map(int, p[2:]))))
        elif p[0] == "SUMMARY": summ[cur] = line
    print(f"{len(Hs)} hypergraphs, labelling search {time.time()-t0:.1f}s", flush=True)
    sets = {}       # canonical set -> (hypergraph index, labelling)
    nonrigid = []
    n_real_H = 0
    with open(outfile, "w") as out:
        for i, E in enumerate(Hs):
            m = len(E)
            print(summ[i] + f"  sparse={int(flags[i][1])}", flush=True)
            if labs[i]:
                n_real_H += 1
                assert flags[i][1], "realisable but not sparse -- contradiction with the midpoint lemma"
            for dim, mids in labs[i]:
                edges = []
                for e, b in zip(E, mids):
                    a, c = [v for v in e if v != b]
                    edges.append((a, b, c))
                ok, why, X = realisable(n, edges, want_point=True, seed=1)
                assert ok, "modular and rational decisions differ"
                A = sorted(X)
                assert is45_definition(A)[0] and len(aps(A)) == m
                A2, EA = hypergraph(A)
                assert canon_many([(n, [tuple(e) for e in EA])])[0][0] == E, "realised hypergraph differs"
                h1 = alpha_bb(n, EA); h2 = alpha_milp(n, EA)
                assert h1 == h2 == n - t, (h1, h2)
                if dim == 2:
                    c = canon(A)
                    if c not in sets:
                        sets[c] = (i, mids)
                        out.write(f"SET H{i} m={m} h={h1} : " + " ".join(map(str, c)) + "\n")
                else:
                    nonrigid.append((i, dim, mids, A))
                    out.write(f"FAMILY H{i} m={m} h={h1} dim={dim} sample : " + " ".join(map(str, A)) + "\n")
    print(f"RESULT n={n} h={n-t}: {len(Hs)} abstract hypergraphs, {n_real_H} realisable; "
          f"{len(sets)} rigid sets up to affine equivalence; {len(nonrigid)} non-rigid labellings; written to {outfile}")

if __name__ == "__main__":
    main()
