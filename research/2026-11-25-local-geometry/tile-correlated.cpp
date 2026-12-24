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
#include <map>
#include <set>
#include <string>
#include <vector>
#include <chrono>
using namespace std;
using D=long double;
struct Arc{D l0,l1,h0,h1;};
using I=array<D,2>;
vector<string> ban={"131","2313","3132","323","23121","12132","22312","21322"};
bool legal(const string &s) {for(auto &b:ban)if(s.find(b)!=string::npos)return false;return true;}
string last(const string&s,int k){return s.substr(s.size()>size_t(k)?s.size()-k:0);}
D cf(const string&s,D z){for(auto i=s.rbegin();i!=s.rend();++i)z=1/(*i-'0'+z);return z;}
D revcf(const string&s,D z){for(auto i=s.begin();i!=s.end();++i)z=1/(*i-'0'+z);return z;}
D ex(string s,int mn) {
 string w;
 for(int i=0;i<56;i++){
  bool q=(i%2==0)==bool(mn),found=false;
  for(char d: q?string("321"):string("123")){
   if(legal(s+d)){w+=d;s=last(s+d,4);found=true;break;}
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
 if(getenv("WORDS")&&string(getenv("WORDS"))=="313")ban={"313"};
 if(getenv("WORDS")&&string(getenv("WORDS"))=="9") {ban.erase(find(ban.begin(),ban.end(),"323"));ban.push_back("21323");ban.push_back("32312");}
 int K=argc>1?atoi(argv[1]):4,T=argc>2?atoi(argv[2]):3;
 int cells=argc>3?atoi(argv[3]):32; assert(cells>=2&&cells<=64); D base=argc>4?atof(argv[4]):1.06;
 int maxround=argc>5?atoi(argv[5]):8;D half=argc>6?atof(argv[6]):3.7;
 bool choose_wide=argc>7?atoi(argv[7]):0;
 const int nSub=argc>8?atoi(argv[8]):1;
 const bool POINT_MODEL=getenv("POINT")!=nullptr;
 const bool CHAIN=getenv("CHAIN")!=nullptr;
 int bmax=ceil(half/log(base)), B=2*bmax+1;
 vector<D> grid; for(int b=-bmax;b<=bmax+1;b++)grid.push_back(pow(base,b));
 vector<string> words{""},moves{""}; for(int i=0;i<K;i++){
  vector<string> next;for(auto&s:words)for(char c:string("123"))if(legal(s+c))next.push_back(s+c);words.swap(next);
 }
 vector<string> cur{""};
 for(int i=0;i<T;i++){
  vector<string> nx;for(auto&s:cur)for(char c:string("123"))if(legal(s+c)){nx.push_back(s+c);moves.push_back(s+c);}cur.swap(nx);
 }
 map<string,int> ids; vector<Side> side;
 for(auto&w:words)for(int p=0;p<2;p++){
   D x=revcf(w,0),y=revcf(w,1),l=ex(last(w,4),!p),h=ex(last(w,4),p);
   ids[w+char('0'+p)]=side.size();
   if(POINT_MODEL){x=y=(x+y)/2;} side.push_back({w,p,{min(x,y),max(x,y)},{l,h},{}});
 }
 int N=side.size();
 for(auto&s:side)for(auto&m:moves)if(legal(s.w+m)){
  string z=s.w+m;int p=(s.par+m.size())%2,id=ids.at(last(z,K)+char('0'+p));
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
 std::cout<<"N "<<N<<" bins "<<B<<" rows "<<N*N*B<<" tiles "<<cells<<endl;
 vector<U> alive(N*N*B,FULL), nxt(alive);
 vector<array<int,3>> watch;
 vector<pair<string,string>> roots={{"1211","2111"},{"1212","2122"},{"12123121231211","2123313312111"},{"1211","1311"},{"1221","1332"}};
 for(auto [x,y]:roots){
  if(x.size()<size_t(K)||y.size()<size_t(K)||!legal(last(x,K))||!legal(last(y,K)))continue;
  int p=x.size()%2,q=y.size()%2;
  int i=ids.at(last(x,K)+char('0'+p)), j=ids.at(last(y,K)+char('0'+q));
  D al=cf(x,side[i].tail[0]),bl=cf(x,side[i].tail[1]),ar=cf(y,side[j].tail[0]),br=cf(y,side[j].tail[1]);
  D target=getenv("TARGET")?strtold(getenv("TARGET"),nullptr):4.1L;
  D u=(target-(3+al+ar))/((bl-al)+(br-ar));int b=bid((br-ar)/(bl-al)), t=floor(u*cells);
  if(b>=0&&b<B&&t>=0&&t<cells){watch.push_back({ix(i,j,b),t,b-bmax});}
  cout<<"root "<<x<<"/"<<y<<" normalized ratio "<<double((br-ar)/(bl-al))<<" normalized target "<<double(u)<<" bin "<<b-bmax<<" tile "<<t<<endl;
 }
 auto t0=chrono::steady_clock::now();
 for(int it=1;it<=maxround;it++){
  long remain=0, ct=0, changed=0;
  #pragma omp parallel for reduction(+:remain,ct,changed) schedule(dynamic,2)
  for(int i=0;i<N;i++)for(int j=0;j<N;j++){
   auto &P=side[i].b,&Q=side[j].b;
   vector<I> iv; vector<Arc> aa; vector<int> parent;
   for(int b=0;b<B;b++){
    int k=ix(i,j,b);
    if(!alive[k])continue;
    U both=alive[k];
    for(int sb=0;sb<nSub&&both;sb++){
    const D jump=(grid[b+1]-grid[b])/nSub;
    auto R=grid[b]+jump*sb,S=grid[b]+jump*(sb+1);if(POINT_MODEL){R=S=(R+S)/2;}iv.clear();aa.clear();
    for(const auto&p:P)for(const auto&q:Q){
     if(p.l+q.l==0||p.l+q.l>T)continue;
     if(choose_wide && ((R>4&&q.l==0)||(S<.25&&p.l==0)))continue;
     int bottom=bid(R*q.wlo/p.whi-1e-17L),top=bid(S*q.whi/p.wlo+1e-17L);
     if(bottom<0||top>=B)continue;
     U live=FULL;
     for(int d=bottom;d<=top&&live;d++)live &= alive[ix(p.n,q.n,d)];
     while(live){
       int lo=__builtin_ctzll(live), hi=lo;
       while(hi<cells&&((live>>hi)&1))hi++;
       live &= ~ml(hi);
       D L=D(lo)/cells,H=D(hi)/cells;
       D a=(1-L)*p.aL+L*p.aU, c=(1-L)*q.aL+L*q.aU;
       D z=(1-H)*p.bL+H*p.bU, w=(1-H)*q.bL+H*q.bU;
       D l=max(mix(a,c,R),mix(a,c,S)),h=min(mix(z,w,R),mix(z,w,S));
       if(l<h)iv.push_back({l,h});
       if(CHAIN){Arc t{mix(a,c,R),mix(a,c,S),mix(z,w,R),mix(z,w,S)};if(t.l0<t.h0&&t.l1<t.h1)aa.push_back(t);}
     }
    }
    if(CHAIN){
     sort(aa.begin(),aa.end(),[](const Arc&a,const Arc&b){return a.l0<b.l0;});
     parent.resize(aa.size());
     for(int i=0;i<(int)aa.size();i++)parent[i]=i;
     auto find=[&](int i){while(parent[i]!=i){parent[i]=parent[parent[i]];i=parent[i];}return i;};
     for(int i=0;i<(int)aa.size();i++)for(int j=i+1;j<(int)aa.size()&&aa[j].l0<=aa[i].h0;j++){
      if(max(aa[i].l1,aa[j].l1)<=min(aa[i].h1,aa[j].h1))parent[find(j)]=find(i);
     }
     vector<I> comp(aa.size(),I{1,0});
     for(int i=0;i<(int)aa.size();i++){
      I& t=comp[find(i)];const Arc &a=aa[i];
      t={min(t[0],max(a.l0,a.l1)),max(t[1],min(a.h0,a.h1))};
     }
     for(auto x:comp)if(x[0]<x[1])iv.push_back(x);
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
  for(auto [k,t,b]:watch)cout<<((nxt[k]>>t)&1)<<" ";
  cout<<endl;
  alive.swap(nxt);nxt=alive;
  if(changed==0||remain==0)break;
 }
}
