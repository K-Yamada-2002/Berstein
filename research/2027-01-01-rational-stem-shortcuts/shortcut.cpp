#include <bits/stdc++.h>
using namespace std;using I=__int128_t;using ll=long long;
struct Key{int a,b,c,d;int8_t l,r; bool operator==(const Key&)const=default;};
struct Hash{size_t operator()(const Key &x)const{uint64_t h=1469598103934665603ULL;for(int y:{x.a,x.b,x.c,x.d,int(x.l),int(x.r)})h=(h^uint32_t(y))*1099511628211ULL; return h;}};
struct State{string s;ll lo,hi;int to[4];};
struct Arc{int to;char type;};
vector<State>S;ll Q,n,p;
vector<Key>K;vector<array<Arc,3>> outs;vector<int> parent;vector<char> pedge;vector<int> depth; vector<string> startsL,startsR;
unordered_map<Key,int,Hash> ids;
Key canon(Key k){for(int x:{k.a,k.b,k.c,k.d})if(x){if(x<0)k.a=-k.a,k.b=-k.b,k.c=-k.c,k.d=-k.d;break;}return k;}
I eval(Key k,ll x,ll y){return I(k.a)*x*y+I(k.b)*x*Q+I(k.c)*y*Q+I(k.d)*Q*Q;}
int side(Key k){ll X[]={S[k.l].lo,S[k.l].hi};ll Y[]={S[k.r].lo,S[k.r].hi};int xi[]={0,1,1,0},yi[]={0,0,1,1};I v[4];int pos=0,neg=0;
for(int i=0;i<4;++i){v[i]=eval(k,X[xi[i]],Y[yi[i]]);pos+=v[i]>0;neg+=v[i]<0;if(!v[i]){I a=I(k.a)*X[xi[i]]+I(k.c)*Q; if(a<0)a=-a;return a<I(n)*Q?0:1;}}
if(pos==4||neg==4)return -1;
for(int i=0;i<4;++i){int j=(i+1)%4;if((v[i]>0)==(v[j]>0))continue;
if(xi[i]==xi[j]){I a=I(k.a)*X[xi[i]]+I(k.c)*Q;if(a<0)a=-a;return a<I(n)*Q?0:1;}
I a=I(k.a)*Y[yi[i]]+I(k.b)*Q;if(a<0)a=-a;return a>I(n)*Q?0:1;}abort();}
optional<Key> step(Key k,int arm,int z){int t=S[arm?k.r:k.l].to[z];if(t<0)return {};if(!arm)k={k.c,k.d,k.a+z*k.c,k.b+z*k.d,(int8_t)t,k.r};else k={k.b,k.a+z*k.b,k.d,k.c+z*k.d,k.l,(int8_t)t};return canon(k);}
int put(Key k,int prev,char edge,int d){auto[it,newv]=ids.emplace(k,K.size());if(newv){K.push_back(k);outs.push_back({Arc{-1,0},Arc{-1,0},Arc{-1,0}});parent.push_back(prev);pedge.push_back(edge);depth.push_back(d);}return it->second;}
pair<string,string> words(const vector<char>&v){pair<string,string> w;for(char a:v)(a>=4?w.second:w.first)+=char('0'+(a>=4?a-3:a));return w;}
pair<string,string> prefix(int x){vector<char> edges;while(parent[x]>=0){edges.push_back(pedge[x]);x=parent[x];}reverse(edges.begin(),edges.end());auto [u,v]=words(edges);int root=-1-parent[x];return {startsL[root]+u,startsR[root]+v};}
void writeCert(string name,int x,vector<char>cyc){auto [u,v]=prefix(x);auto [l,r]=words(cyc);if(l.empty()||r.empty())abort();ofstream f(name);f<<"{\"t\":\""<<p<<"/"<<n<<"\",\"prefix\":[\""<<u<<"\",\""<<v<<"\"],\"returns\":[[\""<<l<<"\",\""<<r<<"\"]]}\n";cout<<name<<" prefix "<<u.size()<<" "<<v.size()<<" cycle "<<l.size()<<" "<<r.size()<<endl;}
void shorten(int dep,int cap){
 ifstream f("current-prefix.txt");string u,v;f>>u>>v;int zero=0;for(int j=0;j<(int)S.size();++j)if(S[j].s=="-")zero=j;
 Key k={0,int(n),int(n),int(3*n-p),(int8_t)zero,(int8_t)zero};for(int j=0;j<2;++j)k=*step(k,0,u[j]-'0');for(int j=0;j<2;++j)k=*step(k,1,v[j]-'0');
 vector<Key> path;vector<char> E;unordered_map<Key,int,Hash> pi;
 size_t i=2,j=2;while(i<u.size()||j<v.size()){int a=side(k);if(a<0||(!a&&i==u.size())||(a&&j==v.size()))abort();int z=(a?v[j++]:u[i++])-'0';pi[k]=path.size();path.push_back(k);E.push_back(z+3*a);k=*step(k,a,z);}
 pi[k]=path.size();path.push_back(k);
 int N=path.size();vector<int> dist(N,INT_MAX),pred(N,-1);vector<vector<char>> conn(N);
 dist[0]=0;int nresc=0;long long tested=0;
 auto improve=[&](int a,int b,vector<char> z){if(dist[a]+int(z.size())<dist[b]){dist[b]=dist[a]+z.size();pred[b]=a;conn[b]=z;}};
 for(int i=0;i<N-1;++i){improve(i,i+1,{E[i]});
  // Try a local alternate route to a later path state. An exact hit
  // may replace many original path edges even if local search is shallow.
  vector<Key> q;vector<int> back,depth;vector<char> edge;unordered_set<Key,Hash> seen;seen.reserve(cap);
  auto add=[&](Key k,int d,int b,char z){if(seen.insert(k).second){q.push_back(k);depth.push_back(d);back.push_back(b);edge.push_back(z);}};
  int arm=side(path[i]);for(int z=1;z<=3;++z){char c=z+3*arm;if(c==E[i])continue;auto h=step(path[i],arm,z);if(h&&side(*h)>=0)add(*h,1,-1,c);}
  for(int w=0;w<(int)q.size()&&w<cap;++w){++tested;auto it=pi.find(q[w]);if(it!=pi.end()&&it->second>i+depth[w]){int b=it->second;vector<char> z;int x=w;while(x>=0){z.push_back(edge[x]);x=back[x];}reverse(z.begin(),z.end());if(dist[i]+int(z.size())<dist[b]){improve(i,b,z);++nresc;}}
  if(depth[w]>=dep||q.size()>=size_t(cap))continue;int arm=side(q[w]);for(int z=1;z<=3;++z){auto h=step(q[w],arm,z);if(h&&side(*h)>=0)add(*h,depth[w]+1,w,z+3*arm);}}
 if(i%1000==0)cout<<"index "<<i<<"/"<<N<<" distance "<<dist[i]<<" shortcuts "<<nresc<<" tested "<<tested<<endl;
 }
 vector<vector<char>> chunks;for(int i=N-1;i>0;i=pred[i])chunks.push_back(conn[i]);reverse(chunks.begin(),chunks.end());vector<char> z;for(auto &x:chunks)z.insert(z.end(),x.begin(),x.end());auto [a,b]=words(z);a=u.substr(0,2)+a;b=v.substr(0,2)+b;
 cout<<"shortened "<<u.size()+v.size()<<" -> "<<a.size()+b.size()<<" ("<<a.size()<<","<<b.size()<<") shortcuts "<<nresc<<" tested "<<tested<<endl;
 ofstream o("local-short-prefix.txt");o<<a<<endl<<b<<endl;
}
int main(int argc,char**argv){p=atoll(argv[1]);n=atoll(argv[2]);int maxnodes=argc>3?atoi(argv[3]):3000000;ios::sync_with_stdio(false);
ifstream f("hulls.txt");int ns;f>>ns>>Q;S.resize(ns);int zero=0;for(int i=0;i<ns;++i){auto &s=S[i];f>>s.s>>s.lo>>s.hi>>s.to[1]>>s.to[2]>>s.to[3];if(s.s=="-")zero=i;}
shorten(atoi(argv[3]),atoi(argv[4]));return 0;
}
