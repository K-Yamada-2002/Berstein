// Integer unions in both directions on the output of images.py.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error enable assertions
#endif

using namespace std;
using S = int64_t;
using W = __int128;
constexpr S Q = S(1) << 55;
constexpr S unit = S(1000000000000);
using I = pair<S,S>;

struct Row {
    string word;
    S width;
    vector<I> segments;
};

struct Longest {
    S margin,L=0,H=0,best=0,count=0;
    bool started=false;
    explicit Longest(S a):margin(a) {}
    void feed(I pt) {
        S a=pt.first-margin, b=pt.second+margin;
        assert(a<b);
        if (!started || H<a) {
            started=true;
            ++count;
            L=a;
            H=b;
        } else {
            assert(L<=a);
            H=max(H,b);
        }
        best=max(best,H-L);
    }
};

struct Bound {
    S v=0,d=0,scaled=0;
    string a,b;
    void take(S x,S y,const Row& first,const Row& second) {
        assert(x>0 && y>0);
        if (!d || W(x)*d<W(v)*y) {
            v=x;
            d=y;
            a=first.word;
            b=second.word;
        }
    }
    void print(int up) {
        assert(d>0 && v<=6*Q);
        W t=(W(v)*unit+(up?d-1:0))/d;
        assert(t>=0 && t<100000*unit);
        scaled=S(t);
        cout<<" "<<scaled<<" "<<a<<" "<<b;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n,k,r,cnt;
    while (cin>>n>>k>>r>>cnt) {
        assert(n>=0 && n<=15 && k>=2 && 2*n+k<=37);
        assert(0<r && r<=100000 && r<=cnt && cnt<=500000);
        S scale=Q>>(2*n);
        int total=0;
        vector<Row> a(r);
        for (auto& u:a) {
            int len;
            cin>>u.word>>u.width>>len;
            assert(cin && len>0 && len<=cnt && 4<u.width && u.width<Q);
            u.segments.resize(len);
            for (auto& v:u.segments) {
                cin>>v.first>>v.second;
                assert(cin && -Q<v.first && v.second<2*Q && v.second-v.first>4);
            }
            assert(total<=cnt-len);
            total+=len;
        }
        assert(total==cnt);
        vector<I> s;
        for (S sign:{1,-1}) {
            Bound B[4];
            S tests=0,visits=0,amb=0,full=0;
            for (int i=0;i<r;i++) for (int j=i;j<r;j++) {
                auto &u=a[i],&v=a[j];
                s.clear();
                for (auto x:u.segments) for (auto y:v.segments) {
                    if (sign==1) s.emplace_back(x.first+y.first,x.second+y.second);
                    else s.emplace_back(x.first-y.second,x.second-y.first);
                }
                sort(s.begin(),s.end());
                Longest lo(-4),hi(4);
                for (auto z:s) {
                    lo.feed(z);
                    hi.feed(z);
                }
                assert(lo.count>=hi.count && lo.best<=hi.best);
                ++tests;
                visits+=S(s.size());
                amb+=lo.count!=hi.count;
                full+=lo.count==1;
                B[0].take(lo.best,scale,u,v);
                B[1].take(hi.best,scale,u,v);
                S d=max(u.width,v.width);
                B[2].take(lo.best,d+4,u,v);
                B[3].take(hi.best,d-4,u,v);
            }
            cout<<n<<" "<<k<<" "<<r<<" "<<cnt<<" "<<sign<<" "<<tests<<" "<<visits<<" "<<amb<<" "<<full;
            for (int j=0;j<4;j++) B[j].print(j%2);
            assert(B[0].scaled<=B[1].scaled && B[2].scaled<=B[3].scaled);
            cout<<"\n";
        }
    }
    assert(cin.eof());
}
