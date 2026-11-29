#!/usr/bin/env python3
"""Short exact certificate for the 30-point construction; stdlib only."""
from itertools import combinations
from fractions import Fraction as Q
from pathlib import Path
from math import comb
from collections import Counter
ROOT=Path(__file__).resolve().parent.parent
G=(0,19,37,38,39,55,59,71,80,105,172,344)
L=(0,172,344); R=(80,59,38)
phi=lambda x: Q(80)-Q(21,172)*x
parts=[set(map(Q,G))]
for _ in range(2): parts.append(set(map(phi,parts[-1])))
assert parts[0]&parts[1]==set(R)
assert parts[1]&parts[2]==set(map(phi,R))
assert not parts[0]&parts[2]
A=sorted(int(x*172**2) for x in set.union(*parts))
assert all((x*172**2).denominator==1 for x in set.union(*parts))
assert A==list(map(int,(ROOT/'witnesses/witness_n30_h17.txt').read_text().split()))
def diffs(S): return [abs(a-b) for a,b in combinations(S,2)]
def aps(S): return {tuple(t) for t in combinations(sorted(S),3) if t[0]+t[2]==2*t[1]}
hist=Counter(len(set(diffs(t))) for t in combinations(A,4))
assert len(A)==30 and min(hist)>=5 and sum(hist.values())==comb(30,4)
assert aps(A)==set.union(*(aps({int(x*172**2) for x in p}) for p in parts))
print('quadruples:',dict(sorted(hist.items())), 'AP count:',len(aps(A)))
# States are masks of the shared triple, 0..6 (7 is prohibited).
M=[[None]*7 for _ in range(7)]; cnt=[[0]*7 for _ in range(7)]
for mask in range(1<<len(G)):
    I={x for j,x in enumerate(G) if mask>>j&1}
    d=diffs(I)
    if len(set(d))!=len(d): continue
    s=sum(1<<i for i,x in enumerate(L) if x in I)
    t=sum(1<<i for i,x in enumerate(R) if x in I)
    assert s<7 and t<7
    k=len(I-set(L)); cnt[s][t]+=1
    M[s][t]=k if M[s][t] is None else max(M[s][t],k)
print('transition M (columns/outgoing and rows/incoming masks 0..6):')
for row in M:print(' '.join('-' if v is None else str(v) for v in row))
v=[s.bit_count() for s in range(7)]
for k in range(3):
    v=[max(v[s]+M[s][t] for s in range(7) if M[s][t] is not None) for t in range(7)]
    print('after copy',k+1,':',v)
assert max(v)==17
print('PASS f(30)<=17 by explicit construction and finite transfer calculation.')
print('Ma–Tang Lemma 2.4 + Henning–Yeo Theorem 5.3 give f(30)>=(9*30+6+16)//17=17.')
