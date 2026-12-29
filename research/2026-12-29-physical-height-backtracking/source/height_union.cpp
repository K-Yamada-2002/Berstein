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

struct Span {
 mpq_class l=0,h=1;
 bool keep(Z const&a,Z const&b){
  if(a>=0&&b>=0)return true;
  if(a<0&&b<0)return false;
  mpq_class t(-a,b-a);t.canonicalize();
  if(a<0){if(t>l)l=t;}else if(t<h)h=t;
  return l<=h;
 }
};
void possible(M const&H0,M const&H1,int i,int j,int sg,string label){
 array<Z,2> p={H0[1],H1[1]},q={H0[2],H1[2]},g={H0[0],H1[0]},z={-H0[3],-H1[3]},T={p[0]+q[0],p[1]+q[1]};
 Span base;if(!base.keep(p[0],p[1])||!base.keep(q[0],q[1]))return;
 array<Z,2> R={st[j].rho*p[0]+st[i].rho*q[0],st[j].rho*p[1]+st[i].rho*q[1]};
 if(!base.keep(R[0]-S*g[0],R[1]-S*g[1])||!base.keep(R[0]+S*g[0],R[1]+S*g[1]))return;
 for(int sw=0;sw<2;sw++){
  if(sw){swap(i,j);swap(p,q);if(sg){for(auto&x:g)x=-x;for(auto&x:z)x=-x;}}
  auto V=base;if(!V.keep(p[0]-q[0],p[1]-q[1]))continue;
  array<Z,2> Q={q[0]*S,q[1]*S};
  int lo=0,hi=W-1;
  if(T[0]>0&&T[1]>0){
   int a=0,b=0;
   while(a<W&&cuts[a+1]*T[0]<Q[0])a++;
   while(b<W&&cuts[b+1]*T[1]<Q[1])b++;
   lo=min(a,b);
   a=b=0;
   while(a<W&&cuts[a+1]*T[0]<=Q[0])a++;
   while(b<W&&cuts[b+1]*T[1]<=Q[1])b++;
   hi=min(W-1,max(a,b));
  }
  for(int k=lo;k<=hi;k++){
   int row=idx(i,j,sg,k);if(bands[row].empty())continue;
   auto A=V;if(!A.keep(Q[0]-cuts[k]*T[0],Q[1]-cuts[k]*T[1])||!A.keep(cuts[k+1]*T[0]-Q[0],cuts[k+1]*T[1]-Q[1]))continue;
   for(auto [a,b]:bands[row]){
    int u=2*a-D,v=2*b-D;Z zz0=z[0]*(2*D)*(2*D),zz1=z[1]*(2*D)*(2*D);
    auto B=A;if(B.keep(zz0-T[0]*u*(2*D)-g[0]*u*u,zz1-T[1]*u*(2*D)-g[1]*u*u)&&B.keep(T[0]*v*(2*D)+g[0]*v*v-zz0,T[1]*v*(2*D)+g[1]*v*v-zz1)){
     auto val=[&](array<Z,2> const& x,mpq_class t)->mpq_class{return mpq_class(x[0])+(mpq_class(x[1])-mpq_class(x[0]))*t;};
     // The chart acceptance requires strict positivity even on a closed span.
     if(val(p,B.l)>0&&val(p,B.h)>0&&val(q,B.l)>0&&val(q,B.h)>0)
       cout<<"SPAN "<<label<<" "<<row<<" "<<a<<" "<<b<<" "<<B.l<<" "<<B.h<<"\n";
    }
   }
  }
 }
 return;
}
M pull(M H,Branch const& a,Branch const& b,int sg){
 int f=sg^((a.w.size()+b.w.size())%2);auto B=orient(b.A,sg?-1:1,f?-1:1);
 auto K=mul(mul(tr(a.A),H),B);if(a.w.size()%2)for(auto &v:K)v=-v;return K;
}
int main(int argc,char**argv){
 ifstream in(argv[1]);in>>n>>W>>D;cuts.resize(W+1);for(auto&x:cuts)in>>x;
 st.resize(n);for(auto&s:st){for(auto&x:s.e)in>>x;in>>s.p>>s.q;for(auto&x:s.chart)in>>x;in>>s.rho;}
 bands.resize(n*n*2*W);ifstream mf(argv[2]);for(auto &v:bands){Mask m;mf>>m;for(int a=0;a<D;){if(!(m>>a&1)){a++;continue;}int b=a+1;while(b<D&&(m>>b&1))b++;v.emplace_back(a,b);a=b;}}
 ifstream p(argv[3]);int i,j,sg;M H0,H1;p>>i>>j>>sg;for(auto&x:H0)p>>x;for(auto&x:H1)p>>x;
 int depth=argc>4?stoi(argv[4]):11;
 auto L=gen(i,depth),R=gen(j,depth);
 long long total=0;
 for(int d=argc>5?stoi(argv[5]):0;d<=depth;d++){long long cnt=0;
  for(int l=0;l<=d;l++)for(auto&a:L[l])for(auto&b:R[d-l]){
   if(!d&&a.j==i&&b.j==j)continue;
   string label=to_string(d)+" "+(a.w.empty()?"-":a.w)+" "+(b.w.empty()?"-":b.w)+" "+to_string(a.j)+" "+to_string(b.j);
   possible(pull(H0,a,b,sg),pull(H1,a,b,sg),a.j,b.j,sg^(d%2),label);
   cnt++;
  }
  total+=cnt;cerr<<"DEPTH "<<d<<" "<<cnt<<"\n";
 }
 cerr<<"TOTAL "<<total<<"\n";
}
