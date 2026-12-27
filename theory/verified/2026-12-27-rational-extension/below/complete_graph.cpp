// Exact balanced H-chart for ordinary F roots, independent of find.cpp heuristic.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <deque>
#include <iostream>
#include <numeric>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using H=array<int,6>;
struct Hash {size_t operator()(H const&s)const{uint64_t x=14695981039346656037ULL;for(int v:s){x^=uint32_t(v);x*=1099511628211ULL;}return x;}};
struct Edge{int v;char side,d;};
const vector<string> bans={"131","2132","2312","2313","3132"};
const vector<string> roots={"11","12","133","21","22","23"};
vector<string> keys={""};vector<array<int,4>> transitions;
bool ends(const string&a,const string&b){return a.size()>=b.size()&&a.substr(a.size()-b.size())==b;}
int ctx(const string&w){int r=0;for(int i=0;i<(int)keys.size();i++)if(keys[i].size()>keys[r].size()&&ends(w,keys[i]))r=i;return r;}
void init(){for(auto b:bans)for(int i=1;i<(int)b.size();i++)keys.push_back(b.substr(0,i));sort(keys.begin(),keys.end());keys.erase(unique(keys.begin(),keys.end()),keys.end());for(auto k:keys){array<int,4> t{};for(int d=1;d<=3;d++){string w=k+char('0'+d);t[d]=ctx(w);for(auto b:bans)if(ends(w,b))t[d]=-1;}transitions.push_back(t);}}
H step(H h,int d,int side,bool track=true){auto[a,b,c,e,l,r]=h;if(side==0){if(track)l=transitions[l][d];h={c,e,a+d*c,b+d*e,l,r};}else{if(track)r=transitions[r][d];h={b,a+d*b,e,c+d*e,l,r};}for(int i=0;i<4;i++)if(h[i]){if(h[i]<0)for(int j=0;j<4;j++)h[j]=-h[j];break;}return h;}
bool meets(H h){long long lo=1LL<<60,hi=-lo;for(auto [a,b]:{pair{5,19},pair{19,24}})for(auto [c,d]:{pair{5,19},pair{19,24}}){long long z=(1LL*h[0]*a+1LL*h[2]*b)*c+(1LL*h[1]*a+1LL*h[3]*b)*d;lo=min(lo,z);hi=max(hi,z);}return lo<=0&&hi>=0;}
int denom(string w){int c=0,d=1;for(char x:w){int e=c+(x-'0')*d;c=d;d=e;}return d;}
int main(){init();int p,n;while(cin>>p>>n){int Rnum=4,Rden=1;for(auto a:roots)for(auto b:roots){int x=denom(a),y=denom(b);if(1LL*x*Rden>1LL*y*Rnum){Rnum=x;Rden=y;}}
 long long num=4LL*n*(1LL*Rnum*Rnum+1LL*Rden*Rden),den=1LL*Rnum*Rden;int cap=(num+den-1)/den;
 vector<H> states;unordered_map<H,int,Hash> ids;vector<vector<Edge>> out,in;vector<Edge> parent;vector<pair<string,string>> initial;int rootcount=0;
 auto put=[&](H h,Edge par,pair<string,string> root){auto [it,fresh]=ids.emplace(h,states.size());if(fresh){states.push_back(h);out.emplace_back();in.emplace_back();parent.push_back(par);initial.push_back(root);}return it->second;};
 for(auto a:roots)for(auto b:roots)if(a<=b){H h={0,n,n,3*n-p,0,0};for(char d:a)h=step(h,d-'0',0);for(char d:b)h=step(h,d-'0',1);if(!meets(h))continue;assert(h[4]>=0&&h[5]>=0);bool ok=true;for(int i=0;i<4;i++)if(abs(h[i])>cap)ok=false;assert(ok);put(h,{-1,0,0},{a,b});rootcount++;}
 const int budget=1500000;bool stopped=false;long long ec=0;
 for(int i=0;i<(int)states.size();i++){if(states.size()>budget){stopped=true;break;}H h=states[i];assert(llabs(1LL*h[0]*h[3]-1LL*h[1]*h[2])==1LL*n*n);for(int side:{0,1})for(int d=1;d<=3;d++){H z=step(h,d,side);if(z[4]<0||z[5]<0||!meets(z))continue;bool ok=true;for(int k=0;k<4;k++)if(abs(z[k])>cap)ok=false;if(!ok)continue;int v=put(z,{i,(char)side,(char)d},{"",""});out[i].push_back({v,(char)side,(char)d});in[v].push_back({i,(char)side,(char)d});ec++;}}
 cout<<p<<'/'<<n<<" cap="<<cap<<" roots="<<rootcount<<" states="<<states.size()<<" edges="<<ec<<" stopped="<<stopped;
 if(stopped){cout<<"\n";continue;}
 int sz=states.size();vector<char> seen(sz);vector<int> order,label(sz,-1);for(int i=0;i<sz;i++)if(!seen[i]){vector<pair<int,int>> stack{{i,0}};seen[i]=1;while(!stack.empty()){auto& [a,k]=stack.back();if(k==(int)out[a].size()){order.push_back(a);stack.pop_back();continue;}int b=out[a][k++].v;if(!seen[b]){seen[b]=1;stack.push_back({b,0});}}}
 reverse(order.begin(),order.end());vector<int> comp;for(int i:order)if(label[i]<0){int c=comp.size();vector<int> queue{i};label[i]=c;for(int k=0;k<(int)queue.size();k++)for(auto e:in[queue[k]])if(label[e.v]<0){label[e.v]=c;queue.push_back(e.v);}comp.push_back(queue.size());}
 int cyc=0,cycstates=0,branch=0;vector<char> self(comp.size());for(int i=0;i<sz;i++)for(auto e:out[i])if(e.v==i)self[label[i]]=1;for(int k=0;k<(int)comp.size();k++)if(comp[k]>1||self[k]){cyc++;cycstates+=comp[k];}
 vector<pair<int,array<Edge,2>>> witnesses;
 for(int i=0;i<sz;i++)for(int side:{0,1}){vector<Edge> v;for(auto e:out[i])if(e.side==side&&label[e.v]==label[i])v.push_back(e);if(v.size()>=2){branch++;witnesses.push_back({i,{v[0],v[1]}});}}
 cout<<" cyclicSCC="<<cyc<<" cycleStates="<<cycstates<<" intrinsicBranches="<<branch<<"\n";
 if(witnesses.empty())continue;int tried=0;for(auto [i,choices]:witnesses){if(tried++>=10)break;vector<Edge> back(sz,{-1,0,0});vector<int> q{i};back[i]={i,0,0};for(int k=0;k<(int)q.size();k++){if(back[choices[0].v].v>=0&&back[choices[1].v].v>=0)break;for(auto e:in[q[k]])if(label[e.v]==label[i]&&back[e.v].v<0){back[e.v]={q[k],e.side,e.d};q.push_back(e.v);}}
 auto add=[](pair<string,string>&s,Edge e){(e.side?s.second:s.first)+=char('0'+e.d);};pair<string,string> w[2];for(int k=0;k<2;k++){auto e=choices[k];add(w[k],e);for(int a=e.v;a!=i;a=back[a].v)add(w[k],back[a]);assert(!w[k].first.empty()&&!w[k].second.empty());}pair<string,string> stem;int a=i;for(;parent[a].v>=0;a=parent[a].v)add(stem,parent[a]);reverse(stem.first.begin(),stem.first.end());reverse(stem.second.begin(),stem.second.end());stem.first=initial[a].first+stem.first;stem.second=initial[a].second+stem.second;if(w[0].first[0]==w[1].first[0]){assert(w[0].second[0]!=w[1].second[0]);swap(stem.first,stem.second);for(auto&s:w)swap(s.first,s.second);}cout<<p<<'/'<<n<<" F "<<stem.first<<' '<<stem.second<<' '<<w[0].first<<' '<<w[0].second<<' '<<w[1].first<<' '<<w[1].second<<'\n';break;}
 }}
