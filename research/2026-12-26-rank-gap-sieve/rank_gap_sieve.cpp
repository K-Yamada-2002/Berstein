// Discovery-only: finite alternating-prefix integer DP on all viable graph paths.
// A reported gap still needs an independent replay of every forbidden lower
// bound and every remaining viable edge's height upper bound.
#include <bits/stdc++.h>
#include <gmpxx.h>
using namespace std;using U=uint64_t;using Z=mpz_class;
struct F{Z n,d;F(Z a=0,Z b=1):n(a),d(b){if(d<=0)throw runtime_error("den");}};
bool operator<(const F&a,const F&b){return a.n*b.d<b.n*a.d;}
bool operator<=(const F&a,const F&b){return !(b<a);}
F operator+(const F&a,const F&b){return F(a.n*b.d+b.n*a.d,a.d*b.d);}
ostream&operator<<(ostream&o,const F&a){return o<<a.n<<"/"<<a.d;}
double value(const F&a){return a.n.get_d()/a.d.get_d();}
struct Node{array<int,3>to{-1,-1,-1};int fail=0;bool end=false,bad=false;};
struct G{vector<vector<pair<int,int>>>fw,rv;int raw;};
G graph(const set<string>&B){
 vector<Node>v(1);
 for(auto&w:B){int p=0;for(char c:w){int d=c-'1';if(v[p].to[d]<0){v[p].to[d]=v.size();v.emplace_back();}p=v[p].to[d];}v[p].end=true;}
 queue<int>q;for(int d=0;d<3;d++){int x=v[0].to[d];if(x<0)v[0].to[d]=0;else q.push(x);}
 while(!q.empty()){int s=q.front();q.pop();v[s].bad=v[s].end||v[v[s].fail].bad;for(int d=0;d<3;d++){int x=v[s].to[d];if(x<0)v[s].to[d]=v[v[s].fail].to[d];else{v[x].fail=v[v[s].fail].to[d];q.push(x);}}}
 int n=v.size();vector<vector<pair<int,int>>>fw(n),rv(n);vector<int>in(n),out(n);vector<char>ok(n);
 for(int s=0;s<n;s++)if(!v[s].bad){ok[s]=1;for(int d=0;d<3;d++){int r=v[s].to[d];if(!v[r].bad){fw[s].push_back({d+1,r});rv[r].push_back({d+1,s});in[r]++;out[s]++;}}}
 for(int s=0;s<n;s++)if(ok[s]&&(!in[s]||!out[s]))q.push(s);
 while(!q.empty()){int s=q.front();q.pop();if(!ok[s])continue;ok[s]=0;
  for(auto[d,r]:fw[s])if(ok[r]&&--in[r]==0)q.push(r);
  for(auto[d,r]:rv[s])if(ok[r]&&--out[r]==0)q.push(r);}
 vector<int>m(n,-1);int nn=0;for(int s=0;s<n;s++)if(ok[s])m[s]=nn++;
 G g;g.fw.resize(nn);g.rv.resize(nn);g.raw=count_if(v.begin(),v.end(),[](auto&a){return !a.end;});
 for(int s=0;s<n;s++)if(ok[s])for(auto[d,r]:fw[s])if(ok[r]){g.fw[m[s]].push_back({d,m[r]});g.rv[m[r]].push_back({d,m[s]});}
 return g;
}
vector<U> keys(const vector<vector<pair<int,int>>>&g,int n){
 vector<U>mx(g.size()),mn(mx),hi(mx),low(mx);U scale=1,comp=0;
 for(int i=0;i<n;i++){for(size_t s=0;s<g.size();s++){U a=0,b=~U(0);for(auto[d,r]:g[s]){a=max(a,U(3-d)*scale+comp-mn[r]);b=min(b,U(3-d)*scale+comp-mx[r]);}hi[s]=a;low[s]=b;}mx.swap(hi);mn.swap(low);scale*=4;comp=4*comp+2;}return mx;
}
string word(U k,int n){string w;for(int i=0;i<n;i++){int d=(k>>(2*(n-1-i)))&3;if(d>2)throw runtime_error("key");w+=char('0'+(i%2?d+1:3-d));}return w;}
struct Mat{Z a=1,b=0,c=0,d=1;};
Mat mat(const string&w){Mat m;for(char c:w){int e=c-'0';Z a=m.b,b=m.a+e*m.b,c1=m.d,d=m.c+e*m.d;m={a,b,c1,d};}return m;}
pair<F,F>bounds(const string&w){auto m=mat(w);F p(m.a+4*m.b,m.c+4*m.d),q(4*m.a+5*m.b,4*m.c+5*m.d);if(q<p)swap(p,q);return {p,q};}
F lo(const string&w){return bounds(w).first;}
pair<string,F> strike(string x,string y,F t){
 int i=0,j=0;while(F(3)+lo(x.substr(0,i))+lo(y.substr(0,j))<=t){
  if(i<int(x.size())&&(j==int(y.size())||mat(x.substr(0,i)).d<=mat(y.substr(0,j)).d))i++;else j++;
  if(i>int(x.size())||j>int(y.size()))throw runtime_error("strike");}
 while(i&&t<F(3)+lo(x.substr(0,i-1))+lo(y.substr(0,j)))i--;
 while(j&&t<F(3)+lo(x.substr(0,i))+lo(y.substr(0,j-1)))j--;
 x.resize(i);y.resize(j);F z=F(3)+lo(x)+lo(y);reverse(x.begin(),x.end());return {x+"3"+y,z};
}
F parse(string s){auto p=s.find('.');if(s.empty()||s.front()=='.'||s.back()=='.'||count(s.begin(),s.end(),'.')>1)throw runtime_error("target decimal");Z n=0,d=1;for(char c:s)if(c!='.'){if(c<'0'||c>'9')throw runtime_error("target decimal");n=n*10+(c-'0');}if(p!=string::npos)for(size_t i=p+1;i<s.size();i++)d*=10;F t(n,d);if(!(F(4)<t&&t<F(22,5)))throw runtime_error("target outside (4,4.4)");return t;}
void run(string ts,int rounds,int depth,string checkpoint){
 F t=parse(ts),Ucap(22,5);set<string>B;auto start=chrono::steady_clock::now();
 ifstream in(checkpoint);if(in){string w;while(in>>w){if(w.find_first_not_of("123")!=string::npos)throw runtime_error("bad checkpoint");F z;for(size_t i=0;i<w.size();i++){string a=w.substr(0,i);reverse(a.begin(),a.end());F l=F(w[i]-'0')+lo(a)+lo(w.substr(i+1));if(z<l)z=l;}if(!(t<z))throw runtime_error("unsafe seed");B.insert(w);if(z<Ucap)Ucap=z;}}
 for(int k=0;k<=rounds;k++){
  G g=graph(B);if(g.fw.size()>1200000){cerr<<"RESOURCE CAP "<<g.fw.size()<<" states, "<<B.size()<<" bans"<<endl;return;}map<string,F>fresh;F phi,plo;int n=6;
  for(;n<=depth;n+=2){
   auto left=keys(g.rv,n),right=keys(g.fw,n);
   unordered_map<U,pair<F,F>>cache;vector<pair<F,F>>L,R;L.reserve(left.size());R.reserve(right.size());
   auto calc=[&](U a){auto it=cache.find(a);if(it==cache.end())it=cache.emplace(a,bounds(word(a,n))).first;return it->second;};
   for(U a:left)L.push_back(calc(a));for(U a:right)R.push_back(calc(a));fresh.clear();phi=F();plo=F();
   for(size_t s=0;s<g.fw.size();s++)for(auto[d,v]:g.fw[s])if(d==3){
    F l=F(3)+L[s].first+R[v].first,h=F(3)+L[s].second+R[v].second;
    if(plo<l)plo=l;if(phi<h)phi=h;
    if(t<l){auto [w,z]=strike(word(left[s],n),word(right[v],n),t);for(int o=0;o<2;o++){if(B.count(w))throw runtime_error("old strike");auto it=fresh.find(w);if(it==fresh.end()||it->second<z)fresh[w]=z;reverse(w.begin(),w.end());}}
   }
   if(!(F(4)<phi))throw runtime_error("missing 3-edge maximum");if(!fresh.empty()||phi<t)break;
  }
  cerr<<ts<<" round="<<k<<" states="<<g.fw.size()<<" depth="<<n<<" bans="<<B.size()<<" new="<<fresh.size()<<" peak=("<<setprecision(17)<<value(plo)<<","<<value(phi)<<") elapsed="<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
  if(fresh.empty()||k==rounds){
   cout<<"{\"point\":\""<<ts<<"\",\"rounds\":"<<k<<",\"bans\":"<<B.size()<<",\"states\":"<<g.fw.size()<<",\"status\":\""<<(phi<t?"gap_M":"unknown")<<"\",\"peaklo\":\""<<plo<<"\",\"peakhi\":\""<<phi<<"\",\"next_bound\":\""<<Ucap<<"\",\"banned_words\":[";
   bool first=true;for(auto&w:B){if(!first)cout<<",";first=false;cout<<"\""<<w<<"\"";}cout<<"]}"<<endl;return;
  }
  for(auto&[w,z]:fresh){B.insert(w);if(z<Ucap)Ucap=z;}
  // Checkpoint only records exact certified words, not acceptance or a gap.
  ofstream out(checkpoint+".tmp");for(auto&w:B)out<<w<<"\n";out.close();if(rename((checkpoint+".tmp").c_str(),checkpoint.c_str()))throw runtime_error("checkpoint rename");
 }
}
int main(int ac,char**av){try{if(ac!=5)throw runtime_error("target rounds maxdepth checkpoint");int d=stoi(av[3]);if(d<6||d>30||d%2)throw runtime_error("depth 6..30 even");int r=stoi(av[2]);if(r<0)throw runtime_error("negative round cap");run(av[1],r,d,av[4]);}catch(exception&e){cerr<<e.what()<<endl;return 1;}}
