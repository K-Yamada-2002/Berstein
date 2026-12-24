// Independent replay: exact rational Python-generated axis bounds rounded
// once, then sum in common numerator units (no projection rounding).
#include <algorithm>
#include <fstream>
#include <iostream>
#include <vector>
#include <cstdint>
#include <stdexcept>
#include <sstream>
using namespace std;using I=long long;using Z=__int128;
void ck(bool p){if(!p)throw runtime_error("invalid or unsupported exclusion");}
int main(int argc,char**argv)try{
 ck(argc==5);ifstream f(argv[1]),d(argv[2]),rows(argv[3]);int N,W,D;I Q;f>>N>>W>>D>>Q;ck(f&&N>0&&W>0&&D>0&&Q==(1LL<<40));
 vector<I> cuts(W+1),shapes(N);for(auto&x:cuts)f>>x;for(auto&x:shapes)f>>x;
 vector<vector<pair<I,I>>> A(N),B(N);for(int i=0;i<N;i++){int n;f>>n;ck(f&&n>0);for(int j=0;j<n;j++){I l,h;f>>l>>h;ck(f&&0<=l&&l<=h&&h<=Q);A[i].emplace_back(l,h);B[i].emplace_back(Q-h,Q-l);}}
 int sample=stoi(argv[4]),row=-1,atom=-1;bool next=bool(d>>row>>atom);long long count=0,rc=0;string line;
 for(int rr=0;rr<2*N*N*W;rr++){
  ck(bool(getline(rows,line)));if(!next||row!=rr)continue;
  int k=rr%W,sign=rr/W%2,g=rr/W/2,i=g/N,j=g%N;
  I q=sample==0?cuts[k]+(cuts[k+1]-cuts[k])/2:sample==1?cuts[k]:cuts[k+1];ck(0<q&&q<=Q);
  vector<pair<Z,Z>> P;const auto& Y=sign?B[j]:A[j];
  for(auto [l,h]:A[i])for(auto [u,v]:Y)P.emplace_back(Z(Q)*l+Z(q)*u,Z(Q)*h+Z(q)*v);
  sort(P.begin(),P.end());vector<pair<Z,Z>> U;
  for(auto p:P){if(U.empty()||U.back().second<p.first)U.push_back(p);else U.back().second=max(U.back().second,p.second);}
  vector<bool> present(D);istringstream cl(line);int a,b,previous=-1;
  while(cl>>a>>b){ck(0<=a&&a<b&&b<=D&&previous<a);for(int k=a;k<b;k++)present[k]=true;previous=b;}
  ck(cl.eof());rc++;int last=-1;
  while(next&&row==rr){
   ck(0<=atom&&atom<D&&atom>last&&present[atom]);last=atom;
   Z left=Z(atom)*Q*(Q+q),right=Z(atom+1)*Q*(Q+q);
   bool covered=false;
   for(auto [l,h]:U)if(Z(D)*l<=left&&right<=Z(D)*h){covered=true;break;}
   if(covered){cerr<<"unexpected covering "<<row<<" "<<atom<<endl;return 2;}
   count++;next=bool(d>>row>>atom);
  }
 }
 ck(!next&&d.eof()&&rows.peek()==EOF);
 cout<<"{\"verified_removed_atoms\":"<<count<<",\"rows\":"<<rc<<"}"<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
