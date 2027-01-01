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
struct Frame{Key k;array<int,3> z;int next;char edge;};
vector<char> shortest_prefix(Key k,const vector<Frame>&st,int at,string&u,string&v){int root=0;for(int j=0;j<at;++j){/* updated separately */}return {};}
int discover(int trials,int cap){
 int best=INT_MAX,bestpair=INT_MAX;
 mt19937 rng(41100);
 for(int tr=0;tr<trials;++tr){
 int root=tr%startsL.size();
 Key k={0,int(n),int(n),int(3*n-p),0,0};int zero=0;for(int j=0;j<(int)S.size();++j)if(S[j].s=="-")zero=j;k.l=k.r=zero;
 for(char d:startsL[root])k=*step(k,0,d-'0');for(char d:startsR[root])k=*step(k,1,d-'0');
 unordered_map<Key,int,Hash> active;active.reserve(cap);unordered_set<Key,Hash> dead;dead.reserve(cap);
 auto frame=[&](Key x,char e){Frame f{x,{1,2,3},0,e};shuffle(f.z.begin(),f.z.end(),rng);return f;};
 vector<Frame> st={frame(k,0)};active[k]=0;int seen=1;
 while(st.size()&&seen<cap){auto &f=st.back();if(f.next>=3){dead.insert(f.k);active.erase(f.k);st.pop_back();continue;}int z=f.z[f.next++],arm=side(f.k);auto ch=step(f.k,arm,z);if(!ch||side(*ch)<0||dead.count(*ch))continue;char edge=z+3*arm;auto it=active.find(*ch);
 if(it!=active.end()){int at=it->second,len=st.size()-at;if(len<best){best=len;vector<char> pre,cyc;for(int j=1;j<=at;++j)pre.push_back(st[j].edge);for(int j=at+1;j<(int)st.size();++j)cyc.push_back(st[j].edge);cyc.push_back(edge);auto[l,r]=words(pre);auto[a,b]=words(cyc);string u=startsL[root]+l,v=startsR[root]+r;int base=at;for(int j=0;j<len;++j){auto jt=ids.find(st[at+j].k);if(jt!=ids.end()){auto[L,R]=prefix(jt->second);if(L.size()+R.size()<u.size()+v.size()){u=L;v=R;base=at+j;}}}
 if(base!=at){rotate(cyc.begin(),cyc.begin()+base-at,cyc.end());tie(a,b)=words(cyc);}
 ofstream o("best-random.json");o<<"{\"t\":\""<<p<<"/"<<n<<"\",\"prefix\":[\""<<u<<"\",\""<<v<<"\"],\"returns\":[[\""<<a<<"\",\""<<b<<"\"]]}\n";cout<<"random "<<tr<<" nodes "<<seen<<" prefix "<<u.size()<<" "<<v.size()<<" cycle "<<a.size()<<" "<<b.size()<<endl;}
 break;
 }
 active[*ch]=st.size();st.push_back(frame(*ch,edge));++seen;
 }
 if(tr%100==0)cout<<"random tested "<<tr<<" best "<<best<<endl;
 }
 return best;
}
int main(int argc,char**argv){p=atoll(argv[1]);n=atoll(argv[2]);int maxnodes=argc>3?atoi(argv[3]):3000000;ios::sync_with_stdio(false);
ifstream f("hulls.txt");int ns;f>>ns>>Q;S.resize(ns);int zero=0;for(int i=0;i<ns;++i){auto &s=S[i];f>>s.s>>s.lo>>s.hi>>s.to[1]>>s.to[2]>>s.to[3];if(s.s=="-")zero=i;}
for(string u:{"11","12","21","22"})for(string v:{"11","12","21","22"}){Key k={0,int(n),int(n),int(3*n-p),(int8_t)zero,(int8_t)zero};bool ok=true;for(char z:u){auto x=step(k,0,z-'0');if(!x){ok=false;break;}k=*x;}for(char z:v){auto x=step(k,1,z-'0');if(!x){ok=false;break;}k=*x;}if(!ok||side(k)<0)continue;int root=startsL.size();startsL.push_back(u);startsR.push_back(v);put(k,-1-root,0,0);}
cout<<"roots "<<K.size()<<endl;ids.reserve(maxnodes);
for(int i=0;i<(int)K.size();++i){Key k=K[i];int arm=side(k);if(arm<0)abort();for(int z=1;z<=3;++z){auto ch=step(k,arm,z);if(!ch||side(*ch)<0)continue;int j=put(*ch,i,z+3*arm,depth[i]+1);outs[i][z-1]={j,char(z+3*arm)};}if(i%100000==0)cout<<"processed "<<i<<" discovered "<<K.size()<<endl;if(K.size()>(size_t)maxnodes){cout<<"LIMIT (partial graph; no completeness claim)"<<endl;break;}}
int N=K.size();cout<<"partial graph vertices "<<N<<endl;discover(1000,100000);return 0;
}
