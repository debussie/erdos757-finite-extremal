"""compare_census10.py -- the 10-point sets with 8 progressions and h = 6 obtained in round 3
(abstract classification + realisation) against the round-1 census of saturated sets (sorted midpoint
structures, file sat_r8_alpha6.txt).  Both lists are reduced to canonical forms up to affine maps.
usage: python3 src/compare_census10.py <round1 census file> <round3 set file>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from structs import solve_structure, to_int_set, canon
old = set()
nlines = 0
for line in open(sys.argv[1]):
    if not line.startswith("S"): continue
    nlines += 1
    struct = [tuple(int(t) for t in tok.split(",")) for tok in line.split(":")[1].split()]
    old.add(canon(to_int_set(solve_structure(struct))))
new = set()
for line in open(sys.argv[2]):
    if line.startswith("SET") and " m=8 " in line:
        new.add(tuple(int(x) for x in line.split(":")[1].split()))
print(f"round-1 census: {nlines} structures, {len(old)} sets up to affine equivalence")
print(f"round-3 pipeline: {len(new)} sets up to affine equivalence")
print("identical lists:", old == new)
