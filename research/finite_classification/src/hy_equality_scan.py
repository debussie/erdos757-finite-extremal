"""
hy_equality_scan.py -- is the Henning-Yeo inequality 17 tau <= 5 n + 3 m ever an equality?
For every (n, m) with n <= NMAX, 1 <= m <= n(n-1)/6 and 17 | 5n + 3m, classify the linear F7-free
3-graphs with n vertices, m edges and tau = (5n+3m)/17 (first implementation).  Also slack 1 on request.
usage: python3 src/hy_equality_scan.py NMAX [slack]
"""
import sys, time, signal
from peel_drive import classify
from peeltypes import types
NMAX = int(sys.argv[1]); slack = int(sys.argv[2]) if len(sys.argv) > 2 else 0
class TO(Exception): pass
def handler(s, f): raise TO()
signal.signal(signal.SIGALRM, handler)
for n in range(3, NMAX + 1):
    for m in range(1, n * (n - 1) // 6 + 1):
        if (5 * n + 3 * m - slack) % 17: continue
        t = (5 * n + 3 * m - slack) // 17
        if t > m or t < 1: continue
        ty = types(n, m, t)
        if not ty:
            print(f"n={n} m={m} tau={t}: no peel type survives counting -> none", flush=True); continue
        t0 = time.time(); signal.alarm(900)
        try:
            found = classify(n, m, t, 1, log=lambda s: None)
            signal.alarm(0)
            print(f"n={n} m={m} tau={t}: {len(ty)} peel types, {len(found)} F7-free classes ({time.time()-t0:.1f}s)", flush=True)
            for s in found: print("    H " + " ".join(f"{a} {b} {c}" for a, b, c in s), flush=True)
        except TO:
            print(f"n={n} m={m} tau={t}: {len(ty)} peel types, NOT FINISHED within 900 s", flush=True)
