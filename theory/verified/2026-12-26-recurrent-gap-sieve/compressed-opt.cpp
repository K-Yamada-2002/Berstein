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
struct G{vector<vector<pair<int,int>>>fw,rv;int raw;};
#include "graph.hpp"
struct RankBuffer{
 const vector<vector<pair<int,int>>>&g;
 vector<U>mx,mn,hi,low; U scale=1,comp=0;
 explicit RankBuffer(const vector<vector<pair<int,int>>>&h):g(h),mx(h.size()),mn(mx),hi(mx),low(mx){}
 void step(){for(size_t s=0;s<g.size();s++){U a=0,b=~U(0);for(auto[d,r]:g[s]){a=max(a,U(3-d)*scale+comp-mn[r]);b=min(b,U(3-d)*scale+comp-mx[r]);}hi[s]=a;low[s]=b;}mx.swap(hi);mn.swap(low);scale*=4;comp=4*comp+2;}
};
struct PairHash{size_t operator()(const pair<U,U>&p)const{U x=p.first,y=p.second;return x*0x9e3779b97f4a7c15ULL ^ (y+0x9e3779b97f4a7c15ULL+(x<<6)+(x>>2));}};
string word(U k,int n){string w;for(int i=0;i<n;i++){int d=(k>>(2*(n-1-i)))&3;if(d>2)throw runtime_error("key");w+=char('0'+(i%2?d+1:3-d));}return w;}
struct Mat{Z a=1,b=0,c=0,d=1;};
Mat mat(const string&w){Mat m;for(char c:w){int e=c-'0';Z a=m.b,b=m.a+e*m.b,c1=m.d,d=m.c+e*m.d;m={a,b,c1,d};}return m;}
pair<F,F>bounds(const string&w){auto m=mat(w);F p(m.a+4*m.b,m.c+4*m.d),q(4*m.a+5*m.b,4*m.c+5*m.d);if(q<p)swap(p,q);return {p,q};}
F lo(const string&w){return bounds(w).first;}
struct PrefixExact{vector<F>lo;vector<Z>den;};
PrefixExact prefix_exact(const string&w){
 PrefixExact out;Mat m;
 for(size_t i=0;;i++){
   F p(m.a+4*m.b,m.c+4*m.d),q(4*m.a+5*m.b,4*m.c+5*m.d);
   out.lo.push_back(q<p?q:p);out.den.push_back(m.d);if(i==w.size())break;
   int e=w[i]-'0';Z a=m.b,b=m.a+e*m.b,c=m.d,d=m.c+e*m.d;m={a,b,c,d};
 }
 return out;
}
pair<string,F> strike(string x,string y,F t){
 auto X=prefix_exact(x),Y=prefix_exact(y);
 int i=0,j=0;while(F(3)+X.lo[i]+Y.lo[j]<=t){
  if(i<int(x.size())&&(j==int(y.size())||X.den[i]<=Y.den[j]))i++;else j++;
  if(i>int(x.size())||j>int(y.size()))throw runtime_error("strike");
 }
 while(i&&t<F(3)+X.lo[i-1]+Y.lo[j])i--;
 while(j&&t<F(3)+X.lo[i]+Y.lo[j-1])j--;
 x.resize(i);y.resize(j);F z=F(3)+X.lo[i]+Y.lo[j];reverse(x.begin(),x.end());return {x+"3"+y,z};
}
using UW=__uint128_t;constexpr U DS=U(1)<<60;constexpr UW DSS=UW(DS)*DS;
struct Grid4{U lowerFloor,lowerCeil,upperFloor,upperCeil;};
Grid4 grid_bounds(U key,int n){
 // Base lower endpoint is exactly 1/4; base upper in [floor(4/5),ceil(4/5)].
 U af=DS/4,ac=DS/4,bf=4*DS/5,bc=(4*DS+4)/5;
 for(int i=n-1;i>=0;i--){
   int k=(key>>(2*(n-1-i)))&3;
   if(k>2)throw runtime_error("rank digit");int d=(i%2?k+1:3-k);
   U u=d*DS+ac,v=d*DS+af;
   af=U(DSS/u);ac=U((DSS+v-1)/v);
   u=d*DS+bc;v=d*DS+bf;bf=U(DSS/u);bc=U((DSS+v-1)/v);
 }
 return n%2?Grid4{bf,bc,af,ac}:Grid4{af,ac,bf,bc};
}
F seed_bound(const string&w){
 size_t n=w.size();string rev(w.rbegin(),w.rend());
 // Outward left at site i = reverse(prefix of word), not a prefix
 // of any fixed reversed full word. Use exact reciprocal endpoint recursion.
 vector<pair<F,F>>right(n+1);right[n]={F(1,4),F(4,5)};
 auto recip=[&](F a,int d){return F(a.d,Z(d)*a.d+a.n);};
 for(size_t i=n;i>0;--i){int d=w[i-1]-'0';right[i-1]={recip(right[i].second,d),recip(right[i].first,d)};}
 pair<F,F>left{F(1,4),F(4,5)};F best;
 for(size_t i=0;i<n;i++){int d=w[i]-'0';F l=F(d)+left.first+right[i+1].first;if(best<l)best=l;left={recip(left.second,d),recip(left.first,d)};}
 return best;
}
F parse(string s){auto p=s.find('.');if(s.empty()||s.front()=='.'||s.back()=='.'||count(s.begin(),s.end(),'.')>1)throw runtime_error("target decimal");Z n=0,d=1;for(char c:s)if(c!='.'){if(c<'0'||c>'9')throw runtime_error("target decimal");n=n*10+(c-'0');}if(p!=string::npos)for(size_t i=p+1;i<s.size();i++)d*=10;F t(n,d);if(!(F(4)<t&&t<F(22,5)))throw runtime_error("target outside (4,4.4)");return t;}
void run(string ts,int rounds,int depth,string checkpoint,string mode,string spectrum){
 F t=parse(ts),Ucap(22,5);Z z=(t.n*DS)/t.d;U tf=z.get_ui();z=(t.n*DS+t.d-1)/t.d;U tc=z.get_ui();set<string>B;auto start=chrono::steady_clock::now();
 ifstream in(checkpoint);if(in){string w;while(in>>w){if(w.find_first_not_of("123")!=string::npos)throw runtime_error("bad checkpoint");F z=seed_bound(w);if(!(t<z))throw runtime_error("unsafe seed");B.insert(w);if(z<Ucap)Ucap=z;}}
 DGraph DG=prune(make_trie(B)); if(mode!="full")DG=minimize(DG);
 for(int k=0;k<=rounds;k++){
  DGraph actual=(spectrum=="L"?recurrent(DG):DG); G g=convert(actual);if(g.fw.size()>2500000){cerr<<"RESOURCE CAP "<<g.fw.size()<<" states, "<<B.size()<<" bans"<<endl;return;}map<string,F>fresh;F phi,plo;int n=6;
  RankBuffer left(g.rv),right(g.fw);
  size_t pairs=0;
  for(n=1;n<=depth;n++){
   left.step();right.step();if(n<6||n%2)continue;
   unordered_map<U,Grid4>cache;unordered_set<pair<U,U>,PairHash> seen;
   auto calc=[&](U a)->const Grid4&{auto it=cache.find(a);if(it==cache.end())it=cache.emplace(a,grid_bounds(a,n)).first;return it->second;};
   fresh.clear();phi=F();plo=F();
   struct Cand{U lk,rk,ceil;};vector<Cand>lowerCandidates,upperCandidates;
   U bestLo=0,bestHi=0;
   for(size_t s=0;s<g.fw.size();s++)for(auto[d,v]:g.fw[s])if(d==3){
    U lk=left.mx[s],rk=right.mx[v]; if(!seen.insert({lk,rk}).second)continue;
    auto &L=calc(lk);auto &R=calc(rk);
    U ll=3*DS+L.lowerFloor+R.lowerFloor,lh=3*DS+L.lowerCeil+R.lowerCeil;
    U hl=3*DS+L.upperFloor+R.upperFloor,hh=3*DS+L.upperCeil+R.upperCeil;
    if(ll>bestLo)bestLo=ll;if(lh>=bestLo)lowerCandidates.push_back({lk,rk,lh});
    if(hl>bestHi)bestHi=hl;if(hh>=bestHi)upperCandidates.push_back({lk,rk,hh});
    bool hit=ll>tc;
    if(!hit&&lh>tf){F l=F(3)+lo(word(lk,n))+lo(word(rk,n));hit=t<l;}
    if(hit){auto [w,z]=strike(word(lk,n),word(rk,n),t);for(int o=0;o<2;o++){if(B.count(w))throw runtime_error("old strike");auto it=fresh.find(w);if(it==fresh.end()||it->second<z)fresh[w]=z;reverse(w.begin(),w.end());}}
   }
   pairs=seen.size();
   // Exact comparison of the few remaining peak candidates. Their rounded
   // ceilings dominate the largest rounded floor; all others are strictly weaker.
   auto exact_peak=[&](const vector<Cand>& candidates,U floor,bool upper){
      F peak;
      for(const auto&c:candidates)if(c.ceil>=floor){auto b1=bounds(word(c.lk,n)),b2=bounds(word(c.rk,n));
       F val=F(3)+(upper?b1.second:b1.first)+(upper?b2.second:b2.first);
       if(peak<val)peak=val;
      }
      return peak;
   };
   if(bestHi>tc&&fresh.empty()&&n<depth)continue;
   plo=exact_peak(lowerCandidates,bestLo,false);phi=exact_peak(upperCandidates,bestHi,true);
   if(!(F(4)<phi))throw runtime_error("missing 3-edge maximum");if(!fresh.empty()||phi<t)break;
  }
  cerr<<ts<<" round="<<k<<" states="<<g.fw.size()<<" full_states="<<DG.size()<<" depth="<<n<<" pairs="<<pairs<<" bans="<<B.size()<<" new="<<fresh.size()<<" peak=("<<setprecision(17)<<value(plo)<<","<<value(phi)<<") elapsed="<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
  if(fresh.empty()||k==rounds){
   cout<<"{\"point\":\""<<ts<<"\",\"rounds\":"<<k<<",\"bans\":"<<B.size()<<",\"states\":"<<g.fw.size()<<",\"status\":\""<<(phi<t?("gap_"+spectrum):"unknown")<<"\",\"peaklo\":\""<<plo<<"\",\"peakhi\":\""<<phi<<"\",\"next_bound\":\""<<Ucap<<"\",\"banned_words\":[";
   bool first=true;for(auto&w:B){if(!first)cout<<",";first=false;cout<<"\""<<w<<"\"";}cout<<"]}"<<endl;return;
  }
  set<string> batch;for(auto&[w,z]:fresh){B.insert(w);batch.insert(w);if(z<Ucap)Ucap=z;}
  // Checkpoint only records exact certified words, not acceptance or a gap.
  ofstream out(checkpoint+".tmp");for(auto&w:B)out<<w<<"\n";out.close();if(rename((checkpoint+".tmp").c_str(),checkpoint.c_str()))throw runtime_error("checkpoint rename");
  auto tb=chrono::steady_clock::now();size_t raw=0,viable=0;
  if(mode=="full"||mode=="rebuild"){auto next=make_trie(B);raw=next.size();DG=prune(next);viable=DG.size();if(mode=="rebuild")DG=minimize(DG);}
  else {auto next=forbid_product(DG,batch);raw=next.size();DG=prune(next);viable=DG.size();DG=minimize(DG);}
  if(mode=="audit"){
     DGraph other=prune(make_trie(B));if(!same_right_languages(DG,other))throw runtime_error("literal automaton comparison failed");
  }
  cerr<<"graphbuild raw="<<raw<<" viable="<<viable<<" quotient="<<DG.size()<<" seconds="<<chrono::duration<double>(chrono::steady_clock::now()-tb).count()<<endl;
 }
}
int main(int ac,char**av){try{if(ac!=7)throw runtime_error("target rounds maxdepth checkpoint full|rebuild|incremental|audit M|L");int d=stoi(av[3]);if(d<6||d>30||d%2)throw runtime_error("depth 6..30 even");int r=stoi(av[2]);if(r<0)throw runtime_error("negative round cap");string mode=av[5];if(mode!="full"&&mode!="rebuild"&&mode!="incremental"&&mode!="audit")throw runtime_error("mode");string spectrum=av[6];if(spectrum!="L"&&spectrum!="M")throw runtime_error("spectrum");run(av[1],r,d,av[4],mode,spectrum);}catch(exception&e){cerr<<e.what()<<endl;return 1;}return 0;}
