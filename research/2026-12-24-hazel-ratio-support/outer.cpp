// Necessary finite cylinder union test for uniform normalized rows.
// All computations outward on grid 2^40 using signed 128-bit integers.
// A deletion here concerns the chosen uniform chart only, not a spectral gap.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using I=int64_t;using Z=__int128_t;constexpr I Q=I(1)<<40;
struct R{I l,h;};struct S{array<int,3> next;I sl,sh,ml,mh,Ml,Mh;};
void ck(bool p,const char*s){if(!p)throw runtime_error(s);}
I fl(Z n,I d){ck(n>=0&&d>0,"floor domain");return I(n/d);}
I ce(Z n,I d){ck(n>=0&&d>0,"ceil domain");return I((n+d-1)/d);}
vector<R> merge(vector<R> a){sort(a.begin(),a.end(),[](R a,R b){return a.l<b.l;});vector<R> o;for(auto x:a)if(!o.empty()&&x.l<=o.back().h)o.back().h=max(o.back().h,x.h);else o.push_back(x);return o;}
R pre(int d,R z){return {fl(Z(Q)*Q,d*Q+z.h),ce(Z(Q)*Q,d*Q+z.l)};}
R norm(const S&s,I r,R z){
 // coefficient enclosures: positive numerator and denominator, clamp only to [0,1]
 I xl=max(I(0),z.l-s.mh),xh=max(I(0),z.h-s.ml);
 I al=fl(Z(xl)*Q,s.Mh-s.ml),ah=ce(Z(xh)*Q,s.Ml-s.mh);
 I cl=Q+fl(Z(r)*s.Ml,Q),ch=Q+ce(Z(r)*s.Mh,Q),
 dl=Q+fl(Z(r)*z.l,Q),dh=Q+ce(Z(r)*z.h,Q);
 return {min(Q,fl(Z(al)*cl,dh)),min(Q,ce(Z(ah)*ch,dl))};
}
R mix(R a,R b,I r){return {fl(Z(Q)*a.l+Z(r)*b.l,Q+r),ce(Z(Q)*a.h+Z(r)*b.h,Q+r)};}
int main(int argc,char**argv)try{
 ck(argc==8,"chart rows S shape.mask|- depth sample(0=mid,1=lo,2=hi) deletions");
 ifstream c(argv[1]),f(argv[2]);int N,W,D,T,Sz=stoi(argv[3]),dep=stoi(argv[5]),sample=stoi(argv[6]);I u; c>>N>>W>>D>>T>>u;
 ck(c&&u==Q&&0<N&&N<=100&&0<W&&W<=600&&D>0&&T>0&&Sz>0&&dep>=0&&dep<=5&&sample>=0&&sample<=2,"header");
 vector<S>s(N);for(auto &v:s){for(int &t:v.next)c>>t;c>>v.sl>>v.sh>>v.ml>>v.mh>>v.Ml>>v.Mh;ck(c&&v.sl>=0&&v.sh<=Q&&v.sl<v.sh&&v.ml<v.Ml&&v.mh<v.Ml&&v.Mh<=Q,"side"); for(int t:v.next)ck(-1<=t&&t<N,"transition");ck(*max_element(v.next.begin(),v.next.end())>=0,"dead state");}
 vector<I> cut(W*T+1);for(auto &v:cut)c>>v;ck(c&&cut[0]>0&&cut.back()==Q&&is_sorted(cut.begin(),cut.end()),"cut");
 vector<string> masks(N,string(Sz,'1'));if(string(argv[4])!="-"){ifstream m(argv[4]);int n,p;m>>n>>p;ck(m&&n==N&&p==Sz,"shape mask");for(auto &v:masks){m>>v;ck(m&&int(v.size())==Sz&&v.find('1')!=string::npos&&v.find_first_not_of("01")==string::npos,"mask row");}}
 // start from the unrestricted tail interval. Iterations maintain outer bounds,
 // even when the graph is a restricted product using broader old extrema.
 vector<R> tail(N,{0,Q}), next(N);
 for(int k=0;k<96;k++){for(int i=0;i<N;i++){R z{Q,0};for(int d=0;d<3;d++)if(s[i].next[d]>=0){auto b=pre(d+1,tail[s[i].next[d]]);z.l=min(z.l,b.l);z.h=max(z.h,b.h);}ck(z.l<z.h,"outer interval");next[i]=z;}tail.swap(next);}
 vector<vector<R>> hull(N);for(int i=0;i<N;i++)hull[i]={tail[i]};
 for(int k=0;k<dep;k++){vector<vector<R>> q(N);for(int i=0;i<N;i++)for(int d=0;d<3;d++)if(s[i].next[d]>=0)for(auto z:hull[s[i].next[d]])q[i].push_back(pre(d+1,z)); for(auto &v:q)v=merge(move(v));hull.swap(q);}
 vector<vector<R>> normed(N),rev(N);vector<I> shapes(N);
 for(int i=0;i<N;i++){
  vector<int> live;for(int j=0;j<Sz;j++)if(masks[i][j]=='1')live.push_back(j);
  int j=sample==1?live.front():sample==2?live.back():live[live.size()/2];
  auto position=[&](int m){return s[i].sl+(s[i].sh-s[i].sl)*m/Sz;};
  I a=position(j),b=position(j+1),r=sample==1?a:sample==2?b:a+(b-a)/2;shapes[i]=r;
  for(auto x:hull[i])normed[i].push_back(norm(s[i],r,x));
  normed[i]=merge(move(normed[i]));for(auto x:normed[i])rev[i].push_back({Q-x.h,Q-x.l});rev[i]=merge(move(rev[i]));
 }
 ofstream out(argv[7]);ck(bool(out),"output");long long nrows=0,rows=0,before=0,removed=0,removedrows=0,pairs=0;string line;
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int sign=0;sign<2;sign++)for(int k=0;k<W;k++,nrows++){
  ck(bool(getline(f,line)),"short rows");istringstream p(line);vector<pair<int,int>> runs;int a,b,last=-1;while(!(p>>ws).eof()){p>>a>>b;ck(p&&0<=a&&a<b&&b<=D&&a>last,"run");runs.emplace_back(a,b);before+=b-a;last=b;}
  if(runs.empty())continue;rows++;
  I lo=cut[k*T],hi=cut[(k+1)*T],r=sample==1?lo:sample==2?hi:lo+(hi-lo)/2;
  vector<R> U;auto &Y=sign?rev[j]:normed[j];U.reserve(normed[i].size()*Y.size());
  for(auto x:normed[i])for(auto y:Y)U.push_back(mix(x,y,r));
  pairs+=U.size();U=merge(move(U));bool changed=false;
  size_t ix=0;for(auto [a,b]:runs)for(int t=a;t<b;t++){
   while(ix<U.size()&&Z(D)*U[ix].h<Z(t+1)*Q)ix++;
   if(ix==U.size()||Z(D)*U[ix].l>Z(t)*Q){out<<nrows<<" "<<t<<"\n";removed++;changed=true;}
  }
  if(changed)removedrows++;
 }
 ck(f.peek()==EOF&&out,"row count or write");
 cout<<"{\"N\":"<<N<<",\"W\":"<<W<<",\"D\":"<<D<<",\"depth\":"<<dep<<",\"sample\":"<<sample<<",\"rows\":"<<rows<<",\"atoms\":"<<before<<",\"removed\":"<<removed<<",\"removed_rows\":"<<removedrows<<",\"pairs\":"<<pairs<<",\"shape_samples\":[";
 for(int i=0;i<N;i++)cout<<(i?",":"")<<shapes[i];cout<<"]}"<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
