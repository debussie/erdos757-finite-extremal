"""compare_impl_logs.py -- per-bottom, per-level node counts of the two implementations must coincide.
usage: python3 src/compare_impl_logs.py <first-implementation logs...> -- <second-implementation logs...>"""
import re, sys
i = sys.argv.index("--"); A_files, B_files = sys.argv[1:i], sys.argv[i+1:]
def norm(L): return tuple(sorted(tuple(sorted(e)) for e in eval(L)))
A = {}; B = {}
for fn in A_files:
    ty = None
    for line in open(fn):
        m = re.match(r"type \(([\d, ]+)\), m=(\d+): \|E\(L\)\|", line)
        if m: ty = (tuple(int(x) for x in m.group(1).replace(" ", "").split(",") if x), int(m.group(2)))
        m = re.match(r"\s+L=(\[.*\]): nodes per level: ([\d ]+);", line)
        if m: A.setdefault(ty, []).append(tuple(map(int, m.group(2).split())))
import os
NSEL = os.environ.get("NSEL")          # optional: only blocks of the second log whose RESULT line has this n
for fn in B_files:
    block = []
    for line in open(fn):
        m = re.match(r"type \(([\d, ]+)\) m=(\d+) L=.*per level: ([\d ]+);", line)
        if m:
            ty = (tuple(int(x) for x in m.group(1).replace(" ", "").split(",") if x), int(m.group(2)))
            block.append((ty, tuple(map(int, m.group(3).split()))))
        m = re.match(r"RESULT \(second implementation\) n=(\d+) ", line)
        if m:
            if NSEL is None or m.group(1) == NSEL:
                for ty, c in block: B.setdefault(ty, []).append(c)
            block = []
ok = True; nb = 0
for k in sorted(set(A) | set(B)):
    a, b = sorted(A.get(k, [])), sorted(B.get(k, []))
    # the first implementation does not reduce the last level by isomorphism: compare all but the last entry there
    same = [x[:-1] for x in a] == [x[:-1] for x in b]
    ok &= same; nb += len(a)
    print(f"type {k[0]} m={k[1]}: bottoms {len(a)} / {len(b)}; counts on all intermediate levels " + ("identical" if same else "DIFFERENT"))
print(f"{nb} bottoms compared:", "ALL IDENTICAL" if ok else "MISMATCH")
