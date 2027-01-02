// Exact necessary uniform-cell deletion for last-return conditioned shapes.
// Mode 0 direct matrix / dyadic endpoints, mode 1 digit-wise CF and independent
// endpoint convex interpolation; geometry differences and sweep differ by mode.
#include <bits/stdc++.h>
#include <gmpxx.h>
using namespace std; using F=mpq_class; using I=__int128_t;
struct M{long a,b,c,d;int odd;string w;};
struct R{F a,b;};
struct P{uint64_t la,ha,lb,hb;int to0,to1;bool odd;};
F rational(long a,long b){F x(a,b);x.canonicalize();return x;}
F eval(M m,F x,bool direct,bool reverse){
 if(direct){if(reverse)swap(m.b,m.c);return (m.a*x+m.b)/(m.c*x+m.d);}
 string w=m.w;if(reverse)std::reverse(w.begin(),w.end());
 for(auto it=w.rbegin();it!=w.rend();++it)x=1/(x+(*it-'0'));
 return x;
}
F norm(F x,F r,R h,bool direct){if(direct)return (x-h.a)/(h.b-h.a)*(1+r*h.b)/(1+r*x);
 auto g=[&](F z)->F{return z/(1+r*z);};return (g(x)-g(h.a))/(g(h.b)-g(h.a));}
R sorted(F a,F b){return {min(a,b),max(a,b)};}
uint64_t lower(F v,uint64_t S){v*=S;mpz_class z;mpz_fdiv_q(z.get_mpz_t(),v.get_num_mpz_t(),v.get_den_mpz_t());return z.get_ui();}
uint64_t upper(F v,uint64_t S){v*=S;mpz_class z;mpz_cdiv_q(z.get_mpz_t(),v.get_num_mpz_t(),v.get_den_mpz_t());return z.get_ui();}
struct Bits{vector<pair<int,int>> runs;};
int main(int ac,char**av){
 if(ac!=8){cerr<<"graph Q Z mode(0/1) rounds outer(0/1) threads\n";return 1;}
 int Q=atoi(av[2]),Z=atoi(av[3]),mode=atoi(av[4]),rounds=atoi(av[5]),outer=atoi(av[6]),threads=atoi(av[7]);
 assert(Q>0&&Z>0&&(mode==0||mode==1));assert(mode==1);bool direct=false;
 uint64_t S=1ULL<<(direct?48:52);
 ifstream in(av[1]);long n,scale,a,b,l,h,nw;string name;in>>n>>scale>>name>>a>>b>>l>>h>>nw;assert(n==1);
 R hull{rational(a,scale),rational(b,scale)},past{rational(l,scale),rational(h,scale)};
 vector<M> ms{{1,0,0,1,0,""}};for(int j=0;j<nw;j++){int s;M m;in>>s>>m.w>>m.a>>m.b>>m.c>>m.d;assert(s==0);m.odd=m.w.size()%2;ms.push_back(m);}
 int K=nw,N=2*K*K*Q;
 vector<R> shapes;for(int k=1;k<=nw;k++){
   R r=sorted(eval(ms[k],past.a,direct,true),eval(ms[k],past.b,direct,true));assert(past.a<=r.a&&r.b<=past.b);shapes.push_back(r);
 }
 // Precompute each literal arm's exact outer endpoints at every parent corner.
 vector<vector<R>> arms(2*K,vector<R>(nw+1));
 for(int i=0;i<K;i++)for(int corner=0;corner<2;corner++)for(int p=0;p<=nw;p++){
   F r=corner?shapes[i].b:shapes[i].a;
   arms[i*2+corner][p]=sorted(norm(eval(ms[p],hull.a,direct,false),r,hull,direct),norm(eval(ms[p],hull.b,direct,false),r,hull,direct));
   assert(arms[i*2+corner][p].b>arms[i*2+corner][p].a);
 }
 vector<F> grid;for(int k=0;k<=Q;k++)grid.push_back(rational(Q+18*k,20*Q));
 auto id=[&](int sg,int i,int j,int k){return ((sg*K+i)*K+j)*Q+k;};
 vector<vector<P>> geom((size_t)N*8);
 long long count=0;
 #pragma omp parallel for schedule(dynamic,16) num_threads(threads) reduction(+:count)
 for(int row=0;row<N;row++){
  int k=row%Q,j=(row/Q)%K,i=(row/Q/K)%K,sg=row/Q/K/K;
  for(int sm=0;sm<8;sm++){
   F q=grid[k+bool(sm&4)];
   auto &v=geom[(size_t)row*8+sm];
   for(int p=0;p<=nw;p++)for(int t=0;t<=nw;t++)if(p||t){
    auto L=arms[2*i+bool(sm&1)][p],Rr=arms[2*j+bool(sm&2)][t];
    if(sg)Rr={1-Rr.b,1-Rr.a};
    F u=L.b-L.a,w=Rr.b-Rr.a;
    F off=(1-q)*L.a+q*Rr.a;
    F high=(1-q)*L.b+q*Rr.b;
    F qr=q*w/(high-off);
    if(qr<grid.front()||qr>grid.back())continue;
    int lo=Q,hi=-1;
    // independent exact closed-bin search.
    if(direct){
     F z=(qr-grid.front())*rational(10*Q,9);mpz_class d;mpz_fdiv_q(d.get_mpz_t(),z.get_num_mpz_t(),z.get_den_mpz_t());int m=d.get_si();
     hi=min(Q-1,m);lo=max(0,m-(z==m));
    }else for(int m=0;m<Q;m++)if(grid[m]<=qr&&qr<=grid[m+1]){lo=min(lo,m);hi=max(hi,m);}
    assert(lo>=0&&lo<=hi&&hi<Q);
    int ni=p?p-1:i,nj=t?t-1:j,sign=sg^ms[p].odd^ms[t].odd;
    v.push_back({lower(off,S),upper(off,S),lower(high,S),upper(high,S),id(sign,ni,nj,lo),id(sign,ni,nj,hi),bool(ms[p].odd)});count++;
   }
  }
 }
 cerr<<"GEOM "<<N<<" "<<count<<" S "<<S<<"\n";
 vector<Bits> live(N),next(N);for(auto&x:live)x.runs={{0,Z}};
 // Everything is allocated on the common integer scale S*Z.
 for(int it=0;it<rounds;it++){
  long long kept=0,rows=0,runs=0;
  #pragma omp parallel for schedule(dynamic,16) num_threads(threads) reduction(+:kept,rows,runs)
  for(int row=0;row<N;row++){
   auto &nr=next[row].runs;nr.clear();
   if(live[row].runs.empty())continue;
   vector<unsigned char> alive(Z);for(auto [a,b]:live[row].runs)fill(alive.begin()+a,alive.begin()+b,1);
   vector<pair<I,I>> spans;vector<int> dif(Z+1);
   for(int sm=0;sm<8;sm++){
    spans.clear();fill(dif.begin(),dif.end(),0);
    for(auto m:geom[(size_t)row*8+sm]){
     for(int to=m.to0;to<=m.to1;to++)for(auto [a,b]:live[to].runs){
      if(m.odd){int x=a;a=Z-b;b=Z-x;}
      I lo=I(m.la)*(Z-a)+I(m.lb)*a,hi=I(m.ha)*(Z-b)+I(m.hb)*b;
      if(direct){
       // Independent union sweep on fixed integer endpoints.
       spans.emplace_back(lo,hi);
      }else{
       // For outer cells mark directly; full uses interval merging.
       if(outer){int x=max<I>(0,(lo+S-1)/S-1),y=min<I>(Z,hi/S+1);if(x<y){dif[x]++;dif[y]--;}}
       else spans.emplace_back(lo,hi);
      }
     }
    }
    if(outer)throw runtime_error("independent replay: full mode only");
    sort(spans.begin(),spans.end());
    vector<pair<I,I>> merged;
    for(auto [a,b]:spans){
      if(merged.empty()||a>merged.back().second)merged.push_back({a,b});
      else merged.back().second=max(merged.back().second,b);
    }
    size_t j=0;
    for(int z=0;z<Z;z++)if(alive[z]){
      I lo=I(z)*S,hi=I(z+1)*S;
      while(j<merged.size()&&merged[j].second<hi)++j;
      alive[z]=(j<merged.size()&&merged[j].first<=lo);
    }
   }
   int a=-1;for(int z=0;z<=Z;z++){if(z<Z&&alive[z]){if(a<0)a=z;++kept;}else if(a>=0){nr.emplace_back(a,z);a=-1;}}
   if(!nr.empty())++rows;runs+=nr.size();
  }
  long long prev=0;for(auto &r:live)for(auto [a,b]:r.runs)prev+=b-a;
  live.swap(next);cerr<<it<<" "<<kept<<" rows "<<rows<<" runs "<<runs<<"\n";
  if(!kept||kept==prev){cerr<<"TERMINAL\n";break;}
 }
 for(int row=0;row<N;row++)if(!live[row].runs.empty()){cout<<row;for(auto [a,b]:live[row].runs)cout<<" "<<a<<" "<<b;cout<<"\n";}
}
