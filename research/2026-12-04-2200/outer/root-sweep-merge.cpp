#include <queue>
#include <tuple>
#include <functional>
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
 std::sort(B.begin(),B.end());std::vector<Box> merged;
 for(Box x:B){
  if(merged.empty()||merged.back().h<x.l)merged.push_back(x);
  else merged.back().h=std::max(merged.back().h,x.h);
 }
 return merged;
}
int main(int argc,char** argv){
 assert(argc>=8);
 int n=std::stoi(argv[1]);unsigned d=std::stoul(argv[2]);
 I lo=std::stoll(argv[3])-3*S,hi=std::stoll(argv[4])-3*S;
 for(int i=7;i<argc;++i)bans.emplace_back(argv[i]);
 auto a=sides(argv[5],n,d),b=sides(argv[6],n,d);

 using Entry=std::tuple<I,std::size_t,std::size_t>;
 std::priority_queue<Entry,std::vector<Entry>,std::greater<Entry>> q;
 size_t naive=0,visits=0;
 auto start_for=[&](std::size_t i,std::size_t j,I v){
   auto it=std::upper_bound(b.begin()+j,b.end(),v-a[i].h,[](I x,const Box& z){return x<z.h;});
   if(it!=b.end()&&a[i].l+it->l<=hi)
     q.emplace(a[i].l+it->l,i,it-b.begin());
 };
 for(std::size_t i=0;i<a.size();++i)start_for(i,0,lo);
 I v=lo; std::vector<Box> top; size_t gaps=0;
 auto hole=[&](Box z){
   if(z.h<=z.l)return;
   ++gaps;top.push_back(z);
   std::sort(top.begin(),top.end(),[](Box a,Box b){return std::make_pair(a.h-a.l,-a.l)>std::make_pair(b.h-b.l,-b.l);});
   if(top.size()>20)top.pop_back();
 };
 while(!q.empty()&&v<hi){
   auto [l,i,j]=q.top();q.pop();++visits;
   I h=a[i].h+b[j].h;
   if(h>v){if(l>v)hole({v,l});v=h;}
   start_for(i,j+1,v);
 }
 if(v<hi)hole({v,hi});
 auto& holes=top;
 std::cout<<"depth="<<n<<" extremal="<<d<<" left="<<a.size()<<" right="<<b.size()<<" heap_pops="<<visits<<" holes="<<gaps<<"\n";
 for(unsigned i=0;i<std::min<unsigned>(holes.size(),20);++i)std::cout<<holes[i].l+3*S<<" "<<holes[i].h+3*S<<" width="<<holes[i].h-holes[i].l<<"\n";
}
