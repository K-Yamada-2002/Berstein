#include<bits/stdc++.h>
#include<gmpxx.h>
using namespace std;
using Z=mpz_class;using M=array<Z,4>;using Mask=uint64_t;
M mul(M const&a,M const&b){return {a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]};}
M adj(M const&a){return {a[3],-a[1],-a[2],a[0]};}
M tr(M const&a){return {a[0],a[2],a[1],a[3]};}
M orient(M a,int s,int t){a[0]*=s*t;a[1]*=s;a[2]*=t;return a;}
struct State{array<int,3> e;int p,q;M chart;Z rho;};
struct Branch{int j;string w;M A;};
vector<State> st;vector<Z> cuts;vector<vector<pair<int,int>>> bands;
int n,W,D,depth;Z S=Z(1)<<32;
int idx(int i,int j,int sg,int k){return (((i*n+j)*2+sg)*W+k);}
vector<vector<Branch>> gen(int i,int depth){
 vector<vector<Branch>> bs(depth+1);
 function<void(int,string,M const&)> rec=[&](int j,string w,M const&m){
  for(int k:{j,st[j].p,st[j].q})if(k>=0){
   M A=mul(mul(st[i].chart,m),adj(st[k].chart));
   assert(2*abs(A[3])>abs(A[2]));
   bs[w.size()].push_back({k,w,A});
  }
  if(w.size()==depth)return;
  for(int d=1;d<=3;d++)if(st[j].e[d-1]>=0)rec(st[j].e[d-1],w+char('0'+d),mul(m,{0,1,1,d}));
 };rec(i,"",{1,0,0,1});return bs;
}
optional<array<int,3>> accept(M H,int i,int j,int sg){
 Z g=H[0],p=H[1],q=H[2],z=-H[3],T=p+q;
 if(p<=0||q<=0||S*abs(g)>st[j].rho*p+st[i].rho*q)return nullopt;
 for(int swap=0;swap<2;swap++){
  if(swap){std::swap(i,j);std::swap(p,q);if(sg){g=-g;z=-z;}}
  if(q>p)continue;
  Z Q=q*S;
  int lo=0,hi=W+1;
  while(lo<hi){int mid=(lo+hi)/2;if(cuts[mid]*T<Q)lo=mid+1;else hi=mid;}
  for(int k:{lo-1,lo})if(0<=k&&k<W&&cuts[k]*T<=Q&&Q<=cuts[k+1]*T){
   int row=idx(i,j,sg,k);
   for(auto [a,b]:bands[row]){
    int u=2*a-D,v=2*b-D;Z zz=z*(2*D)*(2*D);
    if(T*u*(2*D)+g*u*u<=zz&&zz<=T*v*(2*D)+g*v*v)return array<int,3>{row,a,b};
   }
  }
 }
 return nullopt;
}
M pull(M H,Branch const& a,Branch const& b,int sg){
 int f=sg^((a.w.size()+b.w.size())%2);auto B=orient(b.A,sg?-1:1,f?-1:1);
 auto K=mul(mul(tr(a.A),H),B);if(a.w.size()%2)for(auto &v:K)v=-v;return K;
}
int main(int argc,char**argv){
 ifstream in(argv[1]);in>>n>>W>>D;cuts.resize(W+1);for(auto&x:cuts)in>>x;
 st.resize(n);for(auto&s:st){for(auto&x:s.e)in>>x;in>>s.p>>s.q;for(auto&x:s.chart)in>>x;in>>s.rho;}
 bands.resize(n*n*2*W);ifstream mf(argv[2]);for(auto &v:bands){Mask m;mf>>m;for(int a=0;a<D;){if(!(m>>a&1)){a++;continue;}int b=a+1;while(b<D&&(m>>b&1))b++;v.emplace_back(a,b);a=b;}}
 ifstream p(argv[3]);int i,j,sg;M H;p>>i>>j>>sg;for(auto&x:H)p>>x;
 auto L=gen(i,10),R=gen(j,10);
 long long total=0;
 for(int d=0;d<=10;d++){long long cnt=0;
  for(int l=0;l<=d;l++)for(auto&a:L[l])for(auto&b:R[d-l]){
   if(!d&&a.j==i&&b.j==j)continue;
   auto got=accept(pull(H,a,b,sg),a.j,b.j,sg^(d%2));assert(!got);
   cnt++;
  }
  total+=cnt;cout<<"DEPTH "<<d<<" "<<cnt<<"\n";
 }
 cout<<"TOTAL "<<total<<"\n";assert(total==3879918);
 string l,r;int a,b;p>>l>>r>>a>>b;assert(l.size()+r.size()==11);
 auto branch=[&](int i,string w,int t){M m={1,0,0,1};int j=i;for(char c:w){int d=c-'0';j=st[j].e[d-1];assert(j>=0);m=mul(m,{0,1,1,d});}assert(t==j||t==st[j].p||t==st[j].q);return Branch{t,w,mul(mul(st[i].chart,m),adj(st[t].chart))};};
 auto got=accept(pull(H,branch(i,l,a),branch(j,r,b),sg),a,b,sg^1);assert(got);
 cout<<"RETURN "<<(*got)[0]<<" "<<(*got)[1]<<" "<<(*got)[2]<<"\n";
}
