// Derived from 2026-12-12-adaptive-bins/verify.cpp. The fixed table
// records finite error levels. Only positive gains are permitted.
// Scores choose paths. check_chain proves each one with integer bounds.
#define main original_auditor_main
#include "audit-closure.cpp"
#undef main
#include <cmath>
#include <utility>

using namespace audit;
using namespace std;
using Mask = uint64_t;
constexpr int atoms = 64;

Mask span_mask(int a, int b) {
    return (~Mask(0) << a) & (~Mask(0) >> (atoms-b));
}

#include "common.h"
struct Chart {
    Input data;
    int n, width, parts, radius;
    vector<Range> cuts;
    vector<Mask> bits;
    int levels;
    vector<int> base;

    Chart(const char *graph, const char *powers, const char *mask)
        : data(read_input(graph)), n(data.states), width(data.last) {
        for (auto& s : data.sides) {
            prepare_differences(s);
            for(auto d:s.differences)
                require(-2*unit<=d.lower && d.upper<=2*unit,"delta overflow");
        }
        require(data.first == -width && width > 0 && width <= 500 && n <= 100 &&
                data.types == atoms, "unexpected geometry");
        // These check the original input only. Actual knots use fraction().
        for (int i=0; i<atoms; i++)
            require(data.bands[i].lower == i*(unit/atoms) &&
                    data.bands[i].upper == (i+1)*(unit/atoms), "unexpected target knots");
        ifstream grid(powers);
        int w=0;
        grid >> w >> parts;
        require(grid && w == width && parts >= 1 && parts <= 16, "wrong grid");
        radius = 2*width*parts;
        for (int j=-radius; j<=radius; j++) {
            cuts.push_back(read_range(grid));
            if (j%parts == 0 && -width <= j/parts && j/parts <= width) {
                Range r = data.grid[width+j/parts];
                require(r.lower == cuts.back().lower && r.upper == cuts.back().upper,
                        "inconsistent ratio cuts");
            }
        }
        ifstream in(mask, ios::binary);
        base=initial_levels(data);
        in.seekg(0,ios::end);
        levels=int(in.tellg()/(n*n*width*8))-1;
        require(levels>0 && levels<=60,"bad depth");
        in.seekg(0);
        bits.resize((levels+1)*n*n*width);
        for (auto& word : bits) {
            unsigned char bytes[8];
            in.read(reinterpret_cast<char*>(bytes),8);
            require(bool(in), "short bitmap");
            for (int i=0; i<8; i++) word |= Mask(bytes[i]) << (8*i);
        }
        require(in.peek() == EOF, "extra bitmap bytes");
        int cells=n*n*width;
        for(int i=0;i<cells;i++) require(bits[i]==~Mask(0),"missing base");
        for(int i=cells;i<int(bits.size());i++)
            require(!(bits[i]&~bits[i-cells]),"non-nested levels");

    }

    Range cut(int e) const { return cuts.at(radius+e); }

    // The reciprocal of [P^k,P^(k+1)] is the bin indexed by -1-k.
    Mask row(int g, int k, int t) const {
        if (k >= 0) { g = (g%n)*n + g/n; k = -1-k; }
        if(t>levels) return 0;
        return bits.at((g+n*n*max(0,t))*width+width+k);
    }

    int gain(int g,const Transition& x,const Transition& y) const {
        auto wt=[&](int i){return 2+data.sides[i].parity;};
        Wide num=Wide(x.derivative.upper)*y.derivative.upper*wt(x.state)*wt(y.state);
        Wide den=Wide(unit)*unit*wt(g/n)*wt(g%n);
        int d=0;
        while (2*num<=den) { num*=2; d++; }
        return d;
    }
    Integer knot(int i,int j) const {
        return fraction(data.sides[i],j);
    }
};

struct Point { int u, v, knot; };
struct Hop {
    int pair_id, first_bin, last_bin, begin, end;
};
struct Box {
    const Chart& c;
    int t, g, k, start, stop;  // start and stop are fine exponents, inclusive cuts
    const Side &left, &right;
    Range ratio;

    Box(const Chart& chart, int level, int geom, int bin, int a, int b)
        : c(chart), t(level), g(geom), k(bin), start(k*c.parts+a), stop(k*c.parts+b),
          left(c.data.sides[g/c.n]), right(c.data.sides[g%c.n]),
          ratio{c.cut(start).lower, c.cut(stop).upper} {}

    bool ge(Point a, Point b) const {
        // Couple the two endpoints on each side. The mass on low-low
        // varies between its two extreme values. Either is a valid bound.
        auto lower=[&](const Side& s,int u,int v) {
            const auto& A=s.transitions[u];
            const auto& B=s.transitions[v];
            Integer r=c.knot(A.state,a.knot)/(unit/1024);
            Integer t=c.knot(B.state,b.knot)/(unit/1024);
            auto delta=[&](int i,int j){return s.delta(A.endpoint[i],B.endpoint[j]).lower;};
            auto cost=[&](Integer z) {
                return z*delta(0,0)+(1024-r-z)*delta(0,1)
                    +(1024-t-z)*delta(1,0)+(r+t+z-1024)*delta(1,1);
            };
            return max(cost(1024-max(r,t)),cost(max<Integer>(0,1024-r-t)));
        };
        Integer x=lower(left,a.u,b.u), y=lower(right,a.v,b.v);
        return Wide(x)*unit + Wide(y)*(y < 0 ? ratio.upper : ratio.lower) >= 0;
    }

    // Check the entire ratio image directly against the proposed outer cuts.
    // Integer cross products compare the derivative factor to powers of P.
    void check_hop(Hop h, Pair p) const {
        const auto &x = left.transitions[p.left], &y = right.transitions[p.right];
        require(x.state >= 0 && y.state >= 0 && (!p.spine || (x.spine && y.spine)),
                "illegal step");
        int a = h.first_bin, b = h.last_bin;
        require(-c.width <= a && a <= b && b < c.width, "outside chart");
        if (x.constant && x.constant == y.constant) {
            require(a <= k && k <= b, "missed unchanged ratio");
        } else {
            auto l = c.cut(a*c.parts-start), r = c.cut((b+1)*c.parts-stop);
            require(Wide(y.derivative.lower)*unit >= Wide(l.upper)*x.derivative.upper &&
                    Wide(y.derivative.upper)*unit <= Wide(r.lower)*x.derivative.lower,
                    "child ratio escapes");
        }
        require(0 <= h.begin && h.begin < h.end && h.end <= atoms, "bad child band");
        int d=c.gain(g,x,y);
        require(d>0,"nondecreasing level");
        Mask need = span_mask(h.begin,h.end);
        for (int j=a; j<=b; j++)
            require((c.row(x.state*c.n+y.state,j,t-d) & need) == need, "missing child");
    }

    Mask check_chain(int a, int b, const vector<Hop>& path) const {
        require(0 <= a && a < b && b <= atoms && !path.empty(), "bad claim");
        Point front{0,0,a};
        for (auto h : path) {
            Pair p = c.data.pairs.at(h.pair_id);
            check_hop(h,p);
            require(ge(front,{p.left,p.right,h.begin}), "gap before donor");
            front = {p.left,p.right,h.end};
        }
        require(ge(front,{0,0,b}), "missed final target");
        return span_mask(a,b);
    }
};

// Search for chains. Samples and move order can only affect whether we
// find a proof. Every piece returned to the driver goes through check_chain.
struct Axis { double offset, size; };

double middle(Range v) { return (v.lower+v.upper)/(2.0*unit); }

Axis sample(const Side& s, const Transition& x) {
    double r = double(s.shape.lower)/unit;
    double a = middle(s.tails[s.anchor]);
    auto value = [&](int i) {
        double y = middle(s.tails[i]);
        return (s.parity ? -1 : 1)*(y-a)*(1+r*a)/(1+r*y);
    };
    double first = value(x.endpoint[0]);
    return {first,value(x.endpoint[1])-first};
}

struct Offer {
    int id, g, lo, hi, gain;
    Axis x,y;
};

vector<Offer> menu(const Chart& c, int g) {
    const auto &left=c.data.sides[g/c.n], &right=c.data.sides[g%c.n];
    vector<Offer> offers;
    for (int i=0; i<int(c.data.pairs.size()); i++) {
        auto p=c.data.pairs[i];
        auto &x=left.transitions[p.left], &y=right.transitions[p.right];
        if (x.state<0 || y.state<0 || (p.spine && (!x.spine || !y.spine))) continue;
        int lo=0, hi=0;
        if (!(x.constant && x.constant==y.constant)) {
            auto l=x.derivative, r=y.derivative;
            auto a=upper_bound(c.cuts.begin(),c.cuts.end(),Wide(r.lower)*unit,
                [&](Wide z,Range v){return z<Wide(v.upper)*l.upper;});
            auto b=lower_bound(c.cuts.begin(),c.cuts.end(),Wide(r.upper)*unit,
                [&](Range v,Wide z){return Wide(v.lower)*l.lower<z;});
            lo=int(a-c.cuts.begin())-c.radius-1;
            hi=int(b-c.cuts.begin())-c.radius;
        }
        if (lo<=-c.radius || hi>=c.radius) continue;
        int d=c.gain(g,x,y);
        if (!d) continue;
        offers.push_back({i,x.state*c.n+y.state,lo,hi,d,sample(left,x),sample(right,y)});
    }
    stable_sort(offers.begin(),offers.end(),[](const Offer& a,const Offer& b) {
        return a.x.size*a.y.size > b.x.size*b.y.size;
    });
    // Restrict discovery only. Every accepted step is checked directly.
    if (offers.size()>180) offers.resize(180);
    return offers;
}

int floor_div(int i,int d) { return i<0 ? -1-((-1-i)/d) : i/d; }

Mask cover(const Box& box, const vector<Offer>& offers, Mask need) {
    const Chart& c=box.c;
    double r=(middle(c.cut(box.start))+middle(c.cut(box.stop)))/2;
    constexpr double eps=1e-12;
    Mask covered=0;
    vector<Hop> path;
    while (need) {
        int j=__builtin_ctzll(need);
        int pos=j;
        Point front{0,0,j};
        double where=(sample(box.left,box.left.transitions[0]).size*c.knot(box.g/c.n,j)
                    +r*sample(box.right,box.right.transitions[0]).size*c.knot(box.g%c.n,j))/unit;
        path.clear();
        size_t used=0;
        while (pos<atoms && (need>>pos)) {
            double best=where+eps;
            Hop chosen{-1,0,0,0,0};
            for (int i=0; i<int(offers.size()); i++) {
                const auto& o=offers[i];
                double l=o.x.offset+r*o.y.offset, w=o.x.size+r*o.y.size;
                if (l>where+eps || l+w<=best) continue;
                int a=floor_div(box.start+o.lo,c.parts);
                int b=floor_div(box.stop+o.hi-1,c.parts);
                if (a < -c.width || b >= c.width) continue;
                Mask bits=c.row(o.g,a,box.t-o.gain);
                for (int k=a+1; bits && k<=b; k++) bits &= c.row(o.g,k,box.t-o.gain);
                auto at=[&](int m) {
                    return l+(o.x.size*c.knot(o.g/c.n,m)+r*o.y.size*c.knot(o.g%c.n,m))/unit;
                };
                Pair p=c.data.pairs[o.id];
                while (bits) {
                    int x=__builtin_ctzll(bits);
                    if (at(x)>where+eps) break;
                    Mask stop=(~bits)&(~Mask(0)<<x);
                    int y=stop ? __builtin_ctzll(stop) : atoms;
                    bits ^= span_mask(x,y);
                    double end=at(y);
                    if (end<=best || !box.ge(front,{p.left,p.right,x})) continue;
                    best=end;
                    chosen={o.id,a,b,x,y};
                    break;
                }
                if (chosen.pair_id>=0 && i>=32) break;
            }
            if (chosen.pair_id<0) break;
            path.push_back(chosen);
            auto p=c.data.pairs[chosen.pair_id];
            front={p.left,p.right,chosen.end};
            where=best;
            while (pos<atoms && box.ge(front,{0,0,pos+1})) {
                pos++;
                used=path.size();
            }
        }
        if (pos>j) {
            path.resize(used);
            covered |= box.check_chain(j,pos,path);
        }
        need &= ~span_mask(j,max(j+1,pos));
    }
    return covered;
}

// If greedy choices get stuck, keep every reachable right endpoint.
// This is only used on individual atoms still missing in a refined box.
Mask retry(const Box& box, const vector<Offer>& offers, int j) {
    const Chart& c=box.c;
    vector<Hop> choices;
    for (const auto& o : offers) {
        int a=floor_div(box.start+o.lo,c.parts);
        int b=floor_div(box.stop+o.hi-1,c.parts);
        if (a < -c.width || b >= c.width) continue;
        Mask bits=c.row(o.g,a,box.t-o.gain);
        for (int k=a+1; bits && k<=b; k++) bits &= c.row(o.g,k,box.t-o.gain);
        while (bits) {
            int x=__builtin_ctzll(bits);
            Mask stop=(~bits)&(~Mask(0)<<x);
            int y=stop ? __builtin_ctzll(stop) : atoms;
            choices.push_back({o.id,a,b,x,y});
            bits ^= span_mask(x,y);
        }
    }
    vector<int> parent(choices.size(),-2), queue{-1};
    for (size_t s=0; s<queue.size(); s++) {
        int from=queue[s];
        Point front{0,0,j};
        if (from>=0) {
            auto h=choices[from];
            Pair p=c.data.pairs[h.pair_id];
            front={p.left,p.right,h.end};
        }
        for (int i=0; i<int(choices.size()); i++) {
            if (parent[i]!=-2) continue;
            auto h=choices[i];
            Pair p=c.data.pairs[h.pair_id];
            if (!box.ge(front,{p.left,p.right,h.begin})) continue;
            parent[i]=from;
            if (box.ge({p.left,p.right,h.end},{0,0,j+1})) {
                vector<Hop> path;
                for (int t=i; t>=0; t=parent[t]) path.push_back(choices[t]);
                reverse(path.begin(),path.end());
                return box.check_chain(j,j+1,path);
            }
            queue.push_back(i);
        }
    }
    return 0;
}

int main(int argc,char **argv) {
    require(argc==4,"graph.dat powers levels");
    const Chart c(argv[1],argv[2],argv[3]);
    long long rows=0, split=0, failures=0, retries=0;
    for (int g=0; g<c.n*c.n; g++) {
        auto offers=menu(c,g);
        for (int k=-c.width; k<0; k++) {
            // The maximum level of an atom also proves every lower level.
            int first=c.base[g*c.width+c.width+k]+1;
            for(int h=first;h<=c.levels;h++) {
                Mask want=c.row(g,k,h)&~c.row(g,k,h+1);
                if (!want) continue;
                rows += __builtin_popcountll(want);
                Mask whole=cover(Box(c,h,g,k,0,c.parts),offers,want);
                Mask rest=want & ~whole;
                if (!rest) continue;
                split += __builtin_popcountll(rest);
                for (int i=0; i<c.parts; i++) {
                    Box piece(c,h,g,k,i,i+1);
                    Mask part=cover(piece,offers,rest);
                    for (Mask m=rest & ~part; m; m &= m-1) {
                        retries++;
                        part |= retry(piece,offers,__builtin_ctzll(m));
                    }
                    if (rest & ~part) {
                        if (failures<10) cerr << "uncovered " << h << " " << g << ' ' << k << ' '
                            << i << ' ' << (rest & ~part) << '\n';
                        failures++;
                    }
                }
            }
        }
    }
    cout << "{\"geometries\":" << c.n*c.n << ",\"rows\":" << rows
         << ",\"split_rows\":" << split << ",\"retries\":" << retries << ",\"failures\":" << failures << "}\n";
    require(rows>0 && !failures,"finite level verification failed");
}
