// gen_connected.cpp -- all connected linear 3-uniform hypergraphs without isolated vertices with k = 1..K
// edges, up to isomorphism (level-wise: add one edge that meets the current vertex set; canon.h).
// Every connected hypergraph with k >= 2 edges has an edge whose removal leaves a connected hypergraph
// (a leaf of a spanning tree of the intersection graph), so the generation is complete.
// usage: gen_connected K      output lines: "<n> a b c a b c ..."
#include "canon.h"
using namespace std;
typedef vector<array<int,3>> EL;
int main(int argc,char**argv){ int K=atoi(argv[1]); Canon C; set<EL> level; level.insert(EL{{0,1,2}});
  for(int k=1;k<=K;k++){
    for(const EL&G:level){ int n=0; for(auto&e:G) for(int v:e) n=max(n,v+1); printf("%d",n); for(auto&e:G) printf(" %d %d %d",e[0],e[1],e[2]); printf("\n"); }
    fprintf(stderr,"edges=%d classes=%zu\n",k,level.size());
    if(k==K) break;
    set<EL> nxt;
    for(const EL&G:level){ int n=0; for(auto&e:G) for(int v:e) n=max(n,v+1);
      vector<unsigned> adj(n+2,0); for(auto&e:G){ adj[e[0]]|=(1u<<e[1])|(1u<<e[2]); adj[e[1]]|=(1u<<e[0])|(1u<<e[2]); adj[e[2]]|=(1u<<e[0])|(1u<<e[1]); }
      // new edge {a,b,c} with a < b < c, a an old vertex; b, c old or new (new vertices are n, n+1)
      for(int a=0;a<n;a++)for(int b=a+1;b<n+2;b++){ if(b<n&&(adj[a]>>b&1)) continue; if(b==n+1) continue;
        for(int c=b+1;c<n+2;c++){ if(c==n+1&&b!=n) continue; if(c<n&&((adj[a]>>c&1)||(b<n&&(adj[b]>>c&1)))) continue;
          EL H=G; H.push_back({a,b,c}); int n2=max(n,c+1); nxt.insert(C.run(n2,H)); } } }
    level.swap(nxt); }
}
