// Second implementation. Parse the cutting plan alone, rebuild ternary
// cylinder hulls from literal suffix rules, and split at the largest gap.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#include <ctime>
using namespace std;
using Z=int64_t;
using Big=__int128;
constexpr Z W=100000000, D=1000000, Q=40000;
struct I {Z a,b;};
void require(bool x){ if(!x)throw runtime_error("incorrect input or unproved box"); }
struct Domain { I R,S,T; };
vector<string> forbidden,states;
vector<array<int,3>> go;
vector<I> hull;
Z ceiling;
bool ends(const string& s,const string& t){
  return s.size()>=t.size()&&s.substr(s.size()-t.size())==t;
}
void alphabet(bool broad){
  forbidden=broad?vector<string>{"1312","1313","2131","3131"}:vector<string>{"131"};
  for(auto a:forbidden)for(size_t j=0;j<a.size();j++){
    auto p=a.substr(0,j);
    if(find(states.begin(),states.end(),p)==states.end())states.push_back(p);
  }
  int n=states.size();
  go.resize(n);
  for(int i=0;i<n;i++)for(int d=1;d<=3;d++){
     auto w=states[i]+char('0'+d);int h=0;
     for(int j=1;j<n;j++)if(ends(w,states[j])&&states[j].size()>states[h].size())h=j;
     for(auto b:forbidden)if(ends(w,b))h=-1;
     go[i][d-1]=h;
  }
  hull.assign(n,{0,W});
  for(int j=0;j<48;j++){
    vector<I> a(n,{W,0});
    for(int i=0;i<n;i++)for(int d=1;d<=3;d++){
       int t=go[i][d-1];if(t<0)continue;
       auto k=hull[t];Z c=d*W;
       a[i].a=min(a[i].a,W*W/(c+k.b));
       a[i].b=max(a[i].b,1+(W*W-1)/(c+k.a));
    }
    hull.swap(a);
  }
}
struct Point{
 Z value,lo,hi;
};
struct Interval{Point l,h;};
Z diam(const Interval& u,const Interval&v){return (v.h.value-u.l.value)*u.l.hi*v.h.hi;}
Z distance0(const Interval& u,const Interval&v){return (v.l.value-u.h.value)*u.h.lo*v.l.lo;}
struct Mesh{
 vector<Interval> cells;
 I param,scale;Z delta;
 Point make(Z x,bool right){
    require(0<x&&x<W);
    Z lo=8*Q,hi=0;
    for(Z s:{param.a,param.b}){
       Big a=Big(Q)*(D*2+s)*W;
       Big b=Big(2)*(D*W+s*x)*D*1000;
       Big l=a*(right?scale.a:D)*999,h=a*(right?scale.b:D)*1001;
       lo=min(lo,Z(l/b));hi=max(hi,Z((h+b-1)/b));
    }
    require(0<lo&&lo<=hi&&hi<=(right?6:2)*Q);
    return {x,lo,hi};
 }
 void grow(Z p=0,Z q=1,Z a=1,Z b=0,int s=0){
   require(0<=p&&p<=q&&0<=a&&a<=q&&b>=0&&b<=q&&q<(1<<22));
   Z L=W,H=0;
   for(Z t:{hull[s].a,hull[s].b}){
      Big x=Big(W)*(p*W+a*t);Z y=q*W+b*t;
      L=min(L,Z(x/y));H=max(H,Z((x+y-1)/y));
   }
   Interval z{make(L,0),make(H,1)};
   if(diam(z,z)<=delta*Q*Q*97/100){
      cells.push_back(z);
      return;
   }
   for(int d=1;d<=3;d++)if(go[s][d-1]>=0)
      grow(d*p+a,d*q+b,p,q,go[s][d-1]);
 }
 void build(){
   grow();
   sort(cells.begin(),cells.end(),[](const auto&x,const auto&y){return x.l.value<y.l.value;});
   require(!cells.empty()&&cells.size()<4096);
   for(size_t i=1;i<cells.size();i++)require(cells[i-1].h.value<cells[i].l.value);
 }
};
struct Tags {int n;I z[6];};
struct Eliminator{
 Mesh &L,&R;
 int n,m,live;
 vector<unsigned char> valid;
 vector<Tags> tags;
 vector<int> who;
 vector<Z> gaps;
 Eliminator(Mesh &a,Mesh &b):L(a),R(b),n(a.cells.size()),m(b.cells.size()),live(n*m),valid(n*m,1),tags(n*m),who(n+m),gaps(n+m){}
 template<bool row>void cut(const vector<Interval>& u,int start,int stop,int base,int step){
   Z w=diam(u[who[start]],u[who[stop-1]]);
   Z g=min(gaps[start],gaps[stop]);
   if(w<g)for(int k=start;k<stop;k++){
      int v=base+step*who[k];
      auto &r=tags[v];
      if(row){
         if(r.n<6)r.z[r.n++]={w,g};
      }else if(valid[v]){
         for(int h=0;h<r.n;h++)if(max(w,r.z[h].a)<min(g,r.z[h].b)){
             valid[v]=0;--live;break;
         }
      }
   }
   if(stop-start<=1)return;
   int t=start+1;
   for(int i=t+1;i<stop;i++)if(gaps[t]<gaps[i])t=i;
   cut<row>(u,start,t,base,step);
   cut<row>(u,t,stop,base,step);
 }
 template<bool row>void line(const vector<Interval>&u,int base,int step){
   int h=0;
   require(base+step*(int(u.size())-1)<n*m);
   for(int i=0;i<(int)u.size();i++){
      int j=base+step*i;
      if(valid[j]){
         if(row)tags[j].n=0;
         if(h)gaps[h]=min(ceiling,distance0(u[who[h-1]],u[i]));
         who[h++]=i;
      }
   }
   gaps[0]=gaps[h]=ceiling;
   if(h)cut<row>(u,0,h,base,step);
 }
 int review(){
   int t=0;
   while(live){
      int prev=live;
      for(int i=0;i<n;i++)line<true>(R.cells,i*m,1);
      for(int i=0;i<m;i++)line<false>(L.cells,i,m);
      require(live<prev);
      t++;
   }
   return t;
 }
};
ifstream plan;long long leaves=0,positions=0;int depth0=0;
void check(Domain p,int level=0){
  string step;plan>>step;require(plan.good()&&level<=25);
  if(step=="A"){
     Z u,unused,unused2;
     plan>>u>>unused>>unused2;require(plan.good()&&u>=5000&&u<=100000);
     Mesh x{{},p.R,{D,D},u},y{{},p.S,p.T,u};
     try{
       x.build();y.build();
       Eliminator b(x,y);depth0=max(depth0,b.review());
       leaves++;positions+=b.n*b.m;
     }catch(...){
       cerr<<"failure "<<p.R.a<<" "<<p.R.b<<" "<<p.S.a<<" "<<p.S.b<<" "<<p.T.a<<" "<<p.T.b<<" "<<u<<"\n";
       throw;
     }
     return;
  }
  auto q=p;
  auto half=[](I& x,I& y){x.b=y.a=(x.a+x.b)/2;};
  if(step=="R")half(p.R,q.R);
  else if(step=="S")half(p.S,q.S);
  else if(step=="T")half(p.T,q.T);
  else require(false);
  check(p,level+1);check(q,level+1);
}
int main(int argc,char**argv)try{
  require(argc==3);
  bool broad=string(argv[1])=="F4";require(broad||string(argv[1])=="KF");
  plan.open(argv[2]);require(plan.good());
  alphabet(broad);
  ceiling=(broad?20:21)*(W/100)*Q*Q;
  vector<I> a=broad?vector<I>{{263000,307000},{358000,442000}}:vector<I>{{264000,307000},{360000,442000}};
  vector<I> b=a;
  a.push_back({617000,619000});
  b.push_back(broad?I{558000,792000}:I{563000,775000});
  for(auto r:a)for(auto s:b)for(auto t:vector<I>{{320000,500000},{500000,1000000},{1000000,2000000},{2000000,4000000}}){
     check({r,s,t});cerr<<"checked "<<leaves<<" leaves, "<<positions<<" pairs at "<<double(clock())/CLOCKS_PER_SEC<<"s\n";
  }
  require((plan>>ws).eof());
  cout<<argv[1]<<" independent leaves "<<leaves<<" pairs "<<positions<<" rounds_max "<<depth0<<" remaining 0\n";
  return 0;
}catch(const exception&e){cerr<<e.what()<<endl;return 1;}
