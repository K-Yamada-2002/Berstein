// Derived from ../ratio.cpp at ccdd15a. Split symmetric allowed sets into components.
#define WIDTH_AS_LIBRARY
#include "../../../../../../2026-12-20-width/verify.cpp"
#include <cmath>


constexpr int bound=2000;
// Components are expressed in thousandths of the hull width.
struct BandRange { Int l,h; };
vector<BandRange> pieces;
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
// The upper endpoint bound uses right - (1-child.h/1000) * lower_width.
bool possible(Node x, Node y, BandRange parent, BandRange child, Rat& l, Rat& h) {
    return clip(x.low*1000,-y.high*bound,l,h)
        && clip(-x.high*bound,y.low*1000,l,h)
        && clip(1000*x.left+child.l*x.low-parent.h*Q,
                1000*y.left+child.l*y.low-parent.h*Q,l,h)
        && clip(parent.l*Q-1000*x.right+(1000-child.h)*x.low,
                parent.l*Q-1000*y.right+(1000-child.h)*y.low,l,h);
}
bool cuts_earlier(Node x,Node y,Node u,Node v,Rat a,Rat b,BandRange child){
    auto ok=[&](Int r,Int s){
        return Wide(r)*a.q+Wide(s)*a.p<=0 && Wide(r)*b.q+Wide(s)*b.p<=0;
    };
    if(!ok(1000*u.high,-bound*v.low) || !ok(-bound*u.low,1000*v.high))return false;
    for(auto mid:pieces) {
        auto left=[&](Node x,Node u){
            return 1000*(u.right-x.left)-(1000-mid.l)*u.low-child.l*x.low;
        };
        auto right=[&](Node x,Node u){
            return 1000*(x.right-u.left)-(1000-child.h)*x.low-mid.h*u.low;
        };
        if (ok(left(x,u),left(y,v)) && ok(right(x,u),right(y,v))) return true;
    }
    return false;
}
Int upper_root(Wide v) {
    Int r=Int(sqrt((long double)v));
    while (Wide(r)*r<v) r++;
    check(0<r && r<=Q && Wide(r-1)*(r-1)<v,"bad square root");
    return r;
}
int main(int argc,char** argv) try {
    check(argc==4,"usage: omit chart rows A|B|C|forward|reverse");
    string missing=argv[3];
    int bins, direction=0;
    if (missing=="A") {
        pieces={{440,480},{520,560}};
        bins=9;
    } else if (missing=="B") {
        pieces={{440,455},{480,520},{545,560}};
        bins=11;
    } else if (missing=="C") {
        pieces={{455,545}};
        bins=16;
    } else {
        check(missing=="forward" || missing=="reverse","unknown band");
        direction=missing=="forward" ? 1 : 2;
        pieces={{440,455},{455,480},{480,520},{520,545},{545,560}};
        bins=6;
    }
    const int countBands=pieces.size();
    for (int i=0;i<countBands;i++) {
        check(pieces[i].l+pieces[countBands-1-i].h==1000,"reflection");
        if (i) check(pieces[i-1].h<=pieces[i].l,"overlap");
    }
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
    const int nb=2*bins;
    constexpr int M=4;
    vector<Rat> cuts;
    for (int a=bins;a>0;a--) cuts.push_back({bins,bins+a});
    for (int a=0;a<=bins;a++) cuts.push_back({bins+a,bins});
    // d bounds the cost of this step including the forced tails, capped at 6.
    // room is the shortest certified transferable prefix of this step.
    struct Link {int lo,hi,w; unsigned char d,room,start,end;};
    vector<vector<Link>> graph(2*countBands*N*N*nb);
    Int minimum=Q, total=0, shorter=0;
    for (int i:core) for (int j:core) if (i<=j) for (int g:{0,1}) {

        for (const auto& x:paths[i]) for (const auto& y:paths[j]) {
            int paid=x.paid+y.paid;
            if (paid>depth) break;  // make_tree uses breadth-first order.
            if (!paid) continue;
            for (int ip=0;ip<countBands;ip++) for (int ic=0;ic<countBands;ic++) {
                // 0,1,2 = A,B,C in either orientation.
                if (direction && (abs(ic-2)+3-abs(ip-2))%3!=direction) continue;
                int src=nb*(countBands*index_of(i,j,g)+ip);
                Rat l{1,2},h{2,1};
                const Node yy=g?y.reflect():y;
                if (!possible(x,yy,pieces[ip],pieces[ic],l,h)) continue;
                minimum=min(minimum,upper_root(Wide(x.low)*y.low)-1);
                // ic is in parent orientation. Restore the leading child's orientation.
                int flip=x.state>y.state?(g^y.parity):x.parity;
                int t=nb*(countBands*index_of(x.state,y.state,g^x.parity^y.parity)+(flip?countBands-1-ic:ic));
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
                        // Do not move any cut in the prescribed cycles.
                        int room=depth;
                        if (!direction) {
                            room=paid;
                            for (auto p=&x;p;p=p->prev<0?nullptr:&paths[i][p->prev])
                            for (auto q=&y;q;q=q->prev<0?nullptr:&paths[j][q->prev]) {
                                int cost=p->paid+q->paid;
                                if (!cost || cost>=room) continue;
                                if (cuts_earlier(x,yy,*p,g?q->reflect():*q,a,b,pieces[ic])) room=cost;
                            }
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
    }
    constexpr Int unit=1000000000000;
    check(minimum>=Q/(1<<14),"small contraction");
    check(total<20000000,"size bound");
    int layers=direction ? 1 : depth;
    vector<Int> v(graph.size()*layers,unit),w(v);
    cout<<"{\"core\":"<<core.size()<<",\"forced\":"<<longest<<",\"links\":"<<total
        <<",\"shortened\":"<<shorter<<",\"min_width_2p40\":"<<minimum
        <<",\"unit\":"<<unit<<",\"peaks\":[";
    const int steps=direction ? 18 : 16;
    for (int r=1;r<=steps;r++) {
        Int peak=0;
        for (size_t i=0;i<graph.size();i++) {
            if (graph[i].empty()) {
                for (int j=0;j<layers;j++) w[j*graph.size()+i]=0;
                continue;
            }
            // Difference arrays over M subdivisions, then suffix sums in room.
            Wide sums[7][M+1]={};
            for (auto e:graph[i]) {
                auto off=v.begin()+(direction ? 0 : depth-e.d)*graph.size();
                Int child=*max_element(off+e.lo,off+e.hi+1);
                Wide value=Wide(e.w)*child;
                sums[e.room][e.start]+=value;
                sums[e.room][e.end]-=value;
            }
            Wide c[M]={};
            for (int d=depth;d>depth-layers;d--) {
                Wide current=0,z=0;
                for (int a=0;a<M;a++) {
                    c[a]+=sums[d][a];
                    current+=c[a];
                    z=max(z,current);
                }
                check(z<=Wide(10*unit)*(Q/1024),"peak");
                w[(d-depth+layers-1)*graph.size()+i]=ceil_q(z,Q/1024);
            }
            peak=max(peak,w[i]);
        }
        cout<<(r==1?"":",")<<peak;
        if (r==steps && direction) {
            check(2*peak<unit,"cyclic contraction failed");
            cout<<"]}"<<endl;
        } else if (r==steps) {
            Int ratio=0,nonzero=0;
            for (size_t i=0;i<v.size();i++) {
                check(Wide(125)*w[i]<=Wide(123)*v[i],"contraction failed");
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
