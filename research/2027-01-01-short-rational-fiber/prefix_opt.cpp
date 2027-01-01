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
 ifstream f("alternate-short.txt");string u,v,l,r,L,R;f>>u>>v>>l>>r>>L>>R;int zero=0;for(int j=0;j<(int)S.size();++j)if(S[j].s=="-")zero=j;
 Key k={0,int(n),int(n),int(3*n-p),(int8_t)zero,(int8_t)zero};for(int j=0;j<2;++j)k=*step(k,0,u[j]-'0');for(int j=0;j<2;++j)k=*step(k,1,v[j]-'0');
 auto advance=[&](Key x,string L,string R,int offset, vector<Key>*keys,vector<char>*edges){
 size_t i=offset,j=offset;while(i<L.size()||j<R.size()){if(keys)keys->push_back(x);int a=side(x);if(a<0||(!a&&i==L.size())||(a&&j==R.size()))abort();int z=(a?R[j++]:L[i++])-'0';if(edges)edges->push_back(z+3*a);x=*step(x,a,z);}return x;};
 k=advance(k,u,v,2,nullptr,nullptr);vector<Key> cycle;vector<char> edges;if(!(advance(k,l,r,0,&cycle,&edges)==k))abort();cout<<"cycle closure "<<cycle.size()<<endl;
 unordered_map<Key,int,Hash> rid;rid.reserve(cap);vector<Key> rev;vector<int> nxt,root;vector<char> e;
 auto push=[&](Key x,int next,char edge,int rt){auto [it,b]=rid.emplace(x,rev.size());if(b){rev.push_back(x);nxt.push_back(next);e.push_back(edge);root.push_back(rt);}return b;};
 push(cycle[0],-1,0,0);
 for(int i=0;i<(int)rev.size();++i){
 if(rev.size()>size_t(cap))break;
 for(int arm=0;arm<2;++arm)for(int z=1;z<=3;++z)for(int prev=0;prev<(int)S.size();++prev){auto ch=backward(rev[i],arm,z,prev);if(ch)push(*ch,i,z+3*arm,root[i]);}
 if(i%100000==0)cout<<"reverse "<<i<<"/"<<rev.size()<<endl;
 }
 cout<<"Reverse finished "<<rev.size()<<endl;
 struct Frame{Key k;array<int,3> z;int next;char edge;};mt19937 rng(42027);
 auto frame=[&](Key x,char e){Frame f{x,{1,2,3},0,e};shuffle(f.z.begin(),f.z.end(),rng);return f;};
 int best=u.size()+v.size();
 for(int tr=0;tr<844;++tr){
 int rt=tr%startsL.size();Key stt={0,int(n),int(n),int(3*n-p),(int8_t)zero,(int8_t)zero};
 for(char z:startsL[rt])stt=*step(stt,0,z-'0');for(char z:startsR[rt])stt=*step(stt,1,z-'0');
 unordered_set<Key,Hash> visited;vector<Frame> stack={frame(stt,0)};visited.insert(stt);int seen=1;
 while(stack.size()&&seen<200000){auto &f=stack.back();
 if(f.next==0){auto it=rid.find(f.k);if(it!=rid.end()){
 int j=it->second;vector<char> z;for(int a=1;a<(int)stack.size();++a)z.push_back(stack[a].edge);while(nxt[j]>=0){z.push_back(e[j]);j=nxt[j];}if(!(rev[j]==cycle[0]))abort();
 if(z.size()+4<(size_t)best){best=z.size()+4;auto[a,b]=words(z);a=startsL[rt]+a;b=startsR[rt]+b;ofstream o("better-prefix.txt");o<<a<<endl<<b<<endl<<l<<endl<<r<<endl<<L<<endl<<R<<endl;cout<<"prefix improvement trial "<<tr<<" seen "<<seen<<" lengths "<<a.size()<<" "<<b.size()<<endl;}break;}
 }
 if(f.next==3||stack.size()+4>=(size_t)best){stack.pop_back();continue;}
 int arm=side(f.k),z=f.z[f.next++];auto h=step(f.k,arm,z);if(!h||side(*h)<0||!visited.insert(*h).second)continue;
 stack.push_back(frame(*h,z+3*arm));++seen;
 }
 if(tr%100==0)cout<<"prefix random "<<tr<<" best "<<best<<endl;
 }

 cout<<"Reverse finished "<<rev.size()<<" best "<<best<<endl;
}
int main(int argc,char**argv){p=atoll(argv[1]);n=atoll(argv[2]);int maxnodes=argc>3?atoi(argv[3]):3000000;ios::sync_with_stdio(false);
ifstream f("hulls.txt");int ns;f>>ns>>Q;S.resize(ns);int zero=0;for(int i=0;i<ns;++i){auto &s=S[i];f>>s.s>>s.lo>>s.hi>>s.to[1]>>s.to[2]>>s.to[3];if(s.s=="-")zero=i;}
for(string u:{"11","12","21","22"})for(string v:{"11","12","21","22"}){Key k={0,int(n),int(n),int(3*n-p),(int8_t)zero,(int8_t)zero};bool ok=true;for(char z:u){auto x=step(k,0,z-'0');if(!x){ok=false;break;}k=*x;}for(char z:v){auto x=step(k,1,z-'0');if(!x){ok=false;break;}k=*x;}if(!ok||side(k)<0)continue;int root=startsL.size();startsL.push_back(u);startsR.push_back(v);put(k,-1-root,0,0);}
reverseSearch(maxnodes);return 0;
}
