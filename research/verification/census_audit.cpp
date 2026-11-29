// Independent completeness audit: dual incidence masks, not canon.h.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <vector>
using namespace std;
using E=vector<array<int,3>>; using K=vector<int>;
int nv(const E&e){int n=0; for(auto a:e) for(int x:a)n=max(n,x+1);return n;}
// Canonicalize up to edge permutation and vertex permutation; ignore isolated vertices.
K canon(const E&e){int m=e.size(),n=nv(e);vector<int>inc(n);for(int j=0;j<m;j++)for(int v:e[j])inc[v]|=1<<j;
 vector<int>color(m,0);
 while(true){vector<vector<int>>sig(m);for(int j=0;j<m;j++){vector<vector<int>>s;for(int v:e[j]){vector<int>t;for(int k=0;k<m;k++)if(inc[v]>>k&1)t.push_back(color[k]);sort(t.begin(),t.end());s.push_back(t);}sort(s.begin(),s.end());sig[j].push_back(color[j]);for(auto&t:s){sig[j].push_back(-1);sig[j].insert(sig[j].end(),t.begin(),t.end());}}
 map<vector<int>,int>ids;for(auto&s:sig)ids[s]=0;int z=0;for(auto&x:ids)x.second=z++;vector<int>next(m);for(int j=0;j<m;j++)next[j]=ids[sig[j]];if(next==color)break;color=next;}
 vector<vector<int>>cells(*max_element(color.begin(),color.end())+1);for(int j=0;j<m;j++)cells[color[j]].push_back(j);K best;vector<int>order;auto rec=[&](auto&&self,int i)->void{if(i==(int)cells.size()){int mp[8];for(int j=0;j<m;j++)mp[order[j]]=1<<j;K x;for(int b:inc)if(b){int t=0;while(b){int j=__builtin_ctz((unsigned)b);b&=b-1;t|=mp[j];}x.push_back(t);}sort(x.begin(),x.end());if(best.empty()||x<best)best=x;return;}auto c=cells[i];do{order.insert(order.end(),c.begin(),c.end());self(self,i+1);order.resize(order.size()-c.size());}while(next_permutation(c.begin(),c.end()));};rec(rec,0);return best;}
E edges_of(const K&k,int m){E e(m);vector<int>deg(m);for(int v=0;v<(int)k.size();v++)for(int j=0;j<m;j++)if(k[v]>>j&1){assert(deg[j]<3);e[j][deg[j]++]=v;}for(int d:deg)assert(d==3);return e;}
E read_edges(istringstream&ss){E e;int a,b,c;while(ss>>a>>b>>c)e.push_back({a,b,c});return e;}
vector<E> components(E e){vector<E>out;while(!e.empty()){E c{e.back()};e.pop_back();set<int>v(c[0].begin(),c[0].end());bool ch=true;while(ch){ch=false;for(int i=0;i<(int)e.size();){if(v.count(e[i][0])||v.count(e[i][1])||v.count(e[i][2])){for(int x:e[i])v.insert(x);c.push_back(e[i]);e.erase(e.begin()+i);ch=true;}else i++;}}out.push_back(c);}return out;}
int main(int argc,char**argv){assert(argc==4);ifstream cat(argv[1]), cert(argv[2]);ofstream mins(argv[3]);assert(cat&&cert&&mins);map<int,set<K>>ref,positive;string s;while(getline(cat,s)){istringstream ss(s);int n;ss>>n;E e=read_edges(ss);assert(n==nv(e)&&e.size()>=1&&e.size()<=8);assert(ref[e.size()].insert(canon(e)).second);}int verified=0;while(getline(cert,s)){auto p=s.find('|');assert(p!=string::npos);istringstream ss(s.substr(0,p)),tt(s.substr(p+1));E e=read_edges(ss);vector<long long>x;long long a;while(tt>>a)x.push_back(a);int n=x.size();assert(n==nv(e));assert(set<long long>(x.begin(),x.end()).size()==x.size());for(auto t:e){array<long long,3>y{x[t[0]],x[t[1]],x[t[2]]};sort(y.begin(),y.end());assert(y[0]+y[2]==2*y[1]);}auto y=x;sort(y.begin(),y.end());for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++)for(int l=k+1;l<n;l++){array<long long,6>d{y[j]-y[i],y[k]-y[i],y[l]-y[i],y[k]-y[j],y[l]-y[j],y[l]-y[k]};sort(d.begin(),d.end());assert(unique(d.begin(),d.end())-d.begin()>=5);}K key=canon(e);assert(ref[e.size()].count(key));assert(positive[e.size()].insert(key).second);verified++;}
 cerr<<"Literal positive certificates checked: "<<verified<<endl;
 set<K>level{K{1,1,1}};for(int m=1;m<=8;m++){assert(level==ref[m]);int neg=0,minimal=0;for(auto&k:level){if(positive[m].count(k))continue;neg++;E e=edges_of(k,m);bool minimal_here=true;for(int i=0;i<m;i++){E d=e;d.erase(d.begin()+i);for(auto&c:components(d))if(!positive[c.size()].count(canon(c)))minimal_here=false;}if(minimal_here){minimal++;mins<<k.size();for(auto a:e)for(int v:a)mins<<' '<<v;mins<<'\n';}}
 cerr<<"m="<<m<<" generated="<<level.size()<<" exact catalogue match; positive="<<positive[m].size()<<" negative="<<neg<<" minimal candidates="<<minimal<<endl;
 if(m==8)break;set<K>next;for(auto&k:level){E e=edges_of(k,m);int n=k.size();bool used[20][20]={};for(auto t:e)for(int i:t)for(int j:t)used[i][j]=true;for(int a=0;a<n;a++){E f=e;f.push_back({a,n,n+1});next.insert(canon(f));for(int b=a+1;b<n;b++)if(!used[a][b]){f=e;f.push_back({a,b,n});next.insert(canon(f));for(int c=b+1;c<n;c++)if(!used[a][c]&&!used[b][c]){f=e;f.push_back({a,b,c});next.insert(canon(f));}}}}level.swap(next);}
 cerr<<"CATALOGUE AND POSITIVE CERTIFICATES PASS; minimal negative candidates still require exact obstruction test."<<endl;}
