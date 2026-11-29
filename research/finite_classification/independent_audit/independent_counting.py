"""Independent arithmetic audit of the maximum-degree peeling reduction.

This implementation enumerates integer partitions directly; it does not
import any source from the Claude bundle. Comparison with that bundle is
performed only after the independent answer is recorded.
"""
from functools import lru_cache
from pathlib import Path
import json

@lru_cache(None)
def parts(total, minimum=1):
    if total == 0:
        return ((),)
    out=[]
    for first in range(minimum,total+1):
        for tail in parts(total-first,first):
            out.append((first,)+tail)
    return tuple(out)

def cap(c):
    return min(c*(c-1)//2,3*c//2)

@lru_cache(None)
def edge_bound(M, k):
    if k < 0:
        return -1
    ans=-1
    for removed in range(M+1):
        for partition in parts(M-removed):
            odds=sum(c%2 for c in partition)
            if odds-removed < M-2*k:
                continue
            upper=min(cap(M),3*removed+sum(cap(c) for c in partition))
            ans=max(ans,upper)
    return ans

def independently_possible(n,m,t,dmax=None):
    result=[]
    for removed_edges in range(m+1):
        for increasing in parts(removed_edges,3):
            degrees=tuple(reversed(increasing))
            if dmax is not None and degrees and degrees[0]>dmax:
                continue
            a=len(degrees)
            if a>n:
                continue
            M=m-removed_edges
            max_matching=min(M//2,M-t+a)
            if max_matching<0:
                continue
            low=max(0,3*M-(n-a))
            high=edge_bound(M,max_matching)
            if low<=high:
                result.append(dict(m=m,degrees=degrees,bottom_edges=M,
                                   max_matching=max_matching,min_L_edges=low,
                                   max_L_edges=high,
                                   minimum_isolates=n-a-3*M+low))
    return sorted(result,key=lambda r:(len(r['degrees']),r['degrees']))

if __name__=='__main__':
    out={}
    for n,t in ((16,7),(18,8),(20,9),(22,10)):
        rows=[]
        for m in range(n-1):
            rows += independently_possible(n,m,t)
        out[str(n)]=rows
        print('N',n,'tau',t,'rows',len(rows))
        for row in rows:print(row)
    by_s=[]
    for s in range(5):
        data=[]
        for p in parts(11-s):
            if sum(c%2 for c in p)-s >= 3:
                data.append((min(16,3*s+sum(cap(c) for c in p)),p))
        mx=max(x[0] for x in data)
        winners=[p for value,p in data if value==mx]
        by_s.append(dict(s=s,upper=mx,partitions=winners))
    print('M11_nu4',by_s)
    out['M11_nu4_by_barrier_size']=by_s
    Path(__file__).with_name('independent_counting.json').write_text(json.dumps(out,indent=2)+'\n')
