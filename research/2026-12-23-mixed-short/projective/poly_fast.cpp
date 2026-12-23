// Floating-point polyhedral search. Independently replay final mask with certify.py.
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
#include <sstream>
using namespace std;
using P=array<double,3>; using H=array<double,4>;
constexpr double eps=1e-11;
P mix(P a,P b,double t){P p;for(int i=0;i<3;i++)p[i]=a[i]*(1-t)+b[i]*t;return p;}
double ev(H h,P p){return h[0]*p[0]+h[1]*p[1]+h[2]*p[2]+h[3];}
H hsum(H a,H b){for(int i=0;i<4;i++)a[i]+=b[i];return a;}
H scale(H a,double t){for(double&x:a)x*=t;return a;}
H diff(H a,H b){return hsum(a,scale(b,-1));}
bool close(P a,P b){return max({abs(a[0]-b[0]),abs(a[1]-b[1]),abs(a[2]-b[2])})<1e-10;}
struct Box {array<double,3> lo,hi;};
using Face=vector<P>;
Face unique(Face p){Face out;for(auto q:p)if(out.empty()||!close(out.back(),q))out.push_back(q);if(out.size()>1&&close(out.front(),out.back()))out.pop_back();return out;}
Face hull(Face p,int axis){
    int i=(axis+1)%3,j=(axis+2)%3;
    sort(p.begin(),p.end(),[&](P a,P b){return a[i]<b[i]||(a[i]==b[i]&&a[j]<b[j]);});
    p=unique(p);if(p.size()<3)return {};
    auto cross=[&](P a,P b,P c){return (b[i]-a[i])*(c[j]-a[j])-(b[j]-a[j])*(c[i]-a[i]);};
    Face l,r;
    for(P a:p){while(l.size()>1&&cross(l[l.size()-2],l.back(),a)<1e-20)l.pop_back();l.push_back(a);}
    reverse(p.begin(),p.end());
    for(P a:p){while(r.size()>1&&cross(r[r.size()-2],r.back(),a)<1e-20)r.pop_back();r.push_back(a);}
    l.pop_back();r.pop_back();l.insert(l.end(),r.begin(),r.end());
    return l.size()>=3?l:Face{};
}
struct Poly{
    vector<Face> faces;
    bool empty()const{return faces.empty();}
    static Poly box(Box b){
        Poly p;
        for(int a=0;a<3;a++)for(double t:{b.lo[a],b.hi[a]}){
            Face f;int i=(a+1)%3,j=(a+2)%3;
            for(int k:{0,1,3,2}){P q;q[a]=t;q[i]=(k&1)?b.hi[i]:b.lo[i];q[j]=(k&2)?b.hi[j]:b.lo[j];f.push_back(q);}
            p.faces.push_back(f);
        }return p;
    }
    Poly clip(H h)const{
        double lo=1e100,hi=-1e100;
        for(auto &f:faces)for(P p:f){double t=ev(h,p);lo=min(lo,t);hi=max(hi,t);}
        if(lo>=-eps)return *this;
        if(hi<=eps)return {};
        Poly r;Face cap;
        for(auto&f:faces){
            Face z;
            for(int i=0;i<int(f.size());i++){
                P a=f[i],b=f[(i+1)%f.size()];double x=ev(h,a),y=ev(h,b);
                if(x>=-eps){z.push_back(a);if(abs(x)<=eps)cap.push_back(a);}
                if(x*y<0){P p=mix(a,b,x/(x-y));z.push_back(p);cap.push_back(p);}
            }
            z=unique(z);if(z.size()>=3)r.faces.push_back(std::move(z));
        }
        int axis=0;for(int i=1;i<3;i++)if(abs(h[i])>abs(h[axis]))axis=i;
        Face c=hull(cap,axis);if(c.size()>=3)r.faces.push_back(std::move(c));
        if(r.faces.size()<4)return {};
        return r;
    }
};
using Planes=vector<H>;
Poly intersection(Poly p,const Planes& hs){for(H h:hs){p=p.clip(h);if(p.empty())break;}return p;}
bool cutout(const Poly&p,const Planes& hs,vector<Poly>& out){
    if(intersection(p,hs).empty()){out.push_back(p);return false;}
    Poly remain=p;
    for(H h:hs){Poly b=remain.clip(scale(h,-1));if(!b.empty())out.push_back(std::move(b));remain=remain.clip(h);if(remain.empty())break;}return true;
}
struct M{double a,b,c,d;};
M mul(M a,M b){return {a.a*b.a+a.b*b.c,a.a*b.b+a.b*b.d,a.c*b.a+a.d*b.c,a.c*b.b+a.d*b.d};}
M tr(M a){return {a.a,a.c,a.b,a.d};}
struct State{array<int,3> tr;double lo,hi;string rep;int p=-1,s=-1;};
vector<State> st;
struct Axis{int n,j;M f;bool part=false;};
vector<vector<Axis>> axes;
struct Move{int n,i,j;array<H,4> hs;};
vector<vector<Move>> menus;
int N,K,Q,Z,split,depth,hi,hj;double q0,k0,z0;
vector<uint8_t> live;array<vector<double>,3> cuts;
struct Coord{int i,j,s,a,q,z;};
long long ix(Coord x){return (((((static_cast<long long>(x.i)*N+x.j)*2+x.s)*K+x.a)*Q+x.q)*Z+x.z);}
Coord decode(long long u){Coord x;x.z=u%Z;u/=Z;x.q=u%Q;u/=Q;x.a=u%K;u/=K;x.s=u%2;u/=2;x.j=u%N;x.i=u/N;return x;}
M from_raw(int i){double m=(st[i].hi+st[i].lo)/2,h=(st[i].hi-st[i].lo)/2;return {1,-m,0,h};}
M to_raw(int i){double m=(st[i].hi+st[i].lo)/2,h=(st[i].hi-st[i].lo)/2;return {h,m,0,1};}
void prefixes(int src,int state,int n,M f){
    M P=mul(mul(from_raw(src),f),to_raw(state));
    double u=max({abs(P.a),abs(P.b),abs(P.c),abs(P.d)});
    P={P.a/u,P.b/u,P.c/u,P.d/u};axes[src].push_back({n,state,P});
    for(int j:{st[state].p,st[state].s})if(j>=0){
        M R=mul(mul(from_raw(src),f),to_raw(j));
        double t=max({abs(R.a),abs(R.b),abs(R.c),abs(R.d)});
        R={R.a/t,R.b/t,R.c/t,R.d/t};
        axes[src].push_back({n,j,R,true});
    }
    if(n==depth)return;
    for(int d=1;d<=3;d++)if(st[state].tr[d-1]>=0)prefixes(src,st[state].tr[d-1],n+1,mul(f,{0,1,1,double(d)}));
}
Box bounds(Coord x){return {{cuts[0][x.a],cuts[1][x.q],cuts[2][x.z]},{cuts[0][x.a+1],cuts[1][x.q+1],cuts[2][x.z+1]}};}
Planes planes(H l,array<H,3> coords,Box b){
    Planes p{l};for(int i=0;i<3;i++){p.push_back(diff(coords[i],scale(l,b.lo[i])));p.push_back(diff(scale(l,b.hi[i]),coords[i]));}return p;
}
pair<int,int> cells(int i,double a,double b){
    auto& v=cuts[i];
    int l=max(0,int(upper_bound(v.begin(),v.end(),a-1e-10)-v.begin())-1);
    int h=min(int(v.size())-1,int(lower_bound(v.begin(),v.end(),b+1e-10)-v.begin()));
    return {l,h};
}
bool prove(Coord x,vector<int>& dep){
    Box bx=bounds(x);Poly orig=Poly::box(bx);vector<Poly> missing{orig};
    auto use=[&](const Planes& hs){vector<Poly> r;bool changed=false;for(auto&u:missing)changed|=cutout(u,hs,r);missing.swap(r);return changed;};
    auto record=[&](const Move& m,int s,int a,int b,int q,int r,int z,int t){
       for(int i=a;i<b;i++)for(int j=q;j<r;j++)for(int k=z;k<t;k++)dep.push_back(ix({m.i,m.j,s,i,j,k}));
    };
    // Fast sufficient condition: one move maps the whole box into
    // a rectangular block of surviving cells.
    for(auto&m:menus[(x.i*N+x.j)*2+x.s]){
        auto [A,B,C,D]=m.hs;
        for(int e:{1,-1})for(int s:{0,1}){
            int sign=s?-1:1;H L=scale(hsum(B,scale(C,sign)),e);
            array<H,3> c={scale(A,e),scale(C,e*sign),scale(hsum(D,scale(A,sign)),e)};
            array<double,3> lo={1e100,1e100,1e100},hi={-1e100,-1e100,-1e100};bool good=true;
            for(double a:{bx.lo[0],bx.hi[0]})for(double q:{bx.lo[1],bx.hi[1]})for(double z:{bx.lo[2],bx.hi[2]}){
                P p={a,q,z};double d=ev(L,p);if(d<1e-12){good=false;continue;}
                for(int i=0;i<3;i++){double t=ev(c[i],p)/d;lo[i]=min(lo[i],t);hi[i]=max(hi[i],t);}
            }
            if(!good)continue;
            for(int i=0;i<3;i++)if(lo[i]<cuts[i].front()+1e-10||hi[i]>cuts[i].back()-1e-10)good=false;
            if(!good)continue;
            auto [a,b]=cells(0,lo[0],hi[0]);auto [q,r]=cells(1,lo[1],hi[1]);auto [z,t]=cells(2,lo[2],hi[2]);
            if(a>=b||q>=r||z>=t)continue;
            bool all=true;
            for(int i=a;i<b&&all;i++)for(int j=q;j<r&&all;j++)for(int k=z;k<t;k++)if(!live[ix({m.i,m.j,s,i,j,k})]){all=false;break;}
            if(all){record(m,s,a,b,q,r,z,t);return true;}
        }
    }
    for(auto&m:menus[(x.i*N+x.j)*2+x.s]){
        auto [A,B,C,D]=m.hs;
        for(int e:{1,-1})for(int s:{0,1}){
            int sign=s?-1:1;H L=scale(hsum(B,scale(C,sign)),e);
            array<H,3> c={scale(A,e),scale(C,e*sign),scale(hsum(D,scale(A,sign)),e)};
            Box domain={{cuts[0].front(),cuts[1].front(),cuts[2].front()},{cuts[0].back(),cuts[1].back(),cuts[2].back()}};
            Poly P0=intersection(orig,planes(L,c,domain));if(P0.empty())continue;
            array<double,3> lo={1e100,1e100,1e100},hi={-1e100,-1e100,-1e100};
            bool good=true;
            for(auto&face:P0.faces)for(P p:face){
                double d=ev(L,p);if(d<1e-12){good=false;continue;}
                for(int a=0;a<3;a++){double r=ev(c[a],p)/d;lo[a]=min(lo[a],r);hi[a]=max(hi[a],r);}
            }if(!good)continue;
            auto [a,b]=cells(0,lo[0],hi[0]);auto [q,r]=cells(1,lo[1],hi[1]);auto [z,t]=cells(2,lo[2],hi[2]);
            if(a>=b||q>=r||z>=t)continue;
            bool all=true;
            for(int i=a;i<b&&all;i++)for(int j=q;j<r&&all;j++)for(int k=z;k<t;k++)if(!live[ix({m.i,m.j,s,i,j,k})]){all=false;break;}
            if(all){Box bb={{cuts[0][a],cuts[1][q],cuts[2][z]},{cuts[0][b],cuts[1][r],cuts[2][t]}};if(use(planes(L,c,bb)))record(m,s,a,b,q,r,z,t);}
            else for(int i=a;i<b;i++)for(int j=q;j<r;j++){
                for(int k=z;k<t;){
                    while(k<t&&!live[ix({m.i,m.j,s,i,j,k})])k++;
                    int l=k;while(k<t&&live[ix({m.i,m.j,s,i,j,k})])k++;
                    if(l<k){Box bb={{cuts[0][i],cuts[1][j],cuts[2][l]},{cuts[0][i+1],cuts[1][j+1],cuts[2][k]}};if(use(planes(L,c,bb)))record(m,s,i,i+1,j,j+1,l,k);}
                    if(missing.empty())return true;
                    if(missing.size()>128)return false;
                }
            }
            if(missing.empty())return true;
            if(missing.size()>128)return false;
        }
    }return false;
}
void save(const char* path){ofstream f(path,ios::binary);f<<N<<" "<<K<<" "<<Q<<" "<<Z<<" "<<split<<" "<<depth<<" "<<q0<<" "<<k0<<" "<<z0<<"\n";f.write(reinterpret_cast<char*>(live.data()),live.size());}
int main(int argc,char**argv){
    assert(argc==5);
    ifstream f(argv[1]);int n,ofs;double U;
    f>>n>>U>>ofs>>hi>>hj;st.resize(n);
    string extra;getline(f,extra);
    for(auto&s:st){
        getline(f,extra);istringstream row(extra);
        row>>s.tr[0]>>s.tr[1]>>s.tr[2]>>s.lo>>s.hi>>s.rep;row>>s.p>>s.s;
        s.lo/=U;s.hi/=U;
    }
    ifstream m(argv[2],ios::binary);
    m>>N>>K>>Q>>Z>>split>>depth>>q0>>k0>>z0;assert(N==n&&split==ofs);
    m.get();live.resize(2LL*N*N*K*Q*Z);m.read(reinterpret_cast<char*>(live.data()),live.size());assert(m);
    for(int k=0;k<=K;k++)cuts[0].push_back(-k0+2*k0*k/K);
    for(int q=0;q<=Q;q++)cuts[1].push_back(q0+(1-2*q0)*q/Q);
    for(int z=0;z<=Z;z++)cuts[2].push_back(-z0+2*z0*z/Z);
    axes.resize(N);menus.resize(2*N*N);
    for(int i=0;i<N;i++)prefixes(i,i,0,{1,0,0,1});
    for(int i=0;i<N;i++)for(int j=0;j<N;j++){
        if(split&&(i<split)==(j<split))continue;
        for(int s=0;s<2;s++){
            int sign=s?-1:1;
            array<M,4> base={M{1,0,0,double(-sign)},M{0,-1,double(sign),0},M{0,0,0,1},M{0,1,0,0}};
            auto &v=menus[(i*N+j)*2+s];
            for(auto a:axes[i])for(auto b:axes[j])if((a.n+b.n>0||a.part||b.part)&&a.n+b.n<=depth){
                Move w{a.n+b.n,a.j,b.j,{}};
                for(int k=0;k<4;k++){M P=mul(mul(tr(a.f),base[k]),b.f);w.hs[0][k]=P.a;w.hs[1][k]=P.b;w.hs[2][k]=P.c;w.hs[3][k]=P.d;}
                v.push_back(w);
            }
            sort(v.begin(),v.end(),[](Move a,Move b){return a.n<b.n;});
        }
    }
    vector<vector<int>> dep(live.size());
    auto t0=clock();
    for(int pass=1;pass<=stoi(argv[4]);pass++){
        long long remain=0,drop=0,hub=0,reused=0;
        for(long long u=0;u<(long long)live.size();u++)if(live[u]){
            Coord x=decode(u);
            bool cached=!dep[u].empty()&&all_of(dep[u].begin(),dep[u].end(),[](int v){return live[v]!=0;});
            if(cached)reused++;
            else dep[u].clear();
            if(!cached&&!prove(x,dep[u])){live[u]=0;drop++;dep[u].clear();}
            else{remain++;if(x.i==hi&&x.j==hj)hub++;}
        }
        cout<<"poly "<<pass<<" live "<<remain<<" hub "<<hub<<" drop "<<drop<<" reused "<<reused<<" CPU "<<double(clock()-t0)/CLOCKS_PER_SEC<<endl;
        save(argv[3]);if(!remain||!drop)break;
    }
}
