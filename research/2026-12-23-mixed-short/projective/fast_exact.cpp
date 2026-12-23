// Exact one-donor rectangular covering with arbitrary precision integers.
// A positive row is valid for the fixed supplied mask. Failed rows need the
// separate rational polyhedral cover; they do not refute a closed set.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
#include <ctime>
using namespace std;using I=mpz_class;
using M=array<I,4>;using H=array<I,4>;
M mul(const M&a,const M&b){return {a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]};}
M tr(M a){swap(a[1],a[2]);return a;}
struct State{array<int,3> tr;long lo,hi;int p=-1,s=-1;};
struct Axis{int n,j;M f;bool part;};
struct Move{int n,i,j;array<H,4> h;};
int N,K,Q,Z,split,depth,hubi,hubj;long unit,S;
vector<State> st;vector<vector<Axis>> ax;vector<vector<Move>> moves;vector<unsigned char> live;
array<vector<long>,3> cuts;
struct Key{int i,j,s,a,q,z;};
long idx(Key x){return (((((1L*x.i*N+x.j)*2+x.s)*K+x.a)*Q+x.q)*Z+x.z);}
Key decode(long u){Key x;x.z=u%Z;u/=Z;x.q=u%Q;u/=Q;x.a=u%K;u/=K;x.s=u%2;u/=2;x.j=u%N;x.i=u/N;return x;}
M toraw(int i){return {st[i].hi-st[i].lo,st[i].hi+st[i].lo,0,2*unit};}
M fromraw(int i){return {2*unit,-(st[i].hi+st[i].lo),0,st[i].hi-st[i].lo};}
void words(int src,int j,int n,M F){
    ax[src].push_back({n,j,mul(mul(fromraw(src),F),toraw(j)),false});
    for(int k:{st[j].p,st[j].s})if(k>=0)ax[src].push_back({n,k,mul(mul(fromraw(src),F),toraw(k)),true});
    if(n==depth)return;
    for(int d=1;d<=3;d++)if(st[j].tr[d-1]>=0)words(src,st[j].tr[d-1],n+1,mul(F,{0,1,1,d}));
}
pair<long,long> decimal(string s){
    long den=1;auto p=s.find('.');if(p!=string::npos){for(size_t i=p+1;i<s.size();i++)den*=10;s.erase(p,1);}
    long num=stoll(s);long g=gcd(num,den);
    return {num/g,den/g};
}
I ab(I x){if(x<0)x=-x;return x;}
I ev(const H&h,long a,long q,long z){return h[0]*a+h[1]*q+h[2]*z+h[3]*S;}
int lower_cell(int d,const I&num,const I&den){
    auto& c=cuts[d];I z=num*S;if(z<den*c.front()||z>den*c.back())return -1;
    // Include both incident cells at an internal boundary.
    int l=0,h=int(c.size())-1;
    while(l<h){int m=(l+h)/2;if(den*c[m]<z)l=m+1;else h=m;}
    return max(0,l-1);
}
int upper_cell(int d,const I&num,const I&den){
    auto& c=cuts[d];I z=num*S;if(z<den*c.front()||z>den*c.back())return -1;
    int l=0,h=int(c.size())-1;
    while(l<h){int m=(l+h+1)/2;if(den*c[m]<=z)l=m;else h=m-1;}
    return min(int(c.size())-2,l);
}
struct Rect{int i,j,s;array<int,3> a,b;};
bool test(Key x,const Move&m,Rect& r){
    r.i=m.i;r.j=m.j;r.s=-1;r.a={K,Q,Z};r.b={-1,-1,-1};int e0=0;
    for(long aa:{cuts[0][x.a],cuts[0][x.a+1]})for(long qq:{cuts[1][x.q],cuts[1][x.q+1]})for(long zz:{cuts[2][x.z],cuts[2][x.z+1]}){
        I A=ev(m.h[0],aa,qq,zz),B=ev(m.h[1],aa,qq,zz),C=ev(m.h[2],aa,qq,zz),D=ev(m.h[3],aa,qq,zz);
        if(B==0||C==0)return false;
        int e=B>0?1:-1;
        if(e0&&e!=e0)return false;e0=e;
        if(e<0){A=-A;B=-B;C=-C;D=-D;}
        int s=C>0?0:1;if(r.s>=0&&s!=r.s)return false;r.s=s;
        I den=B+ab(C);I hzz=D;if(s)hzz-=A;else hzz+=A;array<I,3> num={A,ab(C),hzz};
        for(int d=0;d<3;d++){
            int a=lower_cell(d,num[d],den),b=upper_cell(d,num[d],den);
            if(a<0||b<0)return false;r.a[d]=min(r.a[d],a);r.b[d]=max(r.b[d],b);
        }
    }
    for(int a=r.a[0];a<=r.b[0];a++)for(int q=r.a[1];q<=r.b[1];q++)for(int z=r.a[2];z<=r.b[2];z++)
        if(!live[idx({r.i,r.j,r.s,a,q,z})])return false;
    return true;
}
int main(int argc,char**argv){
    assert(argc==4);ifstream f(argv[1]);int n,ofs;f>>n>>unit>>ofs>>hubi>>hubj;assert(n>0&&n<=200&&unit>0&&unit<=10000000000000L&&0<=ofs&&ofs<n);
    st.resize(n);string line;getline(f,line);for(auto&s:st){getline(f,line);istringstream row(line);string rep;row>>s.tr[0]>>s.tr[1]>>s.tr[2]>>s.lo>>s.hi>>rep;row>>s.p>>s.s;assert(s.lo<s.hi);}
    ifstream m(argv[2],ios::binary);string qs,ks,zs;m>>N>>K>>Q>>Z>>split>>depth>>qs>>ks>>zs;assert(N==n&&split==ofs&&K>0&&Q>0&&Z>0&&K<=1024&&Q<=1024&&Z<=1024&&0<depth&&depth<=8);
    m.get();live.resize(2LL*N*N*K*Q*Z);m.read(reinterpret_cast<char*>(live.data()),live.size());assert(m&&m.peek()==EOF);for(unsigned char x:live)assert(x<=1);
    auto [qn,qd]=decimal(qs);auto [kn,kd]=decimal(ks);auto [zn,zd]=decimal(zs);
    assert(0<qn&&2*qn<qd&&kn>0&&zn>0&&zn<zd);
    assert(kd<=1000000&&qd<=1000000&&zd<=1000000);
    auto lc=[](long a,long b){__int128 t=(__int128)(a/gcd(a,b))*b;assert(t>0&&t<=1000000000000L);return long(t);};
    S=lc(lc(kd*K,qd*Q),zd*Z);
    for(int a=0;a<=K;a++)cuts[0].push_back(kn*(2*a-K)*(S/(kd*K)));
    for(int q=0;q<=Q;q++)cuts[1].push_back((qn*Q+(qd-2*qn)*q)*(S/(qd*Q)));
    for(int z=0;z<=Z;z++)cuts[2].push_back(zn*(2*z-Z)*(S/(zd*Z)));
    // Bind the exact arithmetic to a full-dimensional monotone input.
    for(int i=0;i<N;i++){
        auto&s=st[i];assert(0<=s.lo&&s.lo<s.hi&&s.hi<=unit);
        assert(*max_element(s.tr.begin(),s.tr.end())>=0);
        for(int d=1;d<=3;d++){
            int j=s.tr[d-1];assert(-1<=j&&j<N);
            if(j>=0){
                if(split)assert((i<split)==(j<split));
                auto&t=st[j];assert((__int128)s.lo*(d*unit+t.hi)<=(__int128)unit*unit);
                assert((__int128)s.hi*(d*unit+t.lo)>=(__int128)unit*unit);
            }
        }
        for(int j:{s.p,s.s}){
            assert(-1<=j&&j<N);
            if(j>=0){
                auto&t=st[j];assert(t.p<0&&t.s<0&&s.lo<=t.lo&&t.hi<=s.hi);
                for(int d=0;d<3;d++)assert(t.tr[d]<0||t.tr[d]==s.tr[d]);
                if(split)assert((i<split)==(j<split));
            }
        }
    }
    for(long u=0;u<(long)live.size();u++)if(live[u]){
        Key x=decode(u);assert(x.i<N&&x.j<N);
        if(split)assert((x.i<split)!=(x.j<split));
        assert(max(abs(cuts[0][x.a]),abs(cuts[0][x.a+1]))<min(cuts[1][x.q],S-cuts[1][x.q+1]));
        assert(max(abs(cuts[2][x.z]),abs(cuts[2][x.z+1]))<S);
    }
    ax.resize(N);moves.resize(2*N*N);
    for(int i=0;i<N;i++)words(i,i,0,{1,0,0,1});
    for(int i=0;i<N;i++)for(int j=0;j<N;j++){
        if(split&&((i<split)==(j<split)))continue;
        for(int s=0;s<2;s++){
            int e=s?-1:1;array<M,4> base={M{1,0,0,-e},M{0,-1,e,0},M{0,0,0,1},M{0,1,0,0}};
            auto&v=moves[(i*N+j)*2+s];
            for(auto&a:ax[i])for(auto&b:ax[j])if((a.n+b.n>0||a.part||b.part)&&a.n+b.n<=depth){
                Move w{a.n+b.n,a.j,b.j,{}};
                for(int k=0;k<4;k++){M P=mul(mul(tr(a.f),base[k]),b.f);for(int l=0;l<4;l++)w.h[l][k]=P[l];}
                v.push_back(std::move(w));
            }sort(v.begin(),v.end(),[](const Move&a,const Move&b){return a.n<b.n;});
        }
    }
    ofstream out(argv[3]);long good=0,bad=0;auto t=clock();
    for(long u=0;u<(long)live.size();u++)if(live[u]){
        Key x=decode(u);auto&v=moves[(x.i*N+x.j)*2+x.s];bool ok=false;Rect r;
        for(int k=0;k<int(v.size());k++)if(test(x,v[k],r)){
            out<<u<<" "<<k<<" "<<r.i<<" "<<r.j<<" "<<r.s;
            for(int j=0;j<3;j++)out<<" "<<r.a[j]<<" "<<r.b[j];
            out<<"\n";ok=true;good++;break;
        }
        if(!ok){out<<u<<" -1\n";bad++;}
        if((good+bad)%10000==0){out.flush();cout<<"rect exact "<<good<<" nonrect "<<bad<<" CPU "<<double(clock()-t)/CLOCKS_PER_SEC<<endl;}
    }
    cout<<"rect exact "<<good<<" nonrect "<<bad<<" CPU "<<double(clock()-t)/CLOCKS_PER_SEC<<endl;
}
