// Outer projection for all unrestricted Markov values in a ternary collar.
// Fixed-point dyadic intervals, competitor lower bounds, no sampling prunes.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using Z=int64_t; using W=__int128_t; using U=uint64_t;
constexpr Z D=Z(1)<<60;
struct I{Z l,h;};
Z fl(W x,Z y){assert(y>0&&x>=0);return x/y;}
Z ce(W x,Z y){assert(y>0&&x>=0);return (x+y-1)/y;}
I rational(Z n,Z d){return {fl(W(n)*D,d),ce(W(n)*D,d)};}
I rem(I a,int d){return {fl(W(D)*D,d*D+a.h),ce(W(D)*D,d*D+a.l)};}
constexpr int WN=81;
struct B { U a,b; I center; };
int main(int ac,char**av) {
 assert(ac==7);
 auto lo=rational(std::stoll(av[1]),std::stoll(av[3]));
 auto hi=rational(std::stoll(av[2]),std::stoll(av[3]));
 int maxdepth=std::stoi(av[4]),cap=std::stoi(av[5]); assert(maxdepth<=40&&maxdepth>0&&cap>0);
 assert(lo.l>3*D&&hi.h<rational(22,5).l&&lo.l<hi.h);
 const I base{rational(5,19).l-4,rational(19,24).h+4};
 for(int d=1;d<=3;d++){ auto r=rem(base,d);assert(base.l<=r.l&&r.h<=base.h);}
 const I clip{lo.l,hi.h};
 auto include=[&](U a,U b,int dep,I &o) {
   int C=dep,M=2*C+1;
   std::array<int,WN> v{};
   v[C]=3;
   for(int j=0;j<dep;j++){v[j]=(a%3)+1;v[M-j-1]=(b%3)+1;a/=3;b/=3;}
   I left=base,right=base;
   for(int j=0;j<C;j++)left=rem(left,v[j]);
   for(int j=M-1;j>C;j--)right=rem(right,v[j]);
   o={std::max(clip.l,3*D+left.l+right.l),std::min(clip.h,3*D+left.h+right.h)};
   if(o.l>o.h)return false;
   // Compute left family forward and right family backward once, then
   // compare every possible competitor's rigorous lower bound.
   std::array<Z,WN> low{};
   I carry=base;
   for(int j=0;j<M;j++){low[j]=carry.l;carry=rem(carry,v[j]);}
   carry=base;
   for(int j=M-1;j>=0;j--) {
      if(j!=C&&v[j]==3&&3*D+low[j]+carry.l>o.h)return false;
      carry=rem(carry,v[j]);
   }
   return true;
 };
 std::vector<B> live{{0,0,clip}};
 I target=clip;
 auto summarize=[&](std::vector<B>& S,int level,bool save){
    std::vector<I> all;
    for(auto b:S)all.push_back(b.center);
    std::sort(all.begin(),all.end(),[](I a,I b){return a.l<b.l||(a.l==b.l&&a.h<b.h);});
    std::vector<I> holes;
    Z cur=target.l;int comp=0;
    for(auto a:all){if(a.h<cur)continue;if(a.l>cur){holes.push_back({cur,a.l});++comp;}cur=std::max(cur,a.h);}
    if(cur<target.h)holes.push_back({cur,target.h});
    std::sort(holes.begin(),holes.end(),[](I a,I b){return a.h-a.l>b.h-b.l;});
    std::cout<<"{\"depth\":"<<level<<",\"nodes\":"<<S.size()<<",\"outer_holes\":"<<holes.size()<<",\"largest\":[";
    for(size_t i=0;i<std::min(holes.size(),size_t(10));i++)std::cout<<(i?",":"")<<"["<<holes[i].l<<","<<holes[i].h<<"]";
    std::cout<<"],\"dyadic_denominator\":"<<D<<"}"<<std::endl;
    if(save){std::ofstream f(av[6]);for(auto b:S)f<<b.a<<' '<<b.b<<' '<<b.center.l<<' '<<b.center.h<<'\n';}
 };
 for(int level=1;level<=maxdepth;level++){
  std::vector<B> next;bool full=true;
  for(auto q:live){for(int i=0;i<3;i++)for(int j=0;j<3;j++){B p{q.a*3u+U(i),q.b*3u+U(j),{}};if(include(p.a,p.b,level,p.center))next.push_back(p);}
    if(next.size()>=size_t(cap)){full=false;break;}
  }
  if(!full){std::cout<<"{\"stop\":\"cap_before_level_completed\",\"depth\":"<<level<<"}"<<std::endl;summarize(live,level-1,true);return 0;}
  live.swap(next);summarize(live,level,level==maxdepth||live.empty());
  if(live.empty())return 0;
 }
}
