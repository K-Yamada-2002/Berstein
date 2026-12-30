// Exact independent streamed union: merge each translated sorted row with
// the already merged union. No heap, no materialization of n^2 atoms.
#include <bits/stdc++.h>
using namespace std;using I=long long;using W=__int128_t;
using P=pair<I,I>;
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int k,m,st,num,den,n;cin>>k>>m>>st>>num>>den>>n;assert(m==1);vector<P>a(n);for(auto &p:a)cin>>p.first>>p.second;
for(int sg:{1,-1}){
 vector<P>b=a;if(sg<0){reverse(b.begin(),b.end());for(auto&p:b)p={-p.second,-p.first};}
 vector<P>u,v;I visits=0;
 for(int i=0;i<n;i++){
   v.clear();size_t z=0;int j=sg>0?i:0;
   visits+=n-j;
   auto add=[&](P p){if(v.empty()||p.first>v.back().second)v.push_back(p);else v.back().second=max(v.back().second,p.second);};
   while(z<u.size()||j<n){
      if(j==n||(z<u.size()&&u[z].first<=a[i].first+b[j].first))add(u[z++]);
      else {add({a[i].first+b[j].first,a[i].second+b[j].second});j++;}
   }
   u.swap(v);
 }
 I best=0;for(auto p:u)best=max(best,p.second-p.first);
 I up=(W(best)*1000000000000000LL+((1LL<<55)-1))/(1LL<<55);
 cout<<k<<" "<<n<<" "<<sg<<" "<<visits<<" "<<u.size()<<" "<<best<<" "<<up<<endl;
}
}
