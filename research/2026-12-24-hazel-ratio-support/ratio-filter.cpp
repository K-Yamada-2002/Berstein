// All-ratio necessary test on sampled dyadic shapes.
// For each grid boundary/midpoint p/(2D), solve the two affine inequalities
// describing whether each finite cylinder-sum hull contains p.
// The interval of possible q=Q*lambda is rounded OUTWARD to integers;
// an uncovered q in a row's bin certifies that the uniform atom fails.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;using I=int64_t;using Z=__int128_t;
void ck(bool p,const char*s){if(!p)throw runtime_error(s);}
Z floor_div(Z a,Z b){ck(b>0,"denominator");return a>=0?a/b:-((-a+b-1)/b);}
Z ceil_div(Z a,Z b){return -floor_div(-a,b);}
struct R{I l,h;};
int main(int argc,char**argv)try{
 ck(argc==4,"axes rows witnesses");ifstream f(argv[1]),rows(argv[2]);int N,W,D;I Q;f>>N>>W>>D>>Q;
 ck(f&&N>0&&W>0&&D>0&&Q==(I(1)<<40),"header");
 vector<I> cuts(W+1),shapes(N);for(auto&x:cuts)f>>x;for(auto&x:shapes)f>>x;
 ck(f&&cuts.front()>0&&cuts.back()==Q&&is_sorted(cuts.begin(),cuts.end()),"cuts");
 vector<vector<R>> A(N),B(N);for(int i=0;i<N;i++){int n;f>>n;ck(f&&n>0,"axis");for(int j=0;j<n;j++){I l,h;f>>l>>h;ck(f&&0<=l&&l<=h&&h<=Q,"axis interval");A[i].push_back({l,h});B[i].push_back({Q-h,Q-l});}}
 ofstream out(argv[3]);ck(bool(out),"output");string line;long long before=0,removed=0,rows_removed=0,pair_tests=0,points=0,covered_points=0;
 vector<unsigned char> live(W*D);vector<I> witness(W*D,-1);vector<int> point_index(W*D,-1);vector<unsigned char> requested(2*D+1);
 auto constraint=[&](Z aa,Z bb,I& l,I&h)->bool{ // aa*Q + bb*q <= 0
   if(bb==0)return aa<=0;
   if(bb>0){Z upper=ceil_div(-aa*Q,bb);if(upper<l)return false;if(upper<h)h=I(upper);}
   else{Z lower=floor_div(aa*Q,-bb);if(lower>h)return false;if(lower>l)l=I(lower);}
   return l<=h;
 };
 for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int sign=0;sign<2;sign++){
  fill(live.begin(),live.end(),0);fill(witness.begin(),witness.end(),-1);fill(point_index.begin(),point_index.end(),-1);fill(requested.begin(),requested.end(),0);int active=0;
  for(int k=0;k<W;k++){
   ck(bool(getline(rows,line)),"row count");istringstream ss(line);int a,b,last=-1;
   while(!(ss>>ws).eof()){ss>>a>>b;ck(ss&&0<=a&&a<b&&b<=D&&a>last,"run");last=b;before+=b-a;active+=b-a;
    for(int t=a;t<b;t++){live[k*D+t]=1;requested[2*t]=requested[2*t+1]=requested[2*t+2]=1;}
   }
  }
  if(!active)continue;
  const auto& Y=sign?B[j]:A[j];
  vector<R> possible;possible.reserve(A[i].size()*Y.size());vector<R> U;U.reserve(possible.capacity());
  // Boundaries first, then midpoints; an atom only needs one witness.
  for(int pass=0;pass<2;pass++)for(int p=pass;p<=2*D;p+=2){
   if(!requested[p])continue;
   vector<int> ta;
   if(p%2==1)ta.push_back(p/2);
   else{if(p>0)ta.push_back(p/2-1);if(p<2*D)ta.push_back(p/2);}
   bool useful=false;for(int k=0;k<W&&!useful;k++)for(int t:ta)if(live[k*D+t]&&witness[k*D+t]<0){useful=true;break;}
   if(!useful)continue;
   points++;possible.clear();U.clear();
   Z c=Z(p)*Q;
   for(auto x:A[i])for(auto y:Y){
    pair_tests++;I l=cuts.front(),h=Q;
    if(constraint(Z(2*D)*x.l-c,Z(2*D)*y.l-c,l,h)&&
       constraint(c-Z(2*D)*x.h,c-Z(2*D)*y.h,l,h))possible.push_back({l,h});
   }
   sort(possible.begin(),possible.end(),[](R a,R b){return a.l<b.l;});
   for(auto x:possible)if(!U.empty()&&x.l<=U.back().h)U.back().h=max(U.back().h,x.h);else U.push_back(x);
   if(U.size()==1&&U[0].l<=cuts.front()&&U[0].h>=Q){covered_points++;continue;}
   size_t ix=0;
   for(int k=0;k<W;k++){
    I lo=cuts[k],hi=cuts[k+1];while(ix<U.size()&&U[ix].h<lo)ix++;
    I q2=-1;
    if(ix==U.size()||U[ix].l>lo)q2=2*lo;
    else if(U[ix].h<hi){I end=min(hi,ix+1<U.size()?U[ix+1].l:hi);ck(U[ix].h<end,"gap");q2=U[ix].h+end;}
    if(q2<0)continue;
    for(int t:ta)if(live[k*D+t]&&witness[k*D+t]<0){witness[k*D+t]=q2;point_index[k*D+t]=p;}
   }
  }
  for(int k=0;k<W;k++){bool changed=false;long long row=(2LL*(i*N+j)+sign)*W+k;for(int t=0;t<D;t++)if(witness[k*D+t]>=0){out<<row<<" "<<t<<" "<<point_index[k*D+t]<<" "<<witness[k*D+t]<<"\n";removed++;changed=true;}rows_removed+=changed;}
 }
 ck(rows.peek()==EOF&&out,"trailing rows or output");
 cout<<"{\"before\":"<<before<<",\"removed\":"<<removed<<",\"rows_removed\":"<<rows_removed<<",\"ratio_points\":"<<points<<",\"all_ratio_covered_points\":"<<covered_points<<",\"pair_tests\":"<<pair_tests<<"}"<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
