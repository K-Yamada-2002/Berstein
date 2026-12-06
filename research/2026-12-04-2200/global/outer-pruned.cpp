#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using I=int64_t;using J=__int128_t;
static constexpr I S=1'000'000'000'000'000'000;
static constexpr J SS=J(S)*S;
struct Box { I l,h; };
Box digit(Box b,int d){
 I x=d*S+b.h,y=d*S+b.l;
 return {I(SS/x),I((SS+y-1)/y)};
}
Box tail(std::string_view w,bool rev){
 Box b={S/4,4*S/5};
 if(rev){for(char d:w)b=digit(b,d-'0');}
 else for(auto it=w.rbegin();it!=w.rend();++it)b=digit(b,*it-'0');
 return b;
}
Box local(const std::string& w,int k){
 std::string_view z=w;
 auto x=tail(z.substr(0,k),true),y=tail(z.substr(k+1),false);
 return {(w[k]-'0')*S+x.l+y.l,(w[k]-'0')*S+x.h+y.h};
}
int main(int argc,char**argv){
 assert(argc==6);
 I lo=std::stoll(argv[1]),hi=std::stoll(argv[2]),grain=std::stoll(argv[3]);
 int depth=std::stoi(argv[4]);uint64_t cap=std::stoull(argv[5]);
 assert(3*S+3*S/5<lo&&lo<hi&&hi<4*S+2*S/5&&grain>0&&depth>=1&&cap>0);
 struct Node{std::string w;int left;};std::vector<Node> pending={{"3",0}};
 std::vector<Box> leaf;
 uint64_t n=0,shape=0,rival=0,ends=0;
 while(!pending.empty()&&n<cap){
  auto N=std::move(pending.back());pending.pop_back();n++;
  auto& w=N.w;auto t=local(w,N.left);
  if(t.h<lo||t.l>hi){shape++;continue;}
  I h=std::min(hi,t.h);
  bool ok=true;
  for(int offset=1;offset<(int)w.size()&&ok;++offset){
    for(int i:{N.left-offset,N.left+offset})
     if(i>=0&&i<(int)w.size()&&w[i]=='3'&&local(w,i).l>h){ok=false;break;}
  }
  if(!ok){rival++;continue;}
  int right=(int)w.size()-1-N.left;
  if(t.h-t.l<=grain||(N.left==depth&&right==depth)){
   ends+=(N.left==depth&&right==depth);leaf.push_back(t);continue;
  }
  auto L=tail(std::string_view(w).substr(0,N.left),true);
  auto R=tail(std::string_view(w).substr(N.left+1),false);
  bool left=right==depth||(N.left<depth&&L.h-L.l>=R.h-R.l);
  for(char d:std::string("123"))pending.push_back(left?Node{d+w,N.left+1}:Node{w+d,N.left});
 }
 std::cout<<"{\"complete\":"<<(pending.empty()?"true":"false")<<",\"visited\":"<<n<<",\"central_prune\":"<<shape
          <<",\"rival_prune\":"<<rival<<",\"leaf_count\":"<<leaf.size()<<",\"hit_depth\":"<<ends<<"}\n";
 if(!pending.empty())return 3;
 std::sort(leaf.begin(),leaf.end(),[](Box a,Box b){return a.l!=b.l?a.l<b.l:a.h<b.h;});
 I v=lo;std::vector<Box> hole;
 for(Box q:leaf){
  if(q.h<=v)continue;
  if(q.l>v)hole.push_back({v,std::min(q.l,hi)});
  v=q.h;if(v>=hi)break;
 }
 if(v<hi)hole.push_back({v,hi});
 std::sort(hole.begin(),hole.end(),[](Box a,Box b){return a.h-a.l>b.h-b.l;});
 std::cout<<"gaps="<<hole.size()<<'\n';
 for(size_t i=0;i<std::min<size_t>(hole.size(),30);i++)std::cout<<hole[i].l<<' '<<hole[i].h<<' '<<hole[i].h-hole[i].l<<'\n';
}
