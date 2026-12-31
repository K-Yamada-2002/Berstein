// Independent exact geometry replay: direct Fraction-generated ratio bin and
// affine offset/width at midpoint, only final outward 2^56 rounding.
#include <bits/stdc++.h>
using namespace std;using I=__int128_t;using L=long long;
struct R{int l,h;};struct V{int row,odd;L a,A,w,W;};struct X{L l,h;};using Runs=vector<R>;
L floorq(I a,I b){assert(a>=0&&b>0);return a/b;}L ceilq(I a,I b){assert(a>=0&&b>0);return (a+b-1)/b;}
Runs intersect(const Runs& a,const Runs& b){Runs v;size_t i=0,j=0;while(i<a.size()&&j<b.size()){int l=max(a[i].l,b[j].l),h=min(a[i].h,b[j].h);if(l<h)v.push_back({l,h});if(a[i].h<=b[j].h)i++;else j++;}return v;}
int main(int argc,char**argv){assert(argc==4);int N,Q,Z=stoi(argv[1]),rounds=stoi(argv[2]);L D;cin>>N>>Q>>D;long n=2L*N*N*Q;vector<vector<V>> E(n);for(auto& e:E){int m;cin>>m;e.resize(m);for(auto&v:e){cin>>v.row>>v.odd>>v.a>>v.A>>v.w>>v.W;assert(0<=v.row&&v.row<n&&v.a<=v.A&&v.w<=v.W&&v.w>0);}}assert(cin);vector<Runs> mask(n,Runs{{0,Z}});auto start=clock();for(int step=0;step<rounds;step++){vector<Runs> next(n);long remain=0,old=0,runs=0,eval=0;for(long i=0;i<n;i++){
 for(auto r:mask[i])old+=r.h-r.l;if(mask[i].empty())continue;vector<X> V0;
 for(auto v:E[i])for(auto r:mask[v.row]){int a=v.odd?Z-r.h:r.l,b=v.odd?Z-r.l:r.h;V0.push_back({v.a+floorq(I(v.w)*a,Z),v.A+ceilq(I(v.W)*b,Z)});eval++;}
 sort(V0.begin(),V0.end(),[](X a,X b){return a.l<b.l;});Runs S;L l=-1,h=-1;auto emit=[&](){if(l>=0){int a=max(0LL,ceilq(I(l)*Z,D)),b=min((L)Z,floorq(I(h)*Z,D));if(a<b)S.push_back({a,b});}};
 for(auto a:V0)if(a.l<=h)h=max(h,a.h);else{emit();l=a.l;h=a.h;}emit();next[i]=intersect(mask[i],S);for(auto r:next[i])remain+=r.h-r.l;runs+=next[i].size();}
 mask=move(next);cout<<step<<" remain "<<remain<<" drop "<<old-remain<<" runs "<<runs<<" eval "<<eval<<" cpu "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;ofstream f(argv[3]);f<<N<<" "<<Q<<" "<<Z<<" 0.05\n";for(auto&v:mask){f<<v.size();for(auto a:v)f<<" "<<a.l<<" "<<a.h;f<<"\n";}if(!remain||remain==old)break;}}
