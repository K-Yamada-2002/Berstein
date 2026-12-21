// Derived from ../../stay.cpp at ccdd15a. Require all three visits and a consecutive pair of visits to A.
#define WIDTH_AS_LIBRARY
#include "../../../../../../2026-12-20-width/verify.cpp"
#include <cmath>

struct Child {
    int state,n;
    Int left,right,lo,hi;
};
vector<vector<Child>> arms;
vector<int> states;
int bins,numerator,halfband;
constexpr Int U=Q;
constexpr Int V=1<<30;
// Process low bits first. The final exponent is numerator / 128.
Int power(Int x) {
    check(0<x && x<=Q,"width");
    Int v=Q;
    for (int bit=1;bit<=64;bit*=2) {
        Wide t=Wide(v)*((numerator&bit)?x:Q);
        v=Int(sqrt((long double)t));
        while (Wide(v)*v>t) v--;
        while (Wide(v+1)*(v+1)<=t) v++;
        check(0<=v && v<=Q && Wide(v)*v<=t,"bad root");
    }
    return v;
}
void setup(int i) {
    make_tree(i);
    for (const auto& x:tree[i]) {
        if (!x.length || find(states.begin(),states.end(),x.state)==states.end()) continue;
        auto l=x.segments.front(), r=x.segments.back();
        Int delta=sides[i].shape.hi-sides[i].shape.lo;
        Int factor=Q+ceil_q(Wide(delta)*(sides[i].M.hi-sides[i].m.lo),Q);
        Int lo=min(l.width().lo,r.width().lo);
        Int hi=min(Q,ceil_q(Wide(min(l.width().hi,r.width().hi))*factor,Q));
        check(0<lo && lo<=hi && hi<=Q,"bounds");
        arms[i].push_back({x.state,x.length,l.left.lo,r.right.hi,lo,hi});
    }
}
int key(int i,int j,int parity) {
    return 2*(min(i,j)*N+max(i,j))+parity;
}
struct Edge {
    int target,prev;
    Int a,b,weight;
};
struct Option {int target,prev;Int weight;int mask;};
using Schedule=vector<Option>;
Schedule build(int i,int j,int g,int t) {
    vector<Edge> edges;
    int scale=2*bins;
    auto project=[&](Int x,Int y,bool upper){
        int k=t+(upper==(y>x));
        Wide w=Wide(scale)*x+Wide(k)*y;
        return upper?ceil_q(w,scale+k):floor_q(w,scale+k);
    };
    for (const Child& x:arms[i]) for (const Child& y:arms[j]) {
        if (x.n+y.n>depth) break;
        if (2*t*y.lo<scale*x.hi || (t+1)*y.hi>2*scale*x.lo) continue;
        Int slack=(500000-halfband);
        Int a=project(x.left+slack*x.lo/1000000,(g?Q-y.right:y.left)+slack*y.lo/1000000,false);
        Int b=project(x.right-slack*x.lo/1000000,(g?Q-y.left:y.right)-slack*y.lo/1000000,true);
        if (1000000*a<=Q*slack || 1000000*(Q-b)<=Q*slack) continue;
        Int low=project(x.lo,y.lo,false);
        check(0<=a && a<b && b<=Q && b-a>=2*halfband*low/1000000,"coordinates");
        edges.push_back({key(x.state,y.state,g^((x.n+y.n)&1)),0,a,b,power(low)});
    }
    sort(edges.begin(),edges.end(),[](auto& x,auto& y){return x.b<y.b;});
    // All predecessors before prev end strictly left of this box.
    for (auto& x:edges) x.prev=lower_bound(edges.begin(),edges.end(),x.a,
            [](auto& y,Int z){return y.b<z;})-edges.begin();
    Schedule result;
    result.reserve(edges.size());
    for (auto& e:edges) result.push_back({e.target,e.prev,e.weight,
        480*Q<1000*e.a && 1000*e.b<520*Q ? 1 :
        ((455*Q<1000*e.a && 1000*e.b<480*Q) || (520*Q<1000*e.a && 1000*e.b<545*Q)) ? 2 :
        (1000*e.a>545*Q || 1000*e.b<455*Q ? 4 : 0)});
    return result;
}

int main(int argc,char**argv) try {
    check(argc==6,"usage: branch graph full bins numerator halfband");
    S=1; bins=stoi(argv[3]);numerator=stoi(argv[4]);depth=6;halfband=stoi(argv[5]);
    check(halfband==60000 && 1<=bins && bins<=64 && 1<=numerator && numerator<=127 && depth==6,"parameters");
    load(argv[1],argv[2]);
    check(N==78,"graph size");
    int s;
    while (cin>>s) {
        check(0<=s && s<N && find(states.begin(),states.end(),s)==states.end(),"state");
        check(count(sides[s].next.begin(),sides[s].next.end(),-1)<=1,"forced");
        states.push_back(s);
    }
    check(!states.empty(),"no states");
    arms.resize(N);
    tree.resize(N);
    for (int i:states) setup(i);
    using Family=vector<Schedule>;
    vector<Family> graph(2*N*N);
    vector<int> keys;
    Int moves=0;
    for (int i:states) for (int j:states) if (i<=j) for(int g:{0,1}) {
        int k=key(i,j,g);
        keys.push_back(k);
        for (int t=bins;t<2*bins;t++) {
            auto z=build(i,j,g,t);
            if (i!=j) {
                auto w=build(j,i,g,t);
                moves+=w.size();
                graph[k].push_back(std::move(w));
            }
            moves+=z.size();
            graph[k].push_back(std::move(z));
        }
    }
    vector<vector<Int>> v(16,vector<Int>(graph.size(),0)),w(v);
    fill(v[0].begin(),v[0].end(),V);
    vector<Int> dp;
    cout<<"{\"pairs\":"<<keys.size()<<",\"moves\":"<<moves<<",\"unit\":"<<V<<",\"steps\":[";
    for (int n=0;n<28;n++) {
        cout<<(n?",":"")<<"[";
        Int done=0;
        for (int mask=0;mask<16;mask++) {
            Int low=V*1000;
            for (int k:keys) {
                Int best=V*1000;
                for (const auto& z:graph[k]) {
                    dp.resize(z.size()+1);
                    dp[0]=0;
                    for (int i=0;i<int(z.size());i++) {
                        auto e=z[i];
                        check(e.prev<=i,"bad order");
                        // Bit 8 requests AA. While waiting for AA, a cleared
                        // low bit means the preceding step certified A.
                        int next=mask & ~e.mask;
                        if (mask & 8) {
                            if (!(e.mask & 1)) next |= 1;
                            else if (!(mask & 1)) next &= ~8;
                        }
                        dp[i+1]=max(dp[i],dp[e.prev]+floor_q(Wide(e.weight)*v[next][e.target],U));
                    }
                    best=min(best,dp.back());
                }
                w[mask][k]=best;
                low=min(low,best);
            }
            cout<<(mask?",":"")<<low;
            done=low;
        }
        cout<<"]"<<flush;
        v.swap(w);
        if (done>=V) break;
    }
    cout<<"]}"<<endl;
} catch(const exception& e) {
    cerr<<e.what()<<endl;return 1;
}
