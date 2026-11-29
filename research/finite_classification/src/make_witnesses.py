"""
make_witnesses.py -- explicit sets showing f(16) <= 10, f(18) <= 11, f(20) <= 12, f(22) <= 13.
Each is a union A u (M*B + T) of two small extremal sets placed so that the union is still a (4,5)-set and
no progression uses points of both parts; then h(union) = h(A) + h(B).
Every set is verified here from the definitions (all 4-subsets; h by two solvers) and the files are then
checked again by the stand-alone program check_definition.cpp.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import is45_definition, hypergraph, alpha_bb, alpha_milp, aps
A14 = [0, 136, 200, 243, 246, 249, 272, 286, 298, 323, 400, 528, 596, 1056]   # h = 8 (Ma-Tang)
A10 = [0, 43, 60, 68, 77, 79, 86, 93, 109, 158]                               # h = 6
A8 = [0, 8, 15, 16, 17, 26, 30, 52]                                           # h = 5
A6 = [0, 4, 7, 8, 9, 14]                                                      # h = 4
def h(A):
    A2, E = hypergraph(A)
    a, b = alpha_bb(len(A2), E), alpha_milp(len(A2), E)
    assert a == b
    return a
def union(A, B):
    hA, hB = h(A), h(B)
    M = 1
    while True:
        M += 1
        for T in (3 * max(A) + 1, 5 * max(A) + 7, 11 * max(A) + 3):
            U = sorted(set(A) | {M * b + T for b in B})
            if len(U) == len(A) + len(B) and is45_definition(U)[0] and len(aps(U)) == len(aps(A)) + len(aps(B)):
                assert h(U) == hA + hB
                return U
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "witnesses")
for name, A, B, target in (("n16_h10", A10, A6, 10), ("n18_h11", A10, A8, 11), ("n20_h12", A14, A6, 12), ("n22_h13", A14, A8, 13)):
    U = union(A, B)
    assert h(U) == target
    open(os.path.join(out, f"witness_{name}.txt"), "w").write(" ".join(map(str, U)) + "\n")
    print(f"{name}: {len(U)} points, (4,5) verified on all 4-subsets, {len(aps(U))} progressions, h = {h(U)}: {U}")
