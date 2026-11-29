#!/usr/bin/env python3
"""Check replay outputs, exact targets, and explicit nonsparsity witnesses."""
from pathlib import Path
import sys
from itertools import combinations
ROOT=Path(__file__).resolve().parent.parent
REPLAY=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT/'logs/finite_replay'
for n,t,expected in [(16,7,7),(18,8,3),(20,9,0),(22,10,0)]:
    path=REPLAY/f'H_{n}.txt'
    old=ROOT/'finite_classification/data'/f'H_{n}_tau{t}.txt'
    assert path.read_bytes()==old.read_bytes()
    lines=path.read_text().splitlines(); assert len(lines)==expected
    for k,line in enumerate(lines,1):
        x=list(map(int,line.split('#')[0].split()[1:])); E=[frozenset(x[i:i+3]) for i in range(0,len(x),3)]
        assert all(len(e)==3 and max(e)<n and min(e)>=0 for e in E)
        assert all(len(a&b)<=1 for a,b in combinations(E,2))
        witness=next((q for j in range(1,len(E)+1) for q in combinations(E,j) if len(set.union(*(set(e) for e in q)))<j+2),None)
        assert witness is not None
        print(f'n={n} survivor {k}: {len(witness)} edges on {len(set.union(*(set(e) for e in witness)))} vertices')
    print(f'PASS n={n}: {expected} abstract classes; all excluded by AP sparsity (or empty list)')
