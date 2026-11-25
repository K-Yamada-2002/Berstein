// Numerical screening only. A surviving mask must be independently replayed
// with exact endpoint and monotonicity enclosures before theorem use.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <functional>
#include <iostream>
#include <cstdint>
#include <cassert>
#include <fstream>
#include <unordered_map>
#include <tuple>
#include <map>
#include <set>
#include <string>
#include <vector>
#include <chrono>
using namespace std;
using D=long double;
using I=array<D,2>;
vector<string> ban={"131","2313","3132","323","23121","12132","22312","21322"};
int MEMORY=4;
bool legal(const string &s) {for(auto &b:ban)if(s.find(b)!=string::npos)return false;return true;}
string last(const string&s,int k){return s.substr(s.size()>size_t(k)?s.size()-k:0);}
D cf(const string&s,D z){for(auto i=s.rbegin();i!=s.rend();++i)z=1/(*i-'0'+z);return z;}
D revcf(const string&s,D z){for(auto i=s.begin();i!=s.end();++i)z=1/(*i-'0'+z);return z;}
D ex(string s,int mn) {
 string w;
 for(int i=0;i<56;i++){
  bool q=(i%2==0)==bool(mn),found=false;
  for(char d: q?string("321"):string("123")){
   if(legal(s+d)){w+=d;s=last(s+d,MEMORY);found=true;break;}
  }
  if(!found)throw logic_error("dead");
 }
 return cf(w,0.5L);
}
struct Branch{int n,l; string w; D aL,aU,bL,bU,wlo,whi;};
struct Side{string w; int par; I shape,tail; vector<Branch> b;};
D lowIn(const Side &s,D t){
 D a=s.tail[0],b=s.tail[1];
 auto p=[&](D r){return (t-a)/(b-a)*(1+r*b)/(1+r*t);};
 return min(p(s.shape[0]),p(s.shape[1]));
}
D highIn(const Side &s,D t){
 D a=s.tail[0],b=s.tail[1];
 auto p=[&](D r){return (t-a)/(b-a)*(1+r*b)/(1+r*t);};
 return max(p(s.shape[0]),p(s.shape[1]));
}
I fx(const Side&s,D a,D b){
 auto j=[&](D x,D y){auto f=[&](D r){return (1+r*x)/(1+r*y);};
  return I{min(f(s.shape[0]),f(s.shape[1])),max(f(s.shape[0]),f(s.shape[1]))};};
 auto u=j(s.tail[0],a),v=j(s.tail[1],b);
 D c=(b-a)/(s.tail[1]-s.tail[0]);
 return {c*u[0]*v[0],c*u[1]*v[1]};
}
int main(int argc,char**argv){
 if(getenv("WORDS")&&string(getenv("WORDS"))=="17") {
  ban={"131","2313","3132","22312","21322","21323","32312","1123121","1212132","1213211","12132123","21231213","2212132","2312121","2312122","31213212","32123121"};
  MEMORY=7;
 }
 if(getenv("WORDS")&&string(getenv("WORDS"))=="9") {
  ban.erase(find(ban.begin(),ban.end(),"323"));ban.push_back("21323");ban.push_back("32312");
 }
 int K=argc>1?atoi(argv[1]):4,T=argc>2?atoi(argv[2]):3;
 int cells=argc>3?atoi(argv[3]):32; assert(cells>=2&&cells<=64); D base=argc>4?atof(argv[4]):1.06;
 int maxround=argc>5?atoi(argv[5]):8;D half=argc>6?atof(argv[6]):3.7;
 bool choose_wide=argc>7?atoi(argv[7]):0;
 const int nSub=argc>8?atoi(argv[8]):1;
 int bmax=ceil(half/log(base)), B=2*bmax+1;
 vector<D> grid; for(int b=-bmax;b<=bmax+1;b++)grid.push_back(pow(base,b));

 if(argc<11){cerr<<"args: K T cells pitch rounds half wide subbins input.tsv bin_padding [output.json]\n";return 2;}
 struct Input{string w,z; int p,q,b,count;};
 vector<Input> in; set<pair<string,int>> seen;
 std::ifstream ifs(argv[9]);string ww,zz;int pp,qq,bb,ct;
 while(ifs>>ww>>zz>>pp>>qq>>bb>>ct)
   if(legal(ww)&&legal(zz)&&int(ww.size())==K&&int(zz.size())==K){
     in.push_back({ww,zz,pp,qq,bb,ct});seen.insert({ww,pp});seen.insert({zz,qq});
   }
 if(in.empty())return 3;
 vector<string> moves{""};
 vector<string> cur{""};
 for(int i=0;i<T;i++){
  vector<string> nx;for(auto&s:cur)for(char c:string("123"))if(legal(s+c)){nx.push_back(s+c);moves.push_back(s+c);}cur.swap(nx);
 }
 map<string,int> ids; vector<Side> side;
 for(auto [w,p]:seen){
   D x=revcf(w,0),y=revcf(w,1),l=ex(last(w,MEMORY),!p),h=ex(last(w,MEMORY),p);
   ids[w+char('0'+p)]=side.size();
   side.push_back({w,p,{min(x,y),max(x,y)},{l,h},{}});
 }
 int N=side.size();
 for(auto&s:side)for(auto&m:moves)if(legal(s.w+m)){
  string z=s.w+m;int p=(s.par+m.size())%2; auto h=ids.find(last(z,K)+char('0'+p));if(h==ids.end())continue;int id=h->second;
  D a=cf(m,side[id].tail[0]),b=cf(m,side[id].tail[1]);
  // p = parent parity plus extension parity; endpoints stay in physical order.
  I f=fx(s,a,b);
  D al=highIn(s,a),au=highIn(s,b),bl=lowIn(s,a),bu=lowIn(s,b);
  s.b.push_back({id,(int)m.size(),m,al,au,bl,bu,f[0],f[1]});
 }
 auto mix=[](D a,D b,D r){return (a+r*b)/(1+r);};
 auto bid=[&](D r){return int(upper_bound(grid.begin(),grid.end(),r)-grid.begin())-1;};
 auto ix=[&](int i,int j,int b){return (i*N+j)*B+b;};

 using U=uint64_t;
 const U FULL=cells==64?~U(0):(U(1)<<cells)-1;
 auto ml=[](int n)->U{return n==64?~U(0):(U(1)<<n)-1;};

 vector<array<int,3>> coordinates;
 unordered_map<long long,int> rows;
 int pad=atoi(argv[10]);
 for(const auto &x:in){
  int l=ids.at(x.w+char('0'+x.p)),r=ids.at(x.z+char('0'+x.q));
  for(int b=max(0,x.b+bmax-pad);b<=min(B-1,x.b+bmax+pad);b++){
   long long h=ix(l,r,b);
   if(rows.emplace(h,coordinates.size()).second)coordinates.push_back({l,r,b});
  }
 }
 std::cout<<"side states "<<N<<" bins "<<B<<" initial rows "<<coordinates.size()<<" tiles "<<cells<<endl;
 vector<U> alive(coordinates.size(),FULL), nxt(alive);
 auto t0=chrono::steady_clock::now();
 for(int it=1;it<=maxround;it++){
  long remain=0, ct=0, changed=0;
  #pragma omp parallel for reduction(+:remain,ct,changed) schedule(dynamic,2)
  for(int k=0;k<int(coordinates.size());k++){
   auto [i,j,b]=coordinates[k];
   auto &P=side[i].b,&Q=side[j].b;
   vector<I> iv;
   {
    if(!alive[k])continue;
    U both=alive[k];
    for(int sb=0;sb<nSub&&both;sb++){
    const D jump=(grid[b+1]-grid[b])/nSub;
    auto R=grid[b]+jump*sb,S=grid[b]+jump*(sb+1);iv.clear();
    for(const auto&p:P)for(const auto&q:Q){
     if(p.l+q.l==0||p.l+q.l>T)continue;
     if(choose_wide && ((R>4&&q.l==0)||(S<.25&&p.l==0)))continue;
     int bottom=bid(R*q.wlo/p.whi-1e-17L),top=bid(S*q.whi/p.wlo+1e-17L);
     if(bottom<0||top>=B)continue;
     U live=FULL;
     for(int d=bottom;d<=top&&live;d++){
      auto at=rows.find(ix(p.n,q.n,d));
      if(at==rows.end())live=0;else live &= alive[at->second];
     }
     while(live){
       int lo=__builtin_ctzll(live), hi=lo;
       while(hi<cells&&((live>>hi)&1))hi++;
       live &= ~ml(hi);
       D L=D(lo)/cells,H=D(hi)/cells;
       D a=(1-L)*p.aL+L*p.aU, c=(1-L)*q.aL+L*q.aU;
       D z=(1-H)*p.bL+H*p.bU, w=(1-H)*q.bL+H*q.bU;
       D l=max(mix(a,c,R),mix(a,c,S)),h=min(mix(z,w,R),mix(z,w,S));
       if(l<h)iv.push_back({l,h});
     }
    }
    sort(iv.begin(),iv.end());
    auto add=[&](D a,D h)->U{
      int l=max(0,int(ceil(a*cells-1e-17L))),r=min(cells,int(floor(h*cells+1e-17L)));
      return l<r?(ml(r)^ml(l)):0;
    };
    D a=0,h=-1; U post=0;
    for(auto [l,r]:iv){if(l>h+1e-18L){post|=add(a,h);a=l;h=r;}else if(r>h)h=r;}
    post|=add(a,h);both &= post;
    }
    U post=both; nxt[k]=post;
    remain+=(post!=0); ct+=__builtin_popcountll(post); changed+=(post!=alive[k]);
   }
  }
  cout<<"round "<<it<<" changed "<<changed<<" states "<<remain<<" tiles "<<ct<<" secs "<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<" watches ";
  
  cout<<endl;
  alive.swap(nxt);nxt=alive;
  if(changed==0||remain==0)break;
 }

 if(argc>11){
  ofstream f(argv[11]);f<<"{\"rows\":[";
  int writes=0;
  for(int k=0;k<int(alive.size());k++)if(alive[k]){
   auto [i,j,b]=coordinates[k];
   if(writes++)f<<",";
   f<<"[\""<<side[i].w<<"\","<<side[i].par<<",\""<<side[j].w<<"\","<<side[j].par<<","<<b-bmax<<",[";
   U w=alive[k];int c=0;
   while(w){
    int l=__builtin_ctzll(w),h=l;while(h<cells&&((w>>h)&1))h++;
    if(c++)f<<",";
    f<<"["<<l<<","<<h<<"]";w&=~ml(h);
   }
   f<<"]]";
  }
  f<<"],\"subbins\":"<<nSub<<",\"suffix\":"<<K<<",\"max_move\":"<<T<<",\"pitch\":\""<<argv[4]<<"\",\"tiles\":"<<cells<<",\"ratio_indices\":["<<-bmax<<","<<bmax<<"]}\n";
 }
}
