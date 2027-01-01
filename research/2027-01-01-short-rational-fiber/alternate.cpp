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
 Key ch=k;
 if(!arm)k={k.c-z*k.a,k.d-z*k.b,k.a,k.b,(int8_t)prev,k.r};
 else k={k.b-z*k.a,k.a,k.d-z*k.c,k.c,k.l,(int8_t)prev};
 k=canon(k);
 if(side(k)!=arm)return {};
 auto x=step(k,arm,z);if(!x||!(*x==ch))abort();return k;
}
void reverseSearch(int cap){
 ifstream f("shortcycle.txt");string u,v,l,r;f>>u>>v>>l>>r;int zero=0;for(int j=0;j<(int)S.size();++j)if(S[j].s=="-")zero=j;
 Key k={0,int(n),int(n),int(3*n-p),(int8_t)zero,(int8_t)zero};for(int j=0;j<2;++j)k=*step(k,0,u[j]-'0');for(int j=0;j<2;++j)k=*step(k,1,v[j]-'0');
 auto advance=[&](Key x,string L,string R,int offset, vector<Key>*keys,vector<char>*edges){
 size_t i=offset,j=offset;while(i<L.size()||j<R.size()){if(keys)keys->push_back(x);int a=side(x);if(a<0||(!a&&i==L.size())||(a&&j==R.size()))abort();int z=(a?R[j++]:L[i++])-'0';if(edges)edges->push_back(z+3*a);x=*step(x,a,z);}return x;};
 k=advance(k,u,v,2,nullptr,nullptr);vector<Key> cycle;vector<char> edges;if(!(advance(k,l,r,0,&cycle,&edges)==k))abort();cout<<"cycle closure "<<cycle.size()<<endl;
 unordered_map<Key,int,Hash> rid;rid.reserve(cap);vector<Key> rev;vector<int> nxt,root;vector<char> e;
 auto push=[&](Key x,int next,char edge,int rt){auto [it,b]=rid.emplace(x,rev.size());if(b){rev.push_back(x);nxt.push_back(next);e.push_back(edge);root.push_back(rt);}return b;};
 for(int i=0;i<(int)cycle.size();++i)push(cycle[i],-1,0,i);
 for(int i=0;i<(int)rev.size();++i){
 if(rev.size()>size_t(cap))break;
 for(int arm=0;arm<2;++arm)for(int z=1;z<=3;++z)for(int prev=0;prev<(int)S.size();++prev){auto ch=backward(rev[i],arm,z,prev);if(ch)push(*ch,i,z+3*arm,root[i]);}
 if(i%100000==0)cout<<"reverse "<<i<<"/"<<rev.size()<<endl;
 }
 cout<<"Reverse finished "<<rev.size()<<endl;
 unordered_map<Key,int,Hash> fwids; fwids.reserve(cap); vector<Key> fw; vector<int> par,origin,dist; vector<char> pe;
 auto add=[&](Key z,int prev,char edge,int rt,int d){auto[it,b]=fwids.emplace(z,fw.size());if(b){fw.push_back(z);par.push_back(prev);pe.push_back(edge);origin.push_back(rt);dist.push_back(d);}return b;};
 for(int i=0;i<(int)cycle.size();++i){auto K=cycle[i];int arm=side(K);for(int z=1;z<=3;++z){char edge=z+3*arm;if(edge==edges[i])continue;auto ch=step(K,arm,z);if(ch&&side(*ch)>=0)add(*ch,-1,edge,i,1);}}
 cout<<"alternate departure roots "<<fw.size()<<endl;
 int best=INT_MAX;
 for(int i=0;i<(int)fw.size();++i){
 auto it=rid.find(fw[i]);if(it!=rid.end()){
 int j=it->second;vector<char> t;while(nxt[j]>=0){t.push_back(e[j]);j=nxt[j];}
 int dest=root[j],orig=origin[i];int total=dist[i]+t.size()+(orig-dest+int(cycle.size()))%int(cycle.size());
 if(total<best){best=total;vector<char> z;int h=i;while(h>=0){z.push_back(pe[h]);h=par[h];}std::reverse(z.begin(),z.end());z.insert(z.end(),t.begin(),t.end());for(int w=dest;w!=orig;w=(w+1)%cycle.size())z.push_back(edges[w]);
 Key c=cycle[orig];for(char a:z){int arm=a>=4; if(side(c)!=arm)abort();c=*step(c,arm,a-3*arm);}if(!(c==cycle[orig]))abort();
 auto rot=edges;rotate(rot.begin(),rot.begin()+orig,rot.end());auto[A,B]=words(rot);auto[C,D]=words(z);vector<char> pre(edges.begin(),edges.begin()+orig);auto[aa,bb]=words(pre);ofstream o("alternate-short.txt");o<<u+aa<<endl<<v+bb<<endl<<A<<endl<<B<<endl<<C<<endl<<D<<endl;cout<<"alternate meeting "<<i<<" lengths "<<A.size()<<" "<<B.size()<<" / "<<C.size()<<" "<<D.size()<<endl;}}
 if(fw.size()>size_t(cap)||dist[i]>=best)break;
 int arm=side(fw[i]);for(int z=1;z<=3;++z){auto h=step(fw[i],arm,z);if(h&&side(*h)>=0)add(*h,i,z+3*arm,origin[i],dist[i]+1);}
 if(i%100000==0)cout<<"forward alternate "<<i<<"/"<<fw.size()<<endl;
 }
 cout<<"alternate finished "<<fw.size()<<" shortest found "<<best<<endl;

 cout<<"Reverse finished "<<rev.size()<<" best "<<best<<endl;
}
int main(int argc,char**argv){p=atoll(argv[1]);n=atoll(argv[2]);int maxnodes=argc>3?atoi(argv[3]):3000000;ios::sync_with_stdio(false);
ifstream f("hulls.txt");int ns;f>>ns>>Q;S.resize(ns);int zero=0;for(int i=0;i<ns;++i){auto &s=S[i];f>>s.s>>s.lo>>s.hi>>s.to[1]>>s.to[2]>>s.to[3];if(s.s=="-")zero=i;}
for(string u:{"11","12","21","22"})for(string v:{"11","12","21","22"}){Key k={0,int(n),int(n),int(3*n-p),(int8_t)zero,(int8_t)zero};bool ok=true;for(char z:u){auto x=step(k,0,z-'0');if(!x){ok=false;break;}k=*x;}for(char z:v){auto x=step(k,1,z-'0');if(!x){ok=false;break;}k=*x;}if(!ok||side(k)<0)continue;int root=startsL.size();startsL.push_back(u);startsR.push_back(v);put(k,-1-root,0,0);}
reverseSearch(maxnodes);return 0;
}
