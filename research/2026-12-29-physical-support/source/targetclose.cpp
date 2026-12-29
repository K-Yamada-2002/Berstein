#include<bits/stdc++.h>
using namespace std;
using M=array<double,4>;
M mul(M a,M b){return {a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]};}
M adj(M a){return {a[3],-a[1],-a[2],a[0]};}
M orient(M a,int s,int t){return {a[0]*s*t,a[1]*s,a[2]*t,a[3]};}
M scale(M a,double s){for(double&v:a)v*=s;return a;}
M add(M a,M b,double s=1){for(int i=0;i<4;i++)a[i]+=s*b[i];return a;}
M coeff(double l,double m,double r,double s,int k){return {k*l*s,k*m*r,k*l*r,-k*m*s};}
struct State{array<int,3> e;int p,q;M chart;double rho;};
struct Branch{int j,len;M mat;string w;double lo,hi;};
struct Move{int i,j,sg;array<M,4> f;string x,y;};
int n,W,D,depth,K;vector<double> cuts;
vector<State> states;
vector<vector<vector<Branch>>> branches;vector<vector<vector<double>>> upper;
using Mask=uint64_t;
vector<Mask> masks; vector<vector<pair<double,double>>> support;
struct Int {double x,y;};
struct Lin{double a,b;};
Lin sum(Lin a,Lin b,double s=1){return {a.a+s*b.a,a.b+s*b.b};}
Lin times(Lin a,double s){return {a.a*s,a.b*s};}
bool keep(Int &I, Lin f){if(f.b>0)I.x=max(I.x,-f.a/f.b);else if(f.b<0)I.y=min(I.y,-f.a/f.b);else if(f.a<0)return false;return I.x<I.y;}
int idx(int i,int j,int sg,int k,int g){return ((((i*n+j)*2+sg)*W+k)*K+g);}
Mask rev(Mask m){Mask r=0;for(int i=0;i<D;i++)if((m>>i)&1)r|=Mask(1)<<(D-1-i);return r;}
void gen(int origin,int j,int l,M r,string w=""){
  vector<int> opts={j};
  if(states[j].p>=0)opts.push_back(states[j].p);
  if(states[j].q>=0)opts.push_back(states[j].q);
  for(auto t:opts){auto a=mul(mul(states[origin].chart,r),adj(states[t].chart)); a=scale(a,1/a[3]);double x=(a[0]*(-.5)+a[1])/(a[2]*(-.5)+a[3]);double y=(a[0]*.5+a[1])/(a[2]*.5+a[3]);branches[origin][l].push_back({t,l,a,w,min(x,y),max(x,y)});}
  if(l==depth)return;
  for(int d=1;d<=3;d++){int t=states[j].e[d-1];if(t>=0)gen(origin,t,l+1,mul(r,{0,1,1,double(d)}),w+char(48+d));}
}

using Code=uint64_t;
Code code(int l,int li,int r,int ri){assert(li<(1<<24)&&ri<(1<<24));return (Code((l<<24)|li)<<32)|Code((r<<24)|ri);}
Move make_move(int i,int j,int sg,Code id){
 uint32_t li=id>>32,ri=id;int l=li>>24,r=ri>>24;
 auto &a=branches[i][l][li&0xffffff],&b0=branches[j][r][ri&0xffffff];
 int flip=sg^((l+r)&1),u=(l&1)?-1:1;auto b=orient(b0.mat,sg?-1:1,flip?-1:1);
 auto [ax,ay,ac,ad]=a.mat;auto [bx,by,bc,bd]=b;
 return {a.j,b0.j,flip,{coeff(ax,ac,by,bd,u),coeff(ay,ad,bx,bc,u),coeff(ax,ac,bx,bc,u),coeff(ay,ad,by,bd,-u)},a.w,b0.w};
}
using V=array<double,3>;
struct Vert{V v;uint64_t flags;};
using Poly=vector<Vert>;
double ev(M f,V x){return f[0]*(1-x[0])+f[1]*x[0]+f[2]*x[1]+f[3]*x[2];}
pair<Poly,Poly> cutpoly(Poly const&P,M f){
 double s=0;for(auto x:f)s=max(s,abs(x));if(!s)return {P,{}};f=scale(f,1/s);
 vector<double> h;double l=1e50,r=-1e50;uint64_t used=0;
 for(auto&v:P){double x=ev(f,v.v);l=min(l,x);r=max(r,x);h.push_back(x);used|=v.flags;}
 const double eps=1e-12;
 if(l>=-eps)return {P,{}};if(r<=eps)return {{},P};
 uint64_t bit=(~used)&(used+1);if(!bit)throw runtime_error("flags");
 Poly pos,neg;
 for(int i=0;i<(int)P.size();i++){
 if(abs(h[i])<eps){auto v=P[i];v.flags|=bit;pos.push_back(v);neg.push_back(v);}
 else if(h[i]<0)neg.push_back(P[i]);
 else{pos.push_back(P[i]);for(int j=0;j<(int)P.size();j++){
 if(h[j]>=-eps)continue;uint64_t common=P[i].flags&P[j].flags;if(__builtin_popcountll(common)<2)continue;
 V x;for(int k=0;k<3;k++)x[k]=(P[j].v[k]*h[i]-P[i].v[k]*h[j])/(h[i]-h[j]);
 Vert v{x,common|bit};pos.push_back(v);neg.push_back(v);
 }}
 }
 if(pos.size()<4||neg.size()<4)throw runtime_error("degenerate");
 return {pos,neg};
}
Poly parent(int i,int j,int k,int zbin,int a,int b,double pad=0){
 Poly p;for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int z=0;z<2;z++){
 double Q=cuts[k+x]+(x?pad:-pad),G=(2.*(zbin+y)/K-1)*((1-Q)*states[j].rho+Q*states[i].rho),t=double(z?b:a)/D-.5+(z?pad:-pad);
 p.push_back({{Q,G,t+G*t*t},uint64_t((1<<x)|(4<<y)|(16<<z))});
 }return p;
}

struct Offer2 {Code m;int k,zbin,l,h;double score;array<M,6> f;};
optional<Offer2> score_move(Move const& m,Code mi,V x,V span){
auto p=m.f[0],q=m.f[1],g=m.f[2],z=m.f[3],tot=add(p,q);
 double T=ev(tot,x);if(T<=0)return nullopt;double Q=ev(q,x)/T,G=ev(g,x)/T,Z=ev(z,x)/T;double rad=(1-Q)*states[m.j].rho+Q*states[m.i].rho;
 if(!(Q>cuts[0]&&Q<cuts.back()&&abs(G)<rad&&Z>-.5+.25*G&&Z<.5+.25*G))return nullopt;
 double t=2*Z/(1+sqrt(1+4*G*Z));int k=int(upper_bound(cuts.begin(),cuts.end(),Q)-cuts.begin())-1;
 if(k<0||k>=2*W)return nullopt;
 int zbin=clamp(int((G/rad+1)*K/2),0,K-1);
 Mask bits=k<W?masks[idx(m.i,m.j,m.sg,k,zbin)]:masks[idx(m.j,m.i,m.sg,2*W-1-k,m.sg?K-1-zbin:zbin)];
 if(k>=W&&m.sg)bits=rev(bits);
 int atom=int((t+.5)*D);if(atom<0||atom>=D||!((bits>>atom)&1))return nullopt;
 int l=atom,h=atom+1;while(l>0&&((bits>>(l-1))&1))l--;while(h<D&&((bits>>h)&1))h++;
 double a=double(l)/D-.5,b=double(h)/D-.5;
 double score=min({(Q-cuts[k])/(cuts[k+1]-cuts[k]),(cuts[k+1]-Q)/(cuts[k+1]-cuts[k]),(rad-abs(G))/(2*rad),(t-a)*D,(b-t)*D});
 auto R=add(scale(p,states[m.j].rho),q,states[m.i].rho);
 array<M,6> ff={add(q,tot,-cuts[k]),add(scale(tot,cuts[k+1]),q,-1),add(g,R,-(2.*zbin/K-1)),add(scale(R,2.*(zbin+1)/K-1),g,-1),add(add(z,tot,-a),g,-a*a),scale(add(add(z,tot,-b),g,-b*b),-1)};
 score=1e100;for(auto &f:ff){double slope=abs(f[1]-f[0])*span[0]+abs(f[2])*span[1]+abs(f[3])*span[2];if(slope>0)score=min(score,ev(f,x)/slope);}

 return Offer2{mi,k,zbin,l,h,score,ff};
}
vector<Offer2> candidates(int i,int j,int sg,V x,unordered_set<Code>const&used,V span){
 double P=1-x[0],Q=x[0],G=x[1],Z=x[2];vector<Offer2> out;
 auto yof=[&](double x){return (Z-P*x)/(Q+G*x);};auto xof=[&](double y){return (Z-Q*y)/(P+G*y);};
 int sign=sg?-1:1;
 auto install=[&](int l,int li,int r,int ri){
  auto &a=branches[i][l][li],&b=branches[j][r][ri];
  if(l+r==0&&a.j==i&&b.j==j)return;
  Code id=code(l,li,r,ri);if(used.count(id))return;
  auto m=make_move(i,j,sg,id);auto o=score_move(m,id,x,span);if(o)out.push_back(*o);
 };
 for(int tot=0;tot<=depth;tot++){
 for(int l=0;l<=tot;l++){int r=tot-l;
  auto &L=branches[i][l],&R=branches[j][r];
  if(L.size()<=R.size()){
   auto &upperR=upper[j][r];
   for(int li=0;li<(int)L.size();li++){
    auto &a=L[li];double y1=yof(a.lo)*sign,y2=yof(a.hi)*sign;
    double lo=min(y1,y2)-1e-12,hi=max(y1,y2)+1e-12;
    int ri=lower_bound(upperR.begin(),upperR.end(),lo)-upperR.begin();
    for(;ri<(int)R.size()&&R[ri].lo<=hi;ri++)if(R[ri].hi>=lo)install(l,li,r,ri);
   }
  }else {
   auto &upperL=upper[i][l];
   for(int ri=0;ri<(int)R.size();ri++){
    auto &b=R[ri];double x1=xof(sign*b.lo),x2=xof(sign*b.hi);
    double lo=min(x1,x2)-1e-12,hi=max(x1,x2)+1e-12;
    int li=lower_bound(upperL.begin(),upperL.end(),lo)-upperL.begin();
    for(;li<(int)L.size()&&L[li].lo<=hi;li++)if(L[li].hi>=lo)install(l,li,r,ri);
   }
  }
 }
 if(!out.empty()){
   double best=-1;for(auto &o:out)best=max(best,o.score);
   if(best>.25||out.size()>=24||tot>=6&&best>.025)break;
 }
 }
 sort(out.begin(),out.end(),[](auto&a,auto&b){return a.score>b.score;});return out;
}
vector<Poly> subtract(vector<Poly>const&todo,Offer2 const&o){
 vector<Poly> ret;
 for(auto const& pp:todo){Poly p=pp;vector<Poly> temp;
 for(auto &f:o.f){auto [in,out]=cutpoly(p,f);if(out.size())temp.push_back(move(out));p=move(in);if(p.empty())break;}
 if(p.empty())ret.push_back(pp);
 else for(auto &x:temp)ret.push_back(move(x));
 }
 return ret;
}

vector<Poly> subtract_full(vector<Poly> const&todo,Move const&m){
 vector<Poly> ret;
 auto p=m.f[0],q=m.f[1],g=m.f[2],z=m.f[3],tot=add(p,q);
 auto R=add(scale(p,states[m.j].rho),q,states[m.i].rho);
 auto plane=[&](double t){return add(add(z,tot,-t),g,-t*t);};
 array<M,6> walls={add(q,tot,-cuts[0]),add(scale(tot,cuts.back()),q,-1),add(R,g),add(R,g,-1),plane(-.5),scale(plane(.5),-1)};
 for(auto const&orig:todo){
   Poly p0=orig;vector<Poly> leftovers;bool covered=false;
   for(auto&f:walls){auto [in,out]=cutpoly(p0,f);if(!out.empty())leftovers.push_back(move(out));p0=move(in);if(p0.empty())break;}
   if(p0.empty()){ret.push_back(orig);continue;}
   double qlo=1,qhi=0;
   for(auto &v:p0){double t=ev(q,v.v)/ev(tot,v.v);qlo=min(qlo,t);qhi=max(qhi,t);}
   int l=max(0,int(upper_bound(cuts.begin(),cuts.end(),qlo)-cuts.begin())-1),h=min(2*W-1,int(upper_bound(cuts.begin(),cuts.end(),qhi)-cuts.begin())-1);
   for(int k=l;k<=h&&!p0.empty();k++){
      Poly cell;
      if(k<h){auto [hi,lo]=cutpoly(p0,add(q,tot,-cuts[k+1]));cell=move(lo);p0=move(hi);}else cell=move(p0);
      if(cell.empty())continue;
      double glo=1,ghi=-1;for(auto&v:cell){double u=ev(g,v.v)/ev(R,v.v);glo=min(glo,u);ghi=max(ghi,u);}
      int gl=clamp(int((glo+1)*K/2),0,K-1),gh=clamp(int((ghi+1)*K/2),0,K-1);
      for(int zbin=gl;zbin<=gh&&!cell.empty();zbin++){
      Poly region;if(zbin<gh){auto [upper,lower]=cutpoly(cell,add(g,R,-(2.*(zbin+1)/K-1)));region=move(lower);cell=move(upper);}else region=move(cell);
      if(region.empty())continue;
      Mask bits=k<W?masks[idx(m.i,m.j,m.sg,k,zbin)]:masks[idx(m.j,m.i,m.sg,2*W-1-k,m.sg?K-1-zbin:zbin)];if(k>=W&&m.sg)bits=rev(bits);
      while(bits&&!region.empty()){
        int a=__builtin_ctzll(bits),b=a+1;while(b<D&&((bits>>b)&1))b++;
        Mask run=(b==64?~0ULL:((1ULL<<b)-1))^((1ULL<<a)-1);bits&=~run;
        auto [high,low]=cutpoly(region,plane(double(a)/D-.5));if(!low.empty())leftovers.push_back(move(low));if(high.empty()){region.clear();break;}
        auto [upper,inside]=cutpoly(high,plane(double(b)/D-.5));if(!inside.empty())covered=true;region=move(upper);
      }
      if(!region.empty())leftovers.push_back(move(region));}
   }
   if(covered)for(auto &p:leftovers)ret.push_back(move(p));else ret.push_back(orig);
 }
 return ret;
}
V centroid(Poly const&p){V v={0,0,0};for(auto&x:p)for(int k=0;k<3;k++)v[k]+=x.v[k]/p.size();return v;}

optional<V> phys(Poly const& p,int i,int j,int sg){
 V ctr=centroid(p);
 auto evalrange=[&](V x,double a,double b,double c,double d){
    double q=x[0],g=x[1],z=x[2],r=1-q;
    return c*r+a*q+a*c*z<=g && g<=d*r+b*q+b*d*z;
 };
 for(auto a:support[i])for(auto b:support[j]){
    if(sg)b={-b.second,-b.first};
    if(evalrange(ctr,a.first,a.second,b.first,b.second))return ctr;
 }
 for(auto a:support[i])for(auto b:support[j]){
    if(sg)b={-b.second,-b.first};
    M lo={-b.first,-a.first,1,-a.first*b.first};
    M hi={b.second,a.second,-1,a.second*b.second};
    double ml=-1e100,mh=-1e100;
    for(auto& x:p){ml=max(ml,ev(lo,x.v));mh=max(mh,ev(hi,x.v));}
    if(ml<=1e-13||mh<=1e-13)continue;
    try{
      auto pp=cutpoly(p,lo).first;
      if(pp.empty())continue;
      pp=cutpoly(pp,hi).first;
      if(!pp.empty())return centroid(pp);
    }catch(runtime_error const&){
      // Conservative fallback: treat uncertain part as supported.
      return ctr;
    }
 }
 return nullopt;
}

struct Result{bool ok;int atom;vector<Code> hints;int work;};
Result certify(int i,int j,int sg,int k,int zbin,int a,int b,int limit,vector<Code> const& cache){
 vector<Poly> todo{parent(i,j,k,zbin,a,b)};vector<Code> hints;
 // Reusing a move can accept further angle/band pieces, so only ban repeated exact offer on a single iteration.
 unordered_set<Code> used;
 V x=centroid(todo[0]);
 for(auto id:cache){if(todo.empty())break; try{auto next=subtract_full(todo,make_move(i,j,sg,id)); if(next.size()>2048)continue; todo=move(next);hints.push_back(id);used.insert(id);}catch(runtime_error const&){} }
 for(int work=0;work<limit;work++){
  if(todo.empty())return {true,-1,hints,work};
  auto p=phys(todo.back(),i,j,sg);
  if(!p){todo.pop_back();continue;}x=*p;
  V lo=x,hi=x;for(auto &v:todo.back())for(int k=0;k<3;k++){lo[k]=min(lo[k],v.v[k]);hi[k]=max(hi[k],v.v[k]);}V span;for(int k=0;k<3;k++)span[k]=max(hi[k]-lo[k],1e-12);auto cand=candidates(i,j,sg,x,used,span);
  bool moved=false;
  for(auto&o:cand){
    try{
      auto next=subtract_full(todo,make_move(i,j,sg,o.m));
      // center is inside this accepted piece; cannot remain. verify and skip floating degeneracy.
      if(next.size()>2048)continue;
      if(next.size()==todo.size()&&next.back().size()==todo.back().size()&&centroid(next.back())==x)continue;
      todo=move(next);hints.push_back(o.m);used.insert(o.m);moved=true;break;
    }catch(runtime_error const&){}
  }
  if(!moved)return {false,clamp(int((2*x[2]/(1+sqrt(1+4*x[1]*x[2]))+.5)*D),a,b-1),hints,work};
 }
 return {false,clamp(int((2*x[2]/(1+sqrt(1+4*x[1]*x[2]))+.5)*D),a,b-1),hints,limit};
}
int main(int argc,char**argv){ifstream in(argv[1]);depth=atoi(argv[2]);int rounds=atoi(argv[3]);int limit=atoi(argv[4]);in>>n>>W>>D;K=atoi(argv[7]);assert(D<=64);cuts.resize(2*W+1);for(int k=0;k<=W;k++)in>>cuts[k];for(int k=W+1;k<=2*W;k++)cuts[k]=1-cuts[2*W-k];
 states.resize(n);for(auto &s:states){for(int&v:s.e)in>>v;in>>s.p>>s.q;for(double&v:s.chart)in>>v;in>>s.rho;}
 branches.resize(n,vector<vector<Branch>>(depth+1));for(int i=0;i<n;i++)gen(i,i,0,{1,0,0,1});
 upper.resize(n,vector<vector<double>>(depth+1));
 for(int i=0;i<n;i++)for(int l=0;l<=depth;l++){
  auto &v=branches[i][l];sort(v.begin(),v.end(),[](auto&a,auto&b){return a.lo<b.lo;});
  double h=-1e100;for(auto &b:v){h=max(h,b.hi);upper[i][l].push_back(h);}
 }

 masks.resize(n*n*2*W*K);ifstream old(argv[6]);for(auto&v:masks)old>>v;
 support.resize(n);ifstream si(argv[8]);int sn;double unit;si>>sn>>unit;assert(sn==n);
 for(auto &v:support){int m;si>>m;for(int j=0;j<m;j++){double l,h;si>>l>>h;v.emplace_back(l/unit,h/unit);}}
 vector<vector<Code>> caches(masks.size());

 for(int r=0;r<rounds;r++){
 long long remain=0,changes=0,works=0,trials=0;auto start=chrono::steady_clock::now();
 ofstream hout(string(argv[5])+".hints.tmp");
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int sg=0;sg<2;sg++){

 for(int k=0;k<W;k++)for(int zbin=0;zbin<K;zbin++){
 auto &m=masks[idx(i,j,sg,k,zbin)];Mask old=m;vector<Code> hints;
 bool done=false;
 while(!done){
 done=true;hints.clear();Mask bits=m;
 while(bits){int l=__builtin_ctzll(bits);int h=l;while(h<D&&((bits>>h)&1))h++;Mask run=(h==64?~0ULL:((1ULL<<h)-1))^((1ULL<<l)-1);bits&=~run;
 auto res=certify(i,j,sg,k,zbin,l,h,limit,caches[idx(i,j,sg,k,zbin)]);works+=res.work;trials++;
 if(!res.ok){m&=~(1ULL<<res.atom);done=false;break;}
 for(auto t:res.hints)if(find(hints.begin(),hints.end(),t)==hints.end())hints.push_back(t);
 }}
 caches[idx(i,j,sg,k,zbin)]=hints;
 for(Code t:hints){auto a=make_move(i,j,sg,t);hout<<(a.x.empty()?"-":a.x)<<"/"<<(a.y.empty()?"-":a.y)<<"/"<<a.i<<"/"<<a.j<<" ";}hout<<"\n";
 changes+=__builtin_popcountll(old^m);remain+=__builtin_popcountll(m);
 }
 }
 cerr<<r<<" "<<remain<<" "<<changes<<" "<<works<<" "<<trials<<" "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<endl;
 hout.close();filesystem::rename(string(argv[5])+".hints.tmp",string(argv[5])+".hints");ofstream out(string(argv[5])+".tmp");for(auto v:masks)out<<v<<"\n";out.close();filesystem::rename(string(argv[5])+".tmp",argv[5]);
 if(!changes||!remain)break;
 }
}
