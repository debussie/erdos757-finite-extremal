"""validate_check.py -- the second implementation (peel_check.py) against the reference enumeration
(bin_brute_lin): number of F7-free classes with n vertices, m edges, transversal number t.
usage: python3 src/validate_check.py n m t1 [t2 ...]"""
import sys, subprocess, os
from peel_check import classify, has_F7
HERE = os.path.dirname(os.path.abspath(__file__))
n, m = int(sys.argv[1]), int(sys.argv[2])
r = subprocess.run([os.path.join(HERE, "..", "bin_brute_lin"), str(n), str(m)], capture_output=True, text=True)
ref = {}
for line in r.stdout.splitlines():
    p = line.split(); t = int(p[1]); v = list(map(int, p[3:]))
    E = [tuple(v[i:i+3]) for i in range(0, len(v), 3)]
    if not has_F7(E):
        ref[t] = ref.get(t, 0) + 1
ok = True
for t in map(int, sys.argv[3:]):
    c = classify(n, m, t, log=lambda s: None)
    ok &= (c == ref.get(t, 0))
    print(f"n={n} m={m} tau={t}: second implementation {c} F7-free classes, reference {ref.get(t, 0)}")
print("VALIDATION", "PASSED" if ok else "FAILED")
