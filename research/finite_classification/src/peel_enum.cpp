// peel_enum.cpp -- exhaustive enumeration of linear 3-uniform hypergraphs H that arise from a given
// "bottom" hypergraph B (maximum degree <= 2) by adding back the peeled vertices.
//
// Setting (REPORT section 2).  Peeling H: delete a vertex of maximum degree while the maximum degree is
// >= 3; the deleted vertices w_1..w_a have degrees d_1 >= ... >= d_a >= 3 at deletion time; what is left is B.
// Reversed: H = B + star(w_a) + ... + star(w_1), where star(w_j) consists of d_j edges {w_j, y, y'} whose
// pairs {y,y'} form a matching on the vertices present at that time, no pair lying in a common edge
// (linearity), and after adding w_j EVERY vertex has degree <= d_j (w_j was a vertex of maximum degree).
// Adding a star raises the transversal number tau by 0 or 1, and by 1 exactly when no minimum
// transversal of the current hypergraph meets all pairs of the star.
//
// Input (stdin):
//   NV  T  F7flag
//   nb  (number of bottom edges) then nb lines "a b c"      (vertex ids 0..nvb-1)
//   nvb (number of vertices present in the bottom stage, including vertices in no bottom edge)
//   a   then a integers: degrees of the stars IN ORDER OF ADDITION (d_a ... d_1, non-decreasing)
// Output: every final hypergraph with NV = nvb + a vertices and tau = T, one per line:
//   "H e1a e1b e1c e2a ..."   (F7-free if F7flag = 1).
// Isomorph rejection: at every level the canonical form (canon.h) of the current hypergraph is recorded and
// a hypergraph isomorphic to one already expanded at the same level is skipped.  This is exact, because
// the set of admissible continuations depends only on the isomorphism type of the current hypergraph
// and on the level.  Output: one canonical form per isomorphism class.
//
// Exactness: everything is integer/bitmask arithmetic; tau and ALL minimum transversals are computed by
// exhaustive branching at every node.
#include <bits/stdc++.h>
#include "canon.h"
using namespace std;
typedef uint32_t u32;
typedef unsigned long long u64;

int NV, TT, F7FLAG; int NSTAR; vector<int> SDEG;
unsigned long long nodes=0, nsol=0, nstars_tested=0;
unsigned long long levelcount[16]; unsigned long long PROGRESS=0;
static Canon CANON; static set<vector<array<int,3>>> OUTSET; static set<vector<array<int,3>>> VISITED[16];   // output: canonical forms, each isomorphism class once per run

struct Hyp {
  int nv=0; vector<array<int,3>> E; vector<u32> M; int deg[26]; u32 adj[26];
  void init(int n){ nv=n; E.clear(); M.clear(); memset(deg,0,sizeof(deg)); memset(adj,0,sizeof(adj)); }
  void add(int a,int b,int c){ E.push_back({a,b,c}); M.push_back((1u<<a)|(1u<<b)|(1u<<c)); deg[a]++;deg[b]++;deg[c]++;
    adj[a]|=(1u<<b)|(1u<<c); adj[b]|=(1u<<a)|(1u<<c); adj[c]|=(1u<<a)|(1u<<b); }
};

// ---------- transversal number and all minimum transversals ----------
static const Hyp* GT; static int KT; static vector<u32>* OUTT; static bool FOUNDT;
static void trec(u32 chosen,u32 excl,int cnt){
  // first uncovered edge; greedy disjoint lower bound
  int first=-1; u32 used=0; int lb=0;
  const vector<u32>&M=GT->M;
  for(size_t i=0;i<M.size();i++) if(!(M[i]&chosen)){
    if((M[i]&~excl)==0) return;            // uncovered edge with all vertices excluded
    if(first<0) first=i;
    if(!(M[i]&used)){ used|=M[i]; lb++; } }
  if(first<0){ if(OUTT) OUTT->push_back(chosen); FOUNDT=true; return; }
  if(cnt+lb>KT) return;
  const array<int,3>&e=GT->E[first];
  for(int k=0;k<3;k++){ u32 b=1u<<e[k]; if(excl&b) continue; trec(chosen|b,excl,cnt+1); excl|=b; }
}
static int tau_all(const Hyp&G, vector<u32>&out){
  // lower bound: greedy matching
  u32 used=0; int lb=0; for(u32 m:G.M) if(!(m&used)){used|=m;lb++;}
  GT=&G;
  for(int k=lb;;k++){ KT=k; out.clear(); OUTT=&out; FOUNDT=false; trec(0,0,0); if(FOUNDT) return k; }
}

// ---------- F7 = AG(2,3) minus two points: centre c with edges {c,a_i,b_i}, plus {a1,a2,a3},{b1,b2,b3} ----------
static bool has_F7(const Hyp&G){
  unordered_set<u32> es(G.M.begin(),G.M.end());
  vector<vector<int>> inc(G.nv); for(size_t i=0;i<G.E.size();i++) for(int v:G.E[i]) inc[v].push_back(i);
  for(int c=0;c<G.nv;c++){ int d=inc[c].size(); if(d<3) continue;
    for(int i=0;i<d;i++)for(int j=i+1;j<d;j++)for(int k=j+1;k<d;k++){
      int p[3][2]; int id[3]={inc[c][i],inc[c][j],inc[c][k]};
      for(int t=0;t<3;t++){ int q=0; for(int v:G.E[id[t]]) if(v!=c) p[t][q++]=v; }
      for(int s=0;s<4;s++){ int x2=p[1][s&1], y2=p[1][1-(s&1)], x3=p[2][(s>>1)&1], y3=p[2][1-((s>>1)&1)];
        u32 m1=(1u<<p[0][0])|(1u<<x2)|(1u<<x3), m2=(1u<<p[0][1])|(1u<<y2)|(1u<<y3);
        if(es.count(m1)&&es.count(m2)) return true; } } }
  return false;
}

// ---------- star enumeration ----------
struct Pair { int y,z; u32 m; };
static vector<Pair> PR; static int DCUR; static const vector<u32>* SCUR;
static vector<vector<int>> STARS;         // each star = sorted list of pair indices
static set<vector<int>> SEEN;
static vector<vector<u64>> MISS;          // MISS[p] = bitset over transversals missed by pair p
static int NW;                            // words per bitset

static void emit(vector<int> ch){ sort(ch.begin(),ch.end()); if(SEEN.insert(ch).second) STARS.push_back(ch); }
// free completion: add pairs with index > last (in sorted sense we dedupe with SEEN anyway)
static void complete_free(vector<int>&ch,u32 used,int start){
  if((int)ch.size()==DCUR){ emit(ch); return; }
  for(int p=start;p<(int)PR.size();p++){ if(PR[p].m&used) continue; ch.push_back(p); complete_free(ch,used|PR[p].m,p+1); ch.pop_back(); }
}
// must-increase search: every transversal must be missed by some chosen pair
static void inc_rec(vector<int>&ch,u32 used,const vector<u64>&rem){
  int first=-1; for(int w=0;w<NW;w++) if(rem[w]){ first=w*64+__builtin_ctzll(rem[w]); break; }
  if(first<0){ // all transversals already missed: remaining pairs are free
    vector<int> c2=ch; complete_free(c2,used,0); return; }
  if((int)ch.size()==DCUR) return;
  int left=DCUR-ch.size();
  if(left==1){ // the last pair must miss every remaining transversal
    u32 U=0; for(int w=0;w<NW;w++){ u64 x=rem[w]; while(x){ int b=__builtin_ctzll(x); x&=x-1; U|=(*SCUR)[w*64+b]; } }
    for(int p=0;p<(int)PR.size();p++){ if((PR[p].m&used)||(PR[p].m&U)) continue; ch.push_back(p); emit(ch); ch.pop_back(); }
    return; }
  u32 X0=(*SCUR)[first];
  for(int p=0;p<(int)PR.size();p++){ if((PR[p].m&used)||(PR[p].m&X0)) continue;   // some pair must miss X0: branch on it
    vector<u64> r2(NW); for(int w=0;w<NW;w++) r2[w]=rem[w]&~MISS[p][w];
    ch.push_back(p); inc_rec(ch,used|PR[p].m,r2); ch.pop_back(); }
}
static void all_rec(vector<int>&ch,u32 used,int start){
  if((int)ch.size()==DCUR){ STARS.push_back(ch); return; }
  for(int p=start;p<(int)PR.size();p++){ if(PR[p].m&used) continue; ch.push_back(p); all_rec(ch,used|PR[p].m,p+1); ch.pop_back(); }
}

static void dfs(int level,const Hyp&G,int tau,const vector<u32>&mt,const vector<int>&prevcode){
  nodes++; levelcount[level]++;
  if(PROGRESS && (nodes%PROGRESS)==0){ fprintf(stderr,"  progress: nodes per level:"); for(int i=0;i<=NSTAR;i++) fprintf(stderr," %llu",levelcount[i]); fprintf(stderr," classes %zu\n",OUTSET.size()); }
  if(level==NSTAR){ if(tau==TT){ nsol++; vector<array<int,3>> f=CANON.run(G.nv,G.E); if(OUTSET.insert(f).second){ printf("H"); for(auto&e:f) printf(" %d %d %d",e[0],e[1],e[2]); printf("\n"); } } return; }
  int d=SDEG[level]; int remaining=NSTAR-level; int need=TT-tau;
  if(need>remaining||need<0) return;
  bool must=(need==remaining);
  // valid pairs
  vector<Pair> pr;
  for(int y=0;y<G.nv;y++){ if(G.deg[y]+1>d) continue; for(int z=y+1;z<G.nv;z++){ if(G.deg[z]+1>d) continue; if(G.adj[y]>>z&1) continue; pr.push_back({y,z,(1u<<y)|(1u<<z)}); } }
  vector<vector<int>> stars;
  { PR=pr; DCUR=d; SCUR=&mt; STARS.clear(); SEEN.clear();
    if(must){ NW=(mt.size()+63)/64; MISS.assign(PR.size(),vector<u64>(NW,0));
      for(size_t p=0;p<PR.size();p++) for(size_t i=0;i<mt.size();i++) if(!(mt[i]&PR[p].m)) MISS[p][i>>6]|=1ULL<<(i&63);
      vector<u64> rem(NW,0); for(size_t i=0;i<mt.size();i++) rem[i>>6]|=1ULL<<(i&63);
      vector<int> ch; inc_rec(ch,0,rem);
    } else { vector<int> ch; all_rec(ch,0,0); }
    stars.swap(STARS); }
  vector<Pair> prl=pr;
  for(auto&st:stars){
    nstars_tested++;
    // code for ordering among equal-degree stars
    vector<int> code; for(int p:st) code.push_back(prl[p].y*32+prl[p].z); sort(code.begin(),code.end());
    Hyp G2=G; int w=G2.nv; G2.nv++; for(int p:st) G2.add(prl[p].y,prl[p].z,w);
    if(F7FLAG && has_F7(G2)) continue;
    // new tau: increases iff no minimum transversal hits all pairs
    bool hit=false; for(u32 X:mt){ bool all=true; for(int p:st) if(!(X&prl[p].m)){all=false;break;} if(all){hit=true;break;} }
    int tau2=tau+(hit?0:1);
    if(TT-tau2>remaining-1) continue;
    // isomorph rejection: an isomorphic hypergraph at the same level has an isomorphic subtree
    if(level+1<NSTAR){ vector<array<int,3>> f=CANON.run(G2.nv,G2.E); if(!VISITED[level+1].insert(f).second) continue; }
    vector<u32> mt2;
    if(level+1<NSTAR){ int t3=tau_all(G2,mt2); if(t3!=tau2){ fprintf(stderr,"INTERNAL ERROR tau mismatch %d %d\n",t3,tau2); exit(1);} }
    else { // final check by independent recomputation
      int t3=tau_all(G2,mt2); if(t3!=tau2){ fprintf(stderr,"INTERNAL ERROR final tau mismatch\n"); exit(1);} }
    dfs(level+1,G2,tau2,mt2,code);
  }
}

int main(int argc,char**argv){
  if(argc>1) PROGRESS=atoll(argv[1]);
  if(scanf("%d %d %d",&NV,&TT,&F7FLAG)!=3) return 1;
  int nb; if(scanf("%d",&nb)!=1) return 1; vector<array<int,3>> be(nb); for(auto&e:be) if(scanf("%d %d %d",&e[0],&e[1],&e[2])!=3) return 1;
  int nvb; if(scanf("%d",&nvb)!=1) return 1;
  if(scanf("%d",&NSTAR)!=1) return 1; SDEG.resize(NSTAR); for(int&x:SDEG) if(scanf("%d",&x)!=1) return 1;
  if(nvb+NSTAR!=NV){ fprintf(stderr,"vertex count mismatch\n"); return 1; }
  Hyp G; G.init(nvb); for(auto&e:be) G.add(e[0],e[1],e[2]);
  vector<u32> mt; int tau=tau_all(G,mt);
  fprintf(stderr,"bottom: %d vertices, %d edges, tau=%d, %zu minimum transversals; stars:",nvb,nb,tau,mt.size()); for(int x:SDEG) fprintf(stderr," %d",x); fprintf(stderr,"; target tau=%d\n",TT);
  dfs(0,G,tau,mt,vector<int>());
  fprintf(stderr,"nodes per level:"); for(int i=0;i<=NSTAR;i++) fprintf(stderr," %llu",levelcount[i]); fprintf(stderr,"; stars tested %llu; solutions %llu; isomorphism classes %zu\n",nstars_tested,nsol,OUTSET.size());
}
