#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using I=std::int64_t; using J=__int128;
const I S=1000000000000000000LL; const J S2=J(S)*S;
struct Box {I l,h;bool operator<(const Box& z)const{return l!=z.l?l<z.l:h<z.h;}};
std::vector<std::string> bans;
bool append_legal(const std::string& w,char d){
 for(const auto& b:bans)if(b.back()==d&&b.size()<=w.size()+1&&w.compare(w.size()-b.size()+1,b.size()-1,b,0,b.size()-1)==0)return false;
 return true;
}
Box enclose(std::string w){
 Box x={S/4,4*S/5};
 for(auto it=w.rbegin();it!=w.rend();++it){
  I a=(*it-'0')*S+x.h,b=(*it-'0')*S+x.l;
  x={I(S2/a),I((S2+b-1)/b)};
 }return x;
}
Box extrema(std::string w,unsigned n){
 auto opt=[=](bool max){std::string v=w;for(unsigned i=0;i<n;++i){
   bool up=max==(v.size()%2==0);
   char d;
   if(up){for(d='1';d<='3'&&!append_legal(v,d);++d){}}
   else{for(d='3';d>='1'&&!append_legal(v,d);--d){}}
   assert(d>='1'&&d<='3');v+=d;
  }return enclose(v);};
 return {opt(false).l,opt(true).h};
}
std::vector<Box> sides(const std::string& root,int depth,unsigned exact){
 std::vector<std::string> q={root};
 for(int k=0;k<depth;++k){std::vector<std::string> next;
  for(const auto& w:q)for(char d='1';d<='3';++d)if(append_legal(w,d))next.emplace_back(w+d);
  q.swap(next);
 }
 std::vector<Box> B;B.reserve(q.size());for(auto& w:q)B.push_back(extrema(w,exact));
 std::sort(B.begin(),B.end());for(unsigned i=1;i<B.size();++i)assert(B[i-1].h<B[i].l);
 return B;
}
int main(int argc,char** argv){
 assert(argc>=8);
 int n=std::stoi(argv[1]);unsigned d=std::stoul(argv[2]);
 I lo=std::stoll(argv[3])-3*S,hi=std::stoll(argv[4])-3*S;
 for(int i=7;i<argc;++i)bans.emplace_back(argv[i]);
 auto a=sides(argv[5],n,d),b=sides(argv[6],n,d);
 std::vector<Box> sums;
 for(auto p:a){
  auto j=std::lower_bound(b.begin(),b.end(),lo-p.h,[](const Box&t,I x){return t.h<x;});
  for(;j!=b.end()&&j->l<=hi-p.l;++j)sums.push_back({p.l+j->l,p.h+j->h});
 }
 std::sort(sums.begin(),sums.end());
 I v=lo; std::vector<Box> holes;
 for(auto z:sums){if(z.h<=v)continue;if(z.l>v)holes.push_back({v,z.l});v=z.h;if(v>=hi)break;}
 if(v<hi)holes.push_back({v,hi});
 std::sort(holes.begin(),holes.end(),[](Box a,Box b){return a.h-a.l>b.h-b.l;});
 std::cout<<"depth="<<n<<" extremal="<<d<<" left="<<a.size()<<" right="<<b.size()<<" pairs="<<sums.size()<<" holes="<<holes.size()<<"\n";
 for(unsigned i=0;i<std::min<unsigned>(holes.size(),20);++i)std::cout<<holes[i].l+3*S<<" "<<holes[i].h+3*S<<" width="<<holes[i].h-holes[i].l<<"\n";
}
