// brute_lin.cpp -- INDEPENDENT reference enumeration used only to validate peel_enum.cpp.
// Generates, up to isomorphism, ALL linear 3-uniform hypergraphs on exactly n labelled vertices
// (isolated vertices allowed) with k = 0..m edges, level by level (add one triple, canonicalise, dedupe).
// For the final level prints every class together with its transversal number, which is computed here by
// plain subset enumeration (no code shared with peel_enum.cpp except canon.h).
// usage: brute_lin n m      output lines: "T <tau> H e..." (canonical edge list)
#include "canon.h"
using namespace std;
typedef vector<array<int,3>> EL;
static int tau_brute(int n,const EL&E){
  vector<unsigned> M; for(auto&e:E) M.push_back((1u<<e[0])|(1u<<e[1])|(1u<<e[2]));
  for(int k=0;k<=n;k++){
    // all k-subsets by Gosper
    if(k==0){ if(M.empty()) return 0; continue; }
    unsigned s=(1u<<k)-1, lim=1u<<n;
    while(s<lim){ bool ok=true; for(unsigned m:M) if(!(m&s)){ok=false;break;} if(ok) return k;
      unsigned c=s&-s, r=s+c; s=(((r^s)>>2)/c)|r; }
  }
  return n;
}
int main(int argc,char**argv){
  int n=atoi(argv[1]), m=atoi(argv[2]);
  set<EL> level; level.insert(EL());
  Canon C;
  for(int k=0;k<m;k++){
    set<EL> nxt;
    for(const EL&G:level){
      vector<unsigned> adj(n,0); for(auto&e:G){ adj[e[0]]|=(1u<<e[1])|(1u<<e[2]); adj[e[1]]|=(1u<<e[0])|(1u<<e[2]); adj[e[2]]|=(1u<<e[0])|(1u<<e[1]); }
      for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){ if(adj[a]>>b&1) continue; for(int c=b+1;c<n;c++){ if((adj[a]>>c&1)||(adj[b]>>c&1)) continue;
        EL H=G; H.push_back({a,b,c}); nxt.insert(C.run(n,H)); } }
    }
    level.swap(nxt);
    fprintf(stderr,"n=%d edges=%d classes=%zu\n",n,k+1,level.size());
  }
  for(const EL&G:level){ printf("T %d H",tau_brute(n,G)); for(auto&e:G) printf(" %d %d %d",e[0],e[1],e[2]); printf("\n"); }
}
