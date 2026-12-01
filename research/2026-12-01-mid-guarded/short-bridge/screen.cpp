#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using I=uint64_t; using W=__uint128_t;
const I S=I(1)<<56;
using P=std::pair<I,I>;
struct T{I a=1,b=0,c=0,d=1,l=0,h=0;std::string suf;};
std::vector<std::string> bans;
T push(const T &x,int digit) {
 T y{x.b,x.a+digit*x.b,x.d,x.c+digit*x.d,0,0,x.suf+char('0'+digit)};
 // Invariant ternary interval [5/19,19/24]; tighter than the original screen.
 I a=y.a+y.b*4,b=y.c+y.d*4,c=y.a*4+y.b*5,d=y.c*4+y.d*5;
 if(W(a)*d>W(c)*b){std::swap(a,c);std::swap(b,d);}
 y.l=W(a)*S/b; y.h=(W(c)*S+d-1)/d; return y;
}
void run(I lo,I hi,I den,I width){
 T root=push(push(T{},1),1); std::vector<P> cells;
 I n=0;
 auto dfs=[&](auto &&f,const T&x,const T&y)->void{
 ++n; assert(n<=50000000);
 I l=x.l+y.l,h=x.h+y.h;
 if(W(h)*den<W(lo)*S || W(l)*den>W(hi)*S) return;
 if(W(h-l)*width<=S){cells.emplace_back(l,h);return;}
 bool left=x.h-x.l>=y.h-y.l;
 for(int k=1;k<=3;k++){
  T z=push(left?x:y,k);
  bool allowed=true;
  for(auto &b:bans)if(z.suf.ends_with(b)){allowed=false;break;}
  if(!allowed)continue;
  if(z.suf.size()>5)z.suf.erase(0,z.suf.size()-5);
  if(left)f(f,z,y);else f(f,x,z);
 }
 };
 dfs(dfs,root,push(push(T{},1),2)); std::sort(cells.begin(),cells.end());
 I front=(W(lo)*S+den-1)/den, target=W(hi)*S/den;
 std::vector<P> holes;
 for(auto [l,h]:cells){if(h<front)continue;if(l>front)holes.emplace_back(front,std::min(l,target));front=std::max(front,h);if(front>=target)break;}
 if(front<target)holes.emplace_back(front,target);
 std::sort(holes.begin(),holes.end(),[](auto a,auto b){return a.second-a.first>b.second-b.first;});
 std::cout<<n<<" "<<cells.size()<<" holes="<<holes.size()<<"\n";
 for(int i=0;i<int(std::min(std::size_t(20),holes.size()));i++)std::cout<<holes[i].first<<" "<<holes[i].second<<" "<<S<<"\n";

}
int main(int ac,char**av){
 assert(ac>=6);
 for(int a=5;a<ac;a++)bans.push_back(av[a]);
 run(std::stoull(av[1]),std::stoull(av[2]),std::stoull(av[3]),std::stoull(av[4]));
}
