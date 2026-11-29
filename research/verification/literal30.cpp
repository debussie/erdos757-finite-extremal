#include <bits/stdc++.h>
using namespace std;
const int N=30;long long A[N]={0,562096,1094608,1124192,1153776,1627120,1745456,1987460,2077760,2086139,2094077,2094518,2094959,2100464,2102015,2103779,2109071,2110268,2113040,2124065,2153612,2168060,2225852,2229464,2233076,2298092,2366720,3106320,5088448,10176896};
int D[N][N];using Bits=array<uint64_t,7>;int T;uint64_t cnt,nodes;unsigned witness;
void dfs(int i,unsigned chosen,Bits used,int k){nodes++;if(k==T){cnt++;witness=chosen;return;}for(int x=i;x<=N-(T-k);x++){auto u=used;bool ok=true;for(unsigned m=chosen;m;m&=m-1){int d=D[__builtin_ctz(m)][x];uint64_t b=1ull<<(d%64);if(u[d/64]&b){ok=false;break;}u[d/64]|=b;}if(ok)dfs(x+1,chosen|(1u<<x),u,k+1);}}
int main(){map<long long,int> id;for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){long long d=A[j]-A[i];if(!id.count(d))id[d]=id.size();D[i][j]=id[d];}for(T=18;T>=17;T--){cnt=nodes=0;dfs(0,0,Bits{},0);cout<<"literal distance search size "<<T<<" count "<<cnt<<" DFS nodes "<<nodes<<endl;if(cnt){cout<<"witness ";for(int i=0;i<N;i++)if(witness>>i&1)cout<<A[i]<<' ';cout<<endl;}}}
