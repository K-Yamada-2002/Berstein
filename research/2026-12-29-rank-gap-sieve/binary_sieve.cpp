#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <climits>
#include <iostream>
#include <fstream>
#include <queue>
#include <set>
#include <string>
#include <vector>
using namespace std;
using I=__int128_t;
using U=uint64_t;
const U Q=1000000000000000000ULL;
const I QQ=I(Q)*Q;
struct Node{array<int,3> to;int f=0;bool bad=false;Node(){to.fill(-1);}};
struct Edge{int d,v;};
using Graph=vector<vector<Edge>>;
struct Bounds{U lo,hi;};
Bounds bounds(const string&w,int k){
 U l=Q/4,h=4*Q/5;
 for(int i=k-1;i>=0;--i){I a=I(w[i]-'0')*Q;U n=QQ/(a+h),m=(QQ+a+l-1)/(a+l);l=n;h=m;}
 return {l,h};
}
bool cf_less(const string&a,const string&b){
 for(size_t i=0;i<a.size();++i)if(a[i]!=b[i])return (i&1)?a[i]<b[i]:a[i]>b[i];
 return false;
}
pair<Graph,Graph> build(const set<string>&B){
 vector<Node> tr(1);
 for(auto&w:B){int v=0;for(char a:w){int d=a-'1';if(tr[v].to[d]<0){tr[v].to[d]=tr.size();tr.emplace_back();}v=tr[v].to[d];}tr[v].bad=true;}
 queue<int> q;for(int d=0;d<3;d++)if(tr[0].to[d]<0)tr[0].to[d]=0;else q.push(tr[0].to[d]);
 while(!q.empty()){int v=q.front();q.pop();tr[v].bad|=tr[tr[v].f].bad;for(int d=0;d<3;d++){int u=tr[v].to[d];if(u<0)tr[v].to[d]=tr[tr[v].f].to[d];else{tr[u].f=tr[tr[v].f].to[d];q.push(u);}}}
 int n=tr.size();Graph G(n),R(n);vector<int>in(n),out(n);vector<bool>alive(n);
 for(int i=0;i<n;i++)if(!tr[i].bad){alive[i]=true;for(int d=0;d<3;d++){int j=tr[i].to[d];if(!tr[j].bad){G[i].push_back({d+1,j});R[j].push_back({d+1,i});out[i]++;in[j]++;}}}
 for(int i=0;i<n;i++)if(alive[i]&&(!in[i]||!out[i]))q.push(i);
 while(!q.empty()){int i=q.front();q.pop();if(!alive[i])continue;alive[i]=false;
  for(auto e:G[i])if(alive[e.v]&&!--in[e.v])q.push(e.v);
  for(auto e:R[i])if(alive[e.v]&&!--out[e.v])q.push(e.v);
 }
 vector<int> id(n,-1);int m=0;for(int i=0;i<n;i++)if(alive[i])id[i]=m++;
 Graph A(m),Z(m);for(int i=0;i<n;i++)if(alive[i])for(auto e:G[i])if(alive[e.v]){A[id[i]].push_back({e.d,id[e.v]});Z[id[e.v]].push_back({e.d,id[i]});}
 return {move(A),move(Z)};
}
struct PathDictionary {
 vector<int> rank,prev_size;
 vector<vector<int>> keys;
 int N;vector<Bounds> final_bounds;
 string word(int r) const{
  string w;w.reserve(N);
  for(int j=N-1;j>=0;j--){
   int K=prev_size[j],key=keys[j][r];
   w+=char('0'+3-key/K);r=K-1-key%K;
  }
  return w;
 }
};
PathDictionary maxima(const Graph&G,int N){
 int n=G.size(),K=1;vector<int>L(n),H(n),nl(n),nh(n);
 PathDictionary P;P.N=N;vector<Bounds> B{{Q/4,4*Q/5}};
 for(int k=0;k<N;k++){
  assert(K<=INT32_MAX/3);
  vector<int> used(3*K,-1);
  for(int i=0;i<n;i++){
   assert(!G[i].empty());int a=3*K,b=-1;
   for(auto e:G[i]){
    int base=(3-e.d)*K+K-1;
    a=min(a,base-H[e.v]);b=max(b,base-L[e.v]);
   }
   nl[i]=a;nh[i]=b;used[a]=used[b]=0;
  }
  vector<int> keys;P.prev_size.push_back(K);
  for(int i=0;i<3*K;i++)if(used[i]>=0){used[i]=keys.size();keys.push_back(i);}
  for(int i=0;i<n;i++){L[i]=used[nl[i]];H[i]=used[nh[i]];}
  vector<Bounds> NB;NB.reserve(keys.size());
  for(int key:keys){int d=3-key/K,r=K-1-key%K;I a=I(d)*Q;NB.push_back({U(QQ/(a+B[r].hi)),U((QQ+a+B[r].lo-1)/(a+B[r].lo))});}
  B.swap(NB);K=keys.size();P.keys.push_back(move(keys));
 }
 P.rank=move(H);P.final_bounds=move(B);return P;
}
int main(int argc,char**argv){
 assert(argc==4||argc==5);string t=argv[1];int N=stoi(argv[2]),cap=stoi(argv[3]);assert(N>0&&N<=200);
 auto dot=t.find('.');U T=0;for(char c:t)if(c!='.')T=T*10+(c-'0');
 int places=dot==string::npos?0:t.size()-dot-1;assert(places<=18);
 while(places++<18)T*=10;
 assert(4*Q<T&&T<4*Q+2*Q/5);
 set<string>B;U next=4*Q+2*Q/5;
 if(argc==5){
  ifstream f(argv[4]);assert(f);string w;int tried=0;
  while(f>>w){tried++;assert(!w.empty()&&w.find_first_not_of("123")==string::npos);
   U z=0;for(int i=0;i<(int)w.size();i++)if(w[i]=='3'){
    auto a=w.substr(0,i),b=w.substr(i+1);reverse(a.begin(),a.end());
    z=max(z,3*Q+bounds(a,a.size()).lo+bounds(b,b.size()).lo);
   }
   if(z>T){B.insert(w);next=min(next,z);reverse(w.begin(),w.end());B.insert(w);}
  }
  cerr<<"seed inspected "<<tried<<" retained "<<B.size()<<" next_bound "<<next<<"\n";
 }
 for(int k=0;k<=cap;k++){
  auto [G,R]=build(B);auto l=maxima(R,N),r=maxima(G,N);
  auto &lb=l.final_bounds,&rb=r.final_bounds;
  U L=0,H=0;set<string>nb;U local=next;int edgecount=0,ambiguous=0;
  for(int s=0;s<(int)G.size();s++)for(auto e:G[s]){
   edgecount++;if(e.d!=3)continue;
   U a=3*Q+lb[l.rank[s]].lo+rb[r.rank[e.v]].lo,b=3*Q+lb[l.rank[s]].hi+rb[r.rank[e.v]].hi;
   L=max(L,a);H=max(H,b);if(a<=T){ambiguous+=b>=T;continue;}
   auto x=l.word(l.rank[s]),y=r.word(r.rank[e.v]);int i=0,j=0;
   auto h=[&](int i,int j){return 3*Q+bounds(x,i).lo+bounds(y,j).lo;};
   auto first=[&](int high,auto pass){int low=0;assert(pass(high));while(low<high){int mid=low+(high-low)/2;if(pass(mid))high=mid;else low=mid+1;}return low;};
   int len=first(2*N,[&](int k){return h((k+1)/2,k/2)>T;});
   i=(len+1)/2;j=len/2;
   i=first(i,[&](int k){return h(k,j)>T;});
   j=first(j,[&](int k){return h(i,k)>T;});
   U z=h(i,j);assert(z>T);local=min(local,z);
   string w=x.substr(0,i);reverse(w.begin(),w.end());w+='3';w+=y.substr(0,j);assert(!B.count(w));nb.insert(w);
   reverse(w.begin(),w.end());assert(!B.count(w));nb.insert(w);
  }
  cerr<<"round "<<k<<" bans "<<B.size()<<" states "<<G.size()<<" edges "<<edgecount<<" next "<<nb.size()<<" ambig "<<ambiguous<<" peaklo "<<L<<" peakhi "<<H<<"\n";
  if(nb.empty()||k==cap){
   string status=nb.empty()&&H<T&&T<next?"gap_M":"unknown";
   cout<<"{\"point\":\""<<t<<"\",\"status\":\""<<status<<"\",\"bans\":"<<B.size()<<",\"states\":"<<G.size()<<",\"peaklo\":\""<<L<<"/"<<Q<<"\",\"peakhi\":\""<<H<<"/"<<Q<<"\",\"next_bound\":\""<<next<<"/"<<Q<<"\",\"banned_words\":[";
   bool first=true;for(auto&w:B){if(!first)cout<<",";first=false;cout<<"\""<<w<<"\"";}cout<<"]}\n";
   return 0;
  }
  B.insert(nb.begin(),nb.end());next=local;
 }
}
