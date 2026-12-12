// Fixed denominator, all relevant numerators. No floating-point comparisons.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error "Run with assertion checks enabled"
#endif
using namespace std;
using Integer = int64_t;
using Wide = __int128_t;
using State = array<int,6>;
constexpr int scale = 1000000;

constexpr pair<Integer,Integer> bounds[]={{1,5},{5,6}};

bool meets(const State& s) {
    auto [a,b,c,d,l,r] = s;
    bool pos=false, neg=false;
    for (auto [x,h]:bounds) for (auto [y,k]:bounds) {
        Integer z=(c*x+d*h)*y-(a*x+b*h)*k;
        pos |= z>=0;
        neg |= z<=0;
    }
    return pos && neg;
}

State step(State s, bool left, int j, int mod) {
    auto [a,b,c,d,l,r]=s;
    if (left) s={b,a+j*b,d,c+j*d,(5*l+j)%mod,r};
    else s={c-j*a,d-j*b,a,b,l,(5*r+j)%mod};
    if (s[0]<0 || (!s[0] && s[1]<0))
        for (int i=0;i<4;i++) s[i]=-s[i];
    return s;
}

// A history is encoded in base 5. The last digit is the least significant.
int weight(int code,int digit) {
    int a=1,b=0,c=0,d=1;
    while (code) {
        int j=code%5;
        assert(1<=j && j<=4);
        a+=j*b; c+=j*d;
        swap(a,b); swap(c,d);
        code/=5;
    }
    int x=a+5*b, y=c+5*d;
    if ((5*a+6*b)*y < (5*c+6*d)*x) { x=5*a+6*b; y=5*c+6*d; }
    // Round 1.0017/sqrt(digit + x/y) upwards.
    int lo=0, hi=2*scale;
    while (hi-lo>1) {
        int mid=(lo+hi)/2;
        if (Wide(mid)*mid*(digit*y+x) >= Wide(1001700)*1001700*y) hi=mid;
        else lo=mid;
    }
    assert(Wide(hi)*hi*(digit*y+x) >= Wide(1001700)*1001700*y);
    return hi;
}

struct Edge { int target, cost; };
struct Row { Edge e[4]; int size=0; };
int check(int n,int m) {
    assert(1<=m && m<=3);
    int mod=1;
    for (int i=0;i<m;i++) mod*=5;
    int digits=3;
    map<State,int> index;
    vector<State> states;
    auto add=[&](State s) {
        auto [it,fresh]=index.emplace(s,int(states.size()));
        if (fresh) states.push_back(s);
        return it->second;
    };
    int roots=0;
    for (int p=4*n;p<=5*n;p++) {
        if (10*p<41*n || 25*p>113*n || gcd(p,n)!=1) continue;
        ++roots;
        add({n,3*n-p,0,-n,0,0});
        if (5*p>22*n) {
            digits=4;
            add({n,4*n-p,0,-n,0,0});
        }
    }
    assert(roots>0);
    vector<Row> graph;
    for (int k=0;k<int(states.size());++k) {
        assert(states.size()<600000);
        State u=states[k];
        for (int i=0;i<4;++i) assert(abs(u[i])<100000);
        assert(abs(Integer(u[0])*u[3]-Integer(u[1])*u[2])==n*n);
        bool left=abs(u[2]+2*u[3])<2*n;
        Row row;
        for (int j=1;j<=digits;j++) {
            int h=u[left?4:5], last=h%5;
            if (last==4 && j<3) continue;
            if ((last==1 || last==2) && j==4) continue;
            if (m>=2 && h%25==19 && j==3) continue; // 343
            State v=step(u,left,j,mod);
            if (meets(v)) row.e[row.size++]={add(v),weight(u[left?4:5],j)};
        }
        graph.push_back(row);
    }
    int size=states.size();
    constexpr Integer base=Integer(1)<<42;
    vector<Integer> x(size,base),y(size);
    for (int iter=1;iter<=3500;iter++) {
        for (int i=0;i<size;i++) {
            Wide sum=0;
            auto &r=graph[i];
            for (int j=0;j<r.size;j++) {
                auto e=r.e[j];
                sum+=Wide(e.cost)*x[e.target];
            }
            Wide w=(sum+scale-1)/scale;
            assert(0<=w && w<(Wide(1)<<61));
            y[i]=Integer(w);
        }
        swap(x,y);
        // A strict contraction of a power in the maximum row-sum norm.
        if (iter%10==0) {
            bool ok=true;
            for (int i=0;i<size;i++) if (x[i]>=base) {ok=false;break;}
            if (ok) {
                cout<<n<<" "<<roots<<" "<<m<<" "<<size<<" "<<iter<<endl;
                return roots;
            }
        }
    }
    return 0;
}

int main() {
    int total=0;
    for (int n=2;n<=100;n++) {
        if (n==7) continue; // The three sevenths have a separate test.
        int memory=1;
        if (n==3 || n==11 || n==13 || n==17 || n==31 || n==37) memory=2;
        if (n==5 || n==19) memory=3;
        int count=check(n,memory);
        assert(count>0);
        total+=count;
    }
    assert(total==1275);
}
