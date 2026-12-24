#include <algorithm>
#include <string>
#include <fstream>
#include <cmath>
#include <array>
#include <vector>
#include <cstdint>
#include <iostream>
#include <cassert>
#include <ctime>
using namespace std;
struct M{ double a,b,c,d;};
M mul(M a,M b){return {a.a*b.a+a.b*b.c,a.a*b.b+a.b*b.d,a.c*b.a+a.d*b.c,a.c*b.b+a.d*b.d};}
M tr(M a){return {a.a,a.c,a.b,a.d};}
double f(M m,double x){return (m.a*x+m.b)/(m.c*x+m.d);}
struct Loop{int dst;string w;M m;double lo,hi,wd,top;};
struct State{string name;double lo,hi,p,pl,ph;vector<Loop> L;};
vector<State> S;int A,K,Q,Z;double q0,u0,z0;vector<uint8_t> live;
struct Box {int i,j,s,k,q,z;};
long ix(Box b){return ((((long(b.i)*A+b.j)*2+b.s)*K+b.k)*Q+b.q)*Z+b.z;}
Box dec(long i){int z=i%Z;i/=Z;int q=i%Q;i/=Q;int k=i%K;i/=K;int s=i%2;i/=2;int j=i%A;i/=A;return{int(i),j,s,k,q,z};}
double ac(double q,double z,int s,int i,int j){double e=s?-1:1,p=S[i].p,r=S[j].p;return (r*(1-q)+p*e*q-p*r*z)/(1-e*p*r);}
M form(double u,double q,double z,int s,int i,int j){double a=ac(q,z,s,i,j)+u;return {a,1-q,s?-q:q,z-(s?-a:a)};}
int idx(double x,double a,double b,int n){if(x<a||x>b)return -1;return min(n-1,int((x-a)/(b-a)*n));}
long index(M m,int i,int j){if(m.b<0)m={-m.a,-m.b,-m.c,-m.d};if(m.b==0||m.c==0)return -1;double denom=m.b+abs(m.c);double q=abs(m.c)/denom,a=m.a/denom;int s=m.c<0;double z=(m.d+(s?-m.a:m.a))/denom,u=a-ac(q,z,s,i,j);int k=0,q1=idx(q,q0,1-q0,Q),z1=idx(z,-z0,z0,Z);if(k<0||q1<0||z1<0)return -1;return ix({i,j,s,k,q1,z1});}
long trans(M H,const Loop& a,const Loop& b){return index(mul(mul(tr(a.m),H),b.m),a.dst,b.dst);}
double root(M H,double x){return -(H.b*x+H.d)/(H.a*x+H.c);}
vector<int> lastL,lastR;long checks;
bool good(M H,long id,int i,int j){auto& L=S[i].L;auto& R=S[j].L;int n=L.size()-1,m=R.size()-1;
 if(lastL[id]>=0){long c=trans(H,L[lastL[id]],R[lastR[id]]);if(c>=0&&live[c])return true;}
 auto test=[&](int a,int b){checks++;long c=trans(H,L[a],R[b]);if(c<0||!live[c])return false;lastL[id]=a;lastR[id]=b;return true;};
 // candidate intervals for right leg where zero graph meets left interval
 for(int a=0;a<=n;a++){
   double y1=root(H,L[a].lo),y2=root(H,L[a].hi);double yl=min(y1,y2),yh=max(y1,y2);if(yl>1||yh<-1)continue;
   if(a<n&&test(a,m))return true;
   auto it=lower_bound(R.begin(),R.begin()+m,yl,[](Loop b,double v){return b.top<v-1e-13;});
   for(int b=it-R.begin();b<m&&R[b].lo<=yh+1e-13;b++){
      if(R[b].hi<yl-1e-13)continue;double qapprox=abs(H.c)/(H.b+abs(H.c)); double rat=qapprox*R[b].wd/((1-qapprox)*L[a].wd);
      if(rat<q0/(1-q0)*.6||rat>(1-q0)/q0*1.8)continue;
      if(test(a,b))return true;
   }
 }
 return false;
}
int main(int argc,char**argv){
 assert(argc==10);ifstream f0(argv[1]);double unit;f0>>A>>unit;S.resize(A);
 for(int i=0;i<A;i++){auto& s=S[i];double r,t;int n;f0>>s.name>>s.lo>>s.hi>>r>>t>>n;s.lo/=unit;s.hi/=unit;r/=unit;t/=unit;double p=(r+t)/2;s.p=p*(s.hi-s.lo)/2/(1+p*(s.lo+s.hi)/2);s.pl=r*(s.hi-s.lo)/2/(1+r*(s.lo+s.hi)/2);s.ph=t*(s.hi-s.lo)/2/(1+t*(s.lo+s.hi)/2);
 for(int j=0;j<n;j++){Loop l;f0>>l.dst>>l.w>>l.m.a>>l.m.b>>l.m.c>>l.m.d;s.L.push_back(l);}}
 for(int i=0;i<A;i++){auto& s=S[i];double c=(s.lo+s.hi)/2,h=(s.hi-s.lo)/2;M from={1,-c,0,h};
 for(auto& l:s.L){auto& d=S[l.dst];M to={(d.hi-d.lo)/2,(d.lo+d.hi)/2,0,1};M m=mul(mul(from,l.m),to);double norm=max({abs(m.a),abs(m.b),abs(m.c),abs(m.d)});m={m.a/norm,m.b/norm,m.c/norm,m.d/norm};double l0=f(m,-1),r0=f(m,1);if(l0>r0)swap(l0,r0);l.m=m;l.lo=l0;l.hi=r0;l.wd=r0-l0;}
 double top=-2;for(auto& l:s.L){top=max(top,l.hi);l.top=top;}s.L.push_back({i,"-",{1,0,0,1},-1,1,2,1});}
 K=stoi(argv[2]);Q=stoi(argv[3]);Z=stoi(argv[4]);q0=stod(argv[5]);u0=stod(argv[6]);z0=stod(argv[7]);int rounds=stoi(argv[8]);const char* out=argv[9];
 long N=2L*A*A*K*Q*Z;live.resize(N);lastL.resize(N,-1);lastR.resize(N,-1);
 auto val=[&](Box b,double ku,double qu,double zu,double su){double r=S[b.i].pl+(S[b.i].ph-S[b.i].pl)*ku,t=S[b.j].pl+(S[b.j].ph-S[b.j].pl)*su,q=q0+(1-2*q0)*(b.q+qu)/Q,z=-z0+2*z0*(b.z+zu)/Z,e=b.s?-1:1;double a=(t*(1-q)+r*e*q-r*t*z)/(1-e*r*t);return M{a,1-q,e*q,z-e*a};};
 for(long i=0;i<N;i++){Box b=dec(i);bool ok=true;for(double r:{0.,1.})for(double s:{0.,1.})for(double t:{0.,1.})for(double w:{0.,1.}){M H=val(b,r,s,t,w);if(abs(H.a)>=min(H.b,abs(H.c)))ok=false;}live[i]=ok;}
 auto start=clock();cout<<"N "<<N<<" states "<<A<<endl;
 for(int round=0;round<rounds;round++){
  checks=0;long cnt=0,drop=0;double x=round==0?.5:(round&1)?.01:.99,y=round==0?.5:(round&2)?.01:.99,z=round==0?.5:(round&4)?.01:.99;
  for(long i=0;i<N;i++)if(live[i]){if(good(val(dec(i),x,y,z,round==0?.5:(round&8)?.01:.99),i,dec(i).i,dec(i).j))cnt++;else{live[i]=0;drop++;}}
  cout<<round<<" count "<<cnt<<" drop "<<drop<<" checks "<<checks<<" CPU "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
  if(!cnt)break;
  ofstream f(out,ios::binary);f<<A<<" "<<K<<" "<<Q<<" "<<Z<<" "<<q0<<" "<<u0<<" "<<z0<<endl;f.write((char*)live.data(),N);
 }
}
