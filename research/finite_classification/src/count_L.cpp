// count_L.cpp -- independent check of the lists of bottom intersection graphs.
// Counts ALL LABELLED simple graphs on M vertices with exactly E edges, maximum degree <= 3 and matching
// number <= NU by plain depth-first search over the vertex pairs in lexicographic order, and tallies them by
// the invariant  {(component size, component edges, sorted component degree sequence)}.
// The driver compares the total with  sum over the isomorphism classes found by peel_drive.py of M!/|Aut|.
// usage: count_L M E NU
#include <bits/stdc++.h>
using namespace std;
int M,E,NU; vector<pair<int,int>> P; int degv[16]; unsigned adjm[16]; unsigned long long total=0; map<string,unsigned long long> tally;
static int mate_[16];
static int maxmatch(unsigned alive){ // exact matching number by branching on the lowest alive vertex
  if(!alive) return 0; int v=__builtin_ctz(alive); unsigned rest=alive&~(1u<<v);
  int best=maxmatch(rest); unsigned nb=adjm[v]&rest;
  while(nb){ int u=__builtin_ctz(nb); nb&=nb-1; best=max(best,1+maxmatch(rest&~(1u<<u))); }
  return best; }
static void leaf(){
  if(maxmatch((1u<<M)-1)>NU) return; total++;
  // component signature
  vector<int> comp(M,-1); vector<string> sig; 
  for(int s=0;s<M;s++) if(comp[s]<0){ vector<int> st={s}; comp[s]=s; vector<int> mem; while(!st.empty()){ int v=st.back(); st.pop_back(); mem.push_back(v); for(int u=0;u<M;u++) if((adjm[v]>>u&1)&&comp[u]<0){comp[u]=s;st.push_back(u);} }
    vector<int> d; int ed=0; for(int v:mem){ d.push_back(degv[v]); ed+=degv[v]; } sort(d.begin(),d.end());
    string t="("+to_string(mem.size())+","+to_string(ed/2)+",["; for(int x:d) t+=to_string(x); t+="])"; sig.push_back(t); }
  sort(sig.begin(),sig.end()); string all; for(auto&t:sig) all+=t; tally[all]++;
}
static void rec(int idx,int chosen,int deficit){
  // deficit = sum over vertices whose pairs are all decided of (3 - deg); final total degree = 2E requires sum(3-deg) = 3M-2E
  if(chosen==E){ leaf(); return; }
  if(idx==(int)P.size()) return;
  if((int)P.size()-idx < E-chosen) return;
  // bound: vertices u < P[idx].first are finished
  int u=P[idx].first, v=P[idx].second;
  // take
  if(degv[u]<3&&degv[v]<3){ degv[u]++;degv[v]++;adjm[u]|=1u<<v;adjm[v]|=1u<<u;
    if(chosen+1<=NU || maxmatch((1u<<M)-1)<=NU) rec(idx+1,chosen+1,deficit);   // matching number is monotone: prune early
    degv[u]--;degv[v]--;adjm[u]&=~(1u<<v);adjm[v]&=~(1u<<u); }
  // skip: if this is the last pair of u, u is finished
  int nd=deficit; if(v==M-1){ nd+=3-degv[u]; if(u==M-2) nd+=3-degv[M-1]; }
  if(nd>3*M-2*E) return;
  rec(idx+1,chosen,nd);
}
int main(int argc,char**argv){ M=atoi(argv[1]);E=atoi(argv[2]);NU=atoi(argv[3]);
  for(int a=0;a<M;a++)for(int b=a+1;b<M;b++)P.push_back({a,b});
  rec(0,0,0);
  printf("M=%d E=%d nu<=%d: labelled graphs %llu\n",M,E,NU,total);
  for(auto&kv:tally) printf("   %llu  %s\n",kv.second,kv.first.c_str());
}
