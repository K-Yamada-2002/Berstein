// Standalone independent replay: direct GMP-rational finite CF endpoints;
// evaluate the normalized fractional-linear map monotonically in x,m,M.
// Check all candidate atoms against exact sampled parameter boxes. No include
// from the search implementation; no use of its traversal, width or shape code.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <functional>
#include <gmpxx.h>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <vector>
#include <chrono>
#include <map>
#include <set>
using namespace std;
using I=int64_t;using W=__int128;
struct Range{I l,h;};
void chk(bool b,const char* s){if(!b)throw runtime_error(s);}
int N,B,D,T;I Q;
struct State{array<int,3> e;I lo,hi,m0,m1,M0,M1;};
vector<State> states;vector<I> cuts;
using Axis=array<vector<Range>,3>;
vector<Axis> axis;vector<array<I,3>> shape_samples;
I scale(mpq_class t,bool up){
 t*=Q;
 mpz_class z; if(up)z=(t.get_num()+t.get_den()-1)/t.get_den(); else z=t.get_num()/t.get_den();
 chk(z.fits_slong_p(),"endpoint overflow");
 return z.get_si();
}
mpq_class R(I v){return mpq_class(v,Q);}
mpq_class normal(const mpq_class& x,const mpq_class& m,const mpq_class&M,const mpq_class&r) {
 return (x-m)/(M-m)*(1+r*M)/(1+r*x);
}
void read_graph(const char* path,int depth){
 ifstream f(path);f>>N>>B>>D>>T>>Q;chk(bool(f)&&Q==(1LL<<40),"graph header");
 states.resize(N);cuts.resize(B*T+1);
 for(auto&s:states){for(int& e:s.e){f>>e;chk(-1<=e&&e<N,"state index");}f>>s.lo>>s.hi>>s.m0>>s.m1>>s.M0>>s.M1;chk(bool(f)&&s.lo<=s.hi&&0<s.m0&&s.m0<=s.m1&&s.m1<s.M0&&s.M0<=s.M1&&s.M1<Q,"state bounds");}
 for(auto &x:cuts)f>>x;
 chk(bool(f)&&cuts.back()==Q&&is_sorted(cuts.begin(),cuts.end()),"ratio cuts");
 shape_samples.resize(N);
 for(int i=0;i<N;i++)for(int q=0;q<3;q++)shape_samples[i][q]=states[i].lo+(states[i].hi-states[i].lo)*q/2;
 if(const char* path=getenv("SAMPLE_SUPPORT")){
  ifstream mask(path);int n,K;mask>>n>>K;chk(bool(mask)&&n==N&&K>0,"shape mask");
  for(int i=0;i<N;i++){
   string bits;mask>>bits;chk((int)bits.size()==K,"shape mask length");vector<int> active;
   for(int k=0;k<K;k++)if(bits[k]=='1')active.push_back(k);chk(!active.empty(),"empty support");
   auto v=[&](int k){return states[i].lo+(states[i].hi-states[i].lo)*k/K;};
   int med=active[active.size()/2];shape_samples[i]={v(active.front()),(v(med)+v(med+1))/2,v(active.back()+1)};
  }
 }
 // We deliberately use only ordinary legal successors; extra restriction
 // labels do not add possibilities to the full language represented by edges.
 axis.resize(N);
 for(int i=0;i<N;i++){
  auto s=states[i];
  vector<pair<mpq_class,mpq_class>> physical;
  vector<int> word;
  function<void(int,int)> walk=[&](int j,int d){
   if(d==depth){
     mpq_class l=R(states[j].m0),h=R(states[j].M1);
     for(int a=(int)word.size()-1;a>=0;a--){
       mpq_class L=1/(word[a]+h),H=1/(word[a]+l);l=L;h=H;
     }
     physical.emplace_back(l,h);return;
   }
   for(int a=0;a<3;a++)if(states[j].e[a]>=0){
     word.push_back(a+1);walk(states[j].e[a],d+1);word.pop_back();
   }
  };walk(i,0);chk(!physical.empty(),"empty language");
  for(int q=0;q<3;q++){
   auto r=R(shape_samples[i][q]);
   for(auto const& [l,h]:physical){
    // x increasing; both hull extremizers decreasing independently.
    mpq_class m=normal(l,R(s.m1),R(s.M1),r),M=normal(h,R(s.m0),R(s.M0),r);
    if(m<0)m=0;if(M>1)M=1;
    chk(0<=m&&m<=M&&M<=1,"normalized interval");
    axis[i][q].push_back({scale(m,false),scale(M,true)});
   }
  }
 }
}
int main(int argc,char**argv)try{
 chk(argc==5,"usage chart deletions depth samples");int depth=stoi(argv[3]),samples=stoi(argv[4]);chk(depth>=1&&depth<=5&&samples>=1&&samples<=10,"parameters");
 read_graph(argv[1],depth);
 ifstream f(argv[2]);map<int,set<int>> target;int r,a;while(f>>r>>a){chk(0<=r&&r<2*N*N*B&&0<=a&&a<D,"deletion");target[r].insert(a);}chk(f.eof(),"deletions");
 vector<pair<int,int>> xy={{1,1},{0,0},{2,2},{0,2},{2,0}};
 long long tested=0,excluded=0,comparisons=0;
 auto start=chrono::steady_clock::now();
 for(auto &[id,atoms]:target){
  int g=id/B,k=id%B,i=g/2/N,j=g/2%N,sign=g%2;
  auto unresolved=atoms;
  tested+=atoms.size();
  for(int s=0;s<samples&&!unresolved.empty();s++){
   auto [a,b]=xy[s/2];I lam=cuts[(k+s%2)*T],den=Q+lam;
   vector<Range> v;
   for(auto x:axis[i][a])for(auto y:axis[j][b]){
    if(sign)y={Q-y.h,Q-y.l};
    I l=I((W(Q)*x.l+W(lam)*y.l)/den),h=I((W(Q)*x.h+W(lam)*y.h+den-1)/den);
    v.push_back({l,h});comparisons++;
   }
   sort(v.begin(),v.end(),[](Range x,Range y){return x.l<y.l;});
   vector<Range> U;
   for(auto x:v){if(U.empty()||x.l>U.back().h)U.push_back(x);else U.back().h=max(U.back().h,x.h);}
   vector<int>hit;
   for(int z:unresolved){
    I lo=I(z)*Q,hi=I(z+1)*Q,front=lo,best=0,bl=lo,bh=lo;
    for(auto x:U){I l=I(D)*x.l,h=I(D)*x.h;if(h<=front)continue;if(l>=hi)break;
     I ll=min(l,hi);if(ll>front&&ll-front>best){best=ll-front;bl=front;bh=ll;}
     front=max(front,min(h,hi));
    }
    if(front<hi&&hi-front>best){best=hi-front;bl=front;bh=hi;}
    if(best){
     cout<<R"({"row":)"<<id<<R"(,"atom":)"<<z<<R"(,"depth":)"<<depth<<R"(,"sample":)"<<s<<R"(,"gap":[)"<<bl<<","<<bh<<R"(],"scale":)"<<I(D)*Q<<R"(,"shape":[)"<<shape_samples[i][a]<<","<<shape_samples[j][b]<<"]}"<<endl;
     hit.push_back(z);excluded++;
    }
   }
   for(int t:hit)unresolved.erase(t);
  }
 }
 cerr<<R"({"rows":)"<<target.size()<<R"(,"tested":)"<<tested<<R"(,"excluded":)"<<excluded<<R"(,"comparisons":)"<<comparisons<<R"(,"seconds":)"<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<"}"<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
