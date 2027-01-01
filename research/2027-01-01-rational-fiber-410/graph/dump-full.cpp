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
int main(int argc,char**argv){p=atoll(argv[1]);n=atoll(argv[2]);int maxnodes=argc>3?atoi(argv[3]):25000000;ios::sync_with_stdio(false);
ifstream f("hulls.txt");int ns;f>>ns>>Q;S.resize(ns);int zero=0;for(int i=0;i<ns;++i){auto &s=S[i];f>>s.s>>s.lo>>s.hi>>s.to[1]>>s.to[2]>>s.to[3];if(s.s=="-")zero=i;}
for(string u:{"11","12","21","22"})for(string v:{"11","12","21","22"}){Key k={0,int(n),int(n),int(3*n-p),(int8_t)zero,(int8_t)zero};bool ok=true;for(char z:u){auto x=step(k,0,z-'0');if(!x){ok=false;break;}k=*x;}for(char z:v){auto x=step(k,1,z-'0');if(!x){ok=false;break;}k=*x;}if(!ok||side(k)<0)continue;int root=startsL.size();startsL.push_back(u);startsR.push_back(v);put(k,-1-root,0,0);}
cout<<"roots "<<K.size()<<endl;ids.reserve(maxnodes);
for(int i=0;i<(int)K.size();++i){Key k=K[i];int arm=side(k);if(arm<0)abort();for(int z=1;z<=3;++z){auto ch=step(k,arm,z);if(!ch||side(*ch)<0)continue;int j=put(*ch,i,z+3*arm,depth[i]+1);outs[i][z-1]={j,char(z+3*arm)};}if(i%100000==0)cout<<"processed "<<i<<" discovered "<<K.size()<<endl;if(K.size()>(size_t)maxnodes){cout<<"LIMIT (partial graph; no completeness claim)"<<endl;break;}}
int N=K.size();cout<<"complete graph "<<N<<endl;
vector<vector<pair<int,char>>>rev(N);for(int i=0;i<N;++i)for(auto a:outs[i])if(a.to>=0)rev[a.to].push_back({i,a.type});
vector<unsigned char> visited(N);vector<int> order;order.reserve(N);int best=INT_MAX;vector<int> pos(N,-1);
for(int x=0;x<N;++x){if(visited[x])continue;vector<pair<int,int>> st={{x,0}};visited[x]=1;pos[x]=0;
while(st.size()){auto &[i,k]=st.back();if(k==3){order.push_back(i);visited[i]=2;pos[i]=-1;st.pop_back();continue;}Arc a=outs[i][k++];int j=a.to;if(j<0)continue;if(visited[j]==0){pos[j]=st.size();visited[j]=1;st.push_back({j,0});}
else if(visited[j]==1){int len=st.size()-pos[j];if(len<best){best=len;vector<char>cyc;for(int z=pos[j];z+1<(int)st.size();++z)cyc.push_back(outs[st[z].first][st[z].second-1].type);cyc.push_back(a.type);writeCert("best-dfs.json",j,cyc);}}}}
vector<int> comp(N,-1);vector<vector<int>> cs;for(int id=N-1;id>=0;--id){int x=order[id];if(comp[x]>=0)continue;int j=cs.size();cs.push_back({x});comp[x]=j;for(int t=0;t<(int)cs[j].size();++t)for(auto [y,edge]:rev[cs[j][t]])if(comp[y]<0){comp[y]=j;cs[j].push_back(y);}}
int cc=max_element(cs.begin(),cs.end(),[](auto&a,auto&b){return a.size()<b.size();})-cs.begin();
 vector<int> candidates=cs[cc];sort(candidates.begin(),candidates.end(),[&](int a,int b){return depth[a]<depth[b];});
 auto low=[](string w){double x=5./19,y=19./24;for(int i=w.size()-1;i>=0;--i){double a=1./(w[i]-'0'+y),b=1./(w[i]-'0'+x);x=a;y=b;}return x;};
 int base=candidates.front();
 for(int x:candidates){int out=0;for(auto e:outs[x])if(e.to>=0&&comp[e.to]==cc)++out;if(out<2)continue;auto [u,v]=prefix(x);if(3+low(u)+low(v)>139957./34155+0.00001){base=x;break;}}
 vector<int> order2{base};
 if(cs[cc].size()<=250000){for(int x:cs[cc])if(x!=base)order2.push_back(x);}
 else{
 vector<int> df(N,-1),dr(N,-1),q1{base},q2{base};df[base]=dr[base]=0;
 for(int i=0;i<int(q1.size());++i)for(auto e:outs[q1[i]])if(e.to>=0&&comp[e.to]==cc&&df[e.to]<0){df[e.to]=df[q1[i]]+1;q1.push_back(e.to);}
 for(int i=0;i<int(q2.size());++i)for(auto [j,e]:rev[q2[i]])if(comp[j]==cc&&dr[j]<0){dr[j]=dr[q2[i]]+1;q2.push_back(j);}
 map<int,int> hist;for(int x:cs[cc]){if(df[x]<0||dr[x]<0)abort();++hist[df[x]+dr[x]];}
 int threshold=0,sum=0;for(auto [k,v]:hist){if(sum+v>250000)break;sum+=v;threshold=k;}
 cout<<"local SCC threshold "<<threshold<<" selected "<<sum<<" of "<<cs[cc].size()<<endl;
 for(int x:cs[cc])if(x!=base&&df[x]+dr[x]<=threshold)order2.push_back(x);
 }
 vector<int> map2(N,-1);for(int i=0;i<(int)order2.size();++i)map2[order2[i]]=i;
ofstream f2("core0.txt");f2<<order2.size()<<endl;for(int x:order2){auto k=K[x];f2<<k.a<<" "<<k.b<<" "<<k.c<<" "<<k.d<<" "<<int(k.l)<<" "<<int(k.r);for(auto e:outs[x]){if(e.to<0||map2[e.to]<0)f2<<" -1 0";else f2<<" "<<map2[e.to]<<" "<<int(e.type);}f2<<endl;}
 ofstream fp("prefixes.tsv");for(int i=0;i<(int)order2.size();++i){auto [a,b]=prefix(order2[i]);fp<<i<<" "<<a<<" "<<b<<endl;}
auto [u,v]=prefix(base);ofstream f3("base-prefix.txt");f3<<u<<endl<<v<<endl;cout<<"dump "<<order2.size()<<" base prefix "<<u.size()<<" "<<v.size()<<endl;return 0;
}
