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
optional<Key> backward(Key k,int arm,int z,int prev){
 if(S[prev].to[z]!=(arm?k.r:k.l))return {};
 Key ch=k;if(!arm)k={k.c-z*k.a,k.d-z*k.b,k.a,k.b,(int8_t)prev,k.r};
 else k={k.b-z*k.a,k.a,k.d-z*k.c,k.c,k.l,(int8_t)prev};k=canon(k);
 if(side(k)!=arm)return {};auto x=step(k,arm,z);if(!x||!(*x==ch))abort();return k;
}
int coreput(Key k){return put(k,-1,0,0);}
int coreEdge(int i,char e){
 int arm=e>=4,z=e-3*arm; if(side(K[i])!=arm)abort();auto x=step(K[i],arm,z);if(!x||side(*x)<0)abort();int j=coreput(*x);if(outs[i][z-1].to>=0&&outs[i][z-1].to!=j)abort();outs[i][z-1]={j,e};return j;
}
void dump(string filename){
 ofstream f(filename);f<<K.size()<<endl;
 for(int i=0;i<(int)K.size();++i){auto k=K[i];f<<k.a<<" "<<k.b<<" "<<k.c<<" "<<k.d<<" "<<int(k.l)<<" "<<int(k.r);for(auto a:outs[i])f<<" "<<a.to<<" "<<int(a.type);f<<endl;}
}
void expand(int passes,int cap,int perRoot,int maxroots){
 ifstream f("scc-seed.txt");string u,v;f>>u>>v;int zero=0;for(int j=0;j<(int)S.size();++j)if(S[j].s=="-")zero=j;
 Key k={0,int(n),int(n),int(3*n-p),(int8_t)zero,(int8_t)zero};for(int j=0;j<2;++j)k=*step(k,0,u[j]-'0');for(int j=0;j<2;++j)k=*step(k,1,v[j]-'0');
 auto advance=[&](Key x,string L,string R,int offset,bool record){size_t i=offset,j=offset;int at=record?coreput(x):-1;while(i<L.size()||j<R.size()){int a=side(x);if(a<0||(!a&&i==L.size())||(a&&j==R.size()))abort();int z=(a?R[j++]:L[i++])-'0';if(record)at=coreEdge(at,z+3*a);x=*step(x,a,z);}return x;};
 k=advance(k,u,v,2,false);int base=coreput(k);string l,r;while(f>>l>>r)if(!(advance(k,l,r,0,true)==k))abort();
 dump("core0.txt");cout<<"initial core "<<K.size()<<endl;
 mt19937 rng(7127);
 for(int pass=1;pass<=passes;++pass){int N=K.size();unordered_map<Key,int,Hash> rid;rid.reserve(cap);
  vector<Key> rev;vector<int> nxt;vector<char> ed;
  auto push=[&](Key x,int next,char edge){auto [it,b]=rid.emplace(x,rev.size());if(b){rev.push_back(x);nxt.push_back(next);ed.push_back(edge);}return b;};
  for(int i=0;i<N;++i)push(K[i],-1,0);
  for(int i=0;i<(int)rev.size();++i){if(rev.size()>size_t(cap))break;for(int arm=0;arm<2;++arm)for(int z=1;z<=3;++z)for(int prev=0;prev<(int)S.size();++prev){auto ch=backward(rev[i],arm,z,prev);if(ch)push(*ch,i,z+3*arm);} }
  cout<<"pass "<<pass<<" reverse size "<<rev.size()<<endl;
  vector<pair<int,char>> roots;for(int i=0;i<N;++i){auto k=K[i];int arm=side(k);for(int z=1;z<=3;++z)if(outs[i][z-1].to<0){auto x=step(k,arm,z);if(x&&side(*x)>=0)roots.push_back({i,z+3*arm});}}
  shuffle(roots.begin(),roots.end(),rng);cout<<"roots "<<roots.size()<<endl;
  int hits=0,total=0;
  for(int rr=0;rr<(int)roots.size()&&rr<maxroots;++rr){auto [origin,first]=roots[rr];if(outs[origin][(first-1)%3].to>=0)continue;int arm=first>=4;Key init=*step(K[origin],arm,first-3*arm);
  unordered_map<Key,int,Hash> seen;seen.reserve(perRoot);vector<Key> fw;vector<int> back;vector<char> e;
  auto add=[&](Key k,int p,char z){if(seen.emplace(k,fw.size()).second){fw.push_back(k);back.push_back(p);e.push_back(z);}};
  add(init,-1,first);
  int meet=-1,fwmeet=-1;
  for(int i=0;i<(int)fw.size()&&i<perRoot;++i){++total;auto it=rid.find(fw[i]);if(it!=rid.end()){meet=it->second;fwmeet=i;break;} // first hit, not shortest total
   if(fw.size()>=size_t(perRoot))continue;int arm=side(fw[i]);for(int z=1;z<=3;++z){auto h=step(fw[i],arm,z);if(h&&side(*h)>=0)add(*h,i,z+3*arm);}}
  if(meet<0)continue;
  vector<char> seq;for(int j=fwmeet;j>=0;j=back[j])seq.push_back(e[j]);std::reverse(seq.begin(),seq.end());while(nxt[meet]>=0){seq.push_back(ed[meet]);meet=nxt[meet];}
  ++hits;int at=origin;for(char e:seq)at=coreEdge(at,e);if(!(K[at]==rev[meet]))abort();if(at>=N)abort();
  if(hits%10==0)cout<<"pass "<<pass<<" roots "<<rr<<" hits "<<hits<<" core "<<K.size()<<" tested "<<total<<endl;
  }
  dump("core"+to_string(pass)+".txt");cout<<"done pass "<<pass<<" core "<<K.size()<<" hits "<<hits<<" tested "<<total<<endl;
  if(!hits)break;
 }
}
int main(int argc,char**argv){p=atoll(argv[1]);n=atoll(argv[2]);int maxnodes=argc>3?atoi(argv[3]):3000000;ios::sync_with_stdio(false);
ifstream f("hulls.txt");int ns;f>>ns>>Q;S.resize(ns);int zero=0;for(int i=0;i<ns;++i){auto &s=S[i];f>>s.s>>s.lo>>s.hi>>s.to[1]>>s.to[2]>>s.to[3];if(s.s=="-")zero=i;}
expand(atoi(argv[3]),atoi(argv[4]),atoi(argv[5]),atoi(argv[6]));return 0;
}
