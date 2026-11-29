// canon_tool.cpp -- reads lines "n a b c a b c ..." (hypergraph on n vertices), prints for each line
//   "H <canonical edge list>  S=<0/1>"   where S=1 iff the hypergraph is "sparse":
//   every set of k >= 1 edges spans at least k+2 vertices (necessary for progression hypergraphs of
//   (4,5)-sets by Ma-Tang's midpoint lemma applied to subsets).
#include "canon.h"
using namespace std;
int main(){ string line; Canon C;
  while(getline(cin,line)){ istringstream is(line); int n; if(!(is>>n)) continue; vector<array<int,3>> E; array<int,3> e; while(is>>e[0]>>e[1]>>e[2]) E.push_back(e);
    auto f=C.run(n,E); int m=E.size(); vector<unsigned> M(m); for(int i=0;i<m;i++) M[i]=(1u<<E[i][0])|(1u<<E[i][1])|(1u<<E[i][2]);
    bool sparse=true; vector<unsigned> un(1u<<m,0);
    for(unsigned s=1;s<(1u<<m)&&sparse;s++){ int low=__builtin_ctz(s); un[s]=un[s&(s-1)]|M[low]; if(__builtin_popcount(un[s])<__builtin_popcount(s)+2) sparse=false; }
    printf("H"); for(auto&t:f) printf(" %d %d %d",t[0],t[1],t[2]); printf("  S=%d\n",sparse?1:0); }
}
