// Independent literal-suffix graph checker. No Aho failure links, no quotient,
// no finite-rank search, no strike generation.
#include <bits/stdc++.h>
#include <gmpxx.h>
using namespace std;
using U=uint64_t; using W=__uint128_t;
constexpr U S=U(1)<<60; constexpr W SS=W(S)*S;
struct QB{mpq_class lo,hi;};
QB qstep(const QB&a,int d){return {1/(d+a.hi),1/(d+a.lo)};}
mpq_class parse(string s){
 if(s.empty()||s.front()=='.'||s.back()=='.'||count(s.begin(),s.end(),'.')>1)throw runtime_error("decimal");
 mpz_class n=0,q=1;bool frac=false;
 for(char c:s){if(c=='.'){frac=true;continue;}if(c<'0'||c>'9')throw runtime_error("decimal");n=n*10+int(c-'0');if(frac)q*=10;}
 mpq_class a(n,q);a.canonicalize();return a;
}
mpq_class strike_bound(const string&w){
 int n=w.size();QB base{mpq_class(1,4),mpq_class(4,5)};
 vector<QB> left(n+1,base),right(n+1,base);
 for(int i=0;i<n;i++)left[i+1]=qstep(left[i],w[i]-'0');
 for(int i=n-1;i>=0;i--)right[i]=qstep(right[i+1],w[i]-'0');
 mpq_class z=0;for(int i=0;i<n;i++){mpq_class x=w[i]-'0'+left[i].lo+right[i+1].lo;if(z<x)z=x;}
 return z;
}
using Graph=vector<array<int,3>>;
struct Edge{int from,to,d;};
Graph literal(const vector<string>&bans){
 vector<string> prefixes{""};for(const auto&w:bans)for(size_t i=1;i<w.size();i++)prefixes.push_back(w.substr(0,i));
 sort(prefixes.begin(),prefixes.end());prefixes.erase(unique(prefixes.begin(),prefixes.end()),prefixes.end());
 unordered_map<string_view,int> dict;dict.reserve(prefixes.size()+bans.size());
 for(size_t i=0;i<prefixes.size();i++)dict.emplace(prefixes[i],i);
 for(const auto&w:bans)dict[w]=-1;
 Graph g(prefixes.size(),array<int,3>{-1,-1,-1});
 for(size_t i=0;i<prefixes.size();i++){
  if(dict.at(prefixes[i])<0)continue;
  string v=prefixes[i]+"1";
  for(int d=0;d<3;d++){
    v.back()='1'+d; int next=-1;bool bad=false;string_view sv(v);
    for(size_t j=0;j<=v.size();j++){auto f=dict.find(sv.substr(j));if(f==dict.end())continue;if(f->second<0){bad=true;break;}if(next<0)next=f->second;}
    if(!bad){if(next<0)throw runtime_error("no suffix");g[i][d]=next;}
  }
 }
 return g;
}
// Iterative Tarjan SCCs with a stack of pending outgoing digits. Different
// from the discovery code's Kosaraju and degree pruning.
vector<int> components(const Graph&g){
 int n=g.size(),time=0,num=0;vector<int>idx(n,-1),low(n),comp(n,-1),stk;
 vector<uint8_t>on(n);
 struct Frame{int v,d,parent;};
 vector<Frame> dfs;
 auto enter=[&](int v,int parent){idx[v]=low[v]=time++;on[v]=1;stk.push_back(v);dfs.push_back({v,0,parent});};
 for(int s=0;s<n;s++)if(idx[s]<0){
   enter(s,-1);
   while(!dfs.empty()){
    int v=dfs.back().v,d=dfs.back().d;
    if(d<3){dfs.back().d++;int r=g[v][d];if(r<0)continue;if(idx[r]<0){enter(r,v);continue;}if(on[r])low[v]=min(low[v],idx[r]);continue;}
    int parent=dfs.back().parent;dfs.pop_back();
    if(low[v]==idx[v]){while(true){int w=stk.back();stk.pop_back();on[w]=0;comp[w]=num;if(w==v)break;}num++;}
    if(parent>=0)low[parent]=min(low[parent],low[v]);
   }
 }
 return comp;
}
vector<Edge> core_edges(const Graph&g,bool rec){
 int n=g.size();auto cc=components(g);vector<int>cnt(n),head(n,-1),next(3*n,-1);
 vector<uint8_t>cyc(n),from(n),to(n);for(int c:cc)cnt[c]++;
 for(int i=0;i<n;i++){if(cnt[cc[i]]>1)cyc[i]=1;for(int d=0;d<3;d++)if(g[i][d]>=0){int r=g[i][d],e=3*i+d;next[e]=head[r];head[r]=e;if(r==i)cyc[i]=1;}}
 queue<int> q;for(int i=0;i<n;i++)if(cyc[i]){q.push(i);from[i]=1;}
 while(!q.empty()){int i=q.front();q.pop();for(int r:g[i])if(r>=0&&!from[r]){from[r]=1;q.push(r);}}
 for(int i=0;i<n;i++)if(cyc[i]){q.push(i);to[i]=1;}
 while(!q.empty()){int i=q.front();q.pop();for(int e=head[i];e>=0;e=next[e])if(!to[e/3]){to[e/3]=1;q.push(e/3);}}
 vector<Edge>out;
 for(int i=0;i<n;i++)if(from[i]&&to[i])for(int d=0;d<3;d++){
   int r=g[i][d];if(r>=0&&from[r]&&to[r]&&(!rec||cc[i]==cc[r]))out.push_back({i,r,d+1});
 }
 return out;
}
struct B4{U lowmin,himin,lowmax,himax;};
B4 step(const B4& a,int d){
 U k=U(d)*S;
 return {U(SS/(k+a.himax)),U((SS+k+a.lowmax-1)/(k+a.lowmax)),
         U(SS/(k+a.himin)),U((SS+k+a.lowmin-1)/(k+a.lowmin))};
}
B4 combine(B4 a,const B4&b){
 a.lowmin=min(a.lowmin,b.lowmin);a.himin=min(a.himin,b.himin);a.lowmax=max(a.lowmax,b.lowmax);a.himax=max(a.himax,b.himax);return a;
}
pair<U,U> cap(vector<Edge>E,int n,int radius){
 vector<int>map(n,-1);int count=0;for(auto e:E){if(map[e.from]<0)map[e.from]=count++;if(map[e.to]<0)map[e.to]=count++;}
 for(auto &e:E){e.from=map[e.from];e.to=map[e.to];}
 B4 base{S/4,(4*S+4)/5,S/4,(4*S+4)/5},empty{S,S,0,0};
 vector<B4> L(count,base),R(count,base),nL(count),nR(count);
 for(int k=0;k<radius;k++){
    fill(nL.begin(),nL.end(),empty);fill(nR.begin(),nR.end(),empty);
    for(auto e:E){
       nL[e.to]=combine(nL[e.to],step(L[e.from],e.d));
       nR[e.from]=combine(nR[e.from],step(R[e.to],e.d));
    }
    L.swap(nL);R.swap(nR);
 }
 U l=0,h=0;for(auto e:E){l=max(l,U(e.d)*S+L[e.from].lowmax+R[e.to].lowmax);h=max(h,U(e.d)*S+L[e.from].himax+R[e.to].himax);}
 if(l==0||l>h)throw runtime_error("cap");
 return {l,h};
}
int main(int argc,char**argv){
 try{
  if(argc!=5)throw runtime_error("usage: target bans M|L radius");
  string point=argv[1],mode=argv[3];if(mode!="M"&&mode!="L")throw runtime_error("mode");
  mpq_class t=parse(point);if(!(t>4&&t<mpq_class(22,5)))throw runtime_error("target");
  int radius=stoi(argv[4]);if(radius<1||radius>160)throw runtime_error("radius");
  ifstream in(argv[2]);if(!in)throw runtime_error("open bans");
  vector<string>B;string w;mpq_class Ucap(22,5);
  while(in>>w){if(w.find_first_not_of("123")!=string::npos)throw runtime_error("digit");mpq_class z=strike_bound(w);if(!(z>t))throw runtime_error("unjustified ban: "+w);Ucap=min(Ucap,z);B.push_back(w);}
  if(set<string>(B.begin(),B.end()).size()!=B.size())throw runtime_error("duplicate ban");
  auto g=literal(B); auto e=core_edges(g,mode=="L");
  set<int>V;for(auto a:e){V.insert(a.from);V.insert(a.to);}
  auto [lo,hi]=cap(e,g.size(),radius);mpq_class a(lo,S),b(hi,S);a.canonicalize();b.canonicalize();
  cout<<"{\"point\":\""<<point<<"\",\"spectrum\":\""<<mode<<"\",\"bans\":"<<B.size()<<",\"literal_states\":"<<g.size()<<",\"viable_states\":"<<V.size()<<",\"edges\":"<<e.size()<<",\"radius\":"<<radius<<",\"cap_lo\":\""<<a<<"\",\"cap_hi\":\""<<b<<"\",\"min_strike\":\""<<Ucap<<"\",\"gap\":"<<(b<t?"true":"false")<<"}\n";
 }catch(const exception&e){cerr<<e.what()<<endl;return 1;}
 return 0;
}
