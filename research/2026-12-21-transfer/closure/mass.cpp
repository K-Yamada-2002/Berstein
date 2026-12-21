// Upper bounds on all itineraries, independent of a partition into rows.
#define WIDTH_AS_LIBRARY
#include "../../2026-12-20-width/verify.cpp"
#include <cmath>


int bound, band;
struct End {int state, parity;};
vector<End> skip;
struct Node {
    int state,parity,paid;
    Int left,right,low,high;
    Node reflect() const {
        return {state,parity,paid,Q-right,Q-left,low,high};
    }
};
vector<vector<Node>> paths;
int index_of(int i,int j,int g) {
    return (min(i,j)*N+max(i,j))*2+g;
}
void prepare(int i) {
    make_tree(i);
    auto& nodes=tree[i];
    auto& out=paths[i];
    for (int k=0;k<int(nodes.size());k++) {
        auto& x=nodes[k];
        // Each nonempty prefix ends just after the last free choice.
        if (k && nodes[x.prev].end-nodes[x.prev].first==1) continue;
        auto l=x.segments.front(), r=x.segments.back();
        // The change in normalized coordinates is a logistic map.
        // Its derivative is between 1/factor and factor.
        Int delta=sides[i].shape.hi-sides[i].shape.lo;
        Int factor=Q+ceil_q(Wide(delta)*(sides[i].M.hi-sides[i].m.lo),Q);
        Int low=floor_q(Wide(max(l.width().lo,r.width().lo))*Q,factor);
        Int high=min(Q,ceil_q(Wide(min(l.width().hi,r.width().hi))*factor,Q));
        if (l.left.lo+l.right.lo>=Q || r.left.hi+r.right.hi<=Q)
            high=min(high,max(l.width().hi,r.width().hi));
        low=max(low,min(l.width().lo,r.width().lo));
        if (!k) low=high=Q;
        check(0<low && low<=high && high<=Q,"invalid width");
        auto t=skip[x.state];
        out.push_back({t.state,(x.length+t.parity)&1,x.length,l.left.lo,r.right.hi,low,high});
    }
    vector<Axis>().swap(nodes);
}
struct Rat {Int p,q;};
bool less_than(Rat a,Rat b) {return Wide(a.p)*b.q<Wide(b.p)*a.q;}
// Test a+b*t <= 0. Coefficients are in units 1/(1000*Q).
bool clip(Int a, Int b, Rat& lo,Rat& hi) {
    if (!b) return a<=0;
    if (b<0) {
        if (less_than(lo,{a,-b})) lo={a,-b};
    } else if (less_than({-a,b},hi)) hi={-a,b};
    return !less_than(hi,lo);
}
bool possible(const Node& a, const Node& b, Rat& l, Rat& h) {
    if (!clip(a.low*1000,-b.high*bound,l,h) ||
        !clip(-a.high*bound,b.low*1000,l,h)) return false;
    if (!band) return true;
    // The two centered height windows are both [(500-band)/1000,(500+band)/1000].
    Int top=500+band,bot=500-band;
    return clip(1000*a.left+bot*a.low-top*Q,
                1000*b.left+bot*b.low-top*Q,l,h)
        && clip(bot*Q-1000*a.right-top*a.high,
                bot*Q-1000*b.right-top*b.high,l,h);
}
Int upper_root(Wide v) {
    Int r=Int(sqrt((long double)v));
    while (Wide(r)*r<v) r++;
    check(0<r && r<=Q && Wide(r-1)*(r-1)<v,"bad square root");
    return r;
}
struct Event {Rat at; int child; Int weight;};
using Edges=vector<Event>;
int main(int argc,char** argv) try {
    check(argc==6,"mass chart rows digits R_milli halfwidth_milli");
    S=1; depth=stoi(argv[3]);bound=stoi(argv[4]);band=stoi(argv[5]);
    check(1<=depth && depth<=8 && 1000<=bound && bound<=10000 &&
          0<=band && band<=500,"bad parameters");
    load(argv[1],argv[2]);
    tree.resize(N);
    paths.resize(N);
    vector<int> core;
    for (int i=0;i<N;i++) {
        check(sides[i].partial<0 && sides[i].second<0,"ordinary states required");
        int j=i,d=0;
        while (count(sides[j].next.begin(),sides[j].next.end(),-1)==2) {
            j=*max_element(sides[j].next.begin(),sides[j].next.end());
            check(++d<N,"forced cycle");
        }
        skip.push_back({j,d&1});
        if (!d) core.push_back(i);
    }
    for (int i:core) prepare(i);
    vector<Edges> edges(2*N*N);
    Int pairs=0, events=0;
    for (int i:core) for (int j:core) if (i<=j) for (int g:{0,1}) {
        auto& row=edges[index_of(i,j,g)];

        for (auto& x:paths[i]) for (auto& y:paths[j]) {
            if (x.paid+y.paid>depth) break;
            if (!x.paid && !y.paid) continue;
            bool same=i==j && &x==&y;
            // Simulate a diagonal jump by single equal choices. Intermediate
            // vertices need not meet any condition on ratios or heights.
            Rat l{1000,bound},h{bound,1000};
            if (same ? x.paid!=1 : !possible(x,g?y.reflect():y,l,h)) continue;
            int t=index_of(x.state,y.state,g^x.parity^y.parity);
            Int weight=upper_root(Wide(x.high)*y.high);
            row.push_back({l,t,weight});
            row.push_back({h,t,-weight});
            pairs++;
        }
        sort(row.begin(),row.end(),[](const Event& a,const Event& b){
            if (less_than(a.at,b.at)) return true;
            if (less_than(b.at,a.at)) return false;
            return a.weight>b.weight;  // starts precede stops
        });
        events+=row.size();
    }
    constexpr Int unit=1000000000000;
    vector<Int> v(edges.size(),unit),w(v);
    cout<<"{\"digits\":"<<depth<<",\"ratio\":"<<bound<<",\"band\":"<<band
        <<",\"branching\":"<<core.size()<<",\"pairs\":"<<pairs<<",\"events\":"<<events
        <<",\"unit\":"<<unit<<",\"maxima\":[";
    for (int r=1;r<=80;r++) {
        Int peak=0;
        for (int i=0;i<int(edges.size());i++) {
            Wide z=0;
            Wide total=0;
            for (const auto& e:edges[i]) {
                total+=Wide(e.weight)*v[e.child];
                z=max(z,total);
            }
            check(total==0,"unbalanced");
            check(z/Q<Wide(1)<<61,"overflow");
            w[i]=ceil_q(z,Q);
            peak=max(peak,w[i]);
        }
        cout<<(r==1?"":",")<<peak;
        if (peak<unit || peak>unit*1000) break;
        v.swap(w);
    }
    cout<<"]}"<<endl;
} catch(const exception& e) {
    cerr<<e.what()<<endl;return 1;
}
