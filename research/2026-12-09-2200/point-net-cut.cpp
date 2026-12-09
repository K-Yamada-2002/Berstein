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
#include <cstdlib>
#include <sstream>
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
 std::vector<unsigned char> hit(n);
 I unhit=n;
 I nodes=0,terminal=0,notRefined=0,external=0,dominated=0,mirror=0;
 std::vector<std::string> bans;
 if(const auto* p=std::getenv("NET_BANS")){
  std::stringstream in(p);std::string w;
  while(std::getline(in,w,',')){if(w.empty())throw std::invalid_argument("empty ban");bans.push_back(w);}
 }
 const auto avoid=[&](const std::string& u){
  return std::none_of(bans.begin(),bans.end(),[&](auto& z){return u.find(z)!=std::string::npos;});
 };
 std::string L="",R="";
 if(std::getenv("NET_BANS")){L="11133";R="12132";}
 std::vector<Atom> stack{{L,R,outward(L),outward(R)}};
 // Directed enclosure of [0;overline{2}]=sqrt(2)-1.
 constexpr B constant{414213562373095LL,414213562373096LL};
 static_assert((W(S)+constant.l)*(W(S)+constant.l)<2*SS &&
               (W(S)+constant.h)*(W(S)+constant.h)>2*SS);
 auto record=[&](const std::string& w){
  std::array<B,73> R;
  R[w.size()]=constant;
  for(int j=int(w.size())-1;j>=0;--j)R[j]=extend(R[j+1],w[j]-'0');
  B L=constant;
  I ml=18*S/5,mh=ml;
  for(unsigned j=0;j<w.size();++j){
   if(w[j]=='3'){
    ml=std::max(ml,3*S+L.l+R[j+1].l);
    mh=std::max(mh,3*S+L.h+R[j+1].h);
   }
   L=extend(L,w[j]-'0');
  }
  if(ml<a||mh>b)return;
  I j=(ml-a)/mesh;
  if(j>=n||hit[j]||mh>=a+(j+1)*mesh)return;
  hit[j]=1; --unhit;
  std::cout<<j<<' '<<w<<'\n';
 };
 while(!stack.empty()&&unhit&&nodes<budget){
  auto [x,y,X,Y]=std::move(stack.back());stack.pop_back();++nodes;
  // A strict lexicographic difference of the overlapping prefixes is permanent.
  auto m=std::min(x.size(),y.size());
  if(x.compare(0,m,y,0,m)>0){++mirror;continue;}
  I l=std::max(a,3*S+X.l+Y.l),h=std::min(b,3*S+X.h+Y.h);
  if(l>h){++external;continue;}
  I jl=(l-a)/mesh,jh=std::min(n-1,(h-a)/mesh);
  if(jl>jh||std::none_of(hit.begin()+jl,hit.begin()+jh+1,[](unsigned char v){return v==0;}))continue;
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
  if(h-l<=mesh*3 || (int(x.size())==depth&&int(y.size())==depth)){
    if(avoid(x+std::string(30,'2'))&&avoid(y+std::string(30,'2')))record(w);
  }
  if(h-l<=mesh || (int(x.size())==depth&&int(y.size())==depth)){
    ++terminal;
    if(h-l>mesh)++notRefined;
    continue;
  }
  const bool left=int(y.size())==depth || (int(x.size())<depth && X.h-X.l>=Y.h-Y.l);
  for(char d: {'1','2','3'}){
   if(left) { auto z=x+d;if(avoid(z))stack.push_back({z,y,outward(z),Y}); }
   else { auto z=y+d;if(avoid(z))stack.push_back({x,z,X,outward(z)}); }
  }
 }
 std::cerr<<"nodes="<<nodes<<" mesh="<<mesh<<" occupied="<<n-unhit<<"/"<<n<<"\n";
}
