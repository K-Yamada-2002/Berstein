// Exploratory physical q,z triangular mask with convex image-hull proof,
// demand-driven. Floating search only; final candidate must pass exact replay.
#include <array>
#include <vector>
#include <algorithm>
#include <iostream>
#include <fstream>
#include <string>
#include <chrono>
#include <cmath>
#include <cassert>
#include <cstdint>
#include <ctime>
#include <unordered_map>
#include <unordered_set>
#include <deque>
#include <tuple>
#include <cstdlib>
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <random>
using namespace std;
struct P{double x,y;};struct Plane{double x,y,b;};
struct M{double a,b,c,d;};
M tr(M A){return {A.a,A.c,A.b,A.d};}
M mul(M A,M B){return {A.a*B.a+A.b*B.c,A.a*B.b+A.b*B.d,A.c*B.a+A.d*B.c,A.c*B.b+A.d*B.d};}
struct Edge{int dst;string w;M m;double lo,hi,width;int parity;M raw;};
struct State{string name;double lo,hi,pl,ph,rl,rh;vector<Edge>E;};
vector<State>S;int A,Q,Z,DEPTH,PS,MAXCOUNT,SHAPE_SPLIT,KS=2;double q0,z0,dx,dy;
using Poly=vector<P>;using Tri=array<P,3>;
constexpr double EPS=1e-10;
double cross(P a,P b,P c){return (b.x-a.x)*(c.y-a.y)-(b.y-a.y)*(c.x-a.x);}
Poly convex(Poly P){
 sort(P.begin(),P.end(),[](auto a,auto b){return a.x<b.x||(a.x==b.x&&a.y<b.y);});
 Poly L,R;
 for(auto p:P){while(L.size()>1&&cross(L[L.size()-2],L.back(),p)<=0)L.pop_back();L.push_back(p);}
 for(auto it=P.rbegin();it!=P.rend();it++){auto p=*it;while(R.size()>1&&cross(R[R.size()-2],R.back(),p)<=0)R.pop_back();R.push_back(p);}
 if(L.size()<2||R.size()<2)return {};
 L.pop_back();R.pop_back();L.insert(L.end(),R.begin(),R.end());return L;
}
Tri triangle(int x,int y,int t){
 double a=x,b=y;
 if(!t)return {{{a,b},{a+1,b},{a+1,b+1}}};
 return {{{a,b},{a+1,b+1},{a,b+1}}};
}
P mid(P a,P b){return {(a.x+b.x)/2,(a.y+b.y)/2};}
array<Tri,4> divide(Tri T){auto a=T[0],b=T[1],c=T[2],d=mid(a,b),e=mid(b,c),f=mid(c,a);return {{{{a,d,f}},{{d,b,e}},{{f,e,c}},{{d,e,f}}}};}
long gid(int i,int j,int s){return (long(i)*A+j)*2+s;}
long id(long g,int q,int z,int t){return (((g*Q+q)*Z+z)*2+t);}
struct Cell{int i,j,s,q,z,t;};
Cell dec(long x){int t=x%2;x/=2;int z=x%Z;x/=Z;int q=x%Q;x/=Q;int s=x%2;x/=2;int j=x%A;x/=A;return{int(x),j,s,q,z,t};}
vector<uint8_t> alive;
constexpr int SHIFT=10;
int MAXADAPT=1;
unordered_set<long> splits,dead;const unordered_set<long>* innerMask=nullptr;
long key(long k,int node=1){return (k<<SHIFT)|node;}
long base(long k){return k>>SHIFT;}
long actual(long b){return b/(KS*KS);}
long sb(long b,int l,int r){return (b*KS+l)*KS+r;}
int lb(long b){return (b/KS)%KS;}
int rb(long b){return b%KS;}
int node(long k){return k&((1<<SHIFT)-1);}
int level(long k){int n=node(k),v=0;while(n>1){n/=4;v++;}return v;}
#include "sym_geometry.inc"
bool leafActive(long k){
 if(!alive[actual(base(k))]||dead.count(k)||splits.count(k))return false;
 int n=node(k);while(n>1){n/=4;if(!splits.count(key(base(k),n)))return false;}return n==1;
}
Tri domain(long k){
 Cell B=dec(actual(base(k)));Tri T=symtri(gid(B.i,B.j,B.s),B.q,B.z,B.t);vector<int> path;
 int n=node(k);while(n>1){path.push_back(n%4);n/=4;}assert(n==1);
 for(auto it=path.rbegin();it!=path.rend();++it)T=divide(T)[*it];return T;
}
struct Map{Plane D,X,Y;};
double val(Plane a,P p){return a.x*p.x+a.y*p.y+a.b;}
M H(double r,double t,double q,double z,int s){
 int e=s?-1:1;
 double a=(t*(1-q)+r*e*q-r*t*z)/(1-e*r*t);
 return {a,1-q,e*q,z-e*a};
}
struct Piece{int l,r;array<Map,4> m;};
struct Move{int a,b;long cg;vector<Piece> parts;double rel;};
Map trans(double r,double t,int s,const Edge&w,const Edge&v){
 int e=w.parity,eps=(s?-1:1)*e*v.parity;
 auto f=[&](double x,double y){
    auto m=mul(mul(tr(w.m),H(r,t,q0+dx*x,-z0+dy*y,s)),v.m);
    double D=e*(m.b+eps*m.c);
    return array<double,3>{D,(e*eps*m.c-q0*D)/dx,(e*(m.d+eps*m.a)+z0*D)/dy};
 };
 auto a=f(0,0),b=f(1,0),c=f(0,1);Map out;
 out.D={b[0]-a[0],c[0]-a[0],a[0]};
 out.X={b[1]-a[1],c[1]-a[1],a[1]};
 out.Y={b[2]-a[2],c[2]-a[2],a[2]};
 return out;
}
struct Shape{double rl,rh,tl,th;};
vector<vector<pair<int,int>>> menu;
bool haveMenu=false;
double shnorm(int i,double r){auto&x=S[i];return r*(x.hi-x.lo)/(2+r*(x.hi+x.lo));}
double past(M M,double r){return (M.a*r+M.c)/(M.b*r+M.d);}
double invpast(M M,double r){return (M.c-M.d*r)/(M.b*r-M.a);}
double bin(int i,int k){return S[i].rl+(S[i].rh-S[i].rl)*k/KS;}
struct BinPart{int k;double l,h;};
vector<BinPart> preimage(M M,double l,double h,int dst){
   auto p=past(M,l),q=past(M,h);if(p>q)swap(p,q);
   vector<BinPart> V;
   if(p<bin(dst,0)-1e-9||q>bin(dst,KS)+1e-9)return V;
   if(q-p<1e-14){for(int j=0;j<KS;j++)if(bin(dst,j)-1e-12<=p&&p<=bin(dst,j+1)+1e-12){V.push_back({j,l,h});break;}return V;}
   for(int j=0;j<KS;j++){
      double a=max(p,bin(dst,j)),b=min(q,bin(dst,j+1));
      if(a>=b)continue;
      double u=invpast(M,a),v=invpast(M,b);if(u>v)swap(u,v);
      // Slight outward rounding is conservative in floating search.
      u=max(l,u-1e-14);v=min(h,v+1e-14);
      if(u<=v)V.push_back({j,u,v});
   }
   return V;
}
vector<Move> moves(Cell B,Shape P){
 auto&L=S[B.i].E;auto&R=S[B.j].E;
 vector<Move> out;vector<pair<int,int>> use;
 if(haveMenu)use=menu[(gid(B.i,B.j,B.s)*Q+B.q)];
 else for(int a=0;a<(int)L.size();a++)for(int b=0;b<(int)R.size();b++)use.push_back({a,b});
 double q=q0+dx*(B.q+.5);
 for(auto [a,b]:use){
   auto&w=L[a];auto&v=R[b];if(w.w=="-"&&v.w=="-")continue;
   double rat=q*v.width/(1-q)/w.width;
   // heuristic loose ratio prefilter, can only reject useful moves.
   if(rat<q0/(1-q0)*.45||rat>(1-q0)/q0*2.25)continue;
   long g=gid(w.dst,v.dst,(B.s?-1:1)*w.parity*v.parity<0);
   Move t{a,b,g,{},abs(log(rat))};
   auto LP=preimage(w.raw,P.rl,P.rh,w.dst),RP=preimage(v.raw,P.tl,P.th,v.dst);
   if(LP.empty()||RP.empty())continue;
   for(auto U:LP)for(auto V:RP){
      Piece C{U.k,V.k,{}};int k=0;
      for(double r:{U.l,U.h})for(double s:{V.l,V.h})
         C.m[k++]=trans(shnorm(B.i,r),shnorm(B.j,s),B.s,w,v);
      t.parts.push_back(C);
   }
   out.push_back(move(t));
 }
 sort(out.begin(),out.end(),[](auto a,auto b){return a.rel<b.rel;});
 return out;
}
// Convex SAT: triangle and polygon have disjoint interiors iff
// a separating edge line from either polygon. For floating candidate
// dependency capture, retain near-boundary intersections conservatively.
bool overlap(const Poly& H,const Tri& T){
 auto separates=[&](P a,P b,const auto& V){
    double norm=hypot(b.x-a.x,b.y-a.y);if(norm==0)return false;
    double top=-1e100;for(auto p:V)top=max(top,cross(a,b,p)/norm);
    return top<1e-11; // touch / tiny sliver ignored here; exact replay mandatory
 };
 for(int i=0;i<(int)H.size();i++)if(separates(H[i],H[(i+1)%H.size()],T))return false;
 for(int i=0;i<3;i++)if(separates(T[i],T[(i+1)%3],H))return false;
 return true;
}
long tests=0,hit=0,splitcalls=0,terminal=0;
bool preferMode=false,dfsMode=false;int preferN=8;
unordered_set<long> ready;unordered_set<long>* wantedPtr=nullptr;
bool virtualSplit=false;int virtualMax=1;long virtualCommitted=0;
unordered_set<long> everReferenced;
bool mayVirtual(long k){
 return virtualSplit&&!innerMask&&level(k)<MAXADAPT&&!ready.count(k)&&(!wantedPtr||!wantedPtr->count(k))&&!everReferenced.count(k);
}
bool capture(long k,const Tri&T,const Poly&H,vector<long>&deps){
 if(!overlap(H,T))return true;
 long ck=canon(k);
 if(!alive[actual(base(ck))]||dead.count(ck))return false;
 if(splits.count(ck)){
    auto sub=divide(T);for(int i=0;i<4;i++)if(!capture(key(base(k),node(k)*4+i),sub[i],H,deps))return false;
 }else {
   if(innerMask&&!innerMask->count(ck))return false;
   if(mayVirtual(ck)){
      auto V=divide(T);vector<int> hit;
      for(int c=0;c<4;c++)if(overlap(H,V[c]))hit.push_back(c);
      if(!hit.empty()&&(int)hit.size()<=virtualMax){
         for(int c:hit)deps.push_back(canon(key(base(k),node(k)*4+c)));
         return true;
      }
   }
   deps.push_back(ck);
 }
 return true;
}

bool image_piece(const Move&M,const Piece&C,const Tri&T,vector<long>& deps){
 ++tests;
 Poly V;double xmin=Q,xmax=0,ymin=Z,ymax=0;
 for(auto c:C.m)for(auto p:T){
    double d=val(c.D,p);if(d<=0)return false;
    double x=val(c.X,p)/d,y=val(c.Y,p)/d;
    if(x<-EPS||x>Q+EPS||y<-EPS||y>Z+EPS)return false;
    x=max(0.,min(double(Q),x));y=max(0.,min(double(Z),y));
    xmin=min(xmin,x);xmax=max(xmax,x);ymin=min(ymin,y);ymax=max(ymax,y);
    V.push_back({x,y});
 }
 // First attempt fast bbox bound. If a missing cell, check precise polygon overlap.
 int x0=max(0,int(floor(xmin-EPS))),x1=min(Q-1,int(floor(xmax+EPS)));
 int y0=max(0,int(floor(ymin-EPS))),y1=min(Z-1,int(floor(ymax+EPS)));
 if(x1-x0+1>20||y1-y0+1>120)return false; // candidate cap
 Poly H;bool made=false;
 size_t base=deps.size();
 for(int x=x0;x<=x1;x++)for(int y=y0;y<=y1;y++){
    for(int t=0;t<2;t++){
       long k=key(sb(id(M.cg,x,y,t),C.l,C.r));
       if(!made){
          H=convex(V);made=true;
          if(H.size()<3){deps.resize(base);return false;}
       }
       if(!capture(k,symtri(M.cg,x,y,t),H,deps)){deps.resize(base);return false;}
    }
 }
 if(deps.size()==base)return false;
 ++hit;return true;
}
bool image(const Move&M,const Tri&T,vector<long>& deps){
   size_t n=deps.size();for(auto&C:M.parts)if(!image_piece(M,C,T,deps)){deps.resize(n);return false;}
   return deps.size()>n;
}
struct Leaf{int a,b;int node;}; // node = base-4 tree path encoding (root 1, children 4*n+k)
struct Part{int pi,ti,ps;vector<Leaf> leaf;};
struct Proof{vector<long>dep;vector<Part>parts;};
bool cover(Tri T,vector<Move>&M,int depth,int node,vector<long>& dep,vector<Leaf>& leaf,int&hint,int& budget){
 if(--budget<0)return false;
 // First use previously successful donor (within current row/shape),
 // or choose small / already covered dependency image if requested.
 vector<long> best;int bestId=-1;double score=1e100;int successes=0;
 auto test=[&](int i){
    if(i<0||i>=(int)M.size())return false;
    size_t d=dep.size();if(!image(M[i],T,dep))return false;
    if(!preferMode){hint=i;leaf.push_back({M[i].a,M[i].b,node});++terminal;return true;}
    vector<long> tmp(dep.begin()+d,dep.end());dep.resize(d);
    sort(tmp.begin(),tmp.end());tmp.erase(unique(tmp.begin(),tmp.end()),tmp.end());
    double c=0;for(auto k:tmp)c+=(ready.count(k)?0:(wantedPtr&&wantedPtr->count(k))?1.:4.)+.001;
    successes++;if(c<score){score=c;best=move(tmp);bestId=i;}
    return false;
 };
 if(test(hint))return true;
 for(int i=0;i<(int)M.size()&&(successes<preferN&&score>=1);i++){
   if(i==hint)continue;
   if(test(i))return true;
 }
 if(bestId>=0){hint=bestId;dep.insert(dep.end(),best.begin(),best.end());leaf.push_back({M[bestId].a,M[bestId].b,node});++terminal;return true;}
 if(!depth)return false;
 ++splitcalls;
 size_t d=dep.size(),l=leaf.size();auto sub=divide(T);
 for(int i=0;i<4;i++)if(!cover(sub[i],M,depth-1,node*4+i,dep,leaf,hint,budget)){dep.resize(d);leaf.resize(l);return false;}
 return true;
}
bool certify(long target,Proof& P){
 Cell B=dec(actual(base(target)));Tri T=domain(target);int li=lb(base(target)),ri=rb(base(target));
 int first=PS;
 for(int ps:first==SHAPE_SPLIT?vector<int>{first}:vector<int>{first,SHAPE_SPLIT}){
    P.dep.clear();P.parts.clear();bool ok=true;
    for(int i=0;i<ps&&ok;i++)for(int j=0;j<ps&&ok;j++){
       double l=bin(B.i,li),h=bin(B.i,li+1),r=bin(B.j,ri),t=bin(B.j,ri+1);
       Shape p{l+(h-l)*i/ps,l+(h-l)*(i+1)/ps,r+(t-r)*j/ps,r+(t-r)*(j+1)/ps};
       auto M=moves(B,p);int hint=-1,budget=MAXCOUNT;Part part{i,j,ps,{}};
       if(!cover(T,M,DEPTH,1,P.dep,part.leaf,hint,budget))ok=false;
       else P.parts.push_back(move(part));
    }
    if(ok){sort(P.dep.begin(),P.dep.end());P.dep.erase(unique(P.dep.begin(),P.dep.end()),P.dep.end());return true;}
 }
 return false;
}
#include "sym_invfrag.inc"
unordered_map<long,InvProof> invproofs; bool invmode=false;
void normalizeDeps(vector<long>&d){
 sort(d.begin(),d.end());d.erase(unique(d.begin(),d.end()),d.end());
 unordered_set<long> K(d.begin(),d.end());
 d.erase(remove_if(d.begin(),d.end(),[&](long k){int n=node(k);while(n>1){n/=4;if(K.count(key(base(k),n)))return true;}return false;}),d.end());
}
void commitVirtual(long target,Proof&P){
 normalizeDeps(P.dep);
 unordered_set<long> K(P.dep.begin(),P.dep.end());
 if(auto it=invproofs.find(target);it!=invproofs.end()){
    for(auto&p:it->second)for(auto&F:p.pieces){for(auto&d:F.dep){while(!K.count(d)){assert(node(d)>1);d=key(base(d),node(d)/4);}}normalizeDeps(F.dep);}
 }
 for(long k:P.dep){
    int n=node(k);
    while(n>1){n/=4;long a=key(base(k),n);
       if(!splits.count(a)){
          assert(mayVirtual(a)&&!dead.count(a)&&alive[actual(base(a))]);
          splits.insert(a);virtualCommitted++;
       }
    }
    assert(leafActive(k));
 }
 for(long d:P.dep)everReferenced.insert(d);
}

long invrescues=0;
bool hybrid_certify(long k,Proof&P){
 if(certify(k,P))return true;
 if(!invmode)return false;
 InvProof V;if(!invcertify(k,V))return false;
 P.dep.clear();P.parts.clear();for(auto&p:V)for(auto&F:p.pieces)for(auto d:F.dep)P.dep.push_back(d);
 sort(P.dep.begin(),P.dep.end());P.dep.erase(unique(P.dep.begin(),P.dep.end()),P.dep.end());assert(!P.dep.empty());
 assert(invproofs.emplace(k,move(V)).second);invrescues++;return true;
}
void graph(const char*path){
 ifstream f(path);double unit;assert(f>>A>>unit);S.resize(A);
 for(auto& s:S){double r,t;int n;f>>s.name>>s.lo>>s.hi>>r>>t>>n;s.lo/=unit;s.hi/=unit;r/=unit;t/=unit;
   s.rl=r;s.rh=t;s.pl=r*(s.hi-s.lo)/2/(1+r*(s.hi+s.lo)/2);s.ph=t*(s.hi-s.lo)/2/(1+t*(s.hi+s.lo)/2);
   for(int k=0;k<n;k++){Edge e;f>>e.dst>>e.w>>e.m.a>>e.m.b>>e.m.c>>e.m.d;e.raw=e.m;e.parity=(e.w=="~"||e.w.size()%2==0)?1:-1;s.E.push_back(e);}
 }
 for(int i=0;i<A;i++){
   auto& s=S[i];M from={1,-(s.hi+s.lo)/2,0,(s.hi-s.lo)/2};
   for(auto& e:s.E){
      auto& d=S[e.dst];M to={(d.hi-d.lo)/2,(d.hi+d.lo)/2,0,1};
      M m=mul(mul(from,e.m),to);double norm=max({abs(m.a),abs(m.b),abs(m.c),abs(m.d)});
      m={m.a/norm,m.b/norm,m.c/norm,m.d/norm};e.m=m;
      double l=(-m.a+m.b)/(-m.c+m.d),h=(m.a+m.b)/(m.c+m.d);
      e.lo=min(l,h);e.hi=max(l,h);e.width=abs(h-l);
   }
   s.E.push_back({i,"-",{1,0,0,1},-1,1,2,1,{1,0,0,1}});
 }
}
void dump(const string& path){
 ofstream f(path,ios::binary);f<<A<<" "<<Q<<" "<<Z<<" "<<q0<<" "<<z0<<endl;f.write((char*)alive.data(),alive.size());
}
template<class T>void put(ofstream& f,T x){f.write((char*)&x,sizeof(x));}
template<class T>T take(ifstream& f){T x;assert(f.read((char*)&x,sizeof(x)));return x;}
uint64_t hashFile(const char*p){ifstream f(p,ios::binary);uint64_t h=1469598103934665603ULL;char x;while(f.get(x))h=(h^(unsigned char)x)*1099511628211ULL;return h;}
void saveState(const string& path,uint64_t graphHash,const unordered_map<long,Proof>& proofs){
 string tmp=path+".tmp";ofstream f(tmp,ios::binary);assert(f);
 f.write("HSYM2",5);put(f,KS);put(f,graphHash);put(f,A);put(f,Q);put(f,Z);put(f,q0);put(f,z0);
 put(f,uint64_t(alive.size()));f.write((char*)alive.data(),alive.size());
 put(f,uint64_t(splits.size()));for(long k:splits)put(f,k);
 put(f,uint64_t(dead.size()));for(long k:dead)put(f,k);
 put(f,uint64_t(proofs.size()));
 for(auto&[k,P]:proofs){put(f,k);put(f,uint64_t(P.dep.size()));for(auto d:P.dep)put(f,d);
  put(f,uint64_t(P.parts.size()));for(auto& p:P.parts){put(f,p.pi);put(f,p.ti);put(f,p.ps);put(f,uint64_t(p.leaf.size()));for(auto l:p.leaf){put(f,l.a);put(f,l.b);put(f,l.node);}}}
 put(f,uint64_t(invproofs.size()));
 for(auto&[k,V]:invproofs){
  assert(proofs.count(k)&&proofs.at(k).parts.empty());
  put(f,k);put(f,uint64_t(V.size()));
  for(auto&p:V){put(f,p.pi);put(f,p.ti);put(f,p.ps);put(f,uint64_t(p.pieces.size()));
   for(auto&F:p.pieces){put(f,F.a);put(f,F.b);put(f,uint64_t(F.C.size()));for(auto C:F.C){put(f,C.l);put(f,C.r);put(f,C.k);put(f,C.e);}put(f,uint64_t(F.dep.size()));for(auto d:F.dep)put(f,d);}
  }
 }
 f.close();assert(f);assert(rename(tmp.c_str(),path.c_str())==0);
}
void restore(const string& path,uint64_t graphHash,unordered_map<long,Proof>& proofs,unordered_map<long,vector<long>>&reverse){
 ifstream f(path,ios::binary);char magic[5];assert(f.read(magic,5));
 bool prior=false;bool newfmt=!memcmp(magic,"HSYM2",5);assert(newfmt&&take<int>(f)==KS);
 assert(take<uint64_t>(f)==graphHash&&take<int>(f)==A&&take<int>(f)==Q&&take<int>(f)==Z&&take<double>(f)==q0&&take<double>(f)==z0);
 size_t n=take<uint64_t>(f);assert(n==alive.size());vector<uint8_t> M(n);assert(f.read((char*)M.data(),n));
 if(prior){
    // A rejected old coarse candidate is not a proof of nonexistence.
    // Reopen it at one adaptive level, not at the already rejected parent.
    for(long i=0;i<(long)n;i++)if(alive[i]&&!M[i])splits.insert(key(i));
 }else{
    for(long i=0;i<(long)n;i++)alive[i]&=M[i];
    size_t c=take<uint64_t>(f);for(size_t i=0;i<c;i++){long k=take<long>(f);assert(0<=base(k)&&base(k)<(long)n*KS*KS);splits.insert(k);}
    c=take<uint64_t>(f);for(size_t i=0;i<c;i++){long k=take<long>(f);assert(0<=base(k)&&base(k)<(long)n*KS*KS);dead.insert(k);}
 }
 size_t num=take<uint64_t>(f);assert(num<=n*16*KS*KS);long kept=0;
 for(size_t i=0;i<num;i++){
    long k=take<long>(f);if(prior)k=key(k);assert(0<=base(k)&&base(k)<(long)n*KS*KS);
    size_t d=take<uint64_t>(f);assert(d<=n*16*KS*KS);Proof P;bool ok=leafActive(k);
    for(size_t t=0;t<d;t++){long j=take<long>(f);if(prior)j=key(j);assert(0<=base(j)&&base(j)<(long)n*KS*KS);P.dep.push_back(j);ok&=leafActive(j);}
    size_t p=take<uint64_t>(f);assert(p<1000);
    for(size_t t=0;t<p;t++){Part V;V.pi=take<int>(f);V.ti=take<int>(f);V.ps=take<int>(f);size_t l=take<uint64_t>(f);assert(l<100000);for(size_t u=0;u<l;u++){Leaf L;L.a=take<int>(f);L.b=take<int>(f);L.node=take<int>(f);V.leaf.push_back(L);}P.parts.push_back(move(V));}
    if(ok){assert(!P.dep.empty()&&(newfmt||!P.parts.empty()));for(auto a:P.dep)reverse[a].push_back(k);ready.insert(k);assert(proofs.emplace(k,move(P)).second);kept++;}
 }
 if(newfmt){
  size_t count=take<uint64_t>(f);
  for(size_t i=0;i<count;i++){
   long k=take<long>(f);size_t n=take<uint64_t>(f);InvProof V;
   for(size_t j=0;j<n;j++){
    InvPart p;p.pi=take<int>(f);p.ti=take<int>(f);p.ps=take<int>(f);size_t np=take<uint64_t>(f);
    for(size_t l=0;l<np;l++){
     PolygonProof F;F.a=take<int>(f);F.b=take<int>(f);size_t nc=take<uint64_t>(f);
     for(size_t t=0;t<nc;t++){Con C;C.l=take<int>(f);C.r=take<int>(f);C.k=take<long>(f);C.e=take<int>(f);F.C.push_back(C);}
     size_t nd=take<uint64_t>(f);for(size_t t=0;t<nd;t++)F.dep.push_back(take<long>(f));p.pieces.push_back(move(F));
    }
    V.push_back(move(p));
   }
   if(proofs.count(k)){assert(proofs.at(k).parts.empty());assert(invproofs.emplace(k,move(V)).second);}
  }
  for(auto&[k,P]:proofs)assert(!P.parts.empty()||invproofs.count(k));
 }
 char x;assert(!f.get(x));cout<<"RESTORED "<<kept<<" of "<<num<<" candidate proofs, adaptive splits "<<splits.size()<<" dead "<<dead.size()<<endl;
}
long coreSeed(const unordered_map<long,Proof>&proofs,const unordered_map<long,vector<long>>&reverse){
 unordered_set<long> bad;deque<long> todo;
 for(auto&[k,P]:proofs)if(any_of(P.dep.begin(),P.dep.end(),[&](long a){return !proofs.count(a);})&&bad.insert(k).second)todo.push_back(k);
 while(!todo.empty()){
   long k=todo.front();todo.pop_front();auto it=reverse.find(k);if(it==reverse.end())continue;
   for(auto p:it->second){auto t=proofs.find(p);if(t!=proofs.end()&&binary_search(t->second.dep.begin(),t->second.dep.end(),k)&&bad.insert(p).second)todo.push_back(p);}
 }
 cout<<"CORE retained "<<proofs.size()-bad.size()<<" of "<<proofs.size()<<endl;
 for(auto&[k,P]:proofs)if(!bad.count(k))return k;
 return -1;
}
void emitClosed(const string& out,long root,const unordered_map<long,Proof>&proofs){
 unordered_set<long> closure;vector<long> todo{root};
 while(!todo.empty()){long k=todo.back();todo.pop_back();if(!closure.insert(k).second)continue;assert(proofs.count(k)&&leafActive(k));for(auto a:proofs.at(k).dep)todo.push_back(a);}
 cout<<"FLOAT ADAPTIVE CLOSED ROOT "<<root<<" reachable "<<closure.size()<<endl;
 vector<long> ids(closure.begin(),closure.end());sort(ids.begin(),ids.end());
 ofstream mask(out+".sym.closed");mask<<A<<" "<<Q<<" "<<Z<<" "<<q0<<" "<<z0<<" "<<KS<<" "<<SHIFT<<" "<<ids.size()<<endl;for(auto k:ids)mask<<k<<endl;
 ofstream g(out+".proof"),h(out+".inverse");g<<count_if(ids.begin(),ids.end(),[&](long k){return !invproofs.count(k);})<<endl;
 for(long k:ids){if(invproofs.count(k)){emit_inv(h,k,invproofs.at(k));continue;}auto&P=proofs.at(k);g<<k<<" "<<P.parts.size()<<endl;for(auto&part:P.parts){g<<part.pi<<" "<<part.ti<<" "<<part.ps<<" "<<part.leaf.size()<<endl;for(auto leaf:part.leaf)g<<leaf.a<<" "<<leaf.b<<" "<<leaf.node<<endl;}}
}
int main(int argc,char**argv){
 assert(argc>=9&&argc<=11);
 graph(argv[1]);invmode=getenv("HULL_INVERSE");virtualSplit=getenv("HULL_VIRTUAL_SPLIT");if(auto p=getenv("HULL_VIRTUAL_MAX"))virtualMax=stoi(p);assert(1<=virtualMax&&virtualMax<=3);if(auto k=getenv("HULL_SHAPE_K"))KS=stoi(k);assert(1<=KS&&KS<=16);if(auto d=getenv("HULL_ADAPT"))MAXADAPT=stoi(d);assert(MAXADAPT>=1&&MAXADAPT<=4);uint64_t graphHash=hashFile(argv[1]);preferMode=getenv("HULL_PREFER");dfsMode=getenv("HULL_DFS");if(auto p=getenv("HULL_PREF_N"))preferN=stoi(p);
 string kind=argv[3];
 ifstream f(argv[2],ios::binary);
 if(kind=="rect"){
   int a,k;double u;assert(f>>a>>k>>Q>>Z>>q0>>u>>z0&&a==A&&k==1);f.get();vector<uint8_t> m(2L*A*A*Q*Z);f.read((char*)m.data(),m.size());assert(f.gcount()==long(m.size()));
   alive.resize(m.size()*2);for(long i=0;i<(long)m.size();i++)alive[2*i]=alive[2*i+1]=m[i];
 }else{
   int a;assert(f>>a>>Q>>Z>>q0>>z0&&a==A);f.get();alive.resize(4L*A*A*Q*Z);f.read((char*)alive.data(),alive.size());assert(f.gcount()==long(alive.size()));
 }
 initnodes();
 for(long a=0;a<(long)alive.size();a++){long b=mirror_actual(a);assert(mirror_actual(b)==a);if(a<b){alive[a]&=alive[b];alive[b]=alive[a];}}
 dx=(1-2*q0)/Q;dy=2*z0/Z;
 DEPTH=stoi(argv[4]);PS=stoi(argv[5]);SHAPE_SPLIT=stoi(argv[6]);MAXCOUNT=stoi(argv[7]);string out=argv[8];
 long cap=argc>=10?stol(argv[9]):100000;assert(cap>0);
 if(argc>=11){
   ifstream m(argv[10]);long n;assert(m>>n&&n==2L*A*A*Q);
   menu.resize(n);for(auto& v:menu){int k;assert(m>>k);for(int i=0;i<k;i++){int a,b;assert(m>>a>>b);v.push_back({a,b});}}haveMenu=true;
 }
 unordered_map<long,Proof> proofs;
 unordered_map<long,vector<long>> reverse;
 deque<long> todo;unordered_set<long>wanted,queued;wantedPtr=&wanted;
 if(auto p=getenv("HULL_STATE"))restore(p,graphHash,proofs,reverse);
 for(auto&[k,P]:proofs)for(auto d:P.dep)everReferenced.insert(d);

 if(auto p=getenv("INV_REOPEN")){
   int lim=stoi(p);vector<long> del(dead.begin(),dead.end());sort(del.begin(),del.end());
   mt19937 rng(20261224);shuffle(del.begin(),del.end(),rng);
   int n=0,success=0;auto start=clock();
   for(long k:del){
    if(n>=lim)break;
    if(!alive[actual(base(k))]||splits.count(k))continue;
    n++;Proof P;
    if(hybrid_certify(k,P)){
      commitVirtual(k,P);assert(dead.erase(k));ready.insert(k);
      for(auto d:P.dep)reverse[d].push_back(k);
      assert(proofs.emplace(k,move(P)).second);success++;
    }
    if(n%128==0)cout<<"REOPEN "<<n<<" revived "<<success<<" inverse "<<invrescues<<" CPU "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
   }
   cout<<"REOPEN FINAL "<<n<<" revived "<<success<<" inverse "<<invrescues<<endl;
   saveState(out+".state",graphHash,proofs);long c=coreSeed(proofs,reverse);if(c>=0){emitClosed(out,c,proofs);return 0;}
 }

 if(auto p=getenv("HULL_REWIRE")){
   int rounds=stoi(p);bool useInv=getenv("HULL_REWIRE_INVERSE");
   assert(rounds>0);
   for(int r=0;r<rounds;r++){
    vector<long> candidates;
    unordered_set<long> before;
    long edges_before=0;
    for(auto&[k,P]:proofs){
     bool bad=false;for(auto d:P.dep)if(!ready.count(d)){bad=true;before.insert(d);edges_before++;}
     if(bad)candidates.push_back(k);
    }
    sort(candidates.begin(),candidates.end(),[&](long k,long l){
       auto missing=[&](long x){return count_if(proofs.at(x).dep.begin(),proofs.at(x).dep.end(),[&](long d){return !ready.count(d);});};
       auto a=missing(k),b=missing(l);return a!=b?a<b:k<l;
    });
    long n=0,changed=0;auto start=clock();innerMask=&ready;
    int limit=candidates.size();if(auto q=getenv("HULL_REWIRE_LIMIT"))limit=min(limit,stoi(q));
    for(long k:candidates){
      if(n>=limit)break;
      n++;Proof P;
      bool ok=certify(k,P);InvProof V;
      if(!ok&&useInv){ok=invcertify(k,V);if(ok){
         P.dep.clear();P.parts.clear();for(auto&p:V)for(auto&F:p.pieces)for(auto d:F.dep)P.dep.push_back(d);
         sort(P.dep.begin(),P.dep.end());P.dep.erase(unique(P.dep.begin(),P.dep.end()),P.dep.end());
      }}
      if(ok){
        assert(all_of(P.dep.begin(),P.dep.end(),[&](long d){return ready.count(d);}));
        invproofs.erase(k);if(!V.empty())invproofs.emplace(k,move(V));
        proofs[k]=move(P);for(auto d:proofs.at(k).dep)reverse[d].push_back(k);changed++;
      }
      if(n%4096==0)cout<<"REWIRE "<<r<<" checked "<<n<<" / "<<limit<<" success "<<changed<<" CPU "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
    }
    innerMask=nullptr;
    unordered_set<long> after;long edges_after=0;
    for(auto&[k,P]:proofs)for(auto d:P.dep)if(!ready.count(d)){after.insert(d);edges_after++;}
    cout<<"REWIRE FINAL "<<r<<" checked "<<n<<" changed "<<changed<<" missing "<<before.size()<<" -> "<<after.size()<<" missing edges "<<edges_before<<" -> "<<edges_after<<endl;
    long c=coreSeed(proofs,reverse);if(c>=0){emitClosed(out,c,proofs);return 0;}
    saveState(out+".state",graphHash,proofs);
    if(!changed)break;
   }
   if(getenv("HULL_REWIRE_ONLY"))return 0;
 }
 if(auto p=getenv("INV_TEST")){assert(!virtualSplit);
  int lim=stoi(p);vector<long> candidates;
  for(auto k:dead)candidates.push_back(k);
  for(auto k:splits)candidates.push_back(k);
  sort(candidates.begin(),candidates.end());mt19937 rng(20261224);shuffle(candidates.begin(),candidates.end(),rng);
  int tested=0,oldPass=0,rescued=0,fail=0;auto start=clock();
  for(auto k:candidates){
    if(tested==lim)break;
    if(!alive[actual(base(k))])continue;
    tested++;Proof P;
    if(certify(k,P)){oldPass++;continue;}
    InvProof V;
    if(invcertify(k,V)){
       ofstream g(out+".inverse-local",ios::app);emit_inv(g,k,V);rescued++;cout<<"RESCUED "<<k<<" total "<<rescued<<endl;
    }else fail++;
    if(tested%50==0)cout<<"INV "<<tested<<" oldpass "<<oldPass<<" rescues "<<rescued<<" fail "<<fail<<" trials "<<invtrials<<" available "<<invavailable<<" CPU "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
  }
  cout<<"INV FINAL "<<tested<<" oldpass "<<oldPass<<" rescues "<<rescued<<" fail "<<fail<<" trials "<<invtrials<<" available "<<invavailable<<" CPU "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
  return 0;
 }
 if(auto pr=getenv("HULL_INNER_CORE_ROUNDS")){
    assert(!invmode&&invproofs.empty());
    int rounds=stoi(pr);assert(rounds>0&&getenv("HULL_STATE"));
    for(int round=0;round<rounds&&!proofs.empty();round++){
       unordered_map<long,Proof> next;unordered_map<long,vector<long>> rev;
       innerMask=&ready;
       long n=0;auto start=clock();
       for(auto&[k,old]:proofs){
          Proof P;
          if(certify(k,P)){for(auto d:P.dep)rev[d].push_back(k);next.emplace(k,move(P));}
          if(++n%8192==0)cout<<"INNER "<<round<<" processed "<<n<<" survived "<<next.size()<<" CPU "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
       }
       innerMask=nullptr;
       cout<<"INNER "<<round<<" processed "<<n<<" survived "<<next.size()<<endl;
       proofs=move(next);reverse=move(rev);ready.clear();for(auto&[k,P]:proofs)ready.insert(k);
       long c=coreSeed(proofs,reverse);if(c>=0){emitClosed(out,c,proofs);return 0;}
       saveState(out+".state",graphHash,proofs);
    }
    cout<<"INNER STOP no closed candidate; not a necessary condition"<<endl;return 0;
 }
 long interval=32768;if(auto p=getenv("HULL_SAVE_EVERY"))interval=stol(p);
 auto enqueue=[&](long k){if(leafActive(k)&&wanted.count(k)&&!proofs.count(k)&&queued.insert(k).second){if(dfsMode)todo.push_front(k);else todo.push_back(k);}};
 auto adopt=[&](long k){if(wanted.insert(k).second)enqueue(k);};
 // Read several root triangle cells, process as alternatives (not a simultaneous closure proof).
 vector<long> roots;int i,j,s,q,z,t;
 while(cin>>i>>j>>s>>q>>z>>t){assert(0<=i&&i<A&&0<=j&&j<A&&s>=0&&s<2&&q>=0&&q<Q&&z>=0&&z<Z&&t>=0&&t<2);for(int l=0;l<KS;l++)for(int r=0;r<KS;r++){
     double tw=sqrt(2.)-1;
     if(getenv("HULL_SEED_HIGH_SHAPE")&&(l!=KS-1||r!=KS-1))continue;
     if(getenv("HULL_SEED_ALL2")&&i==0&&j==0&&!(bin(i,l)<=tw&&tw<=bin(i,l+1)&&bin(j,r)<=tw&&tw<=bin(j,r+1)))continue;
     roots.push_back(canon(key(sb(id(gid(i,j,s),q,z,t),l,r))));
   }}
 assert(!roots.empty());
 long popped=0,fail=0,ok=0,invalidated=0;auto start=clock();
 vector<long> deletions;
 auto status=[&](){
    double sec=double(clock()-start)/CLOCKS_PER_SEC;
    cout<<"pops "<<popped<<" ok "<<ok<<" fail "<<fail<<" invalidated "<<invalidated<<" retained "<<proofs.size()<<" wanted "<<wanted.size()<<" queue "<<todo.size()<<" refined "<<splits.size()<<" dead "<<dead.size()<<" tests "<<tests<<" invrescues "<<invrescues<<" invretained "<<invproofs.size()<<" virtual_committed "<<virtualCommitted<<" split "<<splitcalls<<" CPU "<<sec<<endl;
 };
 sort(roots.begin(),roots.end());roots.erase(unique(roots.begin(),roots.end()),roots.end());
 long root=-1;
 for(size_t rr=0;rr<roots.size();rr++){
   auto R=roots[rr];
   if(splits.count(R)){for(int i=0;i<4;i++)roots.push_back(canon(key(base(R),node(R)*4+i)));continue;}
   if(!leafActive(R))continue;
   root=R;wanted.clear();queued.clear();todo.clear();adopt(root);
   // Restore already checked dependency reachability when choosing a new root.
   auto collect=[&](){
      unordered_set<long> reachable;vector<long> stack{root};
      while(!stack.empty()){long k=stack.back();stack.pop_back();if(!reachable.insert(k).second||!leafActive(k))continue;auto it=proofs.find(k);if(it!=proofs.end())for(auto d:it->second.dep)stack.push_back(d);}
      wanted=move(reachable);todo.clear();queued.clear();for(auto k:wanted)enqueue(k);
   };
   collect();cout<<"ROOT "<<root<<" starting pending "<<todo.size()<<endl;

   auto saturate=[&](){
      long sat=0,n=0;auto start=clock();innerMask=&ready;
      // Current wanted snapshot, no new dependencies. Include only leaves.
      vector<long> attempt;for(auto k:wanted)if(leafActive(k)&&!proofs.count(k))attempt.push_back(k);
      sort(attempt.begin(),attempt.end());long budget=attempt.size();if(auto q=getenv("HULL_SAT_LIMIT"))budget=min<long>(budget,stol(q));
      for(auto k:attempt){
        if(n++>=budget)break;
        if(proofs.count(k))continue;
        Proof P;if(!certify(k,P))continue;
        assert(all_of(P.dep.begin(),P.dep.end(),[&](long d){return ready.count(d);}));
        ready.insert(k);proofs.emplace(k,move(P));
        for(auto d:proofs.at(k).dep)reverse[d].push_back(k);sat++;
      }
      innerMask=nullptr;
      cout<<"SAT checked "<<min(n,budget)<<" / "<<attempt.size()<<" added "<<sat<<" CPU "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
      collect();
   };
   while(!todo.empty()&&leafActive(root)&&popped<cap){
      long k=todo.front();todo.pop_front();queued.erase(k);
      if(!leafActive(k)||!wanted.count(k)||proofs.count(k))continue;
      popped++;Proof P;
      if(hybrid_certify(k,P)){
         commitVirtual(k,P);ok++;ready.insert(k);auto &p=proofs.emplace(k,move(P)).first->second;
         for(auto d:p.dep){reverse[d].push_back(k);adopt(d);}
      }else{
         fail++;deletions.push_back(k);
         if(level(k)<MAXADAPT){splits.insert(k);}
         else dead.insert(k);
         auto rev=reverse.find(k);
         if(rev!=reverse.end()){
            for(auto a:rev->second){auto z=proofs.find(a);if(z!=proofs.end()&&binary_search(z->second.dep.begin(),z->second.dep.end(),k)){proofs.erase(z);invproofs.erase(a);ready.erase(a);invalidated++;enqueue(a);}}
            reverse.erase(rev);
         }
         // Parent proofs containing an invalidated proof remain local and
         // must wait for re-verification; only deleting an admitted cell invalidates.
      }
      if(popped%1024==0){status();collect();}
      if(getenv("HULL_SAT_EVERY")&&popped%stol(getenv("HULL_SAT_EVERY"))==0)saturate();
      if(popped%interval==0){dump(out+".active");saveState(out+".state",graphHash,proofs);long c=coreSeed(proofs,reverse);if(c>=0){emitClosed(out,c,proofs);return 0;}}
   }
   status();
   if(splits.count(root)){for(int i=0;i<4;i++)roots.push_back(canon(key(base(root),node(root)*4+i)));}
   if(leafActive(root)&&todo.empty()){
      collect();
      if(todo.empty()){
         emitClosed(out,root,proofs);return 0;
      }
   }
   if(popped>=cap)break;
 }
 dump(out+".active");saveState(out+".state",graphHash,proofs);
 long c=coreSeed(proofs,reverse);if(c>=0){emitClosed(out,c,proofs);return 0;}
 {ofstream g(out+".deleted");for(auto k:deletions)g<<k<<'\n';}
 cout<<"STOP no closed root; local proof records not a certificate"<<endl;
}
