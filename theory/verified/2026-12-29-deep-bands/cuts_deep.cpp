// New separator search: long eventual periods and arbitrary guarded final exit.
// Search may fail; only complete split trees with necessary bounds and strict
// guarded padding are emitted. Arithmetic is outward except for bridge search.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using Z=int64_t;using W=__int128;
constexpr Z Q=1000000000000000000LL, UNIT=Q/1000000000000LL;
constexpr W B=W(Q)*Q;
constexpr int R=48,K=32;
constexpr int H0=224,H1=768,H2=1536;
struct I{Z l,h;};
constexpr I J{263*(Q/1000),792*(Q/1000)};
constexpr I two{414213562373095048LL,414213562373095049LL};
Z lo(Z x){return Z(B/x);} Z hi(Z x){return Z((B-1)/x)+1;}
I apply(I x,int d){return {lo(d*Q+x.h),hi(d*Q+x.l)};}
struct State{
 I past=J,next=J;
 bool step(int d,Z t,bool inner=false){
   auto x=next;
   if(inner)next={std::max(J.l,hi(x.h)-d*Q),std::min({J.h,lo(x.l)-d*Q,t-d*Q-past.h})};
   else next={std::max(J.l,lo(x.h)-d*Q),std::min({J.h,hi(x.l)-d*Q,t-d*Q-past.l})};
   if(next.l>next.h)return false;
   past=apply(past,d);return true;
 }
};
bool possible(State u,Z t,int n,int &budget){
 if(!n||--budget<0)return true; // unknown may never be used for exclusion
 for(int d:{2,1,3}){State v=u;if(v.step(d,t)&&possible(v,t,n-1,budget))return true;}return false;
}
enum Outcome { IMPOSSIBLE, FOUND, UNKNOWN };
Outcome best(State u,Z t,bool minimum,std::string &w,int H,int &budget){
 if(--budget<0)return UNKNOWN;
 if(int(w.size())==H)return FOUND;
 for(int j=1;j<=3;j++){
   int d=minimum?4-j:j;State v=u;if(!v.step(d,t))continue;
   w.push_back(char('0'+d));
   auto r=best(v,t,!minimum,w,H,budget);
   if(r!=IMPOSSIBLE)return r;
   w.pop_back();
 }
 return IMPOSSIBLE;
}
bool cyc(const std::string&p,Z t,bool minimum){
 State u;
 int n=p.size();
 for(int i=-R;i<0;i++)if(!u.step(p[(i%n+n)%n]-'0',t))return true;
 for(char c:p){
   int d=c-'0';
   for(int j=1;j<=3;j++)if(minimum?j>d:j<d){
      State v=u;int budget=50000;
      if(v.step(j,t)&&possible(v,t,K,budget))return false;
   }
   if(!u.step(d,t))return true;
   minimum=!minimum;
 }
 return true;
}
Z height(const std::string&w,I left,I right){
 std::vector<Z> highs(w.size());
 for(int i=int(w.size())-1;i>=0;i--){highs[i]=right.h;right=apply(right,w[i]-'0');}
 Z t=2*Q+2*J.h;
 for(size_t i=0;i<w.size();i++){
   int d=w[i]-'0';if(d==3)t=std::max(t,d*Q+left.h+highs[i]);
   left=apply(left,d);
 }
 return t;
}
bool finish(State u,Z t,std::string &e,int n,int&budget){
 if(u.next.l<=two.l&&u.next.h>=two.h)return true;
 if(!n||--budget<0)return false;
 for(int d:{2,3,1}){State v=u;if(!v.step(d,t,true))continue;
  e.push_back(char('0'+d));if(finish(v,t,e,n-1,budget))return true;e.pop_back();}
 return false;
}
bool padding(const std::string&a,const std::string&p,I x,Z t,std::string&e){
 std::string b;while(int(b.size())<R)b+=p;
 I left=J,right=J;
 for(size_t i=0;i<b.size();i++){left=apply(left,b[i]-'0');right=apply(right,b[b.size()-1-i]-'0');}
 if(height(a+b,x,right)>=t||height(p,left,right)>=t)return false;
 for(size_t i=0;i<p.size();i++){e=p.substr(0,i);if(height(b+e,left,two)<t)return true;}
 State u{left,J};for(char c:b)if(!u.step(c-'0',t,true))return false;
 e.clear();int budget=1800;
 return finish(u,t,e,80,budget)&&height(b+e,left,two)<t;
}
struct Result{std::string recipe;bool ok=false;};
struct Band{
 Z lower,upper;int maxPast,visits=0;
 long long work=0;int maxPeriod=0,maxStem=0,maxContext=0;std::string data;
 bool one(State u,int k,bool minimum,int H,Result &out){
   auto x=u.past; std::string w(1,char('0'+k));
   if(!u.step(k,upper)){out={"N "+std::to_string(k)+" 0\n",true};return true;}
   int budget=80000;
   auto res=best(u,upper,!minimum,w,H+32,budget);
   if(res==IMPOSSIBLE){out={"N "+std::to_string(k)+" "+std::to_string(H+32)+"\n",true};return true;}
   if(res==UNKNOWN)return false;
   w.resize(H);
   for(int n=2;n<=H/2;n+=2){
      if(w.compare(H-2*n,n,w,H-n,n))continue;
      int i=H-2*n;while(i>0&&w[i-1]==w[i-1+n])i--;
      if(H-i<R+n)continue;
      auto a=w.substr(0,i),p=w.substr(i,n);std::string e;
      if(padding(a,p,x,lower,e)&&cyc(p,upper,minimum^(i%2))){
         out={"Y "+std::to_string(k)+" "+std::to_string(H)+" "+(a.empty()?"-":a)+" "+p+" "+(e.empty()?"-":e)+"\n",true};
         maxPeriod=std::max(maxPeriod,n);maxStem=std::max(maxStem,i);return true;
      }
      // Try all compatible even periods, not just the first suffix match.
   }
   return false;
 }
 bool context(const std::string&s,int d){
   if(++visits>24000)return false;
   State u;
   for(char c:s)if(!u.step(c-'0',upper)){
      data+="N 0 0\n";return true;
   }
   Result out;
   for(int H:{H0,H1,H2}){
      // expensive periods only once incoming past is narrow.
      if(H>H0&&int(s.size())<8)break;
      if(one(u,d,true,H,out)||one(u,d+1,false,H,out)){
         maxContext=std::max(maxContext,int(s.size()));data+=out.recipe;return true;
      }
   }
   if(int(s.size())>=maxPast)return false;
   data+="S\n";
   return context("3"+s,d)&&context("2"+s,d)&&context("1"+s,d);
 }
};
long long examined=0,solved=0,width=0;
void cover(Z a,Z b,int d,int depth,int maxdepth,int maxPast){
 ++examined;
 Band x{a*UNIT,b*UNIT+2,maxPast,0,0,0,0,0,""};
 if(x.context("",d)){
   ++solved;width+=b-a;
   std::cout<<"CELL "<<a<<" "<<b<<" "<<d<<" "<<x.maxPeriod<<" "<<x.maxStem<<" "<<x.maxContext<<"\n"<<x.data;
   std::cout.flush();
   return;
 }
 if(depth>=maxdepth||b-a<=1)return;
 Z m=a+(b-a)/2;
 cover(a,m,d,depth+1,maxdepth,maxPast);
 cover(m,b,d,depth+1,maxdepth,maxPast);
}
int main(int argc,char**argv){
 assert(argc==3||argc==5);
 assert(W(Q+two.l)*(Q+two.l)<2*B&&2*B<W(Q+two.h)*(Q+two.h));
 int count=std::stoi(argv[1]),depth=std::stoi(argv[2]);
 int maxPast=argc==5?std::stoi(argv[3]):14;
 int type=argc==5?std::stoi(argv[4]):0;
 for(int i=0;i<count;i++){Z w,a,b;std::cin>>w>>a>>b;if(!std::cin)throw std::runtime_error("input");if(w!=b-a)throw std::runtime_error("width");
   for(int d=1;d<=2;d++)if(!type||d==type)cover(a,b,d,0,depth,maxPast);
   std::cerr<<"gap "<<i+1<<" checked "<<examined<<" solved "<<solved<<" width_sum "<<width<<"\n";
 }
}
