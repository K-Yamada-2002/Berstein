// Verify each emitted exact point/rational-ratio witness by direct
// cross multiplication against every finite cylinder pair, without
// computing or rounding any ratio intervals.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;using I=int64_t;using Z=__int128_t;
void ck(bool p,const char*s){if(!p)throw runtime_error(s);}
int main(int argc,char**argv)try{
 ck(argc==4,"axes rows witnesses");ifstream f(argv[1]),rows(argv[2]),w(argv[3]);
 int N,W,D;I Q;f>>N>>W>>D>>Q;ck(f&&N>0&&W>0&&D>0&&Q==(1LL<<40),"header");
 vector<I> cuts(W+1),sample(N);for(auto&x:cuts)f>>x;for(auto&x:sample)f>>x;
 vector<vector<pair<I,I>>> A(N),B(N);for(int i=0;i<N;i++){int n;f>>n;ck(f&&n>0,"axis");while(n--){I l,h;f>>l>>h;ck(f&&0<=l&&l<=h&&h<=Q,"axis hull");A[i].emplace_back(l,h);B[i].emplace_back(Q-h,Q-l);}}
 I row=-1,q2=-1;int t=-1,p=-1;
 bool more=bool(w>>row>>t>>p>>q2);long long count=0,tested=0,distinct=0;string line;
 for(I rr=0;rr<2LL*N*N*W;rr++){
  ck(bool(getline(rows,line)),"row count");if(!more||row!=rr)continue;
  int k=rr%W,sign=rr/W%2,g=rr/W/2,i=g/N,j=g%N;
  vector<bool> present(D);istringstream q(line);int a,b,last=-1;
  while(q>>a>>b){ck(0<=a&&a<b&&b<=D&&a>last,"row run");last=b;for(int u=a;u<b;u++)present[u]=true;}ck(q.eof(),"bad row");
  last=-1;distinct++;const auto &Y=sign?B[j]:A[j];
  while(more&&row==rr){
   ck(0<=t&&t<D&&t>last&&present[t]&&2*t<=p&&p<=2*t+2&&2*cuts[k]<=q2&&q2<=2*cuts[k+1],"witness binding");last=t;
   Z value=Z(p)*Q*(2*Q+q2);
   for(auto [l,h]:A[i])for(auto [u,v]:Y){
    tested++;Z lo=Z(2*D)*(Z(2*Q)*l+Z(q2)*u),hi=Z(2*D)*(Z(2*Q)*h+Z(q2)*v);
    if(lo<=value&&value<=hi){cerr<<"covered "<<row<<" "<<t<<" "<<p<<" "<<q2<<endl;return 2;}
   }
   count++;more=bool(w>>row>>t>>p>>q2);
  }
 }
 ck(!more&&w.eof()&&rows.peek()==EOF,"trailing input");
 cout<<"{\"verified_witnesses\":"<<count<<",\"rows\":"<<distinct<<",\"pair_checks\":"<<tested<<"}"<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
