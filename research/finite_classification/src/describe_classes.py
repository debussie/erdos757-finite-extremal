"""describe_classes.py -- for each abstract class in a file: degree sequence, sparsity, the smallest set of
k edges spanning at most k+1 vertices (if any), and containment of F7.
usage: python3 src/describe_classes.py n file"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hyp_tools import read_H
from peel_check import has_F7
n = int(sys.argv[1])
for idx, E in enumerate(read_H(sys.argv[2])):
    m = len(E); deg = [0] * n
    for e in E:
        for v in e: deg[v] += 1
    masks = [sum(1 << v for v in e) for e in E]
    best = None; un = [0] * (1 << m)
    for s in range(1, 1 << m):
        low = (s & -s).bit_length() - 1
        un[s] = un[s & (s - 1)] | masks[low]
        k = bin(s).count("1"); sp = bin(un[s]).count("1")
        if sp < k + 2 and (best is None or k < best[0]):
            best = (k, sp)
    print(f"H{idx}: m={m} degrees {''.join(map(str, sorted(deg, reverse=True)))} F7={'yes' if has_F7(E) else 'no'} "
          + ("sparse" if best is None else f"NOT sparse: {best[0]} edges on {best[1]} vertices"))
