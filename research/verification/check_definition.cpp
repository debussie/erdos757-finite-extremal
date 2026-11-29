// check_definition.cpp -- literal-definition checker, independent of all other code in this project.
//   (1) (4,5): every 4 points determine >= 5 distinct positive distances (all 4-subsets);
//   (2) h = largest subset with pairwise distinct positive distances, by plain backtracking over
//       subsets that maintains the multiset of distances (no use of 3-APs or hypergraphs).
// input: integers on stdin (one set).  output: n, (4,5) yes/no, h and one Sidon subset of size h.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int n; vector<ll> A; int best=0; vector<int> bestset, cur;
unordered_set<ll> used;
void rec(int i){
  if((int)cur.size() + (n - i) <= best) return;
  if(i==n){ best=cur.size(); bestset=cur; return; }
  // try to take A[i]
  vector<ll> nd; bool ok=true;
  for(int j:cur){ ll d=A[i]-A[j]; if(used.count(d)){ok=false;break;} nd.push_back(d); }
  if(ok){ sort(nd.begin(),nd.end()); for(size_t k=1;k<nd.size();k++) if(nd[k]==nd[k-1]) ok=false; }
  if(ok){ for(ll d:nd) used.insert(d); cur.push_back(i); rec(i+1); cur.pop_back(); for(ll d:nd) used.erase(d); }
  rec(i+1);
}
int main(){
  ll x; while(cin>>x) A.push_back(x); sort(A.begin(),A.end()); A.erase(unique(A.begin(),A.end()),A.end()); n=A.size();
  bool ok45=true;
  for(int a=0;a<n&&ok45;a++)for(int b=a+1;b<n&&ok45;b++)for(int c=b+1;c<n&&ok45;c++)for(int d=c+1;d<n;d++){
    ll v[6]={A[b]-A[a],A[c]-A[a],A[d]-A[a],A[c]-A[b],A[d]-A[b],A[d]-A[c]}; sort(v,v+6); int k=1; for(int i=1;i<6;i++) if(v[i]!=v[i-1]) k++;
    if(k<5){ ok45=false; break; } }
  rec(0);
  printf("n=%d  (4,5)-set: %s  h=%d  Sidon subset:",n,ok45?"yes":"NO",best); for(int i:bestset) printf(" %lld",A[i]); printf("\n");
}
