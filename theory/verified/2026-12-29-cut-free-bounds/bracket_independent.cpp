// Separate dyadic implementation of cut-free continuation stopping bounds.
// Search controls only choose when to stop; a nonpositive/unproved case is
// never discarded. All arc and weight bounds are rigorous directed integers.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <limits>
#include <map>
#include <string>
#include <tuple>
#include <utility>
using Z=std::int64_t;
using W=__int128;
constexpr Z U=Z(1)<<60, S=Z(1)<<30;
constexpr W U2=W(U)*U;
constexpr int G=16384;
constexpr int DEFAULT_DEN=25;
Z den=DEFAULT_DEN;
int H=32, branchBudget=60, maxPast=24, maxPart=48;
int bDepth=24, bMaxDepth=31, bBudget=650, look=10;
struct I{ Z lo=0,hi=-1; bool nonempty()const{return hi>=lo;} };
Z ceilq(W a,Z b){return Z((a+b-1)/b);}
I hull{Z(W(263)*U/1000),ceilq(W(792)*U,1000)};
I two;
I meet(I a,I b){return {std::max(a.lo,b.lo),std::min(a.hi,b.hi)};}
I invert_digit(int d,I w){
  return {Z(U2/(d*U+w.hi)),ceilq(U2,d*U+w.lo)};
}
struct Node {
  I back, tail;
  bool ok()const{return tail.nonempty();}
};
Node step(Node x,int d,Z cap,bool sufficient){
  if(!x.ok())return x;
  I img;
  if(sufficient)
    img={ceilq(U2,x.tail.hi)-d*U,Z(U2/x.tail.lo)-d*U};
  else
    img={Z(U2/x.tail.hi)-d*U,ceilq(U2,x.tail.lo)-d*U};
  img=meet(img,hull);
  img.hi=std::min(img.hi,cap-d*U-(sufficient?x.back.hi:x.back.lo));
  return {invert_digit(d,x.back),img};
}
bool contains(I a,I b){return a.lo<=b.lo&&a.hi>=b.hi;}
Z powers[4*G];
bool valid_power(int i,Z estimate){
  W lower=W(i)*i<<60;
  for(int j=0;j<den;j++)lower=lower*estimate/S;
  return lower>=(W(G)*G<<60);
}
void prep(){
  // Certified downward-rounded products of dyadic rational powers. An
  // approximate proposal can only cost more, since the integer test is
  // necessary to accept every entry. Independent Python exact power test
  // validates the finite table separately.
  for(int i=G;i<4*G;i++){
    Z estimate=std::min(S,Z(std::ceil(S*std::pow(double(i)/G,-2.0/den))));
    while(!valid_power(i,estimate))++estimate;
    assert(estimate<=S);
    powers[i]=estimate;
  }
  Z v=Z(std::sqrt(2.L)*U)-U;
  while(W(U+v)*(U+v)>2*U2)--v;
  while(W(U+v+1)*(U+v+1)<=2*U2)++v;
  two={v,v+1};
  assert(contains(hull,two));
  for(int d=1;d<=3;d++)assert(contains(hull,invert_digit(d,hull)));
  assert(invert_digit(3,hull).hi<invert_digit(2,hull).lo&&invert_digit(2,hull).hi<invert_digit(1,hull).lo);
}
Z advance_weight(Z w,int d,I back){
  int i=d*G+int(W(G)*back.lo/U);
  assert(i>=G&&i<4*G);
  return ceilq(W(w)*powers[i],S);
}
struct Counter{
  long long visits=0,leaves=0,nodes=0,bridges=0,cacheHits=0,pairs=0;
  Z worst=0;
  int deepest=0,mostPast=0,mostPart=0;
} total;

struct Problem{
  Z lower, upper;
  int horizon,budget;
  std::map<std::tuple<Z,Z,int,bool>,I> memo;
  bool possible(Node x,int depth){
    if(!x.ok())return false;
    if(!depth||contains(x.tail,two)) return true;
    for(int k: {2,1,3})if(possible(step(x,k,upper,false),depth-1))return true;
    return false;
  }
  bool search_bridge(Node x,int n,bool preferSmall,int &remaining,I &value){
    if(!x.ok()||remaining--<=0)return false;
    ++total.bridges;
    bool mayEnd=contains(x.tail,two);
    if(mayEnd&&n>=bDepth){value=two;return true;}
    if(n<bMaxDepth){
      for(int i=1;i<=3;i++){
        int d=preferSmall?4-i:i;
        if(search_bridge(step(x,d,lower,true),n+1,!preferSmall,remaining,value)){
          value=invert_digit(d,value);
          return true;
        }
      }
    }
    if(mayEnd){value=two;return true;}
    return false;
  }
  I insertion(I past,int d,bool small){
    auto key=std::make_tuple(past.lo,past.hi,d,small);
    if(auto pos=memo.find(key);pos!=memo.end()){++total.cacheHits;return pos->second;}
    Node x=step({past,hull},d,lower,true);
    I value;
    int left=bBudget;
    if(search_bridge(x,1,!small,left,value)) value=invert_digit(d,value);
    else value=hull;
    memo[key]=value;
    return value;
  }
  std::array<Node,2> pair_children(Node x,int d){
    auto a=insertion(x.back,d,true), b=insertion(x.back,d+1,false);
    x.tail=meet(x.tail,{b.lo,a.hi});
    return {step(x,d,upper,false),step(x,d+1,upper,false)};
  }
  Z pair(Node x,Z weight,int d,int n){
    ++total.pairs;
    auto ys=pair_children(x,d);
    if(!possible(ys[0],look)||!possible(ys[1],look))return 0;
    Z a=cost(ys[0],advance_weight(weight,d,x.back),n+1);
    if(!a)return 0;
    Z b=cost(ys[1],advance_weight(weight,d+1,x.back),n+1);
    if(!b)return 0;
    return a+b;
  }
  Z cost(Node x,Z weight,int n){
    ++total.nodes;
    if(!x.ok())return 0;
    if(n>=H||budget<=0)return weight;
    std::array<Node,4> ch{};
    int mask=0;
    for(int d=1;d<=3;d++) {
      ch[d]=step(x,d,upper,false);
      if(ch[d].ok())mask|=1<<d;
    }
    if(!mask)return 0;
    if(mask&(mask-1)){
      if(n>=horizon||--budget<0)return weight;
    }
    Z answer=0;
    // Max of all possible fork/singleton patterns, not sum across mutually
    // incompatible configurations. Stopping here always remains valid.
    for(int d=1;d<=2;d++)if((mask&(6<<(d-1)))==(6<<(d-1))){
      answer=std::max(answer,pair(x,weight,d,n));
      if(answer>=weight)return weight;
    }
    // Singletons ordered by their immediate stop cost to allow pruning.
    for(int d=1;d<=3;d++) if(mask&(1<<d)){
      Z c=advance_weight(weight,d,x.back);
      if(c>answer)answer=std::max(answer,cost(ch[d],c,n+1));
    }
    return std::min(answer,weight);
  }
  bool run(const std::string& suffix,int d,int depth,I &past){
    Node x{hull,hull};
    for(char c:suffix){x=step(x,c-'0',upper,false);if(!x.ok())return true;}
    past=x.back;
    int cap=std::min(H,10+depth/4+int(suffix.size()));
    for(int trial=0;;trial+=4){
      horizon=std::min(cap,trial); budget=branchBudget;
      Z result=pair(x,S,d,0);
      if(result<S){total.worst=std::max(total.worst,result);total.deepest=std::max(total.deepest,horizon);return true;}
      if(horizon>=cap||budget<=0||(!horizon && cap<14 && result>14*S/10))return false;
    }
  }
};
bool cover(const std::string& p,int d,Z a,Z b,int z){
  ++total.visits;
  I r;
  Problem task{a,b+2,0,0,{}};
  if(task.run(p,d,z,r)){
    ++total.leaves;total.mostPast=std::max(total.mostPast,int(p.size()));total.mostPart=std::max(total.mostPart,z);
    return true;
  }
  if((z>=maxPart||b-a<=1)&&int(p.size())>=maxPast){
    std::cerr<<"unresolved "<<d<<" "<<p<<" "<<a<<" "<<b<<"\n";return false;
  }
  if(int(p.size())<maxPast && (z>=maxPart||b-a<=1||W(1000)*(b-a)<W(400)*(r.hi-r.lo))){
    for(char i:std::string("321"))if(!cover(i+p,d,a,b,z))return false;
    return true;
  }
  Z mid=a+(b-a)/2;
  return cover(p,d,a,mid,z+1)&&cover(p,d,mid,b,z+1);
}
int main(int argc,char**argv){
  if(argc>1)den=std::stoi(argv[1]);
  if(argc>2)H=std::stoi(argv[2]);
  if(argc>3)branchBudget=std::stoi(argv[3]);
  if(argc>4)maxPast=std::stoi(argv[4]);
  if(argc>5)bDepth=std::stoi(argv[5]);
  if(argc>6)bMaxDepth=std::stoi(argv[6]);
  if(argc>7)bBudget=std::stoi(argv[7]);
  if(argc>8)look=std::stoi(argv[8]);
  assert(den>=25&&den<=100&&H<=100&&branchBudget>0&&maxPast<=40&&bDepth<=bMaxDepth&&look>=1);
  prep();
  if(argc>9 && std::string(argv[9])=="table"){for(int i=G;i<4*G;i++)std::cout<<i<<" "<<powers[i]<<"\n";return 0;}
  constexpr Z a0=4127328000LL,b0=4216371000LL,grain=10000000;
  int d0=argc>9?std::stoi(argv[9]):1, d1=argc>9?d0:2;
  Z start=argc>10?std::stoll(argv[10]):a0,stop=argc>11?std::stoll(argv[11]):b0;
  assert(a0<=start&&start<stop&&stop<=b0);
  for(int d=d0;d<=d1;d++){
    total={};
    for(Z a=start;a<stop;a+=grain){
      Z b=std::min(stop,a+grain);
      if(!cover("",d,Z(W(a)*U/1000000000),ceilq(W(b)*U,1000000000),0)) return 1;
      std::cout<<"split "<<d<<" "<<a<<" "<<b<<" leaves "<<total.leaves<<" visits "<<total.visits
       <<" past "<<total.mostPast<<" part "<<total.mostPart<<" depth "<<total.deepest
       <<" cost "<<total.worst<<"/"<<S<<" nodes "<<total.nodes<<" pairs "<<total.pairs
       <<" bridges "<<total.bridges<<" cache "<<total.cacheHits<<std::endl;
    }
  }
}
