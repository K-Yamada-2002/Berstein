#include <map>
// Floating point pilot, no proof. Work in coordinates of a chosen past.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <fstream>
#include <cmath>
#include <cstdlib>
#include <vector>
#include <string>
#include <ctime>
#include <iomanip>
#include <random>
using namespace std;
int N,O,W,D,dmax,rew,it;double spread=.125,epsr=0;double micros=1e-10,stop=2.e-16,shave=0;int width_floor=0;bool signs=false;
double maxrat,doneat=.6;
double ell,ipitch,invD,margin,progress=.998;
struct State {int dig[3],p,b;double l,r,a,h;string name;vector<pair<int,int>> rev;};
vector<State> S;
struct Seg {double a,b;};
using Set=vector<Seg>;
vector<Set> R;
long long visits,links,ext,retro,offers;
int row(int i,int j,int flip,int k) {return ((i*N+j)*2+flip)*W+k;}
void load(const char* f){
 ifstream in(f); in>>N>>O;
 S.resize(N);
 for(int i=0;i<N;i++){
    int j;auto &s=S[i];
    in>>j>>s.name>>s.dig[0]>>s.dig[1]>>s.dig[2]>>s.p>>s.b>>s.l>>s.r>>s.a>>s.h;
    for(int d=1;d<=3;d++)if(s.dig[d-1]>=0)S[s.dig[d-1]].rev.push_back({i,d});
    assert(j==i&&in);
 }
 maxrat=exp(ell);
}
inline bool hits(const Set &init,double l,double h) {
 auto i=lower_bound(init.begin(),init.end(),l,[](Seg p,double a){return p.b<=a;});
 return i!=init.end()&&i->a<h;
}
inline void eat(Set& need,double l,double h){
 if(l>=h)return;
 for(size_t i=0;i<need.size();){
  auto &x=need[i];
  if(h<=x.a)return;
  if(l>=x.b){++i;continue;}
  if(l>x.a){ if(h<x.b){double b=x.b;x.b=l;need.insert(need.begin()+i+1,{h,b});return;}x.b=l;i++;continue;}
  if(h<x.b){x.a=h;return;}
  need.erase(need.begin()+i);
 }
}
int alg=0;string order="123";
struct Side{int i,k;double r,l,h,w,lg;int fst,last;int cmp=0;int j=0;};
struct Tree{
  vector<Side> T;
  vector<int> roots;
  int push(int i,int k,double r,double l,double h){
    int id=T.size();
    T.push_back({i,k,r,l,h,h-l,log(h-l)*ipitch,0,0});return id;
  }
  pair<double,double> branch(int i,int j,int d,double r,int k){
    auto &s=S[i];
    auto proj=[&](double v) {
       double p=1./(v+d);
       double t=(p-s.l)/(s.r-s.l)*(1+r*s.r)/(1+r*p);
       if(t<1e-10)t=0.;
       if(t>1-1e-10)t=1.;
       return (k&1)?1-t:t;
    };
    double l=proj(S[j].r),h=proj(S[j].l);
    if(k&1)swap(l,h);
    return {l,h};
  }
  void split(int u){
    Side x=T[u];
    if(x.fst)return;
    T[u].fst=T.size();
    for(int d=1;d<=3;d++){
      int j=S[x.i].dig[d-1]; if(j<0)continue;
      auto [l,h]=branch(x.i,j,d,x.r,x.k);

      push(j,x.k+1,1/(d+x.r),x.l+l*x.w,x.l+h*x.w);
      T.back().j=d;
      T.back().cmp=x.cmp?x.cmp:1;
    }
    T[u].last=T.size();
  }
  void init(int s,mt19937& rng,int mode){
    int i=s;vector<pair<int,int>> hist;
    for(int t=0;t<rew;t++){
      assert(!S[i].rev.empty());
      int j,d;
      if(mode>=2)tie(j,d)=S[i].rev[rng()%S[i].rev.size()];
      else{
        double best=2;
        for(auto [a,b]:S[i].rev){
           double l=(mode^t)&1?-1/(b+S[a].a):1/(b+S[a].h);
           if(l<best){best=l;j=a;d=b;}
        }
      }
      hist.push_back({i,d});i=j;
    }
    if(mode>=2){
      // tail of a random actual past
      int j=i, ds[16];for(int t=0;t<16;t++){auto q=S[j].rev[rng()%S[j].rev.size()];j=q.first;ds[t]=q.second;}
      double r=.4142135623731;
      for(int t=15;t>=0;t--)r=1./(ds[t]+r);
      push(i,-rew,r,0,1);
    }else push(i,-rew,((mode^rew)&1)?S[i].h:S[i].a,0,1);
    int u=0; roots.push_back(0);
    for(int t=rew-1;t>=0;t--){
      auto [j,d]=hist[t];split(u);int a=T[u].fst;
      for(int b=1;b<d;b++)a+=S[i].dig[b-1]>=0;
      assert(T[a].i==j);u=a;i=j;roots.push_back(u);
    }
    reverse(roots.begin(),roots.end());

    for(int y=0;y<=rew;y++){
       T[roots[y]].cmp=y?-2:0;
       if(y>0){
          int g=T[roots[y-1]].j;
          for(int z=T[roots[y]].fst;z<T[roots[y]].last;z++){
             int d=T[z].j;
             if(z!=roots[y-1])T[z].cmp=(order[d-1]>order[g-1]?1:-1);
          }
       }
    }
    double l=T[u].l,w=T[u].w;
    for(auto &q:T){
      q.l=(q.l-l)/w;q.h=(q.h-l)/w;q.w=q.h-q.l;q.lg=log(q.w)*ipitch;
    }
  }
};

int bound=2;double lift=0,edge=0,brid=0,erow=0,bump=0;int cMode=0;double trim=.1,inner=.11,scale=.1,alpha=.5;
long long work=0,cap=1000000,allvis=0;
struct Event{double t;int k;bool operator<(const Event&y)const{return t<y.t;}};
struct Solve{
 Tree &A,&B;
 int flip;
 double z;
 Set need;
 vector<Event> events;
 void sweep(int u,int v,double d0,double cut,double l0,double h0,bool root){
     if(++work>=cap)return;
     Side x=A.T[u],y=B.T[v];
     double l=x.l+z*(flip?1-y.h:y.l),r=l+x.w+z*y.w;
     if(l>=h0||r<=l0||(!root&&!hits(need,l-erow,r+erow)))return;
     if(max(x.w,z*y.w)<=cut){
        double L=max(l+trim*(r-l),l0),H=min(r-trim*(r-l),h0);
        if(L<H){
           events.push_back({L,1});
           events.push_back({H,-1});
        }
        return;
     }
     if(x.w>=z*y.w){
        A.split(u);int f=A.T[u].fst,h=A.T[u].last;
        for(int i=f;i<h;i++)sweep(i,v,d0,cut,l0,h0,root);
     }else{
        B.split(v);int f=B.T[v].fst,h=B.T[v].last;
        for(int j=f;j<h;j++)sweep(u,j,d0,cut,l0,h0,root);
     }
 }
 void apply(int u,int v,double l,double w,bool root){
     double cut=max(A.T[u].w,z*B.T[v].w)*scale;
     events.clear();
     double gap=bump*cut, ww=lift*cut, ee=edge*cut;
     erow=ww+2*gap+2*ee;
     sweep(u,v,w,cut,l+inner*w,l+(1-inner)*w,root);
     sort(events.begin(),events.end());
     int k=0;double start=l; double a0=l,b0=l-1;
     auto pay=[&](){
       if(b0-a0<ww+2*ee||b0-a0<=1e-14)return;
       if(root)need.push_back({a0+ee,b0-ee});
       else eat(need,a0+ee+margin*w+micros,b0-ee-margin*w-micros);
     };
     for(auto e:events){
       k+=e.k;
       if(e.k==1&&k==bound)start=e.t;
       if(e.k==-1&&k==bound-1&&e.t>start+2e-15){
          if(start>b0+gap){pay();a0=start;}
          b0=e.t;
       }
     }
     pay();
 }
 void visit(int u,int v,double px,double py,bool old){
   if(work>=cap)return;
   const Side x=A.T[u],y=B.T[v];
   if(old&&x.k>=0&&y.k>=0&&x.l>=-1e-10&&x.h<=1.0000000001&&y.l>=-1e-10&&y.h<=1.0000000001)return;
   double a=x.l+z*(flip?1-y.h:y.l),yw=z*y.w,w=x.w+yw;
   if(!hits(need,a,a+w))return;
   visits++;

   bool lexi;
   if (alg==5) {
       lexi=x.k>0 || (x.k==0 && (x.cmp>0 || (x.cmp==0 && y.cmp>0)));
   } else if (alg==6) {
       lexi=x.k+y.k>0 || (x.k+y.k==0 && (x.cmp>0 || (x.cmp==0 && y.cmp>0)));
   } else {
       lexi=w<progress*(1+z);
   }
   if (lexi){
      if(x.w<=yw*maxrat&&yw<=x.w*maxrat)apply(u,v,a,w,false);
      if(!hits(need,a,a+w))return;

   }
   if(x.k+y.k>=dmax||w<stop)return;
   if(x.w<py && x.w*maxrat>=yw*.35){
     A.split(u);int l=A.T[u].fst,h=A.T[u].last;
     for(int t=l;t<h;t++)visit(t,v,x.w,py,old);
   }
   if(yw<=px && yw*maxrat>=x.w*.35){
     B.split(v);int l=B.T[v].fst,h=B.T[v].last;
     for(int t=l;t<h;t++)visit(u,t,px,yw,old);
   }
 }
 void go(){
   visit(A.roots[0],B.roots[0],1.e30,1.e30,false);
   if(need.empty()||!rew)return;
   visit(0,0,1.e30,1.e30,true);
 }
};
double length(const Set&v){
  double s=0;
  for(auto p:v)s+=p.b-p.a;
  return s;
}
int main(int c,char**v){
 if(c!=10)return 1;
 load(v[1]);alg=atoi(v[9]);assert(5<=alg&&alg<=7);dmax=atoi(v[2]);rew=atoi(v[3]);ell=atof(v[4]);maxrat=exp(ell);
 if(getenv("LIFT"))lift=atof(getenv("LIFT"));
 if(getenv("EDGE"))edge=atof(getenv("EDGE"));
 if(getenv("BUMP"))bump=atof(getenv("BUMP"));
 if(getenv("MARGIN"))margin=atof(getenv("MARGIN"));
 int nums=atoi(v[5]);W=64;ipitch=W/ell;
 bound=atoi(v[6]);scale=atof(v[7]);trim=atof(v[8]);
 if(getenv("INNER"))inner=atof(getenv("INNER"));
 if(getenv("EPS"))micros=atof(getenv("EPS"));else micros=1e-13;
 if(getenv("PROG"))progress=atof(getenv("PROG"));
 mt19937 rnd(4211);
 int pass=0,pass1=0,non=0,sat=0,num=0;
 double tot=0,full=0,loss=0,worst=0;
 map<string,int> cnt;
 for(int j=0;j<nums;j++){
    int i0=rnd()%N,j0=rnd()%N,g=rnd()%2;
    double k=-((rnd()%1000000+0.5)/1000000.)*W;
    double z=exp(k/ipitch);
    Tree A,B;A.init(i0,rnd,2);B.init(j0,rnd,2);
    Solve sol{A,B,g,z,{}};
    visits=work=0;num++;
    sol.apply(A.roots[0],B.roots[0],0,1+z,true);
    double l0=length(sol.need)/(1+z);
    full+=l0;
    if(l0<=0)continue;
    non++;
    sol.go();allvis+=work;
    if(work>=cap)sat++;
    double total=length(sol.need)/(1+z);
    if(total<=1e-13)pass++;
    else cnt[S[i0].name+":"+S[j0].name]++;
    if(total<1e-5)pass1++;
    worst=max(total,worst);loss+=total;
 }
 cout<<v[1]<<" d="<<dmax<<" er="<<rew<<" alg="<<alg<<" n="<<num<<" active="<<non<<" bad="<<non-pass<<" sat="<<sat<<" loss="<<loss/full<<endl;
}
