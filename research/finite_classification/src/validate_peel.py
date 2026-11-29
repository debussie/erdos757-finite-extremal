"""
validate_peel.py -- compare the peel classification (peel_drive.py + bin_peel_enum) with the independent
level-wise reference enumeration (bin_brute_lin) : for given (n, m) and each transversal number t in the
requested list, the two SETS of canonical forms must be identical.
usage: python3 src/validate_peel.py n m t1 [t2 ...]
"""
import sys, subprocess, os, time
from peel_drive import classify
HERE = os.path.dirname(os.path.abspath(__file__))
n, m = int(sys.argv[1]), int(sys.argv[2]); ts = [int(x) for x in sys.argv[3:]]
t0 = time.time()
r = subprocess.run([os.path.join(HERE, "..", "bin_brute_lin"), str(n), str(m)], capture_output=True, text=True)
ref = {}
for line in r.stdout.splitlines():
    p = line.split(); t = int(p[1]); v = list(map(int, p[3:]))
    ref.setdefault(t, set()).add(tuple(tuple(v[i:i+3]) for i in range(0, len(v), 3)))
print(f"reference: n={n} m={m}: " + ", ".join(f"tau={t}: {len(s)}" for t, s in sorted(ref.items())) + f"  ({time.time()-t0:.1f}s)")
ok = True
for t in ts:
    t0 = time.time()
    found = set(classify(n, m, t, 0, log=lambda *a: None).keys())
    same = (found == ref.get(t, set()))
    ok &= same
    print(f"  tau={t}: peel {len(found)} classes, reference {len(ref.get(t, set()))} classes, identical sets: {same}  ({time.time()-t0:.1f}s)")
print("VALIDATION", "PASSED" if ok else "FAILED")
