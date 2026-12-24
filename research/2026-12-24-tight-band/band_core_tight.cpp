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
bool leafActive(long k){
 if(!alive[actual(base(k))]||dead.count(k)||splits.count(k))return false;
 int n=node(k);while(n>1){n/=4;if(!splits.count(key(base(k),n)))return false;}return n==1;
}
Tri domain(long k){
 Cell B=dec(actual(base(k)));Tri T=triangle(B.q,B.z,B.t);vector<int> path;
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
bool capture(long k,const Tri&T,const Poly&H,vector<long>&deps){
 if(!overlap(H,T))return true;
 if(!alive[actual(base(k))]||dead.count(k))return false;
 if(splits.count(k)){
    auto sub=divide(T);for(int i=0;i<4;i++)if(!capture(key(base(k),node(k)*4+i),sub[i],H,deps))return false;
 }else {if(innerMask&&!innerMask->count(k))return false;deps.push_back(k);}
 return true;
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
using Bits=array<uint64_t,4>;
vector<Bits> bands;
int segN=4;
long testsBand=0,passesBand=0;
bool getbit(const Bits&B,int z){return B[z/64]>>(z%64)&1;}
void setbit(Bits&B,int z){B[z/64]|=1ULL<<(z%64);}
bool anybit(const Bits&B){return B[0]||B[1]||B[2]||B[3];}
Bits bandAt(long g,int q){return bands[g*Q+q];}
void andbits(Bits&A,const Bits&B){for(int k=0;k<4;k++)A[k]&=B[k];}
int countbits(const Bits&B){int n=0;for(auto v:B)n+=__builtin_popcountll(v);return n;}
struct Int{double a,b;};
struct BandDonor{int a,b;int x0,x1,y0,y1,segment;double lo,hi;};
Plane plsub(Plane a,Plane b,double c){return {a.x-c*b.x,a.y-c*b.y,a.b-c*b.b};}
Plane plscale(Plane a,double c){return{a.x*c,a.y*c,a.b*c};}
bool inequality(Int&v,Plane h,int x){
 double t=h.x*x+h.b;
 if(abs(h.y)<1e-20)return t>=0;
 double y=-t/h.y;
 if(h.y>0)v.a=max(v.a,y);else v.b=min(v.b,y);
 return v.a<v.b;
}
bool clipline(Int&v,Plane h,int q){return inequality(v,h,q)&&inequality(v,h,q+1);}
struct OneMove{int a,b;long g;array<Map,4>M;double widthL,widthR;};
vector<OneMove> gmoves(int i,int j,int s){
 vector<OneMove> V;auto&L=S[i].E;auto&R=S[j].E;
 for(int a=0;a<(int)L.size();a++)for(int b=0;b<(int)R.size();b++){
    auto&w=L[a];auto&v=R[b];if(w.w=="-"&&v.w=="-")continue;
    OneMove t{a,b,gid(w.dst,v.dst,(s?-1:1)*w.parity*v.parity<0),{},w.width,v.width};int k=0;
    for(double r:{S[i].pl,S[i].ph})for(double u:{S[j].pl,S[j].ph})t.M[k++]=trans(r,u,s,w,v);
    V.push_back(t);
 }
 return V;
}
vector<pair<int,int>> runs(const Bits&B){
 vector<pair<int,int>> V;int l=-1;for(int y=0;y<=Z;y++){
   bool a=y<Z&&getbit(B,y);
   if(a&&l<0)l=y;
   if(!a&&l>=0){V.push_back({l,y});l=-1;}
 }
 return V;
}

vector<vector<pair<int,int>>> spanRuns;
long spanId(long g,int x0,int x1){return (g*Q+x0)*Q+x1;}
void buildSpanRuns(){
 spanRuns.clear();spanRuns.resize(2L*A*A*Q*Q);
 for(long g=0;g<2L*A*A;g++)for(int x0=0;x0<Q;x0++){
   Bits C=bandAt(g,x0);
   for(int x1=x0;x1<Q&&anybit(C);x1++){
      if(x1>x0)andbits(C,bandAt(g,x1));
      if(anybit(C))spanRuns[spanId(g,x0,x1)]=runs(C);
   }
 }
}
vector<Int> mergeIntervals(vector<Int> V){
 sort(V.begin(),V.end(),[](auto a,auto b){return a.a<b.a;});vector<Int> out;
 for(auto v:V){if(!out.empty()&&v.a<=out.back().b)out.back().b=max(out.back().b,v.b);else out.push_back(v);}
 return out;
}
void coverRow(long g,int q,const vector<OneMove>&M,Bits old,Bits&next,vector<BandDonor>*receipt=nullptr){
 if(!anybit(old))return;
 double qp=q0+dx*(q+.5);
 auto W=runs(old);double ymin=W.front().first,ymax=W.back().second;
 vector<Int> I;vector<int> order;
 for(int i=0;i<(int)M.size();i++)order.push_back(i);
 sort(order.begin(),order.end(),[&](int a,int b){auto score=[&](int j){return abs(log(qp*M[j].widthR/(1-qp)/M[j].widthL));};return score(a)<score(b);});
 // Try every pair and a small number of fixed vertical subdivisions solely
 // to tighten the q-image span; this is not a necessary elimination.
 int tried=0;
 for(int idx:order){auto&m=M[idx];
    double rat=qp*m.widthR/(1-qp)/m.widthL;
    if(rat<q0/(1-q0)*.35||rat>(1-q0)/q0*3)continue;

    Int base{ymin,ymax};bool good=true;
    for(auto c:m.M){
      double bound=0;for(double xx:{0.,double(Q)})for(double yy:{0.,double(Z)})bound=max(bound,abs(val(c.D,{xx,yy})));
      Plane margin=c.D;margin.b-=1e-10*bound;
      if(!(bound>0)||!clipline(base,margin,q)||!clipline(base,c.X,q)||!clipline(base,plsub(plscale(c.D,Q),c.X,1),q)){good=false;break;}
    }
    if(!good||base.a>=base.b)continue;
    // Critical inverse q-bin cuts: each corner's child q is fractional
    // linear in parent z, so its crossing of a grid cut is linear.
    vector<double> cuts{base.a,base.b};
    for(auto c:m.M)for(int x:{q,q+1}){
      double lo=val(c.X,{double(x),base.a})/val(c.D,{double(x),base.a}),hi=val(c.X,{double(x),base.b})/val(c.D,{double(x),base.b});
      if(lo>hi)swap(lo,hi);
      for(int k=max(1,int(floor(lo))+1);k<=min(Q-1,int(ceil(hi))-1);k++){
        auto h=plsub(c.X,c.D,k);if(abs(h.y)<1e-20)continue;double y=-(h.x*x+h.b)/h.y;
        if(base.a+1e-10<y&&y<base.b-1e-10)cuts.push_back(y);
      }
    }
    sort(cuts.begin(),cuts.end());cuts.erase(unique(cuts.begin(),cuts.end(),[](double a,double b){return abs(a-b)<1e-10;}),cuts.end());
    vector<pair<int,int>> spans;
    for(int t=1;t<(int)cuts.size();t++){
      double y=(cuts[t-1]+cuts[t])/2,xl=Q,xh=0;
      for(auto c:m.M)for(int x:{q,q+1}){double v=val(c.X,{double(x),y})/val(c.D,{double(x),y});xl=min(xl,v);xh=max(xh,v);}
      int x0=max(0,int(floor(xl+1e-10))),x1=min(Q-1,int(floor(xh-1e-10)));if(x0<=x1)spans.push_back({x0,x1});
    }
    sort(spans.begin(),spans.end());spans.erase(unique(spans.begin(),spans.end()),spans.end());
    for(auto[x0,x1]:spans){
      Int p=base;bool ok=true;
      for(auto c:m.M)if(!clipline(p,plsub(c.X,c.D,x0),q)||!clipline(p,plsub(plscale(c.D,x1+1),c.X,1),q)){ok=false;break;}
      if(!ok||p.a>=p.b)continue;
      const auto&C=spanRuns[spanId(m.g,x0,x1)];if(C.empty())continue;
      for(auto[y0,y1]:C){
         Int r=p;bool ok=true;
         for(auto c:m.M){
            if(!clipline(r,plsub(c.Y,c.D,y0),q)||!clipline(r,plsub(plscale(c.D,y1),c.Y,1),q)){ok=false;break;}
         }
         ++testsBand;
         if(ok&&r.a<r.b){I.push_back(r);if(receipt)receipt->push_back({m.a,m.b,x0,x1+1,y0,y1,-1,r.a,r.b});passesBand++;}
      }
    }
    if(++tried%16==0&&!I.empty()){
       auto U=mergeIntervals(I);bool all=true;
       for(auto[a,b]:W)if(!any_of(U.begin(),U.end(),[&](auto v){return v.a<=a+1e-10&&b<=v.b+1e-10;})){all=false;break;}
       if(all){next=old;return;}
    }
 }
 auto V=mergeIntervals(move(I));
 for(int y=0;y<Z;y++)if(getbit(old,y)&&any_of(V.begin(),V.end(),[&](auto v){return v.a<=y+1e-10&&y+1<=v.b+1e-10;}))setbit(next,y);
}

vector<BandDonor> compressReceipt(const vector<BandDonor>&V,Bits old){
 vector<int> sel;for(auto[a,b]:runs(old)){
   double x=a;
   while(x<b-1e-10){
      int best=-1;double top=x;
      for(int i=0;i<(int)V.size();i++)if(V[i].lo<=x+1e-10&&V[i].hi>top+1e-12){best=i;top=V[i].hi;}
      if(best<0)return V;
      sel.push_back(best);x=top;
   }
 }
 sort(sel.begin(),sel.end());sel.erase(unique(sel.begin(),sel.end()),sel.end());
 vector<BandDonor> out;for(int i:sel)out.push_back(V[i]);return out;
}

// Shrink a selected donor's child rectangle to the actual image of
// just the portion of the parent z-band needed by the greedy union.
vector<BandDonor> compressTight(const vector<BandDonor>&V,Bits old,const vector<OneMove>&M,int q){
 vector<BandDonor> out;
 for(auto[a,b]:runs(old)){
   double x=a;
   while(x<b-1e-10){
      int best=-1;double top=x;
      for(int i=0;i<(int)V.size();i++)if(V[i].lo<=x+1e-10&&V[i].hi>top+1e-12){best=i;top=V[i].hi;}
      if(best<0)return compressReceipt(V,old);
      double y=min(top,double(b));
      auto d=V[best];auto it=find_if(M.begin(),M.end(),[&](auto&m){return m.a==d.a&&m.b==d.b;});assert(it!=M.end());
      double xl=Q,xh=0,yl=Z,yh=0;bool good=true;
      for(auto c:it->M)for(double xx:{double(q),double(q+1)})for(double zz:{x,y}){
         double D=val(c.D,{xx,zz});if(D<=0){good=false;break;}
         double v=val(c.X,{xx,zz})/D,w=val(c.Y,{xx,zz})/D;xl=min(xl,v);xh=max(xh,v);yl=min(yl,w);yh=max(yh,w);
      }
      if(good){
         int x0=max(d.x0,int(floor(xl-1e-9))),x1=min(d.x1,int(ceil(xh+1e-9))),y0=max(d.y0,int(floor(yl-1e-9))),y1=min(d.y1,int(ceil(yh+1e-9)));
         if(x0<x1&&y0<y1){d.x0=x0;d.x1=x1;d.y0=y0;d.y1=y1;}
      }
      d.lo=x;d.hi=y;out.push_back(d);x=y;
   }
 }
 return out;
}
void emitReceipt(ostream&h,long g,int q,const vector<BandDonor>&V){
 h<<g<<" "<<q<<" "<<V.size()<<endl;
 for(auto v:V)h<<v.a<<" "<<v.b<<" "<<v.x0<<" "<<v.x1<<" "<<v.y0<<" "<<v.y1<<" "<<v.segment<<" "<<v.lo<<" "<<v.hi<<endl;
}
long mirrorRow(long k){
 int q=k%Q;long g=k/Q;int s=g%2;g/=2;int j=g%A,i=g/A;
 return gid(j,i,s)*Q+(Q-1-q);
}
Bits mirrorBits(const Bits&B,int s){
 Bits C{};for(int z=0;z<Z;z++)if(getbit(B,z))setbit(C,s?Z-1-z:z);return C;
}
bool rectangleStill(long g,int q,BandDonor v){
 int s=g%2;long a=g/2;int j=a%A,i=a/A;
 auto L=S[i].E[v.a],R=S[j].E[v.b];int ss=(s?-1:1)*L.parity*R.parity<0;
 long gg=gid(L.dst,R.dst,ss);
 const auto&C=spanRuns[spanId(gg,v.x0,v.x1-1)];
 return any_of(C.begin(),C.end(),[&](auto z){return z.first<=v.y0&&v.y1<=z.second;});
}
bool reusable(long g,int q,Bits old,vector<BandDonor>&V){
 if(!anybit(old)){V.clear();return true;}
 if(V.empty())return false;
 V.erase(remove_if(V.begin(),V.end(),[&](auto v){return !rectangleStill(g,q,v);}),V.end());
 vector<Int>I;for(auto v:V)I.push_back({v.lo,v.hi});auto U=mergeIntervals(move(I));
 for(auto[a,b]:runs(old))if(!any_of(U.begin(),U.end(),[&](auto v){return v.a<=a+1e-10&&b<=v.b+1e-10;}))return false;
 return true;
}
vector<BandDonor> mirrorReceipt(long g,const vector<BandDonor>&V){
 int s=g%2;long a=g/2;int j=a%A,i=a/A;vector<BandDonor> W;
 for(auto v:V){auto L=S[i].E[v.a],R=S[j].E[v.b];int ss=(s?-1:1)*L.parity*R.parity<0;
    W.push_back({v.b,v.a,Q-v.x1,Q-v.x0,ss?Z-v.y1:v.y0,ss?Z-v.y0:v.y1,-1,s?Z-v.hi:v.lo,s?Z-v.lo:v.hi});}
 return W;
}

long canonicalRow(long k){return min(k,mirrorRow(k));}
vector<long> rowDeps(long g,const vector<BandDonor>&V){
 int s=g%2;long a=g/2;int j=a%A,i=a/A;vector<long> D;
 for(auto v:V){
    auto L=S[i].E[v.a],R=S[j].E[v.b];int ss=(s?-1:1)*L.parity*R.parity<0;long gg=gid(L.dst,R.dst,ss);
    for(int q=v.x0;q<v.x1;q++)D.push_back(canonicalRow(gg*Q+q));
 }
 sort(D.begin(),D.end());D.erase(unique(D.begin(),D.end()),D.end());return D;
}
bool extractBandCore(vector<vector<BandDonor>>&cache,const string&out){
 long nr=bands.size();vector<uint8_t> good(nr),bad(nr);
 vector<vector<long>> reverse(nr),deps(nr);
 buildSpanRuns();long local=0;long ncell=0;
 for(long k=0;k<nr;k++)if(k<mirrorRow(k)&&anybit(bands[k])){
    long g=k/Q;int q=k%Q;
    if(reusable(g,q,bands[k],cache[k])){cache[k]=compressReceipt(cache[k],bands[k]);good[k]=1;local++;ncell+=2*countbits(bands[k]);deps[k]=rowDeps(g,cache[k]);for(long d:deps[k])reverse[d].push_back(k);}
 }
 deque<long> todo;
 for(long k=0;k<nr;k++)if(good[k]&&any_of(deps[k].begin(),deps[k].end(),[&](long d){return !good[d];})){bad[k]=1;todo.push_back(k);}
 while(!todo.empty()){
    long k=todo.front();todo.pop_front();for(long d:reverse[k])if(good[d]&&!bad[d]){bad[d]=1;todo.push_back(d);}
 }
 long count=0,cells=0;for(long k=0;k<nr;k++)if(good[k]&&!bad[k]){count++;cells+=2*countbits(bands[k]);}
 cout<<"BAND CORE locally valid "<<local<<" local cells "<<ncell<<" closed canonical rows "<<count<<" closed cells "<<cells<<endl;
 if(!count)return false;
 // Every selected child rectangle lies in a retained core row;
 // its reflected counterpart follows the same chart involution.
 for(long k=0;k<nr;k++)if(!good[canonicalRow(k)]||bad[canonicalRow(k)])bands[k]={};
 buildSpanRuns();
 ofstream g(out+".core.rect",ios::binary);g<<A<<" 1 "<<Q<<" "<<Z<<" "<<q0<<" 0 "<<z0<<endl;
 for(auto&x:bands)for(int y=0;y<Z;y++)g.put(getbit(x,y)?1:0);g.close();
 ofstream h(out+".core.band.proof");h.precision(17);h<<nr<<" "<<segN<<" 1/10000000000"<<endl;
 for(long k=0;k<nr;k++){
    long l=mirrorRow(k);long gg=k/Q;int q=k%Q;
    if(!anybit(bands[k])){emitReceipt(h,gg,q,{});continue;}
    if(k<l){assert(reusable(gg,q,bands[k],cache[k]));emitReceipt(h,gg,q,cache[k]);}
    else emitReceipt(h,gg,q,mirrorReceipt(l/Q,cache[l]));
 }
 cout<<"FLOAT BAND CORE ROOT "<<count<<" canonical rows "<<cells<<" cells"<<endl;
 return true;
}
int main(int argc,char**argv){
 assert(argc==6);graph(argv[1]);ifstream f(argv[2],ios::binary);int A0,K;double u;assert(f>>A0>>K>>Q>>Z>>q0>>u>>z0&&A0==A&&K==1&&Z<=256&&Q%2==0);f.get();
 dx=(1-2*q0)/Q;dy=2*z0/Z;long nr=2L*A*A*Q;bands.resize(nr);
 for(long k=0;k<nr;k++)for(int y=0;y<Z;y++){char v;assert(f.get(v));if(v)setbit(bands[k],y);}
 for(long k=0;k<nr;k++){long l=mirrorRow(k);assert(mirrorRow(l)==k&&l!=k);if(k<l){int s=(k/Q)%2;auto B=mirrorBits(bands[l],s);andbits(bands[k],B);bands[l]=mirrorBits(bands[k],s);}}
 int rounds=stoi(argv[3]);segN=stoi(argv[4]);string out=argv[5];auto start=clock();vector<vector<BandDonor>> cache(nr);
 for(int r=0;r<rounds;r++){
   buildSpanRuns();
   vector<Bits> next(nr);long before=0,after=0,reused=0, searched=0;
   for(int i=0;i<A;i++)for(int j=0;j<A;j++)for(int s=0;s<2;s++){
     long g=gid(i,j,s);bool any=false;for(int q=0;q<Q;q++){long k=g*Q+q;if(k<mirrorRow(k)&&anybit(bandAt(g,q)))any=true;}if(!any)continue;
     auto M=gmoves(i,j,s);
     for(int q=0;q<Q;q++){
       long k=g*Q+q,l=mirrorRow(k);if(k>l)continue;
       auto old=bandAt(g,q);if(!anybit(old)){cache[k].clear();continue;}
       before+=2*countbits(old);
       if(reusable(g,q,old,cache[k])){next[k]=old;reused++;}
       else{vector<BandDonor> V;coverRow(g,q,M,old,next[k],&V);cache[k]=compressTight(V,next[k],M,q);searched++;}
       next[l]=mirrorBits(next[k],s);after+=2*countbits(next[k]);
     }
   }
   cout<<"ROUND "<<r<<" remain "<<after<<" drop "<<before-after<<" reused "<<reused<<" searched "<<searched<<" cachedTests "<<testsBand<<" passes "<<passesBand<<" CPU "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
   bands=move(next);
   ofstream g(out+".rect",ios::binary);g<<A<<" 1 "<<Q<<" "<<Z<<" "<<q0<<" 0 "<<z0<<endl;
   for(auto&x:bands)for(int y=0;y<Z;y++)g.put(getbit(x,y)?1:0);g.close();
   if(!after)break;
   if(extractBandCore(cache,out))break;
   if(after==before){
      cout<<"FLOAT SYMMETRIC BAND FIXED POINT "<<after<<endl;
      ofstream h(out+".band.proof");h.precision(17);h<<nr<<" "<<segN<<" 1/10000000000"<<endl;
      for(long k=0;k<nr;k++){
         long l=mirrorRow(k);long g=k/Q;int q=k%Q;
         if(k<l){if(anybit(bands[k]))assert(reusable(g,q,bands[k],cache[k]));emitReceipt(h,g,q,cache[k]);}
         else emitReceipt(h,g,q,mirrorReceipt(l/Q,cache[l]));
      }
      break;
   }
 }
}
