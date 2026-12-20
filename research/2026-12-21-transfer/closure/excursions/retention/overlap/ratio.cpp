// Derived from ../../../mass.cpp at 252d813. Track ratios and legal changes of cuts.
#define WIDTH_AS_LIBRARY
#include "../../../../../2026-12-20-width/verify.cpp"
#include <cmath>


constexpr int bound=2000, band=26;
struct End {int state, forced;};
vector<End> skip;
struct Node {
    int state,parity,paid;
    Int left,right,low,high;
    int prev=-1,tail=0;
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
    vector<int> id(nodes.size(),-1);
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
        int p=x.prev;
        while(p>=0 && id[p]<0)p=nodes[p].prev;
        id[k]=out.size();
        out.push_back({t.state,(x.length+t.forced)&1,x.length,l.left.lo,r.right.hi,low,high,p<0?-1:id[p],k? t.forced:0});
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
    // The two centered height windows are both [(500-band)/1000,(500+band)/1000].
    Int top=500+band,bot=500-band;
    return clip(1000*a.left+bot*a.low-top*Q,
                1000*b.left+bot*b.low-top*Q,l,h)
        && clip(bot*Q-1000*a.right-top*a.high,
                bot*Q-1000*b.right-top*b.high,l,h);
}
// Every retained point of the final pair lies in the intermediate band.
bool cuts_earlier(Node x, Node y, Node u, Node v, Rat l, Rat h) {
    auto ok=[&](Int a,Int b){
        return Wide(a)*l.q+Wide(b)*l.p<=0 && Wide(a)*h.q+Wide(b)*h.p<=0;
    };
    if(!ok(1000*u.high,-bound*v.low) || !ok(-bound*u.low,1000*v.high))return false;
    Int bot=500-band,top=500+band;
    auto left=[&](Node a,Node b){
        return 1000*(b.right-a.left)-top*b.low-bot*a.low;
    };
    auto right=[&](Node a,Node b){
        return 1000*(a.right-b.left)-bot*a.low-top*b.low;
    };
    return ok(left(x,u),left(y,v)) && ok(right(x,u),right(y,v));
}
Int upper_root(Wide v) {
    Int r=Int(sqrt((long double)v));
    while (Wide(r)*r<v) r++;
    check(0<r && r<=Q && Wide(r-1)*(r-1)<v,"bad square root");
    return r;
}
int main(int argc,char** argv) try {
    check(argc==3,"usage: ratio graph unused-rows");
    S=1;
    depth=6;
    load(argv[1],argv[2]);
    check(N==78,"chart");
    tree.resize(N);
    paths.resize(N);
    vector<int> core;
    int longest=0;
    for (int i=0;i<N;i++) {
        check(sides[i].partial<0 && sides[i].second<0,"ordinary states required");
        int j=i,d=0;
        while (count(sides[j].next.begin(),sides[j].next.end(),-1)==2) {
            j=*max_element(sides[j].next.begin(),sides[j].next.end());
            check(++d<=2,"forced run");
        }
        skip.push_back({j,d});
        longest=max(longest,d);
        if (!d) core.push_back(i);
    }
    for (int i:core) prepare(i);
    constexpr int bins=32, nb=2*bins, M=4;
    vector<Rat> cuts;
    for (int a=bins;a>0;a--) cuts.push_back({bins,bins+a});
    for (int a=0;a<=bins;a++) cuts.push_back({bins+a,bins});
    // d bounds the cost of this step including the forced tails, capped at 6.
    // room is the shortest certified transferable prefix of this step.
    struct Link {int lo,hi,w; unsigned char d,room,start,end;};
    vector<vector<Link>> graph(2*N*N*nb);
    Int minimum=Q, total=0, shorter=0;
    for (int i:core) for (int j:core) if (i<=j) for (int g:{0,1}) {
        int src=nb*index_of(i,j,g);
        for (const auto& x:paths[i]) for (const auto& y:paths[j]) {
            int paid=x.paid+y.paid;
            if (paid>depth) break;  // make_tree uses breadth-first order.
            if (!paid) continue;
            Rat l{1,2},h{2,1};
            const Node yy=g?y.reflect():y;
            if (!possible(x,yy,l,h)) continue;
            minimum=min(minimum,upper_root(Wide(x.low)*y.low)-1);
            int t=nb*index_of(x.state,y.state,g^x.parity^y.parity);
            int weight=int(ceil_q(upper_root(Wide(x.high)*y.high),1024));
            auto d=static_cast<unsigned char>(min(depth,paid+x.tail+y.tail));
            for (int k=0;k<nb;k++) {
                if (less_than(cuts[k+1],l) || less_than(h,cuts[k])) continue;
                auto knot=[&](int s) {
                    Rat a=cuts[k],b=cuts[k+1];
                    return Rat{a.p*(M-s)+b.p*s,a.q*(M-s)+b.q*s};
                };
                bool first=true;
                for (unsigned char m=0;m<M;m++) {
                    Rat a=max(knot(m),l,less_than), b=min(knot(m+1),h,less_than);
                    if (less_than(b,a)) continue;
                    // The ratio after this step is t_parent * width(y) / width(x).
                    int lo=0,hi=nb-1;
                    while (lo<nb && Wide(cuts[lo+1].p)*a.q*x.high<Wide(cuts[lo+1].q)*a.p*y.low) lo++;
                    while (hi>=0 && Wide(cuts[hi].p)*b.q*x.low>Wide(cuts[hi].q)*b.p*y.high) hi--;
                    check(lo<=hi,"empty");
                    if (x.state>y.state) {
                        swap(lo,hi);
                        lo=nb-1-lo;
                        hi=nb-1-hi;
                    }
                    int room=paid;
                    for (auto p=&x;p;p=p->prev<0?nullptr:&paths[i][p->prev])
                    for (auto q=&y;q;q=q->prev<0?nullptr:&paths[j][q->prev]) {
                        int cost=p->paid+q->paid;
                        if (!cost || cost>=room) continue;
                        if (cuts_earlier(x,yy,*p,g?q->reflect():*q,a,b)) room=cost;
                    }
                    // Compress adjacent subdivisions only within this one word pair.
                    auto& z=graph[src+k];
                    if (!first && z.back().end==m && z.back().lo==t+lo &&
                        z.back().hi==t+hi && z.back().room==room) {
                        z.back().end++;
                    } else {
                        z.push_back({t+lo,t+hi,weight,d,static_cast<unsigned char>(room),m,
                                     static_cast<unsigned char>(m+1)});
                        first=false;
                        total++;
                        if (room<paid) shorter++;
                    }
                }
            }
        }
    }
    constexpr Int unit=1000000000000;
    check(minimum>=Q/(1<<14),"small contraction");
    check(total<20000000,"size bound");
    vector<Int> v(graph.size()*depth,unit),w(v);
    cout<<"{\"core\":"<<core.size()<<",\"forced\":"<<longest<<",\"links\":"<<total
        <<",\"shortened\":"<<shorter<<",\"min_width_2p40\":"<<minimum
        <<",\"unit\":"<<unit<<",\"peaks\":[";
    for (int r=1;r<=16;r++) {
        Int peak=0;
        for (size_t i=0;i<graph.size();i++) {
            if (graph[i].empty()) {
                for (int j=0;j<depth;j++) w[j*graph.size()+i]=0;
                continue;
            }
            // Difference arrays over M subdivisions, then suffix sums in room.
            Wide sums[7][M+1]={};
            for (auto e:graph[i]) {
                auto off=v.begin()+(depth-e.d)*graph.size();
                Int child=*max_element(off+e.lo,off+e.hi+1);
                Wide value=Wide(e.w)*child;
                sums[e.room][e.start]+=value;
                sums[e.room][e.end]-=value;
            }
            Wide c[M]={};
            for (int d=depth;d;d--) {
                Wide current=0,z=0;
                for (int a=0;a<M;a++) {
                    c[a]+=sums[d][a];
                    current+=c[a];
                    z=max(z,current);
                }
                check(z<=Wide(4*unit)*(Q/1024),"peak");
                w[(d-1)*graph.size()+i]=ceil_q(z,Q/1024);
            }
            peak=max(peak,w[i]);
        }
        cout<<(r==1?"":",")<<peak;
        if (r==16) {
            Int ratio=0,nonzero=0;
            for (size_t i=0;i<v.size();i++) {
                check(Wide(200)*w[i]<=Wide(199)*v[i],"contraction failed");
                if (v[i]) {
                    nonzero++;
                    ratio=max(ratio,ceil_q(Wide(unit)*w[i],v[i]));
                }
            }
            cout<<"],\"ratio\":"<<ratio<<",\"nonzero\":"<<nonzero<<"}"<<endl;
        }
        v.swap(w);
    }
} catch (const exception& e) {
    cerr<<e.what()<<endl;
    return 1;
}
