// Integer decision for piecewise linear avoidance of two finite outer covers.
// Usage: sweep graph depth k [b], with slope tolerance k/10000,
// component diameter <= 2^-depth after rounding, initial radius b/10^6.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <stdexcept>
using namespace std;
using Z = int64_t;
using W = __int128_t;
constexpr Z D = 10000000000000LL, R = 10000, INF = 4*D*R;
struct I { Z a,b; };
struct State { array<int,3> out; I hull{0,D}; };
using Intervals = vector<I>;

void check(bool b) { if (!b) throw runtime_error("failed check"); }
vector<State> read_graph(const char* path) {
    ifstream in(path);
    int n,m; in >> n >> m;
    check(in && m==n && n>0);
    vector<State> g(n);
    for (int i=0;i<n;i++) {
        int index; string w,tail;
        in >> index >> w;
        check(index==i);
        for (auto& u:g[i].out) { in>>u; check(-1<=u && u<n); }
        getline(in,tail);
        check(bool(in));
    }
    for (int k=0;k<32;k++) {
        vector<State> h=g;
        for (auto& s:g) {
            I t{D,0};
            for (int d=1;d<=3;d++) {
                int j=s.out[d-1];
                if (j<0) continue;
                auto [a,b]=h[j].hull;
                Z l=D*d+a, r=D*d+b;
                t.a=min(t.a,Z(W(D)*D/r));
                t.b=max(t.b,Z((W(D)*D+l-1)/l));
            }
            check(t.a<t.b);
            s.hull=t;
        }
    }
    return g;
}
struct Cover {
    vector<State> g;
    Intervals x;
    int depth;
    void split(int i,Z a=1,Z b=0,Z c=0,Z d=1,int step=0) {
        check(step<50 && max({a,b,c,d})<100000000);
        auto [l,r]=g[i].hull;
        if (step%2) swap(l,r);
        auto bound=[&](Z x,bool up) {
            W den=W(c)*x+W(d)*D;
            W nom=(W(a)*x+W(b)*D)*D;
            return Z((nom+(up?den-1:0))/den);
        };
        Z lo=bound(l,false),hi=bound(r,true);
        check(lo<hi && lo>0 && hi<D);
        if (W(hi-lo)*(Z(1)<<depth)<=D) { x.push_back({lo,hi});return; }
        for (int e=1;e<=3;e++) {
            int j=g[i].out[e-1];
            if (j>=0) split(j,b,a+e*b,d,c+e*d,step+1);
        }
    }
    void order() {
        sort(x.begin(),x.end(),[](I l,I r){return l.a<r.a;});
        for (size_t i=1;i<x.size();i++) check(x[i-1].b<x[i].a);
    }
    pair<int,size_t> decide(Z k,Z b) const {
        Z low=R-k, high=R+k;
        Intervals gaps, M, Q;
        Z end=-INF;
        for (I u:x) {
            gaps.push_back({end,u.a*R});
            end=u.b*R;
        }
        gaps.push_back({end,INF});
        Z start=x.front().a*R, radius=b*(D/1000000)*R;
        M.push_back({start-radius,start+radius});
        Z prev=x.front().a;
        int count=0;
        for (I u:x) {
            Z l=low*(u.a-prev), h=high*(u.a-prev);
            Z m=low*(u.b-u.a), n=high*(u.b-u.a);
            prev=u.b;
            Q.clear();
            size_t p=upper_bound(gaps.begin(),gaps.end(),M[0].a+l,
                      [](Z z,I t){return z<t.b;})-gaps.begin();
            for (size_t j=0;j<M.size();j++) {
                Z left=M[j].a+l, right=M[j].b+h;
                while (j+1<M.size() && M[j+1].a+l<right)
                    right=M[++j].b+h;
                while (p<gaps.size() && gaps[p].b<=left) ++p;
                while (p<gaps.size() && gaps[p].a<right) {
                    Z a=max(left,gaps[p].a), c=min(right,gaps[p].b);
                    Z s=a+m, t=min(c+n,gaps[p].b);
                    if (a<c && s<t) {
                        if (!Q.empty() && Q.back().b>s) Q.back().b=max(Q.back().b,t);
                        else Q.push_back({s,t});
                    }
                    if (gaps[p].b<=right) ++p;
                    else break;
                }
            }
            ++count;
            if (Q.empty()) return {count,0};
            Q.swap(M);
        }
        return {count,M.size()};
    }
};
#ifndef LIP_SWEEP_LIBRARY
int main(int argc,char** argv) {
    if (argc!=4 && argc!=5) return 2;
    int d=stoi(argv[2]),k=stoi(argv[3]),b=argc==5?stoi(argv[4]):100;
    check(5<=d && d<=31 && 0<=k && k<10000 && 0<b && b<=100000);
    Cover X{read_graph(argv[1]),{},d};
    X.split(12);
    X.order();
    auto [m,n]=X.decide(k,b);
    cout << d<<" "<<k<<" "<<b<<" "<<X.x.size()<<" "<<m<<" "<<n<<" "
         <<(n?"avoid":"hit")<<"\n";
}
#endif
