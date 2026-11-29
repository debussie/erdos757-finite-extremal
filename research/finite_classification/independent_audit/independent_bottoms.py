"""Generate the small bottom graphs by Tutte-barrier templates.

Independent of Claude's edge-addition/isomorph generator. For each barrier
S and component-size partition, generate the connected components by
labelled edge-subset exhaustion, then every possible edge incident to S.
The Tutte upper bound restricts the needed components to at most7 vertices.
Isomorphism is checked by a separate direct adjacency-preserving bijection
search. No external packages or Claude source files are imported.
"""
import json,itertools,time
from pathlib import Path
from functools import lru_cache
from independent_counting import parts,cap,independently_possible

def graph(n,edges):
    g=[0]*n
    for a,b in edges:g[a]|=1<<b;g[b]|=1<<a
    return tuple(g)

def graph_edges(g):
    return tuple((a,b) for a in range(len(g)) for b in range(a+1,len(g)) if g[a]>>b&1)

def connected(g):
    if not g:return True
    found=1;front=1
    while front:
        v=(front&-front).bit_length()-1;front&=front-1
        new=g[v]&~found;found|=new;front|=new
    return found==(1<<len(g))-1

def matching(g):
    @lru_cache(None)
    def f(mask):
        if not mask:return 0
        v=(mask&-mask).bit_length()-1;rem=mask&~(1<<v)
        ans=f(rem);nb=g[v]&rem
        while nb:
            w=(nb&-nb).bit_length()-1;nb&=nb-1
            ans=max(ans,1+f(rem&~(1<<w)))
        return ans
    return f((1<<len(g))-1)

def same(g,h):
    if len(g)!=len(h):return False
    n=len(g);dg=[x.bit_count() for x in g];dh=[x.bit_count() for x in h]
    sg=[(dg[v],tuple(sorted(dg[w] for w in range(n) if g[v]>>w&1))) for v in range(n)]
    sh=[(dh[v],tuple(sorted(dh[w] for w in range(n) if h[v]>>w&1))) for v in range(n)]
    if sorted(sg)!=sorted(sh):return False
    f=[-1]*n
    def rec(left,used):
        if not left:return True
        best=None
        for v in left:
            cand=[w for w in range(n) if not(used>>w&1) and sg[v]==sh[w]
                  and all(((g[v]>>u)&1)==((h[w]>>f[u])&1) for u in range(n) if f[u]>=0)]
            if not cand:return False
            if best is None or len(cand)<len(best[1]):best=(v,cand)
        v,cand=best;remain=[u for u in left if u!=v]
        for w in cand:
            f[v]=w
            if rec(remain,used|(1<<w)):return True
            f[v]=-1
        return False
    return rec(list(range(n)),0)

@lru_cache(None)
def connected_graphs(n,m):
    if n==1:return ((),) if m==0 else ()
    if m<n-1 or m>cap(n):return ()
    assert n<=7,(n,m)
    pairs=list(itertools.combinations(range(n),2));out=[]
    for es in itertools.combinations(pairs,m):
        deg=[0]*n
        ok=True
        for a,b in es:
            deg[a]+=1;deg[b]+=1
            if deg[a]>3 or deg[b]>3:ok=False;break
        if not ok or min(deg)==0:continue
        g=graph(n,es)
        if not connected(g):continue
        if not any(same(g,h) for h in out):out.append(g)
    return tuple(graph_edges(h) for h in out)

def edge_allocations(partition,total_min,total_max):
    ranges=[range((c-1 if c>1 else 0),cap(c)+1) for c in partition]
    for ecounts in itertools.product(*ranges):
        if total_min<=sum(ecounts)<=total_max:yield ecounts

def enumerate_bottom(M,k,E):
    output=[];template_count=0;labelled_completions=0
    for s in range(M+1):
        for partition in parts(M-s):
            if sum(c%2 for c in partition)-s<M-2*k:continue
            if sum(cap(c) for c in partition)+3*s<E:continue
            for ec in edge_allocations(partition,E-3*s,E):
                families=[connected_graphs(c,e) for c,e in zip(partition,ec)]
                if any(not family for family in families):continue
                for blocks in itertools.product(*families):
                    internal=[];off=s
                    for c,edges in zip(partition,blocks):
                        internal.extend((a+off,b+off) for a,b in edges);off+=c
                    need=E-len(internal)
                    deg=[0]*M
                    for a,b in internal:deg[a]+=1;deg[b]+=1
                    potential=[(a,b) for a in range(s) for b in range(a+1,M)
                               if deg[a]<3 and deg[b]<3]
                    template_count+=1
                    for extra in itertools.combinations(potential,need):
                        dd=deg[:];ok=True
                        for a,b in extra:
                            dd[a]+=1;dd[b]+=1
                            if dd[a]>3 or dd[b]>3:ok=False;break
                        if not ok:continue
                        es=internal+list(extra);g=graph(M,es)
                        # Independently check the matching condition, although
                        # the exhibited Tutte barrier already guarantees it.
                        if matching(g)>k:
                            raise AssertionError('Tutte template violated matching bound')
                        labelled_completions+=1
                        if not any(same(g,h) for h in output):output.append(g)
    result={'M':M,'matching_bound':k,'edge_count':E,'classes':len(output),
            'templates':template_count,'labelled_template_completions':labelled_completions,
            'graphs':[list(map(list,graph_edges(g))) for g in output]}
    print({k:v for k,v in result.items() if k!='graphs'},flush=True)
    return result

if __name__=='__main__':
    needed=set()
    for n,t in ((16,7),(18,8),(20,9),(22,10)):
        for m in range(n-1):
            for row in independently_possible(n,m,t):
                for E in range(row['min_L_edges'],row['max_L_edges']+1):
                    needed.add((row['bottom_edges'],row['max_matching'],E))
    start=time.monotonic()
    result=[enumerate_bottom(*x) for x in sorted(needed)]
    Path(__file__).with_name('independent_bottoms.json').write_text(json.dumps(result,indent=2)+'\n')
    print('seconds',time.monotonic()-start)
