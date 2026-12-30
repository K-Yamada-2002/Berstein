#include <bits/stdc++.h>
using namespace std;
using I=long long; using W=__int128;
struct Row{int state,n,d;vector<pair<I,I>> v;};
struct Result{I b;int i,j,sg;bool operator<(const Result &o)const{return tie(b,i,j,sg)<tie(o.b,o.i,o.j,o.sg);}};
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int k,m;cin>>k>>m;vector<Row> a(m);
for(auto& r:a){int n;cin>>r.state>>r.n>>r.d>>n;r.v.resize(n);for(auto& p:r.v)cin>>p.first>>p.second;}
vector<Result> best;vector<pair<I,I>> s;
for(int i=0;i<m;i++)for(int j=i;j<m;j++)if(i==0)for(int sg:{1,-1}){
 const auto &p=a[i].v,&q=a[j].v;
 s.clear();s.reserve(p.size()*q.size());
 for(auto x:p)for(auto y:q)s.push_back(sg>0?make_pair(x.first+y.first,x.second+y.second):make_pair(x.first-y.second,x.second-y.first));
 sort(s.begin(),s.end());
 I l=s[0].first,r=s[0].second,b=r-l;for(auto x:s){if(x.first>r){l=x.first;r=x.second;}else r=max(r,x.second);b=max(b,r-l);}
 best.push_back({b,i,j,sg});
}
sort(best.begin(),best.end());
cout<<"k "<<k<<" pairs "<<best.size()<<"\n";
for(int q=0;q<min<int>(50,best.size());q++){auto z=best[q];auto x=a[z.i],y=a[z.j];long long aup=(W(z.b)*1000000000000000LL+((1LL<<55)-1))/(1LL<<55);cout<<aup<<" "<<x.state<<':'<<x.n<<':'<<x.d<<" "<<y.state<<':'<<y.n<<':'<<y.d<<" "<<z.sg<<" "<<x.v.size()<<" "<<y.v.size()<<" "<<z.b<<"\n";}
}
