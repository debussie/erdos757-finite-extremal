// realize_lab.cpp -- which abstract linear 3-graphs are progression hypergraphs of (4,5)-sets?
//
// For a hypergraph H (n <= 32 vertices, m <= 30 edges) this enumerates ALL assignments of a midpoint to
// every edge such that the midpoints are pairwise distinct (necessary in a weak Sidon set) and such that
// the solution space W of the equations x_a + x_c = 2 x_b contains a (4,5)-set whose progression
// hypergraph is exactly H.  By REPORT section 5 this holds iff on W
//     (i)   no x_i - x_j vanishes identically (i != j),
//     (ii)  no x_i + x_j - x_k - x_l vanishes identically ({i,j} != {k,l}),
//     (iii) no x_i + x_j - 2 x_k vanishes identically unless {i,j,k} is an edge of H.
// All three conditions are monotone (once violated they stay violated when equations are added, as long
// as in (iii) the triple is not an edge of H), so they are used to prune a depth-first search over the
// edges.  Exactness: arithmetic is modulo the prime p = 2^61 - 1.  Every minor of the integer matrices
// involved has absolute value at most 6^((m+1)/2) < p (Hadamard), so ranks, and therefore "vanishes
// identically on W", are the same modulo p and over Q.  A random evaluation is used only to find
// candidate coincidences quickly; every candidate is confirmed by comparing the complete linear forms.
//
// usage: realize_lab [mode [firstonly]]
//   mode 0 (default): progression hypergraph EXACTLY H, as described above;
//   mode 1: H is only required to be a SUB-hypergraph of the progression hypergraph of some (4,5)-set:
//           (iii) is replaced by "the triples whose progression relation is forced on W form a linear
//           hypergraph" (again monotone, and again necessary and sufficient);
//   firstonly 1: stop at the first admissible labelling.
// input lines:  "n a b c a b c ..."      output: "G <index>" then lines "R dim mid_1 ... mid_m" and a summary.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64; typedef unsigned __int128 u128;
static const u64 P=(1ULL<<61)-1;
static inline u64 addm(u64 a,u64 b){ u64 s=a+b; return s>=P?s-P:s; }
static inline u64 subm(u64 a,u64 b){ return a>=b?a-b:a+P-b; }
static inline u64 mulm(u64 a,u64 b){ u128 t=(u128)a*b; u64 s=(u64)(t&P)+(u64)(t>>61); return s>=P?s-P:s; }
static u64 powm(u64 a,u64 e){ u64 r=1; while(e){ if(e&1) r=mulm(r,a); a=mulm(a,a); e>>=1; } return r; }
static inline u64 invm(u64 a){ return powm(a,P-2); }

static int n,m; static vector<array<int,3>> E; static vector<int> lab; static u64 RHO[40];
static set<array<int,3>> ESET;
struct Sys { int rk=0; u64 row[32][34]; int piv[32]; };
static unsigned long long nodes, found; static int MODE=0, FIRSTONLY=0;

static bool add_eq(Sys&S,int a,int b,int c){ // x_a + x_c - 2 x_b ; returns false never (dependent rows are fine)
  u64 r[34]; for(int j=0;j<n;j++) r[j]=0; r[a]=addm(r[a],1); r[c]=addm(r[c],1); r[b]=subm(r[b],2);
  for(int i=0;i<S.rk;i++){ u64 f=r[S.piv[i]]; if(f){ for(int j=0;j<n;j++) r[j]=subm(r[j],mulm(f,S.row[i][j])); } }
  int pc=-1; for(int j=0;j<n;j++) if(r[j]){pc=j;break;}
  if(pc<0) return true;
  u64 iv=invm(r[pc]); for(int j=0;j<n;j++) r[j]=mulm(r[j],iv);
  for(int i=0;i<S.rk;i++){ u64 f=S.row[i][pc]; if(f){ for(int j=0;j<n;j++) S.row[i][j]=subm(S.row[i][j],mulm(f,r[j])); } }
  for(int j=0;j<n;j++) S.row[S.rk][j]=r[j]; S.piv[S.rk]=pc; S.rk++; return true;
}
// linear form of x_v on W in terms of the free variables (vector of length n)
static void form(const Sys&S,int v,u64*out){ for(int j=0;j<n;j++) out[j]=0; for(int i=0;i<S.rk;i++) if(S.piv[i]==v){ for(int j=0;j<n;j++) if(j!=v) out[j]=subm(0,S.row[i][j]); return; } out[v]=1; }
static bool admissible(const Sys&S){
  static u64 F[34][34]; u64 val[34];
  for(int v=0;v<n;v++){ form(S,v,F[v]); u64 s=0; for(int j=0;j<n;j++) if(F[v][j]) s=addm(s,mulm(F[v][j],RHO[j])); val[v]=s; }
  // (i)
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(val[i]==val[j]){ bool same=true; for(int k=0;k<n;k++) if(F[i][k]!=F[j][k]){same=false;break;} if(same) return false; }
  // (ii)
  vector<pair<u64,int>> sums; sums.reserve(n*(n-1)/2);
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) sums.push_back({addm(val[i],val[j]),i*64+j});
  sort(sums.begin(),sums.end());
  for(size_t t=0;t+1<sums.size();t++){ for(size_t u=t+1;u<sums.size()&&sums[u].first==sums[t].first;u++){
      int i=sums[t].second/64,j=sums[t].second%64,k=sums[u].second/64,l=sums[u].second%64; bool same=true;
      for(int c=0;c<n;c++) if(addm(F[i][c],F[j][c])!=addm(F[k][c],F[l][c])){same=false;break;}
      if(same) return false; } }
  // (iii)
  vector<array<int,3>> forced;
  for(int k=0;k<n;k++){ u64 tv=addm(val[k],val[k]); auto it=lower_bound(sums.begin(),sums.end(),make_pair(tv,-1));
    for(;it!=sums.end()&&it->first==tv;++it){ int i=it->second/64,j=it->second%64; if(i==k||j==k) continue;
      bool same=true; for(int c=0;c<n;c++) if(addm(F[i][c],F[j][c])!=addm(F[k][c],F[k][c])){same=false;break;}
      if(!same) continue; array<int,3> t={i,j,k}; sort(t.begin(),t.end());
      if(MODE==0){ if(!ESET.count(t)) return false; } else forced.push_back(t); } }
  if(MODE==1){ // sub-hypergraph mode: extra forced progressions are allowed as long as all forced progressions form a linear hypergraph
    sort(forced.begin(),forced.end()); forced.erase(unique(forced.begin(),forced.end()),forced.end());
    for(size_t a=0;a<forced.size();a++)for(size_t b=a+1;b<forced.size();b++){ int c=0; for(int x:forced[a]) for(int y:forced[b]) if(x==y) c++; if(c>=2) return false; } }
  return true;
}
static void dfs(const Sys&S,unsigned usedmid,int done){
  nodes++; if(FIRSTONLY&&found) return;
  if(done==m){ found++; printf("R %d",n-S.rk); for(int e=0;e<m;e++) printf(" %d",lab[e]); printf("\n"); return; }
  int be=-1,bc=99; for(int e=0;e<m;e++) if(lab[e]<0){ int c=0; for(int v:E[e]) if(!(usedmid>>v&1)) c++; if(c<bc){bc=c;be=e;} }
  if(bc==0) return;
  for(int t=0;t<3;t++){ int b=E[be][t]; if(usedmid>>b&1) continue; int a=E[be][(t+1)%3], c=E[be][(t+2)%3];
    Sys S2=S; add_eq(S2,a,b,c); if(!admissible(S2)) continue; lab[be]=b; dfs(S2,usedmid|(1u<<b),done+1); lab[be]=-1; }
}
int main(int argc,char**argv){
  if(argc>1) MODE=atoi(argv[1]); if(argc>2) FIRSTONLY=atoi(argv[2]);
  mt19937_64 rng(757); for(int i=0;i<40;i++) RHO[i]=rng()%P;
  string line; int idx=0;
  while(getline(cin,line)){ istringstream is(line); if(!(is>>n)) continue; E.clear(); array<int,3> e; while(is>>e[0]>>e[1]>>e[2]) E.push_back(e); m=E.size();
    ESET.clear(); for(auto t:E){ sort(t.begin(),t.end()); ESET.insert(t); }
    lab.assign(m,-1); nodes=found=0; printf("G %d\n",idx); Sys S; dfs(S,0,0);
    printf("SUMMARY graph %d: n=%d m=%d search nodes %llu realisable labellings %llu\n",idx,n,m,nodes,found); fflush(stdout); idx++; }
}
