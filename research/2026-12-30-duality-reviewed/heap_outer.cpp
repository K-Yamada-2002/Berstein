#include <bits/stdc++.h>
using namespace std;using I=long long;using W=__int128_t;
struct T {I l,r;int i,j; bool operator>(const T&o)const{return tie(l,r,i,j)>tie(o.l,o.r,o.i,o.j);}};
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int k,m;cin>>k>>m;assert(m==1);int st,num,den,n;cin>>st>>num>>den>>n;vector<pair<I,I>> a(n);
for(auto &x:a)cin>>x.first>>x.second;for(int i=1;i<n;i++)assert(a[i-1].second<a[i].first);
for(int sg:{1,-1}){
 vector<pair<I,I>> b=a;
 if(sg<0){reverse(b.begin(),b.end());for(auto& x:b)x={-x.second,-x.first};}
 priority_queue<T,vector<T>,greater<T>> pq;
 auto make=[&](int i,int j){return T{a[i].first+b[j].first,a[i].second+b[j].second,i,j};};
 for(int i=0;i<n;i++)pq.push(make(i,sg>0?i:0));
 I L=0,H=0,best=0,visits=0,components=0;
 while(!pq.empty()){
    auto t=pq.top();pq.pop();if(!visits||t.l>H){L=t.l;H=t.r;components++;}else H=max(H,t.r);
    best=max(best,H-L);visits++;if(t.j+1<n)pq.push(make(t.i,t.j+1));
 }
 assert(visits==(sg>0?I(n)*(n+1)/2:I(n)*n));
 I up=(W(best)*1000000000000000LL+((1LL<<55)-1))/(1LL<<55);
 cout<<k<<" "<<n<<" "<<sg<<" "<<visits<<" "<<components<<" "<<best<<" "<<up<<endl;
}
}
