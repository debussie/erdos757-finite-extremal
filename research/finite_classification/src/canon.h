// canon.h -- canonical form of a 3-uniform hypergraph on n <= 32 labelled vertices (isolated vertices allowed).
// Method: colour refinement + individualisation of the smallest non-trivial cell, keeping the
// lexicographically smallest relabelled sorted edge list.  Vertices of a cell that are "twins"
// (transposing them is an automorphism) are branched on only once.
// Two hypergraphs get the same canonical form if and only if they are isomorphic:
//   "only if" is automatic (the form is a relabelling of the input);
//   "if" holds because every choice made depends only on the isomorphism type of the coloured hypergraph.
#ifndef CANON_H
#define CANON_H
#include <bits/stdc++.h>
struct Canon {
  int n; std::vector<std::array<int,3>> E; std::vector<std::vector<int>> inc;
  std::vector<std::array<int,3>> best; bool have; unsigned long long leaves;
  int refine(std::vector<int>&col){
    int ncls; { std::set<int> s(col.begin(),col.end()); ncls=s.size(); }
    while(true){
      std::vector<std::pair<std::vector<int>,int>> sig(n);
      for(int v=0;v<n;v++){ std::vector<std::pair<int,int>> ps;
        for(int e:inc[v]){ int a=-1,b=-1; for(int x:E[e]) if(x!=v){ if(a<0)a=col[x]; else b=col[x]; } if(a>b) std::swap(a,b); ps.push_back({a,b}); }
        std::sort(ps.begin(),ps.end()); std::vector<int> s; s.push_back(col[v]); for(auto&p:ps){s.push_back(p.first);s.push_back(p.second);} sig[v]={s,v}; }
      std::sort(sig.begin(),sig.end());
      std::vector<int> nc(n); int r=-1; for(int i=0;i<n;i++){ if(i==0||sig[i].first!=sig[i-1].first) r++; nc[sig[i].second]=r; }
      col=nc; if(r+1==ncls) return ncls; ncls=r+1; }
  }
  bool twins(int u,int v){
    std::vector<std::pair<int,int>> A,B;
    for(int e:inc[u]){ bool hasv=false; int a=-1,b=-1; for(int x:E[e]){ if(x==v)hasv=true; if(x!=u){ if(a<0)a=x; else b=x; } } if(hasv) continue; if(a>b)std::swap(a,b); A.push_back({a,b}); }
    for(int e:inc[v]){ bool hasu=false; int a=-1,b=-1; for(int x:E[e]){ if(x==u)hasu=true; if(x!=v){ if(a<0)a=x; else b=x; } } if(hasu) continue; if(a>b)std::swap(a,b); B.push_back({a,b}); }
    std::sort(A.begin(),A.end()); std::sort(B.begin(),B.end()); return A==B;
  }
  void rec(std::vector<int> col){
    int ncls=refine(col);
    if(ncls==n){ leaves++; std::vector<std::array<int,3>> f; for(auto&e:E){ std::array<int,3> t={col[e[0]],col[e[1]],col[e[2]]}; std::sort(t.begin(),t.end()); f.push_back(t); }
      std::sort(f.begin(),f.end()); if(!have||f<best){best=f;have=true;} return; }
    std::vector<int> cnt(ncls,0); for(int v=0;v<n;v++) cnt[col[v]]++;
    int tc=-1; for(int c=0;c<ncls;c++) if(cnt[c]>1 && (tc<0||cnt[c]<cnt[tc])) tc=c;
    std::vector<int> mem; for(int v=0;v<n;v++) if(col[v]==tc) mem.push_back(v);
    std::vector<int> reps;
    for(int v:mem){ bool dup=false; for(int u:reps) if(twins(u,v)){dup=true;break;} if(!dup) reps.push_back(v); }
    for(int v:reps){ std::vector<int> c2(n); for(int x=0;x<n;x++) c2[x]=2*col[x]+1; c2[v]=2*col[v]; rec(c2); }
  }
  std::vector<std::array<int,3>> run(int n_,const std::vector<std::array<int,3>>&E_){
    n=n_; E=E_; inc.assign(n,{}); for(size_t i=0;i<E.size();i++) for(int v:E[i]) inc[v].push_back(i);
    have=false; leaves=0; best.clear(); rec(std::vector<int>(n,0)); return best; }
};
#endif
