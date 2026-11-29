"""
classify_n.py -- all linear, F7-free 3-uniform hypergraphs with n vertices, at most n-2 edges and
transversal number exactly t, up to isomorphism (first implementation: peel_drive.py + bin_peel_enum).
usage: python3 src/classify_n.py n t outfile [mmax]
Every line of outfile:  "H <edges...>  # m=<m> type <degrees>"
"""
import sys, time
from peel_drive import classify
from peeltypes import types
n, t, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
mmax = int(sys.argv[4]) if len(sys.argv) > 4 else n - 2
allf = {}
for m in range(mmax, -1, -1):
    ty = types(n, m, t)
    if not ty:
        print(f"m={m}: no peel type survives the counting bound", flush=True)
        continue
    t0 = time.time()
    found = classify(n, m, t, 1, log=lambda s: print(s, flush=True))
    print(f"RESULT n={n} m={m} tau={t}: {len(found)} isomorphism classes ({time.time()-t0:.1f}s)", flush=True)
    for s, (degs, L) in found.items():
        allf[s] = (m, degs)
with open(out, "w") as f:
    for s, (m, degs) in sorted(allf.items(), key=lambda kv: (-kv[1][0], kv[0])):
        f.write("H " + " ".join(f"{a} {b} {c}" for a, b, c in s) + f"  # m={m} type {degs}\n")
print(f"TOTAL n={n} tau={t} m<={mmax}: {len(allf)} isomorphism classes written to {out}")
