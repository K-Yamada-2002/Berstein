// Exact optimistic pointwise covering test. Parent shape midpoint, ratio bin
// midpoint. All donor chart states legal, outward grid enclosures. No floating
// arithmetic in candidate elimination. Full mask starts active.
#include <bits/stdc++.h>
using namespace std;using ll=long long;using I=__int128_t;
struct Edge{int dst;string w;int odd;ll lL,lU,hL,hU,wL,wU;};struct R{int l,h;};using Runs=vector<R>;struct W{ll l,h;};
int N,Q,Z;ll P,SCALE,q0num=1,q0den=10;vector<vector<Edge>> E,ER;vector<Runs> mask;
ll floor_div(I a,I b){assert(a>=0&&b>0);return a/b;}
ll ceil_div(I a,I b){assert(a>=0&&b>0);return (a+b-1)/b;}
long row(int i,int j,int s,int q){return (((long)i*N+j)*2+s)*Q+q;}
long cnt(const Runs& a){long r=0;for(auto x:a)r+=x.h-x.l;return r;}
Runs intersect(const Runs&a,const Runs&b){Runs c;size_t i=0,j=0;while(i<a.size()&&j<b.size()){int l=max(a[i].l,b[j].l),h=min(a[i].h,b[j].h);if(l<h)c.push_back({l,h});if(a[i].h<=b[j].h)i++;else j++;}return c;}
// Return possible closed ratio bins for outward rational endpoints a/b,c/d.
pair<int,int> bins(I a,I b,I c,I d){
 // ratio bins [ (q0num*Q+(q0den-2*q0num)*j)/(q0den*Q), ... ]
 int L=0,H=Q-1;
 auto bound=[&](I x,I y,int k){return x*q0den*Q - y*(q0num*Q+(q0den-2*q0num)*k);};
 if(bound(c,d,0)<0||bound(a,b,Q)>0)return{1,0};
 // binary search first closed upper endpoint >=lower and last closed lower endpoint <=upper
 int l=0,h=Q-1;while(l<h){int m=(l+h)/2;if(bound(a,b,m+1)>0)l=m+1;else h=m;}L=l;
 l=0;h=Q-1;while(l<h){int m=(l+h+1)/2;if(bound(c,d,m)<0)h=m-1;else l=m;}H=l;
 return{L,H};}
struct Move{int dstL,dstR,oddL,oddR;ll l0L,l0U,r0L,r0U,wLL,wLU,wRL,wRU;};
vector<vector<Move>> moves;
int main(int argc,char**argv){assert(argc==12);q0num=stoi(argv[7]);q0den=stoi(argv[8]);assert(q0num>0&&2*q0num<q0den);int qoff=stoi(argv[9]);assert(0<=qoff&&qoff<=2);string seed=argv[10];ifstream f(argv[1]);f>>N>>SCALE;Q=stoi(argv[2]);Z=stoi(argv[3]);int rounds=stoi(argv[4]);string out=argv[5];int cap=stoi(argv[6]);
 auto read=[&](istream&f,vector<vector<Edge>>&V){V.resize(N);for(int i=0;i<N;i++){string name;int m;f>>name>>m;while(m--){Edge e;f>>e.dst>>e.w>>e.odd>>e.lL>>e.lU>>e.hL>>e.hU>>e.wL>>e.wU;assert(e.wL>0);V[i].push_back(e);}}assert(f);};read(f,E);ifstream ff(argv[11]);int NN;ll SS;ff>>NN>>SS;assert(NN==N&&SS==SCALE);read(ff,ER);for(int i=0;i<N;i++){assert(E[i].size()==ER[i].size());for(size_t j=0;j<E[i].size();j++)assert(E[i][j].dst==ER[i][j].dst&&E[i][j].w==ER[i][j].w&&E[i][j].odd==ER[i][j].odd);}
 moves.resize(2*N*N);for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int s=0;s<2;s++){
  auto&V=moves[(i*N+j)*2+s];for(auto l:E[i])for(auto r:ER[j]){
   if(l.w=="-"&&r.w=="-")continue;if(cap>0 && int(l.w=="-"||l.w=="~"?0:l.w.size())+int(r.w=="-"||r.w=="~"?0:r.w.size())>cap)continue;
   // widths already normalized. Filter only moves for which even maximal child width proportion cannot meet ratio range.
   // no global ratio prefilter
   V.push_back({l.dst,r.dst,l.odd,r.odd,l.lL,l.lU,s?SCALE-r.hU:r.lL,s?SCALE-r.hL:r.lU,l.wL,l.wU,r.wL,r.wU});}}
 long n=2L*N*N*Q;mask.assign(n,Runs{{0,Z}});if(seed!="-"){ifstream h(seed);int a,q,z;double x;h>>a>>q>>z>>x;assert(a==N&&q==Q&&z==Z&&abs(x-double(q0num)/q0den)<1e-12);for(auto&b:mask){int m;h>>m;b.resize(m);int end=0;for(auto&v:b){h>>v.l>>v.h;assert(end<=v.l&&v.l<v.h&&v.h<=Z);end=v.h;}}assert(h);}auto start=clock();
 for(int rd=0;rd<rounds;rd++){
  vector<Runs> next(n);long pre=0,post=0,runct=0,mcount=0,evaluated=0;
  for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int s=0;s<2;s++)for(int q=0;q<Q;q++){
   long rr=row(i,j,s,q);auto&old=mask[rr];pre+=cnt(old);if(old.empty())continue;
   ll den=2*q0den*Q,rn=2*q0num*Q+(q0den-2*q0num)*(2*q+qoff),ln=den-rn;
   vector<W> all;
   for(auto& m:moves[(i*N+j)*2+s]){mcount++;
    I a=I(rn)*m.wRL,b=a+I(ln)*m.wLU,c=I(rn)*m.wRU,d=c+I(ln)*m.wLL;auto [ql,qh]=bins(a,b,c,d);if(ql>qh)continue;
    int cs=s^m.oddL^m.oddR;ll lo=floor_div(I(ln)*m.l0L+I(rn)*m.r0L,den),hi=ceil_div(I(ln)*m.l0U+I(rn)*m.r0U,den),wl=floor_div(I(ln)*m.wLL+I(rn)*m.wRL,den),wh=ceil_div(I(ln)*m.wLU+I(rn)*m.wRU,den);
    // Union of every possible ratio bin rather than intersection: necessary.
    for(int qb=ql;qb<=qh;qb++)for(auto z:mask[row(m.dstL,m.dstR,cs,qb)]){
     evaluated++;int a=m.oddL?Z-z.h:z.l,b=m.oddL?Z-z.l:z.h;
     ll l=lo+floor_div(I(wl)*a,Z),h=hi+ceil_div(I(wh)*b,Z);all.push_back({l,h});}
   }
   if(all.empty())continue;sort(all.begin(),all.end(),[](W x,W y){return x.l<y.l;});vector<W> merged;
   for(auto w:all){if(!merged.empty()&&w.l<=merged.back().h)merged.back().h=max(w.h,merged.back().h);else merged.push_back(w);}
   Runs yes;for(auto w:merged){int l=max(0LL,ceil_div(I(w.l)*Z,SCALE)),h=min((ll)Z,floor_div(I(w.h)*Z,SCALE));if(l<h)yes.push_back({l,h});}
   next[rr]=intersect(old,yes);post+=cnt(next[rr]);runct+=next[rr].size();
  }
  mask=move(next);cout<<rd<<" remain "<<post<<" drop "<<pre-post<<" runs "<<runct<<" moves "<<mcount<<" eval "<<evaluated<<" cpu "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
  ofstream g(out+".sparse");g<<N<<" "<<Q<<" "<<Z<<" "<<double(q0num)/q0den<<"\n";for(auto&x:mask){g<<x.size();for(auto a:x)g<<" "<<a.l<<" "<<a.h;g<<"\n";}
  if(!post||pre==post||runct>2000000)break;
 }
}
