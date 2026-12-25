// Exact upper envelope and recurrent-return audit for a ternary avoidance
// SFT. Each input ban must separately be certified necessary at threshold t.
#include <array>
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <queue>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>
using I=std::int64_t;using W=__int128_t;
constexpr I S=1000000000000000000LL;constexpr W SS=W(S)*S;
struct B{I l,h;};constexpr B INITIAL{S/4,4*S/5};
B cf(B z,int d){I a=I(d)*S+z.h,b=I(d)*S+z.l;return{I(SS/a),I((SS+b-1)/b)};}
struct Node{std::array<int,3> go{{-1,-1,-1}};int fail=0;bool bad=false;};
struct Rev{int from;char digit;};
int main(int argc,char**argv){
 if(argc!=3)throw std::runtime_error("usage bansFile rounds");
 int rounds=std::stoi(argv[2]);if(rounds<1||rounds>200)throw std::runtime_error("round count");
 std::ifstream file(argv[1]);if(!file)throw std::runtime_error("ban file");
 std::set<std::string> bans;std::string w;int maxlen=0;
 while(file>>w){if(w.empty()||w.find_first_not_of("123")!=std::string::npos)throw std::runtime_error("bad ban");bans.insert(w);maxlen=std::max(maxlen,int(w.size()));}
 std::vector<Node> g(1);
 for(auto&s:bans){
  if(!bans.count(std::string(s.rbegin(),s.rend())))throw std::runtime_error("reflection");
  int i=0;for(char c:s){int d=c-'1';if(g[i].go[d]<0){g[i].go[d]=g.size();g.emplace_back();}i=g[i].go[d];}g[i].bad=true;
 }
 std::queue<int> q;for(int d=0;d<3;d++){int j=g[0].go[d];if(j<0)g[0].go[d]=0;else q.push(j);}
 while(!q.empty()){
  int i=q.front();q.pop();g[i].bad=g[i].bad||g[g[i].fail].bad;
  for(int d=0;d<3;d++){int j=g[i].go[d];if(j<0)g[i].go[d]=g[g[i].fail].go[d];else{g[j].fail=g[g[i].fail].go[d];q.push(j);}}
 }
 int N=g.size();std::vector<char> live(N,false);
 live[0]=true;q.push(0);std::size_t reachable=0;
 while(!q.empty()){int i=q.front();q.pop();++reachable;for(int j:g[i].go)if(!g[j].bad&&!live[j]){live[j]=true;q.push(j);}}
 std::vector<std::vector<Rev>> pred(N);std::vector<int> in(N),out(N);
 for(int i=0;i<N;i++)if(live[i])for(int d=0;d<3;d++){int j=g[i].go[d];if(live[j]){pred[j].push_back({i,char(d+1)});++in[j];++out[i];}}
 for(int i=0;i<N;i++)if(live[i]&&(!in[i]||!out[i]))q.push(i);
 while(!q.empty()){
  int i=q.front();q.pop();if(!live[i])continue;live[i]=false;
  for(int j:g[i].go)if(live[j]){if(!--in[j])q.push(j);}
  for(auto e:pred[i])if(live[e.from]){if(!--out[e.from])q.push(e.from);}
 }
 std::vector<int> ids;ids.reserve(reachable);std::uint64_t edges=0;
 for(int i=0;i<N;i++)if(live[i]){ids.push_back(i);for(int j:g[i].go)edges+=live[j];}
 if(ids.empty())throw std::runtime_error("empty");
 int hub=0;for(int k=0;k<=maxlen;k++)hub=g[hub].go[1];
 if(!live[hub]||g[hub].go[1]!=hub)throw std::runtime_error("no all-2 hub");
 auto bfs=[&](bool back){
  std::vector<int>d(N,-1);d[hub]=0;q.push(hub);int m=0,n=0;
  while(!q.empty()){
   int i=q.front();q.pop();++n;m=std::max(m,d[i]);
   auto push=[&](int j){if(live[j]&&d[j]<0){d[j]=d[i]+1;q.push(j);}};
   if(back){for(auto e:pred[i])push(e.from);}
   else for(int j:g[i].go)push(j);
  }
  return std::pair<int,int>{n,m};
 };
 auto [from,mfrom]=bfs(false);auto [to,mto]=bfs(true);
 // All-2-extendible states, by deleting those whose 2 successor was deleted.
 std::vector<char> safe=live;
 for(int i:ids)if(!safe[g[i].go[1]]){safe[i]=false;q.push(i);}
 while(!q.empty()){int i=q.front();q.pop();for(auto e:pred[i])if(e.digit==2&&safe[e.from]){safe[e.from]=false;q.push(e.from);}}
 std::vector<int> pad(N,-1);int nsafe=0,npad=0,mpad=0;
 for(int i:ids)if(safe[i]){++nsafe;pad[i]=0;q.push(i);}
 while(!q.empty()){int i=q.front();q.pop();++npad;mpad=std::max(mpad,pad[i]);for(auto e:pred[i])if(live[e.from]&&pad[e.from]<0){pad[e.from]=pad[i]+1;q.push(e.from);}}
 // Need only UPPER cap. Compute both lower/upper ext hulls with
 // integer outward reciprocal DP on forward/backward graph.
 std::vector<B> f(N,INITIAL),p(N,INITIAL),nf=f,np=p;
 for(int k=0;k<rounds;k++){
  for(int i:ids){
   B a{S,0},b{S,0};
   for(int d=0;d<3;d++){int j=g[i].go[d];if(live[j]){auto z=cf(f[j],d+1);a.l=std::min(a.l,z.l);a.h=std::max(a.h,z.h);}}
   for(auto e:pred[i])if(live[e.from]){auto z=cf(p[e.from],e.digit);b.l=std::min(b.l,z.l);b.h=std::max(b.h,z.h);}
   nf[i]=a;np[i]=b;
  }
  f.swap(nf);p.swap(np);
 }
 I cap=2*S+2*INITIAL.h;int maxi=-1,maxj=-1;std::uint64_t c3=0;
 for(int i:ids){int j=g[i].go[2];if(live[j]){++c3;I z=3*S+p[i].h+f[j].h;if(z>cap){cap=z;maxi=i;maxj=j;}}}
 std::cout<<"{\"ban_count\":"<<bans.size()<<",\"max_ban_length\":"<<maxlen<<",\"states\":"<<N<<",\"reachable\":"<<reachable<<",\"bi_infinite\":"<<ids.size()<<",\"edges\":"<<edges<<",\"central3_edges\":"<<c3<<",\"from_hub\":"<<from<<",\"to_hub\":"<<to<<",\"max_from\":"<<mfrom<<",\"max_to\":"<<mto<<",\"safe2\":"<<nsafe<<",\"pad_reached\":"<<npad<<",\"max_pad\":"<<mpad<<",\"scale\":"<<S<<",\"rounds\":"<<rounds<<",\"cap_grid\":"<<cap<<",\"max_edge\":["<<maxi<<","<<maxj<<"]}\n";
}
