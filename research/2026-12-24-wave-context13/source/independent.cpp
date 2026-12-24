// Independent literal-context audit of contextual ban families.
// Full literal n-1 de Bruijn graph; no prefix automaton or greedy extrema.
// Exact outward dyadic dynamic programming with signed __int128 division.
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
#include <string>
#include <queue>
#include <algorithm>
#include <limits>
using namespace std;
using I=int64_t;using Z=__int128_t;
constexpr I Q=I(1)<<60;
struct Tail{I ml,mh,Ml,Mh;};
struct Edge{int to,d;};
I fl(Z a,I b){return I(a/b);}I ce(Z a,I b){return I((a+b-1)/b);}
bool bad(const string&w,const vector<string>&b){for(auto&s:b)if(w.find(s)!=string::npos)return true;return false;}
struct G{
 vector<vector<Edge>> f,r;vector<bool> active;int nv=0,ne=0;
 G(vector<string>b){int m=0;for(auto&s:b)m=max(m,int(s.size())-1);int n=1;for(int i=0;i<m;i++)n*=3;
  int mod=n/3;active.resize(n);f.resize(n);r.resize(n);vector<string>w(n);
  for(int v=0;v<n;v++){int p=v;w[v]=string(m,'1');for(int j=m-1;j>=0;j--){w[v][j]='1'+p%3;p/=3;}active[v]=!bad(w[v],b);}
  vector<int>a(n),z(n);
  for(int v=0;v<n;v++)if(active[v])for(int d=1;d<=3;d++){int u=(v%mod)*3+d-1;if(active[u]&&!bad(w[v]+char('0'+d),b)){f[v].push_back({u,d});r[u].push_back({v,d});a[u]++;z[v]++;}}
  queue<int> q;for(int v=0;v<n;v++)if(active[v]&&(!a[v]||!z[v]))q.push(v);
  while(!q.empty()){int v=q.front();q.pop();if(!active[v])continue;active[v]=false;for(auto e:f[v])if(active[e.to]&&!--a[e.to])q.push(e.to);for(auto e:r[v])if(active[e.to]&&!--z[e.to])q.push(e.to);}
  for(int v=0;v<n;v++){
   if(!active[v]){f[v].clear();r[v].clear();continue;}
   nv++;auto trim=[&](vector<Edge>&e){e.erase(remove_if(e.begin(),e.end(),[&](Edge a){return !active[a.to];}),e.end());};
   trim(f[v]);trim(r[v]);if(f[v].empty()||r[v].empty())throw runtime_error("trim");ne+=f[v].size();
  }
 }
 vector<Tail> ext(const vector<vector<Edge>>&g,int depth){
  int n=g.size();vector<Tail>x(n,{0,Q,0,Q}),y=x;
  for(int k=0;k<depth;k++){
   for(int v=0;v<n;v++)if(active[v]){Tail z{Q,Q,0,0};for(auto e:g[v]){I d=I(e.d)*Q;
    z.ml=min(z.ml,fl(Z(Q)*Q,d+x[e.to].Mh));z.mh=min(z.mh,ce(Z(Q)*Q,d+x[e.to].Ml));
    z.Ml=max(z.Ml,fl(Z(Q)*Q,d+x[e.to].mh));z.Mh=max(z.Mh,ce(Z(Q)*Q,d+x[e.to].ml));
   } y[v]=z;}
   x.swap(y);
  }
  return x;
 }
 bool contains(const string&w){vector<bool>a=active,b(active.size());for(char d:w){fill(b.begin(),b.end(),false);for(int i=0;i<int(a.size());i++)if(a[i])for(auto e:f[i])if(e.d==d-'0')b[e.to]=true;a.swap(b);}return any_of(a.begin(),a.end(),[](bool q){return q;});}
};
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);
 string name;int n,p,d;
 while(cin>>name>>n>>p>>d){vector<string>b(n),w(p);for(auto&s:b)cin>>s;for(auto&s:w)cin>>s;G g(b);auto l=g.ext(g.r,d),r=g.ext(g.f,d);I lo=0,hi=0;
  for(int v=0;v<int(g.active.size());v++)if(g.active[v])for(auto e:g.f[v]){lo=max(lo,I(e.d)*Q+l[v].Ml+r[e.to].Ml);hi=max(hi,I(e.d)*Q+l[v].Mh+r[e.to].Mh);}
  cout<<name<<" "<<g.nv<<" "<<g.ne<<" "<<lo<<" "<<hi;
  for(auto&s:w)cout<<" "<<(g.contains(s)?1:0);cout<<"\n";
 }
}
