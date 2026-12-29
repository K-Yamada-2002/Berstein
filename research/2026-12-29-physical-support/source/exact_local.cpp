#include<bits/stdc++.h>
#include<gmpxx.h>
using namespace std;using Z=mpz_class;using M=array<Z,4>;using Mask=uint64_t;
Z S=Z(1)<<32;const long PAD=100000,INFLATE=10000;
M mul(M a,M b){return {a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]};}
M adj(M a){return {a[3],-a[1],-a[2],a[0]};}
M orient(M a,int s,int t){return {a[0]*s*t,a[1]*s,a[2]*t,a[3]};}
M scale(M a,Z s){for(Z&v:a)v*=s;return a;}
M add(M a,M b,Z s=1){for(int i=0;i<4;i++)a[i]+=s*b[i];return a;}
M coeff(Z l,Z m,Z r,Z s,int k){return {k*l*s,k*m*r,k*l*r,-k*m*s};}
Z dot(M const&a,M const&b){Z d=0;for(int k=0;k<4;k++)d+=a[k]*b[k];return d;}
M primitive(M a){Z g=0;for(Z &v:a)mpz_gcd(g.get_mpz_t(),g.get_mpz_t(),v.get_mpz_t());assert(g>0);for(Z&v:a)v/=g;assert(a[0]+a[1]>0);return a;}
struct Vertex{M v;Z flags;};using Poly=vector<Vertex>;
pair<Poly,Poly> cut(Poly const&p,M const&f){
 vector<Z> signs;bool pos=false,neg=false;
 for(auto &v:p){Z d=dot(f,v.v);pos|=d>0;neg|=d<0;signs.push_back(d);}
 if(!neg){assert(pos);return {p,{}};}if(!pos)return {{},p};
 Z flags=0;for(auto&v:p)flags|=v.flags;Z fresh=(~flags)&(flags+1);
 Poly high,low;
 for(int i=0;i<(int)p.size();i++){
  Z t=signs[i];auto &v=p[i];
  if(!t){auto w=v;w.flags|=fresh;high.push_back(w);low.push_back(w);}
  else if(t<0)low.push_back(v);
  else{high.push_back(v);for(int j=0;j<(int)p.size();j++)if(signs[j]<0){auto &w=p[j];Z common=w.flags&v.flags;if(mpz_popcount(common.get_mpz_t())<2)continue;Vertex r{primitive(add(scale(w.v,t),v.v,-signs[j])),common|fresh};high.push_back(r);low.push_back(r);}}
 }
 assert(high.size()>=4&&low.size()>=4);return {high,low};
}
struct State{array<int,3> e;int p,q;M chart;Z rho;};
int n,W,D,depth,K;vector<Z> cuts;vector<State> states;vector<Mask> masks; vector<vector<pair<Z,Z>>> support;Z PU;
int idx(int i,int j,int sg,int k,int g){return ((((i*n+j)*2+sg)*W+k)*K+g);}
Mask rev(Mask m){Mask r=0;for(int i=0;i<D;i++)if((m>>i)&1)r|=Mask(1)<<(D-1-i);return r;}
M height(M total,M g,M z,long a,long b){return add(add(scale(z,Z(b)*b),total,-Z(a)*b),g,-Z(a)*a);}
Poly parent(int i,int j,int k,int zbin,int a,int b){
 Poly out;
 for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int e=0;e<2;e++){
 Z q=PAD*cuts[k+x],p=PAD*S-q;
 Z r=p*states[j].rho+q*states[i].rho,v=S*K*INFLATE,g=r*((2*(zbin+y)-K)*INFLATE);
 Z x0=Z(2*(e?b:a)-D)*PAD,y0=2*D*PAD;
 Z z=(p+q)*v*x0*y0+g*x0*x0;
 out.push_back({primitive({p*v*y0*y0,q*v*y0*y0,g*y0*y0,z}),Z((1<<x)|(4<<y)|(16<<e))});
 }return out;
}
M raw(string w){M a={1,0,0,1};for(char e:w)a=mul(a,{0,1,1,e-'0'});return a;}
M branch(int i,string w,int t){int j=i;for(char e:w){j=states[j].e[e-'1'];assert(j>=0);}assert(t>=0&&(t==j||t==states[j].p||t==states[j].q));
 M a=mul(mul(states[i].chart,raw(w)),adj(states[t].chart));assert(2*PAD*a[3]>(PAD+2)*abs(a[2]));return a;
}
struct Offer{
 int i,j,sg;M total,q,g,z,rad;array<M,6>walls;vector<Poly> rest;bool changed;
 map<int,M> planes,heights,gplanes;
 Offer(int i0,int j0,int s,array<M,4> f):i(i0),j(j0),sg(s){
 auto p=f[0];q=f[1];g=f[2];z=f[3];total=add(p,q);auto r=add(scale(p,states[j].rho),q,states[i].rho);rad=r;
 walls={height(total,g,z,-1,2),scale(height(total,g,z,1,2),-1),add(scale(q,S),total,-cuts[0]),add(scale(p,S),total,-cuts[0]),add(r,g,S),add(r,g,-S)};
 }
 M plane(int k){auto it=heights.find(k);if(it!=heights.end())return it->second;return heights[k]=height(total,g,z,2*k-D,2*D);}
 void apply(Poly poly,int k,int zbin){
 Mask bits=k<W?masks[idx(i,j,sg,k,zbin)]:masks[idx(j,i,sg,2*W-1-k,sg?K-1-zbin:zbin)];if(k>=W&&sg)bits=rev(bits);
 while(bits){
 int a=__builtin_ctzll(bits),b=a+1;while(b<D&&((bits>>b)&1))b++;
 Mask run=(b==64?~0ULL:((1ULL<<b)-1))^((1ULL<<a)-1);bits&=~run;
 auto [mid,out]=cut(poly,plane(a));if(!out.empty())rest.push_back(move(out));if(mid.empty())return;
 auto [hi,inside]=cut(mid,plane(b));if(!inside.empty())changed=true;poly=move(hi);if(poly.empty())return;
 }
 rest.push_back(move(poly));
 }
 void splitg(Poly poly,int qbin,int a,int b){
 if(a+1==b){apply(move(poly),qbin,a);return;}
 int m=(a+b)/2;if(!gplanes.count(m))gplanes[m]=add(scale(g,S*K),rad,-Z(2*m-K));
 auto [right,left]=cut(poly,gplanes[m]);if(!left.empty())splitg(move(left),qbin,a,m);if(!right.empty())splitg(move(right),qbin,m,b);
 }
 void split(Poly poly,int a,int b){
 if(a+1==b){splitg(move(poly),a,0,K);return;}
 int m=(a+b)/2;if(!planes.count(m))planes[m]=add(scale(q,S),total,-cuts[m]);
 auto [right,left]=cut(poly,planes[m]);if(!left.empty())split(move(left),a,m);if(!right.empty())split(move(right),m,b);
 }
 vector<Poly> subtract(vector<Poly>const&todo){
  vector<Poly> result;
  for(auto &original:todo){rest.clear();changed=false;Poly poly=original;
    for(auto&f:walls){auto [in,out]=cut(poly,f);poly=move(in);if(poly.empty())break;if(!out.empty())rest.push_back(move(out));}
    if(!poly.empty())split(move(poly),0,2*W);
    if(changed)for(auto&p:rest)result.push_back(move(p));else result.push_back(original);
  }return result;
 }
};
Offer offer(int i,int j,int sg,string l,string r,int a,int b){
 int len=l.size()+r.size();assert(len<=12);assert(len>0||a!=i||b!=j);
 M A=branch(i,l,a),B=branch(j,r,b);int u=(l.size()%2)?-1:1,flip=sg^(len%2);
 B=orient(B,sg?-1:1,flip?-1:1);
 return Offer(a,b,flip,{coeff(A[0],A[2],B[1],B[3],u),coeff(A[1],A[3],B[0],B[2],u),coeff(A[0],A[2],B[0],B[2],u),coeff(A[1],A[3],B[1],B[3],-u)});
}

bool supported(Poly const& p,int i,int j,int sg){
 for(auto a:support[i])for(auto b:support[j]){
  if(sg)b={-b.second,-b.first};
  M lo={-PU*b.first,-PU*a.first,PU*PU,-a.first*b.first},hi={PU*b.second,PU*a.second,-PU*PU,a.second*b.second};
  bool l=false,h=false;for(auto&v:p){l|=dot(lo,v.v)>0;h|=dot(hi,v.v)>0;}
  if(!l||!h)continue;
  auto pp=cut(p,lo).first;if(pp.empty())continue;
  pp=cut(pp,hi).first;if(!pp.empty())return true;
 }
 return false;
}
int main(int argc,char**argv){
 ifstream in(argv[1]);in>>n>>W>>D;K=atoi(argv[5]);assert(D<=64);
 cuts.resize(2*W+1);for(int k=0;k<=W;k++)in>>cuts[k];for(int k=W+1;k<=2*W;k++)cuts[k]=S-cuts[2*W-k];
 states.resize(n);for(auto &s:states){for(int&v:s.e)in>>v;in>>s.p>>s.q;for(Z&v:s.chart)in>>v;in>>s.rho;}
 masks.resize(n*n*2*W*K);ifstream mi(argv[2]);for(auto &m:masks)mi>>m;

 ifstream hi(argv[3]);ofstream fail(argv[4]);
 support.resize(n);ifstream si(argv[6]);int sn;si>>sn>>PU;assert(sn==n);
 for(auto &v:support){int m;si>>m;for(int j=0;j<m;j++){Z l,h;si>>l>>h;assert(l<h);v.emplace_back(l,h);}}
 int nf=0,nc=0,nt=0;
 string line;
 while(getline(hi,line)){
  if(line.empty())continue;istringstream words(line);int row,atom;words>>row>>atom;
  assert(0<=row&&row<(int)masks.size()&&0<=atom&&atom<D);
  int zbin=row%K,k=(row/K)%W,sg=(row/K/W)%2,j=(row/K/W/2)%n,i=(row/K/W/2)/n;
  vector<Poly> todo{parent(i,j,k,zbin,atom,atom+1)};string w;int nm=0;
  while(words>>w&&!todo.empty()){
   replace(w.begin(),w.end(),'/',' ');istringstream is(w);string l,r;int a,b;is>>l>>r>>a>>b;if(l=="-")l="";if(r=="-")r="";
   auto o=offer(i,j,sg,l,r,a,b);todo=o.subtract(todo);nm++;
  }
  for(auto it=todo.begin();it!=todo.end();){if(!supported(*it,i,j,sg))it=todo.erase(it);else ++it;}
  if(!todo.empty()){fail<<row<<" "<<atom<<" "<<todo.size()<<" "<<nm<<"\n";nf++;}
  nc++;nt+=nm;
 }
 cerr<<"LOCAL "<<nc<<" "<<nf<<" "<<nt<<"\n";

}
