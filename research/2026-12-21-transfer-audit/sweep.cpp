#include <vector>
#include <string>
#include <iostream>
#include <queue>
#include <algorithm>
#include <cassert>
using namespace std;
using L=long long;
using P=pair<L,L>;
struct Job {L left; int i,j; bool operator>(const Job &a)const{return left>a.left;}};
int main(int argc,char**argv){
 assert(argc==3);
 L lo=stoll(argv[1]),hi=stoll(argv[2]); // units 1/(2Q)
 string h;getline(cin,h);cerr<<h<<endl;
 vector<P> a;L x,y;
 while(cin>>x>>y)a.push_back({x,y});
 assert(is_sorted(a.begin(),a.end()));
 for(int i=1;i<(int)a.size();i++) assert(a[i-1].second<=a[i].second);
 vector<int> indices(a.size());vector<Job> store;
 for(int i=0;i<(int)a.size();i++){
  int j=lower_bound(a.begin()+i,a.end(),lo-a[i].second,[](const P&b,L s){return b.second<s;})-a.begin();
  if(j<(int)a.size()&&a[i].first+a[j].first<=hi)store.push_back({a[i].first+a[j].first,i,j});
 }
 priority_queue<Job,vector<Job>,greater<Job>> pending(greater<Job>{},move(store));
 L end=lo,total=0,gaps=0;vector<P> misses;
 while(!pending.empty()&&end<hi){
  auto [l,i,j]=pending.top();pending.pop();total++;
  L r=a[i].second+a[j].second;
  if(l>end) {misses.push_back({end,l});gaps++;}
  end=max(end,r);
  if(++j<(int)a.size()&&a[i].first+a[j].first<=hi)pending.push({a[i].first+a[j].first,i,j});
 }
 if(end<hi){misses.push_back({end,hi});gaps++;}
 for(auto [l,r]:misses)cout<<l<<' '<<r<<'\n';
 cerr<<"pairs "<<total<<" gap_count "<<gaps<<" end "<<end<<endl;
}
