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
using namespace std;
using I=int64_t;using W=__int128;
struct Range{I l,h;};
void chk(bool b,const char* s){if(!b)throw runtime_error(s);}
int N,B,D,T;I Q;
struct State{array<int,3> e;I lo,hi,m0,m1,M0,M1;};
vector<State> states;vector<I> cuts;
using Axis=array<vector<Range>,3>;
vector<Axis> axis;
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
   auto r=R(s.lo+(s.hi-s.lo)*q/2);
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
vector<unsigned char> row(istream&f){
 string line;chk(bool(getline(f,line)),"short mask");istringstream ss(line);
 vector<unsigned char> bits(D);int a,b,prev=-1;
 while(!(ss>>ws).eof()){ss>>a>>b;chk(bool(ss)&&prev<a&&a>=0&&a<b&&b<=D,"bad mask row");fill(bits.begin()+a,bits.begin()+b,1);prev=b;}
 return bits;
}
int main(int argc,char**argv)try{
 chk(argc==6,"usage chart original output-mask depth samples");int depth=stoi(argv[4]),samples=stoi(argv[5]);chk(depth>0&&samples>0&&samples<=10,"parameters");
 read_graph(argv[1],depth);
 ifstream orig(argv[2]),filtered(argv[3]);chk(bool(orig)&&bool(filtered),"mask paths");
 vector<pair<int,int>> xy={{1,1},{0,0},{2,2},{0,2},{2,0}};
 vector<Range> v;long long before=0,after=0,tight=0,rows=0,dif=0;
 auto start=chrono::steady_clock::now();
 vector<unsigned char> cover(D);
 for(int id=0;id<2*N*N*B;id++){
  auto old=row(orig),actual=row(filtered);bool relevant=false;
  for(int a=0;a<D;a++){chk(!actual[a]||old[a],"mask added atom");before+=old[a];after+=actual[a];relevant|=old[a];}
  if(!relevant)continue;rows++;
  int g=id/B,k=id%B,i=g/2/N,j=g/2%N,sign=g%2;
  // At each exact parameter sample, combine precomputed outward CF hulls,
  // then remove every atom not contained in the merged union. Scaling
  // coordinates by Q and multiplying by D avoids any grid rounding ambiguity.
  for(int s=0;s<samples;s++){
   auto [a,b]=xy[s/2];I lam=cuts[(k+s%2)*T];
   I denom=Q+lam;
   auto low=[&](I x,I y){return I((W(Q)*x+W(lam)*y)/denom);};
   auto high=[&](I x,I y){return I((W(Q)*x+W(lam)*y+denom-1)/denom);};
   v.clear();
   for(auto x:axis[i][a])for(auto y:axis[j][b]){
     if(sign)y={Q-y.h,Q-y.l};
     v.push_back({low(x.l,y.l),high(x.h,y.h)});
   }
   sort(v.begin(),v.end(),[](Range a,Range b){return a.l<b.l;});
   // Sweep components by expanding right extent; independently count each
   // enclosed height atom using exact cross-products against component ends.
   fill(cover.begin(),cover.end(),0);
   int atom=0;
   for(size_t t=0;t<v.size();){
     I l=v[t].l,h=v[t].h;t++;
     while(t<v.size()&&v[t].l<=h){h=max(h,v[t].h);t++;}
     while(atom<D&&W(atom)*Q<W(D)*l)atom++;
     while(atom<D&&W(atom+1)*Q<=W(D)*h)cover[atom++]=1;
   }
   for(int a=0;a<D;a++)old[a]&=cover[a];
  }
  for(int a=0;a<D;a++){if(old[a]&&!actual[a]){cerr<<"independent disagreement "<<id<<" "<<a<<endl;return 2;}tight+=old[a];dif+=actual[a]&&!old[a];}
 }
 chk(orig.peek()==EOF&&filtered.peek()==EOF,"mask long");
 cout<<"{\"rows\":"<<rows<<",\"original_atoms\":"<<before<<",\"reported_retained\":"<<after<<",\"independent_retained\":"<<tight<<",\"additional_independent_exclusions\":"<<dif<<",\"verified_exclusions\":"<<before-after<<",\"elapsed\":"<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<"}"<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
