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
 deque<int> q;
 auto enqueue=[&](int k){if(blocks[k].live&&!blocks[k].queued){blocks[k].queued=true;q.push_back(k);}};
 for(int k=0;k<n;k++)for(auto z:blocks[k].deps)if(!contains(proved[z.row],band(z.l,z.h))){enqueue(k);break;}
 long long start=q.size(),removed=0;
 while(!q.empty()){
  int k=q.front();q.pop_front();auto &b=blocks[k];if(!b.live)continue;b.live=false;removed++;
  M gone{};for(auto t:b.target)set(gone,band(t.l,t.h));del(proved[b.row],gone);
  for(int i:reverse[b.row])if(blocks[i].live&&!blocks[i].queued)for(auto z:blocks[i].deps)if(z.row==b.row&&overlaps(gone,band(z.l,z.h))){enqueue(i);break;}
 }
 long long core=0,core_rows=0;for(const auto &m:proved){core+=count(m);core_rows+=count(m)>0;}
 cout<<"{\"states\":"<<N<<",\"width\":"<<W<<",\"grid\":"<<D<<",\"shape\":"<<S<<",\"depth\":"<<depth<<",\"blocks\":"<<n<<",\"donor_runs\":"<<depall<<",\"proved_rows\":"<<pr<<",\"proved_atoms\":"<<pc<<",\"demanded_rows\":"<<dr<<",\"demanded_atoms\":"<<dc<<",\"missing_rows\":"<<mr<<",\"missing_atoms\":"<<missing<<",\"initial_bad_blocks\":"<<start<<",\"removed_blocks\":"<<removed<<",\"core_rows\":"<<core_rows<<",\"core_atoms\":"<<core<<"}"<<endl;
 if(argc==3&&core){ofstream o(argv[2]);for(auto m:proved){int i=0;while(i<D){while(i<D&&!(m[i/64]>>(i%64)&1))i++;int a=i;while(i<D&&(m[i/64]>>(i%64)&1))i++;if(a<i)o<<a<<" "<<i<<" ";}o<<"\n";}}
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
