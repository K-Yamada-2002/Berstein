// Independent exact suffix automaton and dyadic extremum/return audit.
// No Aho failure-link construction; longest suffix in a verified
// substring-minimal list of prefixes or complete bans. CSR predecessor
// storage and separate forward/backward infinite-path trim.
#include <iostream>
#include <fstream>
#include <vector>
#include <array>
#include <string>
#include <string_view>
#include <unordered_set>
#include <unordered_map>
#include <deque>
#include <cstdint>
#include <algorithm>
#include <stdexcept>
using I=std::int64_t;using W=__int128_t;
constexpr I Q=I(1)<<60;constexpr W QQ=W(Q)*Q;
struct B{I l,h;};constexpr B init{Q/4,I((W(4)*Q+4)/5)};
B apply(B p,int d){I a=I(d)*Q+p.h,b=I(d)*Q+p.l;return{I(QQ/a),I((QQ+b-1)/b)};}
int main(int argc,char**argv){
 if(argc!=2)throw std::runtime_error("usage: bans");std::ifstream in(argv[1]);if(!in)throw std::runtime_error("file");
 std::vector<std::string> ban;std::string w;int length=0;
 while(in>>w){if(w.empty()||w.find_first_not_of("123")!=std::string::npos)throw std::runtime_error("word");ban.push_back(w);length=std::max(length,int(w.size()));}
 std::unordered_set<std::string_view> forbidden;for(auto&s:ban)forbidden.insert(s);
 if(forbidden.size()!=ban.size())throw std::runtime_error("duplicate");
 std::unordered_set<std::string> prefixes;
 prefixes.insert("");
 for(auto&s:ban){
  if(!forbidden.count(std::string(s.rbegin(),s.rend())))throw std::runtime_error("reflection");
  std::string_view z=s;
  // Substring-minimality makes longest-suffix lookup exact even when
  // a forbidden suffix is shorter than some possible candidate prefix.
  for(unsigned i=0;i<s.size();i++)for(unsigned n=1;n<=s.size()-i;n++)
   if(n<s.size()&&forbidden.count(z.substr(i,n)))throw std::runtime_error("nonminimal");
  for(unsigned i=1;i<s.size();i++)prefixes.insert(s.substr(0,i));
 }
 std::vector<std::string> names;names.reserve(prefixes.size());
 for(auto&s:prefixes)names.push_back(s);
 prefixes.clear();prefixes.rehash(0);
 std::sort(names.begin(),names.end());
 int N=names.size();std::unordered_map<std::string_view,int> id;id.reserve(N);
 for(int i=0;i<N;i++)id.emplace(names[i],i);
 if(names.front()!="")throw std::runtime_error("root");
 std::vector<std::array<int,3>> E(N);
 for(int i=0;i<N;i++)for(int d=0;d<3;d++){
  std::string s=names[i]+char('1'+d);std::string_view v=s;int j=-2;
  for(unsigned k=0;k<=s.size();k++){
   auto suf=v.substr(k);
   if(forbidden.count(suf)){j=-1;break;}
   auto it=id.find(suf);if(it!=id.end()){j=it->second;break;}
  }
  if(j<-1)throw std::runtime_error("suffix");E[i][d]=j;
 }
 std::deque<int> q{0};std::vector<char> live(N,false);live[0]=true;int reach=0;
 while(!q.empty()){
  int i=q.front();q.pop_front();++reach;
  for(int j:E[i])if(j>=0&&!live[j]){live[j]=true;q.push_back(j);}
 }
 std::vector<int> deg(N),offset(N+1);
 for(int i=0;i<N;i++)if(live[i])for(int j:E[i])if(j>=0){++deg[i];++offset[j+1];}
 for(int i=0;i<N;i++)offset[i+1]+=offset[i];
 std::vector<int> from(offset[N]),write=offset;std::vector<char> digit(offset[N]);
 for(int i=0;i<N;i++)if(live[i])for(int d=0;d<3;d++){int j=E[i][d];if(j>=0){int k=write[j]++;from[k]=i;digit[k]=d+1;}}
 // First trim states unable to continue forever to the right.
 for(int i=0;i<N;i++)if(live[i]&&!deg[i]){live[i]=false;q.push_back(i);}
 while(!q.empty()){int j=q.front();q.pop_front();for(int k=offset[j];k<offset[j+1];k++){int i=from[k];if(live[i]&&!--deg[i]){live[i]=false;q.push_back(i);}}}
 // Then trim states without an infinite allowed past, using indegree
 // computed in the forward-live graph. Removing sources cannot
 // destroy another forward path, since no live vertex entered them.
 std::fill(deg.begin(),deg.end(),0);
 for(int i=0;i<N;i++)if(live[i])for(int j:E[i])if(j>=0&&live[j])++deg[j];
 for(int i=0;i<N;i++)if(live[i]&&!deg[i]){live[i]=false;q.push_back(i);}
 while(!q.empty()){int i=q.front();q.pop_front();for(int j:E[i])if(j>=0&&live[j]&&!--deg[j]){live[j]=false;q.push_back(j);}}
 std::vector<int> V;std::uint64_t ne=0,n3=0;
 for(int i=0;i<N;i++)if(live[i]){
  V.push_back(i);for(int d=0;d<3;d++)if(E[i][d]>=0&&live[E[i][d]]){++ne;if(d==2)++n3;}
 }
 if(V.empty())throw std::runtime_error("empty");
 int h=0;for(int k=0;k<=length;k++){h=E[h][1];if(h<0)throw std::runtime_error("all2");}
 if(!live[h]||E[h][1]!=h)throw std::runtime_error("hub");
 auto distances=[&](bool reverse,bool twoOnly,const std::vector<int>&seeds){
  std::vector<int>d(N,-1);for(int i:seeds){d[i]=0;q.push_back(i);}
  while(!q.empty()){
   int i=q.front();q.pop_front();
   auto push=[&](int j){if(j>=0&&live[j]&&d[j]<0){d[j]=d[i]+1;q.push_back(j);}};
   if(reverse){for(int k=offset[i];k<offset[i+1];k++)if(!twoOnly||digit[k]==2)push(from[k]);}
   else for(int k=0;k<3;k++)if(!twoOnly||k==1)push(E[i][k]);
  }
  return d;
 };
 auto fw=distances(false,false,{h}),bk=distances(true,false,{h}),twos=distances(true,true,{h});
 int nfw=0,nbk=0,mfw=0,mbk=0;std::vector<int>safe;
 for(int i:V){if(fw[i]>=0){++nfw;mfw=std::max(mfw,fw[i]);}if(bk[i]>=0){++nbk;mbk=std::max(mbk,bk[i]);}if(twos[i]>=0)safe.push_back(i);}
 auto pad=distances(true,false,safe);int npad=0,mpad=0;
 for(int i:V)if(pad[i]>=0){++npad;mpad=std::max(mpad,pad[i]);}
 // Dyadic recurrence at different scale; iterate exactly 96 rounds.
 std::vector<B>f(N,init),r(N,init),nf(N,init),nr(N,init);
 for(int n=0;n<96;n++){
  for(int i:V){
   B a{Q,0},b{Q,0};
   for(int d=0;d<3;d++){int j=E[i][d];if(j<0||!live[j])continue;auto z=apply(f[j],d+1);a.l=std::min(a.l,z.l);a.h=std::max(a.h,z.h);}
   for(int k=offset[i];k<offset[i+1];k++)if(live[from[k]]){auto z=apply(r[from[k]],digit[k]);b.l=std::min(b.l,z.l);b.h=std::max(b.h,z.h);}
   nf[i]=a;nr[i]=b;
  }
  f.swap(nf);r.swap(nr);
 }
 I cap=2*Q+2*init.h;
 for(int i:V){int j=E[i][2];if(j>=0&&live[j])cap=std::max(cap,3*Q+r[i].h+f[j].h);}
 std::cout<<"{\"bans\":"<<ban.size()<<",\"proper_prefix_states\":"<<N<<",\"reachable\":"<<reach<<",\"bi_infinite\":"<<V.size()<<",\"edges\":"<<ne<<",\"central3_edges\":"<<n3<<",\"from_hub\":"<<nfw<<",\"to_hub\":"<<nbk<<",\"max_from\":"<<mfw<<",\"max_to\":"<<mbk<<",\"safe2\":"<<safe.size()<<",\"pad_reached\":"<<npad<<",\"max_pad\":"<<mpad<<",\"scale\":"<<Q<<",\"rounds\":96,\"cap_grid\":"<<cap<<"}\n";
}
