#include <vector>
#include <algorithm>
#include <string>
#include <iostream>
#include <cassert>
using namespace std;
using I=__int128_t;
struct Row {int n,l;};
I read(){string s; cin>>s;assert(cin);I r=0;for(char c:s){assert(c>='0'&&c<='9');r=r*10+c-'0';}return r;}
string dec(I x){if(!x)return "0";assert(x>0);string s;while(x){s.push_back(char('0'+x%10));x/=10;}reverse(s.begin(),s.end());return s;}
int main(){
 I Q=read(),a=read(),A=read(),b=read(),B=read();assert(a>0&&A>a&&b>0&&B>b);
 for(int d,K,pass;cin>>d>>K>>pass;){
  I L=read(),H=read();assert(L>0&&H>L&&K<=4194304);
  auto lo=[&](Row r){return r.n*a-r.l*B;};
  auto hi=[&](Row r){return r.n*A-r.l*b;};
  vector<Row> seq;seq.reserve(K+1);
  for(int n=0;n<=K;n++){
   int l=n*a/B;
   Row row{n,l};
   assert(0<=lo(row)&&hi(row)<b);
   seq.push_back(row);
  }
  int compens=seq.back().l;
  sort(seq.begin(),seq.end(),[&](Row l,Row r){return lo(l)<lo(r);});
  assert(seq[0].n==0);
  I max_gap=0,min_of_max=0;
  for(int j=1;j<=K;j++){
   assert(hi(seq[j-1])<lo(seq[j]));
   max_gap=max(max_gap,hi(seq[j])-lo(seq[j-1]));
   min_of_max=max(min_of_max,lo(seq[j])-hi(seq[j-1]));
  }
  max_gap=max(max_gap,B-lo(seq.back()));
  min_of_max=max(min_of_max,b-hi(seq.back()));
  if(pass) assert(max_gap<L); else assert(min_of_max>H);
  cout<<d<<" "<<K<<" "<<compens<<" "<<pass<<" "<<dec(min_of_max)<<" "<<dec(max_gap)<<" "<<dec(Q)<<endl;
 }
}
