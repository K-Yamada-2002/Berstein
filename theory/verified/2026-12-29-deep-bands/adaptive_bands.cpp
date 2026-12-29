#include <queue>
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

struct Task{Z a,b;};
struct Wider{bool operator()(Task u,Task v){return u.b-u.a<v.b-v.a;}};
using PQ=std::priority_queue<Task,std::vector<Task>,Wider>;
long long attempts=0, success=0, width=0, calls=0;
bool solve2(Z a,Z b,int past,std::string &data) {
  ++calls;
  if(a>=b)return false;
  std::string report;
  for(int d=1;d<=2;d++){
    Band x{a*UNIT,b*UNIT+2,past,0,0,0,0,0,""};
    if(!x.context("",d))return false;
    report+="CELL "+std::to_string(a)+" "+std::to_string(b)+" "+std::to_string(d)
      +" "+std::to_string(x.maxPeriod)+" "+std::to_string(x.maxStem)+" "+std::to_string(x.maxContext)+"\n"+x.data;
  }
  data=std::move(report);
  return true;
}
int main(int argc,char**argv){
  assert(argc==3);
  int num=std::stoi(argv[1]),budget=std::stoi(argv[2]);
  PQ queue;
  for(int i=0;i<num;i++){Z w,a,b;std::cin>>w>>a>>b;assert(std::cin&&w==b-a);queue.push({a,b});}
  while(!queue.empty()&&attempts<budget){
    auto [a,b]=queue.top();queue.pop();attempts++;
    if(b-a<2)continue;
    Z x=a+(b-a)/2,r=std::min({Z(1000),x-a,b-x});
    std::string cert;
    bool ok=false;
    for(Z h=r;h>=1;h/=10){
      if(solve2(x-h,x+h,24,cert)){r=h;ok=true;break;}
    }
    if(!ok){
      if(x>a+1)queue.push({a,x});
      if(b>x+1)queue.push({x,b});
      continue;
    }
    // Adaptive band enlargement, preserving previously found certificate
    // whenever an expansion fails. Recompute only a candidate band, never
    // claim an uncovered piece. Independent certificate inspector follows.
    Z maxr=std::min(x-a,b-x),good=r,bad=maxr+1;
    while(good<maxr){
      Z h=std::min(maxr,good*8);
      std::string tmp;
      if(solve2(x-h,x+h,24,tmp)){good=h;cert=std::move(tmp);}
      else{bad=h;break;}
    }
    for(int i=0;i<4&&bad<=maxr&&bad-good>1;i++){
      Z h=good+(bad-good)/2;
      std::string tmp;
      if(solve2(x-h,x+h,24,tmp)){good=h;cert=std::move(tmp);}
      else bad=h;
    }
    Z l=x-good,h=x+good;
    // Try a one-sided expansion to the whole remaining half if the
    // opposite boundary is the limiting cap. A few conservative trials.
    for(int dir:{-1,1}){
      for(int j=0;j<4;j++){
        Z ll=dir<0?std::max(a,l-(h-l)):l;
        Z hh=dir>0?std::min(b,h+(h-l)):h;
        if(ll==l&&hh==h)break;
        std::string tmp;if(!solve2(ll,hh,24,tmp))break;
        l=ll;h=hh;cert=std::move(tmp);
      }
    }
    std::cout<<cert;std::cout.flush();
    ++success;width+=h-l;
    if(l>a+1)queue.push({a,l});
    if(b>h+1)queue.push({h,b});
    if(success%10==0)std::cerr<<"attempts "<<attempts<<" success "<<success<<" width "<<width<<" calls "<<calls<<"\n";
  }
  std::cerr<<"FINAL attempts "<<attempts<<" success "<<success<<" width "<<width<<" calls "<<calls<<"\n";
}
