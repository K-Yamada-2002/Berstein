// Alternating upper bounds for small chain components in two coordinate fibres.
// No floating-point decisions.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <fstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using I=int64_t;
using H=__int128;
constexpr I U=100000000, V=32768, B=1000000;
void check(bool x,const char* m="check failed"){ if(!x)throw runtime_error(m); }
struct Span{I l,r;};
#ifdef F4
constexpr I top=20*U/100*V*V;
constexpr int nexts[7][3]={{2,1,1},{3,1,1},{2,1,5},{2,1,4},{-1,1,1},{6,1,1},{2,-1,-1}};
Span tail[7];
void verify(){
   for(auto&v:tail)v={0,U};
   for(int k=0;k<36;k++){
      Span old[7];copy(begin(tail),end(tail),old);
      for(int i=0;i<7;i++){
         I l=U,r=0;
         for(int d=1;d<=3;d++){
            int j=nexts[i][d-1];if(j<0)continue;
            auto o=old[j];
            l=min(l,U*U/(d*U+o.r));r=max(r,(U*U+d*U+o.l-1)/(d*U+o.l));
         }
         check(l>=old[i].l&&l<r&&r<=old[i].r);tail[i]={l,r};
      }
   }
   for(int i=0;i<7;i++)for(int d=1;d<=3;d++){
     int j=nexts[i][d-1];if(j<0)continue;
     check(tail[i].l*(d*U+tail[j].r)<=U*U&&U*U<=tail[i].r*(d*U+tail[j].l),"not invariant");
   }
}
#else
constexpr I top=21*U/100*V*V;
constexpr Span tail[3]={{26491000,77485300},{29056900,77485300},{26491000,44152000}};
constexpr int nexts[3][3]={{1,0,0},{1,0,2},{-1,0,0}};
void verify(){
  for(int i=0;i<3;i++)for(int d=1;d<=3;d++){
    int j=nexts[i][d-1];if(j<0)continue;
    check(tail[i].l*(d*U+tail[j].r)<=U*U&&U*U<=tail[i].r*(d*U+tail[j].l),"not invariant");
  }
}
#endif
struct Chart { Span r,s,t; };
struct Mat{I a=1,b=0,c=0,d=1;
  Mat step(int k)const{return {b,a+k*b,d,c+k*d};}
  I at(I t,bool upper)const{
     check(0<=a&&(a<=c||(c==0&&a==1))&&0<=b&&b<=d&&0<=c&&c<=d&&1<=d&&d<(1<<21),"height matrix");
     I den=c*t+d*U; return I((H(a*t+b*U)*U+(upper?den-1:0))/den);
  }
  Span push(Span t)const{
     if(a*d<b*c)swap(t.l,t.r);
     return {at(t.l,false),at(t.r,true)};
  }
};
struct Tip{I x,low,high;};
struct Part {Tip l,r;};
using Axis=vector<Part>;
I span(const Part&i,const Part&j){return (j.r.x-i.l.x)*i.l.high*j.r.high;}
I gap(const Part&i,const Part&j){return (j.l.x-i.r.x)*i.r.low*j.l.low;}
struct Make{
 Span r,t;
 I limit;
 Axis out;
 Tip tip(I x,bool scale)const{
   auto bound=[&](bool up){
      I v=(up==(x<U/2))?r.r:r.l,p=scale?(up?t.r:t.l):B;
      H num=H(U)*(2*B+v)*V*p*(up?1002:998);
      H den=H(2)*(U*B+x*v)*B*1000;
      I ans=I((num+(up?den-1:0))/den);
      check(0<ans&&ans<=(scale?6:2)*V);
      return ans;
   };
   return {x,bound(false),bound(true)};
 }
 void visit(int i=0,Mat m={}){
    auto [a,b]=m.push(tail[i]); check(0<=a&&a<b&&b<=U); Part z{tip(a,false),tip(b,true)};
    if(span(z,z)<=limit){
       if(!out.empty())check(out.back().r.x<a,"intersection");
       out.push_back(z);return;
    }
    for(int f=0;f<3;f++){
       int k=m.a*m.d<m.b*m.c?f+1:3-f;
       int j=nexts[i][k-1];
       if(j>=0)visit(j,m.step(k));
    }
 }
};
struct Marks{
 int n=0;Span a[6];
 void add(I l,I h){if(n<6)a[n++]={l,h};}
 bool meets(I l,I h)const{
    for(int i=0;i<n;i++)if(a[i].l<h&&l<a[i].r)return true;
    return false;
 }
};
struct Count{int left,rounds;I total;};
struct Stack{int left;I g;};
struct Prune{
 const Axis &x,&y;
 int n,m,num;
 vector<Marks> tags;
 vector<unsigned char> alive;
 vector<int> ix;
 vector<Stack> stack;
 Prune(const Axis&a,const Axis&b):x(a),y(b),n(x.size()),m(y.size()),num(n*m),tags(num),alive(num,1),ix(n+m),stack(n+m){
   check(n&&m&&n<=4096&&m<=4096);
 }
 template<bool flag>void go(const Axis&z,int origin,int step){
    check(origin+step*(int(z.size())-1)<n*m);
    int n=0;
    for(int i=0,j=origin;i<int(z.size());i++,j+=step)if(alive[j]){
       ix[n++]=i;
       if(flag)tags[j].n=0;
    }
    int k=0;
    // Each stack item starts a block just after the recorded outside gap.
    // A witness uses both gaps of the current block, regardless of its interior.
    for(int e=0;e<=n;e++){
       I g=(e==n||!e)?top:min(top,gap(z[ix[e-1]],z[ix[e]]));
       while(k){
          auto p=stack[k-1];I r=min(p.g,g);
          I l=span(z[ix[p.left]],z[ix[e-1]]);
          if(l<r)for(int a=p.left;a<e;a++){
             int j=origin+ix[a]*step;
             if(flag)tags[j].add(l,r);
             else if(alive[j]&&tags[j].meets(l,r)){alive[j]=0;num--;}
          }
          if(g<p.g)break;
          --k;
       }
       if(e<n)stack[k++]={e,g};
    }
 }
 Count run(){
   int rounds=0;
   while(num){
      int old=num;rounds++;
      for(int j=0;j<m;j++)go<true>(x,j,m);
      for(int i=0;i<n;i++)go<false>(y,i*m,1);
      if(old==num)break;
   }
   return {num,rounds,I(n)*m};
 }
};
Count test(Chart p,I units){
  Make a{p.r,{B,B},units*V*V},b{p.s,p.t,units*V*V};
  a.visit();b.visit();
  return Prune(a.out,b.out).run();
}
long long total=0,cells=0,failed=0,checks=0;
int finest=100000,rounds=0;
auto st=clock();
void box(Chart p,int k=0){
   auto dif=[](Span s){return s.r-s.l;};
   I dx=dif(p.r),dy=dif(p.s),dz=(p.t.r-p.t.l)*2500000/p.t.l;
   I widest=max({dx,dy,dz});int delta=60000;
   Count a{};
   while(1){
      a=test(p,delta);checks++;
      if(!a.left)break;
      if(widest>35000||delta<=10000)break;
      delta/=2;
   }
   if(!a.left){
      cells++;total+=a.total;finest=min(finest,delta);rounds=max(rounds,a.rounds);
      if(cells%250==0)cerr<<cells<<" leaves "<<total<<" cells "<<checks<<" tests "<<finest<<" min "<<rounds<<" max steps "<<(clock()-st)*1./CLOCKS_PER_SEC<<"s\n";
      cout<<"A "<<delta<<" "<<a.total<<" "<<a.rounds<<"\n";return;
   }
   if(widest<12000||k>=20){
      failed++;cerr<<"stuck "<<p.r.l<<" "<<p.r.r<<" "<<p.s.l<<" "<<p.s.r<<" "<<p.t.l<<" "<<p.t.r<<" remain "<<a.left<<"/"<<a.total<<"\n";
      cout<<"F\n";return;
   }
   Chart b=p;
   auto split=[](Span&x,Span&y){x.r=y.l=(x.l+x.r)/2;};
   if(dz==widest){split(p.t,b.t);cout<<"T\n";}
   else if(dx==widest){split(p.r,b.r);cout<<"R\n";}
   else {split(p.s,b.s);cout<<"S\n";}
   box(p,k+1);box(b,k+1);
}
int main()try{
  verify();
#ifdef F4
  vector<Span> X={{263000,307000},{358000,442000},{617000,619000}};
  vector<Span> Y={{263000,307000},{358000,442000},{558000,792000}};
#else
  vector<Span> X={{264000,307000},{360000,442000},{617000,619000}};
  vector<Span> Y={{264000,307000},{360000,442000},{563000,775000}};
#endif
  for(auto r:X)for(auto s:Y)for(int b=0;b<4;b++){
     Span t{max<I>(320000,250000LL<<b),500000LL<<b};
     box({r,s,t});
  }
  cerr<<"done "<<cells<<" "<<total<<" "<<checks<<" "<<finest<<" "<<rounds<<" failures "<<failed<<" CPU "<<(clock()-st)*1./CLOCKS_PER_SEC<<endl;
  return failed?2:0;
}catch(const exception&e){cerr<<e.what()<<endl;return 1;}
