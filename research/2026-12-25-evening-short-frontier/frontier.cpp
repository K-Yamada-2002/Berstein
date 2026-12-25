// Diagnostic: greatest closed block subset of the captured dependencies.
// It certifies no local inequalities; independently replay any nonempty core.
#include <iostream>
#include <fstream>
#include <vector>
#include <array>
#include <deque>
#include <cstdint>
#include <algorithm>
#include <stdexcept>
using namespace std;
using M=array<uint64_t,4>;
struct Band{int l,h;}; struct Dep{int row,l,h;};
struct B{int row;vector<Band> target;vector<Dep> deps;bool live=true,queued=false;};
M band(int l,int h){M x{};for(int i=l;i<h;){int k=i/64,u=min(h,(k+1)*64);int len=u-i;uint64_t b=len==64?~0ULL:((1ULL<<len)-1);x[k]|=b<<(i%64);i=u;}return x;}
void set(M &x,const M &a){for(int k=0;k<4;k++)x[k]|=a[k];}
bool contains(const M&x,const M&a){for(int k=0;k<4;k++)if(a[k]&~x[k])return false;return true;}
bool overlaps(const M&x,const M&a){for(int k=0;k<4;k++)if(a[k]&x[k])return true;return false;}
void del(M&x,const M&a){for(int k=0;k<4;k++)x[k]&=~a[k];}
long long count(const M&x){long long a=0;for(auto b:x)a+=__builtin_popcountll(b);return a;}
void check(bool a,const char*s){if(!a)throw runtime_error(s);}
int main(int argc,char**argv)try{
 check(argc==2||argc==3,"checkpoint [output-core-rows]");ifstream f(argv[1],ios::binary);
 auto get=[&](){uint32_t v;f.read((char*)&v,4);check(bool(f),"short");return int(v);};
 check(get()==0x48475a31,"magic");int N=get(),W=get(),D=get(),S=get(),depth=get(),n=get(),rows=2*N*N*W;
 check(0<D&&D<=256&&n>=0,"dimensions");vector<B> blocks(n);vector<M> proved(rows),demand(rows);
 vector<vector<int>> reverse(rows);
 int depall=0;
 for(int k=0;k<n;k++){
  auto &b=blocks[k];b.row=get();int nt=get(),nd=get();check(0<=b.row&&b.row<rows&&0<nt&&nt<=D&&nd>=0,"block");
  for(int t=0;t<nt;t++){int l=get(),h=get();check(0<=l&&l<h&&h<=D,"target");auto a=band(l,h);check(!overlaps(proved[b.row],a),"overlap");set(proved[b.row],a);b.target.push_back({l,h});}
  int prev=-1;for(int t=0;t<nd;t++){int r=get(),l=get(),h=get();check(0<=r&&r<rows&&0<=l&&l<h&&h<=D,"donor");b.deps.push_back({r,l,h});set(demand[r],band(l,h));if(prev!=r)reverse[r].push_back(k);prev=r;depall++;}
 }
 check(f.peek()==EOF,"trailing");
 long long pc=0,dc=0,missing=0,pr=0,dr=0,mr=0;
 for(int i=0;i<rows;i++){pc+=count(proved[i]);dc+=count(demand[i]);pr+=count(proved[i])>0;dr+=count(demand[i])>0;auto a=demand[i];del(a,proved[i]);missing+=count(a);mr+=count(a)>0;}

 vector<long long> bygroup(2*N*N),bybin(W);
 vector<pair<long long,int>> top;
 for(int i=0;i<rows;i++){
   auto a=demand[i];del(a,proved[i]);long long n=count(a);if(!n)continue;
   bygroup[i/W]+=n;bybin[i%W]+=n;
   top.push_back({n,i});
 }
 sort(top.rbegin(),top.rend());
 cout<<"{\"proved_atoms\":"<<pc<<",\"missing_atoms\":"<<missing<<",\"top_rows\":[";
 for(int k=0;k<min(20,int(top.size()));k++){int i=top[k].second;auto a=demand[i];del(a,proved[i]);if(k)cout<<",";cout<<"["<<i<<","<<top[k].first;int j=0;while(j<D){while(j<D&&!(a[j/64]>>(j%64)&1))j++;int l=j;while(j<D&&(a[j/64]>>(j%64)&1))j++;if(l<j)cout<<",["<<l<<","<<j<<"]";}cout<<"]";}
 vector<pair<long long,int>> g,b;for(int i=0;i<int(bygroup.size());i++)g.push_back({bygroup[i],i});for(int i=0;i<W;i++)b.push_back({bybin[i],i});sort(g.rbegin(),g.rend());sort(b.rbegin(),b.rend());
 cout<<"],\"top_groups\":[";for(int k=0;k<10;k++){if(k)cout<<",";int i=g[k].second;cout<<"["<<i/2/N<<","<<i/2%N<<","<<i%2<<","<<g[k].first<<"]";}
 cout<<"],\"top_bins\":[";for(int k=0;k<10;k++){if(k)cout<<",";cout<<"["<<b[k].second-W<<","<<b[k].first<<"]";}cout<<"]}"<<endl;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
