// Floating-point candidate elimination in a 3D projectivized bilinear-form space.
// No interval claim without an independently checked fixed recurrent set.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#include <string>
#include <ctime>
using namespace std;
struct Mat{double a,b,c,d;};
Mat mul(Mat A,Mat B){return {A.a*B.a+A.b*B.c,A.a*B.b+A.b*B.d,A.c*B.a+A.d*B.c,A.c*B.b+A.d*B.d};}
Mat tr(Mat A){return {A.a,A.c,A.b,A.d};}
struct State{array<int,3> tr;double lo,hi,rl,rh;string rep;};
vector<State> st;
struct Axis{int dest,len;Mat map;};
vector<vector<Axis>> ax;
struct Move{int i,j;Mat L,R;int dl,dr;};
vector<vector<Move>> moves;
int N,K,Q,Z,split,hi,hj,depth,maxdepth;
double q0=.08,k0=.7,z0=1;
vector<uint8_t> alive;
struct Coord{int i,j,sg,k,q,z;};
long long index(Coord x){return (((((static_cast<long long>(x.i)*N+x.j)*2+x.sg)*K+x.k)*Q+x.q)*Z+x.z);}
Coord decode(long long u){Coord x; x.z=u%Z;u/=Z;x.q=u%Q;u/=Q;x.k=u%K;u/=K;x.sg=u%2;u/=2;x.j=u%N;x.i=u/N;return x;}
Mat to_raw(int i){double m=(st[i].hi+st[i].lo)/2,h=(st[i].hi-st[i].lo)/2;return {h,m,0,1};}
Mat from_raw(int i){double m=(st[i].hi+st[i].lo)/2,h=(st[i].hi-st[i].lo)/2;return {1,-m,0,h};}
void enumerate(int src,int state,int n,Mat M){
    Mat P=mul(mul(from_raw(src),M),to_raw(state));
    // Positive scalar normalization reduces coefficient magnitudes.
    double s=max({abs(P.a),abs(P.b),abs(P.c),abs(P.d)});
    P={P.a/s,P.b/s,P.c/s,P.d/s};
    ax[src].push_back({state,n,P});
    if(n==maxdepth)return;
    for(int d=1;d<=3;d++){int t=st[state].tr[d-1];if(t>=0)enumerate(src,t,n+1,mul(M,{0,1,1,double(d)}));}
}
struct Val { double k,q,z; int i,j,sg; };
Val transform(const Move& m, double k,double q,double z,int sg){
    double sign=sg?-1:1, a=k;
    Mat H={a,1-q,sign*q,z-sign*a};
    Mat B=mul(mul(tr(m.L),H),m.R);
    int i=m.i,j=m.j;
    if(B.b<0){B={-B.a,-B.b,-B.c,-B.d};}
    if(B.b<=0||B.c==0)return {1e10,0,1e10,i,j,0};
    double s=(B.c<0?-1:1),den=B.b+abs(B.c);
    return {B.a/den,abs(B.c)/den,(B.d+s*B.a)/den,i,j,s<0};
}
int cell(double x,double lo,double top,int n){if(x<lo||x>top)return -1;return min(n-1,int((x-lo)/(top-lo)*n));}
long long id(Val v){
    int a=cell(v.k,-k0,k0,K),b=cell(v.q,q0,1-q0,Q),c=cell(v.z,-z0,z0,Z);
    if(a<0||b<0||c<0)return -1;
    return index({v.i,v.j,v.sg,a,b,c});
}
struct Box{double k0,k1,q0,q1,z0,z1;};
bool physical(const Coord& x,const Box& box){
    // A = sigma*B + rho*C - rho*sigma*D, where B=1-q, C=sg*q,
    // D=z-sg*A. At least one corner residual <=0 and one >=0.
    double sign=x.sg?-1:1;
    double lo=1e100,hi=-1e100;
    for(double r:{st[x.i].rl,st[x.i].rh})for(double s:{st[x.j].rl,st[x.j].rh})
      for(double a:{box.k0,box.k1})for(double q:{box.q0,box.q1})for(double z:{box.z0,box.z1}){
        double v=a*(1-sign*r*s)-s*(1-q)-r*sign*q+r*s*z;
        lo=min(lo,v);hi=max(hi,v);
      }
    return lo<=1e-12&&hi>=-1e-12;
}
Box bounds(Coord x){
    return {-k0+2*k0*x.k/K,-k0+2*k0*(x.k+1)/K,q0+(1-2*q0)*x.q/Q,q0+(1-2*q0)*(x.q+1)/Q,-z0+2*z0*x.z/Z,-z0+2*z0*(x.z+1)/Z};
}
bool cover(const Move&m,const Coord& x,const Box& box){
    vector<Val> vs;
    for(double k:{box.k0,box.k1})for(double q:{box.q0,box.q1})for(double z:{box.z0,box.z1})vs.push_back(transform(m,k,q,z,x.sg));
    int ai=K,af=-1,bi=Q,bf=-1,ci=Z,cf=-1;
    auto v0=vs[0];
    for(auto v:vs){
        if(v.i!=v0.i||v.j!=v0.j||v.sg!=v0.sg)return false;
        // pessimistic floating expansion; exact replay still required
        int a=cell(v.k-1e-12,-k0,k0,K),a1=cell(v.k+1e-12,-k0,k0,K);
        int b=cell(v.q-1e-12,q0,1-q0,Q),b1=cell(v.q+1e-12,q0,1-q0,Q);
        int c=cell(v.z-1e-12,-z0,z0,Z),c1=cell(v.z+1e-12,-z0,z0,Z);
        if(a<0||a1<0||b<0||b1<0||c<0||c1<0)return false;
        ai=min(ai,a);af=max(af,a1);bi=min(bi,b);bf=max(bf,b1);ci=min(ci,c);cf=max(cf,c1);
    }
    for(int a=ai;a<=af;a++)for(int b=bi;b<=bf;b++)for(int c=ci;c<=cf;c++)
        {Coord y={v0.i,v0.j,v0.sg,a,b,c};
        if(!alive[index(y)]&&physical(y,bounds(y)))return false;
        }
    return true;
}
bool prove(const Coord& x,const Box& b,int budget){
    if(!physical(x,b))return true;
    auto& options=moves[x.i*N+x.j];
    for(auto&m:options)if(cover(m,x,b))return true;
    if(budget==0)return false;
    // Split the dimension having the broadest relative span.
    array<double,3> width={(b.k1-b.k0)/(2*k0/K),(b.q1-b.q0)/((1-2*q0)/Q),(b.z1-b.z0)/(2*z0/Z)};
    int i=max_element(width.begin(),width.end())-width.begin();
    Box l=b,r=b;
    if(i==0){l.k1=r.k0=(b.k0+b.k1)/2;}
    if(i==1){l.q1=r.q0=(b.q0+b.q1)/2;}
    if(i==2){l.z1=r.z0=(b.z0+b.z1)/2;}
    return prove(x,l,budget-1)&&prove(x,r,budget-1);
}
void save(const char* f){
    ofstream out(f,ios::binary);
    out<<N<<" "<<K<<" "<<Q<<" "<<Z<<" "<<split<<" "<<depth<<" "<<q0<<" "<<k0<<" "<<z0<<"\n";
    out.write(reinterpret_cast<const char*>(alive.data()),alive.size());
}
int main(int argc,char**argv){
    assert(argc==12);
    ifstream f(argv[1]);double unit;
    f>>N>>unit>>split>>hi>>hj;
    st.resize(N);
    for(auto&s:st){f>>s.tr[0]>>s.tr[1]>>s.tr[2]>>s.lo>>s.hi>>s.rl>>s.rh>>s.rep;s.lo/=unit;s.hi/=unit;s.rl/=unit;s.rh/=unit;assert(s.lo<s.hi); double m=(s.lo+s.hi)/2,h=(s.hi-s.lo)/2;s.rl=s.rl*h/(1+s.rl*m);s.rh=s.rh*h/(1+s.rh*m);}
    K=stoi(argv[2]);Q=stoi(argv[3]);Z=stoi(argv[4]);depth=stoi(argv[5]);maxdepth=depth;
    q0=stod(argv[6]);k0=stod(argv[7]);z0=stod(argv[8]);
    int rounds=stoi(argv[9]),boxrounds=stoi(argv[10]),sub=6;
    ax.resize(N);moves.resize(N*N);
    for(int i=0;i<N;i++)enumerate(i,i,0,{1,0,0,1});
    // Include one-sided moves; proof of simultaneous infinite growth
    // uses bounded gradient ratio on an actual zero in child hull.
    for(int i=0;i<N;i++)for(int j=0;j<N;j++){
        if(split&&((i<split)==(j<split)))continue;
        for(auto a:ax[i])for(auto b:ax[j])if(a.len+b.len>0&&a.len+b.len<=depth)
            moves[i*N+j].push_back({a.dest,b.dest,a.map,b.map,a.len,b.len});
        sort(moves[i*N+j].begin(),moves[i*N+j].end(),[](Move a,Move b){return a.dl+a.dr < b.dl+b.dr;});
    }
    long long count=2LL*N*N*K*Q*Z;
    alive.resize(count);
    for(long long u=0;u<count;u++){auto x=decode(u);double ma=max(abs(-k0+2*k0*x.k/K),abs(-k0+2*k0*(x.k+1)/K));
        double mq=min(q0+(1-2*q0)*x.q/Q,1-(q0+(1-2*q0)*(x.q+1)/Q));
        alive[u]=!moves[x.i*N+x.j].empty()&&ma+1e-9<mq&&physical(x,bounds(x));}
    vector<int16_t> last(count,-1);
    auto start=clock();
    cout<<"N "<<N<<" count "<<count<<" options "<<moves[hi*N+hj].size()<<" hub "<<hi<<":"<<hj<<endl;
    for(int pass=0;pass<rounds;pass++){
        long long live=0,drop=0,hub=0;
        // center first; then near corners of the grid cell
        double ka=.5,qa=.5,za=.5;
        if(pass){ka=(pass&1)?.01:.99;qa=(pass&2)?.01:.99;za=(pass&4)?.01:.99;}
        for(long long u=0;u<count;u++)if(alive[u]){
            auto x=decode(u);
            double k=-k0+2*k0*(x.k+ka)/K,q=q0+(1-2*q0)*(x.q+qa)/Q,z=-z0+2*z0*(x.z+za)/Z;
            if(!physical(x,{k,k,q,q,z,z})){live++;if(x.i==hi&&x.j==hj)hub++;continue;}
            auto& opts=moves[x.i*N+x.j];
            auto good=[&](int j){long long v=id(transform(opts[j],k,q,z,x.sg));return v>=0&&alive[v];};
            bool ok=last[u]>=0&&good(last[u]);
            if(!ok){for(int j=0;j<int(opts.size());j++)if(good(j)){ok=true;last[u]=j;break;}}
            if(!ok){alive[u]=0;drop++;}
            else {live++;if(x.i==hi&&x.j==hj)hub++;}
        }
        cout<<"sample "<<pass+1<<" live "<<live<<" hub "<<hub<<" drop "<<drop<<" CPU "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
        if(!live)break;
    }
    save(argv[11]);
    for(int pass=0;pass<boxrounds;pass++){
        long long live=0,drop=0,hub=0;
        for(long long u=0;u<count;u++)if(alive[u]){
            auto x=decode(u);
            Box b{-k0+2*k0*x.k/K,-k0+2*k0*(x.k+1)/K,q0+(1-2*q0)*x.q/Q,q0+(1-2*q0)*(x.q+1)/Q,-z0+2*z0*x.z/Z,-z0+2*z0*(x.z+1)/Z};
            bool ok=prove(x,b,sub);
            if(!ok){alive[u]=0;drop++;}
            else{live++;if(x.i==hi&&x.j==hj)hub++;}
        }
        cout<<"box "<<pass+1<<" live "<<live<<" hub "<<hub<<" drop "<<drop<<" CPU "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
        save(argv[11]);
        if(!drop||!live)break;
    }
}
