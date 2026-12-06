// Exact fixed-point enclosure of conditioned CF sum cylinders.
// Mixed grammars are allowed on the two sides; all exclusions are relative.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
#include <utility>
#include <sstream>
#include <set>
#include <queue>
#include <cstdint>
using I=int64_t;using W=__int128_t;
const I U=I(1)<<44;
struct Box{I a,b;};
I down(W a,W b){assert(a>=0&&b>0);return a/b;}
I up(W a,W b){assert(a>=0&&b>0);return (a+b-1)/b;}
Box frac(I a,I b){return {down(W(U)*a,b),up(W(U)*a,b)};}
Box rhs(int d,Box v){return{down(W(U)*U,d*W(U)+v.b),up(W(U)*U,d*W(U)+v.a)};}
struct A {
 std::vector<std::string>bans,K;
 std::vector<std::array<int,4>> move;
 std::vector<Box> bounds;
 explicit A(std::string spec){
  std::stringstream ss(spec);std::string s;
  while(std::getline(ss,s,',')) if(!s.empty()) bans.push_back(s);
  std::set<std::string> X{""};for(const auto& b:bans)for(size_t i=1;i<b.size();i++)X.insert(b.substr(0,i));K.assign(X.begin(),X.end());
  move.resize(K.size());bounds.resize(K.size());
  for(size_t st=0;st<K.size();st++)for(int d=1;d<=3;d++){
   std::string w=K[st]+char('0'+d);int dst=-1;
   if(std::none_of(bans.begin(),bans.end(),[&](const std::string& q){return w.find(q)!=std::string::npos;})){
    size_t n=0;dst=0;
    for(size_t i=1;i<K.size();i++)if(w.size()>=K[i].size()&&K[i].size()>n&&w.substr(w.size()-K[i].size())==K[i]){
      n=K[i].size();dst=i;
    }
   }
   move[st][d]=dst;
  }
  std::vector<bool>live(K.size(),true);
  for(bool again=true;again;){
   again=false;
   for(size_t st=0;st<K.size();st++)if(live[st]){
    if(std::none_of(move[st].begin()+1,move[st].end(),[&](int j){return j>=0&&live[j];})){live[st]=false;again=true;}
   }
  }
  for(size_t st=0;st<K.size();st++)for(int d=1;d<=3;d++)if(move[st][d]>=0&&!live[move[st][d]])move[st][d]=-1;
  for(size_t st=0;st<K.size();st++)if(live[st]){
   Box result{};
   for(int side=0;side<2;side++){
    int now=st;std::vector<int> ds;
    for(int j=0;j<65;j++){
     bool high=(side^(j%2))==0; // low value prefers the larger first digit
     bool found=false;
     for(int d=1;d<=3;d++){
      int c=high?4-d:d;
      if(move[now][c]>=0){ds.push_back(c);now=move[now][c];found=true;break;}
     }
     assert(found);
    }
    Box v{frac(5,19).a,frac(19,24).b};
    for(auto it=ds.rbegin();it!=ds.rend();++it)v=rhs(*it,v);
    if(side==0)result.a=v.a;
    else result.b=v.b;
   }
   assert(result.a<result.b);bounds[st]=result;
  }
 }
};
struct M { I a,b,c,d; int s,depth; std::uint64_t w;};
M inc(const A& s,M m,int d){
 const auto j=s.move[m.s][d];assert(j>=0);
 return {m.b,m.a+d*m.b,m.d,m.c+d*m.d,j,m.depth+1,m.w*3+unsigned(d-1)};
}
M make(const A& s,std::string w){
 M m{1,0,0,1,0,0,0};
 for(char d:w)m=inc(s,m,d-'0');
 return m;
}
Box hull(const A& s,M m){
 auto z=s.bounds[m.s];
 auto n=[&](I x){return W(m.a)*x+W(m.b)*U;};
 auto d=[&](I x){return W(m.c)*x+W(m.d)*U;};
 I p=m.depth%2?z.b:z.a,q=m.depth%2?z.a:z.b;
 return {down(n(p)*U,d(p)),up(n(q)*U,d(q))};
}
int main(int argc,char**argv){
 assert(argc==10);
 A A1(argv[1]),A2(argv[2]);std::string p=argv[3],q=argv[4];
 I den=std::stoll(argv[7]);Box target{frac(std::stoll(argv[5]),den).a,frac(std::stoll(argv[6]),den).b};
 int depth=std::stoi(argv[8]);auto cap=std::stoll(argv[9]);
 assert(depth<=34&&depth>=int(p.size()+q.size()));
 std::vector<std::pair<M,M>> Q{{make(A1,p),make(A2,q)}};
 assert(std::max(Q[0].first.d,Q[0].second.d)<=64*std::min(Q[0].first.d,Q[0].second.d));
 std::vector<Box> B;
 long long checks=0;
 while(!Q.empty()){
  auto [l,r]=Q.back();Q.pop_back();
  if(++checks>cap){std::cout<<"{\"capped\":true,\"visits\":"<<checks<<"}\n";return 3;}
  auto a=hull(A1,l),b=hull(A2,r);
  auto lower=std::max(target.a,3*U+a.a+b.a),upper=std::min(target.b,3*U+a.b+b.b);
  if(lower>upper)continue;
  if(l.depth+r.depth==depth){B.push_back({lower,upper});continue;}
  if(l.d<=r.d)for(int d=1;d<=3;d++){if(A1.move[l.s][d]>=0)Q.push_back({inc(A1,l,d),r});}
  else for(int d=1;d<=3;d++)if(A2.move[r.s][d]>=0)Q.push_back({l,inc(A2,r,d)});
 }
 std::sort(B.begin(),B.end(),[](auto a,auto b){return a.a<b.a;});
 std::vector<Box>gaps;I c=target.a;
 for(auto b:B){if(c<b.a)gaps.push_back({c,b.a});c=std::max(c,b.b);}
 if(c<target.b)gaps.push_back({c,target.b});
 std::sort(gaps.begin(),gaps.end(),[](auto a,auto b){return a.b-a.a>b.b-b.a;});
 std::cout<<"{\"capped\":false,\"visits\":"<<checks<<",\"leaves\":"<<B.size()<<",\"gaps\":"<<gaps.size()<<",\"denominator\":"<<U<<",\"largest\":[";
 for(size_t i=0;i<std::min<size_t>(gaps.size(),100);i++)
    std::cout<<(i?",":"")<<'['<<gaps[i].a<<','<<gaps[i].b<<']';
 std::cout<<"]}\n";
}
