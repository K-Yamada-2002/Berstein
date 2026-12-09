// Exact outward search for a central maximum; streaming mesh of possible heights.
// C++ floor/ceiling is explicit, without floating-point pruning.
#include <iostream>
#include <vector>
#include <array>
#include <string>
#include <cstdint>
#include <numeric>
#include <stdexcept>
#include <algorithm>
using I=std::int64_t;
using W=__int128_t;
constexpr I S=1000000000000000LL;
constexpr W SS=W(S)*S;
struct B { I l,h; };
constexpr B init{S/4,4*S/5};
B extend(B z,int d){
 const I u=d*S+z.h,v=d*S+z.l;
 return {I(SS/u),I((SS+v-1)/v)};
}
I ceildiv(I x,I y){return (x+y-1)/y;}
I readnum(std::string s){
 if(s.size()<3||s[0]<'3'||s[0]>'4'||s[1]!='.'||s.size()>17) throw std::invalid_argument(s);
 I v=s[0]-'0';s.erase(0,2);s.resize(15,'0');
 for(char c:s){if(c<'0'||c>'9')throw std::invalid_argument(s); v=v*10+c-'0';}
 return v;
}
struct Atom{
 std::string x,y;
 B X,Y;
};
B outward(const std::string& w){
 B t=init;
 for(auto i=w.rbegin();i!=w.rend();++i)t=extend(t,*i-'0');
 return t;
}
int main(int argc,char**argv){
 if(argc!=6)throw std::invalid_argument("usage: A B bins budget maxArm");
 I a=readnum(argv[1]),b=readnum(argv[2]),n=std::stoi(argv[3]),budget=std::stoll(argv[4]); 
 int depth=std::stoi(argv[5]); if(a<=18*S/5||b>=22*S/5||a>=b||n<=0||n>100000||depth<1||depth>35||budget<1)throw std::invalid_argument("range");
 auto mesh=ceildiv(b-a,n);
 n=ceildiv(b-a,mesh);
 std::vector<I> dif(n+1),minDep(n,99);
 I nodes=0,terminal=0,notRefined=0,external=0,dominated=0,mirror=0;
 std::vector<Atom> stack{{"","",init,init}};
 auto record=[&](I l,I h){
  auto j=l==a?0:(l-a-1)/mesh; auto k=std::min(n-1,(h-a)/mesh);
  if(j<=k){++dif[j];--dif[k+1];}
 };
 while(!stack.empty()){
  auto [x,y,X,Y]=std::move(stack.back());stack.pop_back();++nodes;
  // A strict lexicographic difference of the overlapping prefixes is permanent.
  auto m=std::min(x.size(),y.size());
  if(x.compare(0,m,y,0,m)>0){++mirror;continue;}
  I l=std::max(a,3*S+X.l+Y.l),h=std::min(b,3*S+X.h+Y.h);
  if(l>h){++external;continue;}
  std::string w(x.rbegin(),x.rend());w+='3';w+=y;
  std::array<B,73> rights;
  rights[w.size()]=init;
  for(int j=int(w.size())-1;j>=0;--j)rights[j]=extend(rights[j+1],w[j]-'0');
  auto L=init; bool reject=false;
  for(unsigned j=0;j<w.size();++j){
   if(j!=x.size()&&w[j]=='3'&&3*S+L.l+rights[j+1].l>h){reject=true;break;}
   L=extend(L,w[j]-'0');
  }
  if(reject){++dominated;continue;}
  if(h-l<=mesh||nodes>=budget||(int(x.size())==depth&&int(y.size())==depth)){
    ++terminal;
    if(h-l>mesh)++notRefined;
    record(l,h);continue;
  }
  const bool left=int(y.size())==depth || (int(x.size())<depth && X.h-X.l>=Y.h-Y.l);
  for(char d: {'1','2','3'}){
   if(left) { auto z=x+d;stack.push_back({z,y,outward(z),Y}); }
   else { auto z=y+d;stack.push_back({x,z,X,outward(z)}); }
  }
 }
 std::cout<<"{\"loGrid\":"<<a<<",\"hiGrid\":"<<b<<",\"scale\":"<<S<<",\"step\":"<<mesh<<",\"stats\":{\"nodes\":"<<nodes<<",\"external\":"<<external<<",\"mirror\":"<<mirror<<",\"dominated\":"<<dominated<<",\"terminal\":"<<terminal<<",\"notRefined\":"<<notRefined<<"},\"counts\":[";
 I v=0;
 for(I i=0;i<n;++i){v+=dif[i];if(i)std::cout<<',';std::cout<<v;}
 std::cout<<"]}\n";
}
