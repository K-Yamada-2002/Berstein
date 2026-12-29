// Numeric-only discovery; each unmarked candidate requires exact literal audit.
#include <bits/stdc++.h>
using namespace std; using R=long double;
struct Node {int st; R a,b,c,d,lo,hi;};
vector<string> bans,states; vector<array<int,3>> g;
vector<R> lo,hi; int o,j; R alpha=sqrtl(2)-1,m=(2*sqrtl(26)-7)/11,sstar=(2*sqrtl(26)-7)/5;
bool suffix(const string &s,const string&t){return s.size()>=t.size()&&s.compare(s.size()-t.size(),t.size(),t)==0;}
int state(string s){int k=0; for(int i=0;i<(int)states.size();i++)if(states[i].size()>states[k].size()&&suffix(s,states[i]))k=i;return k;}
void init(){ifstream f("bans.txt");string w;set<string> pref{""};while(f>>w){bans.push_back(w);for(int i=1;i<(int)w.size();i++)pref.insert(w.substr(0,i));}states.assign(pref.begin(),pref.end());g.resize(states.size());
 for(int i=0;i<(int)states.size();i++)for(int d=1;d<=3;d++){string s=states[i]+char('0'+d);bool bad=false;for(auto&w:bans)if(suffix(s,w))bad=true;g[i][d-1]=bad?-1:state(s);}
 o=state("222"); j=state("111"); lo.assign(g.size(),.25L);hi.assign(g.size(),.8L);
 for(int n=0;n<60;n++){auto L=lo,H=hi;for(int i=0;i<(int)g.size();i++){L[i]=1;H[i]=0;for(int d=1;d<=3;d++){int k=g[i][d-1];if(k>=0){L[i]=min(L[i],1/(d+hi[k]));H[i]=max(H[i],1/(d+lo[k]));}}assert(L[i]<=H[i]);}lo=L;hi=H;}
}
Node bounds(Node x,bool y){R z=y?sstar:alpha,v=y?m:alpha;auto ev=[&](R u){R f=(x.a*u+x.b)/(x.c*u+x.d);return (f-v)/((1+z*f)*(1+z*v));};x.lo=ev(lo[x.st]);x.hi=ev(hi[x.st]);if(x.lo>x.hi)swap(x.lo,x.hi); if(y)x.lo=max(x.lo,0.L); return x;}
Node child(Node x,int d,bool y){return bounds({g[x.st][d-1],x.b,x.a+d*x.b,x.d,x.c+d*x.d,0,0},y);}
struct UF{vector<int> p;UF(int n):p(n+1){iota(p.begin(),p.end(),0);}int f(int x){while(p[x]!=x){p[x]=p[p[x]];x=p[x];}return x;}void fill(int a,int b){for(int i=f(a);i<=b;i=f(i))p[i]=f(i+1);}};
struct Pair{Node a,b;};
int sweep(R T,R E,int N,long long cap){
 R step=E/N; UF u(N); vector<Pair> stack{{bounds({o,1,0,0,1,0,0},false),bounds({j,1,0,0,1,0,0},true)}};long long visits=0;const R margin=1e-17L;
 while(!stack.empty()&&u.f(0)<N&&visits++<cap){auto [x,y]=stack.back();stack.pop_back();
  R l=-(x.hi+T*y.hi)-margin,h=-(x.lo+T*y.lo)+margin;
  if(h<0||l>E)continue;
  int a=max(0,(int)floorl(l/step)),b=min(N-1,(int)floorl(h/step));if(a>b||u.f(a)>b)continue;
  R dx=x.hi-x.lo,dy=T*(y.hi-y.lo);
  if(dx+dy<step/4){u.fill(a,b);continue;}
  if(dx>=dy){for(int d=1;d<=3;d++)if(g[x.st][d-1]>=0)stack.push_back({child(x,d,false),y});}else{for(int d=1;d<=3;d++)if(g[y.st][d-1]>=0)stack.push_back({x,child(y,d,true)});}
 }
 if(!stack.empty()&&u.f(0)<N)return -1;
 int count=0;for(int a=u.f(0);a<N;){int b=a;while(b+1<N&&u.f(b+1)==b+1)b++;if(a>0||b>0){cout<<setprecision(18)<<T<<" "<<(a+.5L)*step<<" "<<(b+.5L)*step<<" "<<visits<<" "<<a<<" "<<b<<" "<<N<<" "<<E<<"\n";count++;}a=u.f(b+1);}
 return count;
}
int main(int argc,char**argv){init();if(argc>7){string V=argv[7],w;for(int k=0;k<6;k++)w+=V;j=state(w);R A=1,B=0,C=0,D=1;for(char d:V){int x=d-'0';tie(A,B,C,D)=tuple<R,R,R,R>{B,A+x*B,D,C+x*D};}R disc=sqrtl((D-A)*(D-A)+4*B*C);m=2*B/(D-A+disc);sstar=2*C/(D-A+disc);cerr<<"V "<<V<<" j "<<j<<" m "<<m<<" s "<<sstar<<"\n";}R l=stold(argv[1]),h=stold(argv[2]),step=stold(argv[3]),E=stold(argv[4]);int N=stoi(argv[5]);long long cap=stoll(argv[6]);int done=0,fail=0,found=0;for(int k=0;l+k*step<=h+step/100;k++){int n=sweep(l+k*step,E,N,cap);if(n<0)fail++;else{done++;found+=n;}}cerr<<"completed "<<done<<" capped "<<fail<<" bands "<<found<<" states "<<g.size()<<"\n";}
