// Derived from 2026-12-12-adaptive-bins/search.cpp. Discovery only.
// The levels are checked separately in check.cpp. No convergence required.
#define main original_auditor_main
#include "audit-closure.cpp"
#undef main
#include <cmath>

using namespace std;
using namespace audit;
using Bits = uint64_t;
constexpr int atoms=64;
constexpr double eps=1e-12;
struct Axis { int ext, state; double start[2], size[2]; };
struct Move { int child, lo, hi, gain; Axis x,y; };
struct Dependency { int move, piece; Bits bits; };
struct Sample { int u,v,j; double x[2],y[2]; };

Input chart;
int n,width,parts;

vector<Range> cuts;
vector<double> ratios;
vector<vector<Axis>> axes;
vector<vector<Move>> graph;
int level;
vector<vector<Bits>> known;
vector<vector<Dependency>> cache;

#include "common.h"
inline Integer fraction(int i,int j){return fraction(chart.sides[i],j);}
inline int weight(int i){return 2+chart.sides[i].parity;}
vector<int> terminal;

// Pair equal portions at each end. Only the excess crosses over.
// The result has scale 1024 * unit.
Integer lower(const Side& s, int u, int i, int v, int j) {
    const auto& a=s.transitions[u];
    const auto& b=s.transitions[v];
    const Integer x=fraction(chart.sides[a.state],i)/(unit/1024);
    const Integer y=fraction(chart.sides[b.state],j)/(unit/1024);
    auto d=[&](int m,int n){return s.delta(a.endpoint[m],b.endpoint[n]).lower;};
    Integer ans=(1024-max(x,y))*d(0,0)+min(x,y)*d(1,1);
    return ans+(x>y ? (x-y)*d(1,0) : (y-x)*d(0,1));
}

double mid(Range r) { return (r.lower+r.upper)/(2.0*unit); }

int index_of(int g,int k) {
    if (k<0) return g*width+k+width;
    return (g%n*n+g/n)*width+width-1-k;
}

Bits run_mask(int a,int b) {
    return (~Bits(0)<<a) & (~Bits(0)>>(atoms-b));
}

Bits available(const Move& m,int k,int q) {
    // q == parts means the whole parent bin.
    auto div=[&](int z){return z<0 ? -1-((-1-z)/parts) : z/parts;};
    int a=k+div(m.lo+(q==parts ? 0 : q));
    int b=k+div(m.hi+(q==parts ? parts-1 : q));
    if (a < -width || b >= width) return 0;
    // The child certifies its own, possibly much lower, precision.
    const auto& table=known[max(0,level-m.gain)];
    Bits z=table[index_of(m.child,a)];
    for (int i=a+1; i<=b && z; i++) z &= table[index_of(m.child,i)];
    return z;
}

pair<int,int> shifts(const Transition& x,const Transition& y) {
    if (x.constant && x.constant==y.constant) return {0,0};
    auto l=x.derivative, r=y.derivative;
    auto a=upper_bound(cuts.begin(),cuts.end(),Wide(r.lower)*unit,
        [&](Wide z,Range v){return z<Wide(v.upper)*l.upper;});
    auto b=lower_bound(cuts.begin(),cuts.end(),Wide(r.upper)*unit,
        [&](Range v,Wide z){return Wide(v.lower)*l.lower<z;});
    return {int(a-cuts.begin())-2*width*parts-1,int(b-cuts.begin())-2*width*parts};
}

void prepare() {
    for (auto& side:chart.sides) {
        prepare_differences(side);
        for (Range z:side.differences)
            require(-2*unit<=z.lower && z.upper<=2*unit,"delta overflow");
        axes.emplace_back();
        for (auto& u:side.transitions) {
            Axis a{};
            a.state=u.state;
            a.ext=int(axes.back().size());
            if (u.state>=0) for (int i=0; i<2; i++) {
                double r=double(i ? side.shape.upper : side.shape.lower)/unit;
                double t=mid(side.tails[side.anchor]);
                auto value=[&](int j) {
                    double x=mid(side.tails[j]);
                    return (side.parity ? -1 : 1)*(x-t)*(1+r*t)/(1+r*x);
                };
                a.start[i]=value(u.endpoint[0]);
                a.size[i]=value(u.endpoint[1])-a.start[i];
            }
            axes.back().push_back(a);
        }
    }
    for (int a=0; a<n; a++) for (int b=0; b<n; b++) {
        vector<Move> moves;
        for (auto p:chart.pairs) {
            auto &x=chart.sides[a].transitions[p.left], &y=chart.sides[b].transitions[p.right];
            if (x.state<0 || y.state<0 || (p.spine && (!x.spine || !y.spine))) continue;
            auto [lo,hi]=shifts(x,y);
            if (hi>=2*width*parts || lo<=-2*width*parts) continue;

            if (!(x.constant && x.constant==y.constant)) {
                require(Wide(y.derivative.lower)*unit >=
                        Wide(cuts.at(2*width*parts+lo).upper)*x.derivative.upper &&
                        Wide(y.derivative.upper)*unit <=
                        Wide(cuts.at(2*width*parts+hi).lower)*x.derivative.lower,
                        "bad derivative shift");
            }
            Wide top=Wide(x.derivative.upper)*y.derivative.upper*weight(x.state)*weight(y.state);
            Wide base=Wide(unit)*unit*weight(a)*weight(b);
            int gain=0;
            while (top*2<=base) {top*=2;gain++;}
            if (!gain) continue;
            moves.push_back({x.state*n+y.state,lo,hi,gain,axes[a][p.left],axes[b][p.right]});
        }
        stable_sort(moves.begin(),moves.end(),[](const Move& a,const Move& b) {
            return a.x.size[0]*a.y.size[0] > b.x.size[0]*b.y.size[0];
        });
        if(moves.size()>175)moves.resize(175);
        graph.push_back(std::move(moves));
    }
}

Sample at(const Axis& a,const Axis& b,int j) {
    double t=double(fraction(a.state,j))/unit;
    double u=double(fraction(b.state,j))/unit;
    return {a.ext,b.ext,j,
            {a.start[0]+t*a.size[0],a.start[1]+t*a.size[1]},
            {b.start[0]+u*b.size[0],b.start[1]+u*b.size[1]}};
}

// A coarse index to shorten the scan for the next donor. It may miss donors.
struct Index {
    vector<int> buckets[48];
    void build(int g,int first,int stop) {
        const auto &x=axes[g/n][0], &y=axes[g%n][0];
        double r=ratios[(first+width)*parts], s=ratios[(stop+width)*parts];
        for (auto& b:buckets) b.clear();
        for (int i=0; i<int(graph[g].size()); i++) {
            const auto& m=graph[g][i];
            if (stop+m.lo/parts < -width || first+m.hi/parts>=width) continue;
            auto pos=[&](double t,int end) {
                return (m.x.start[0]+end*m.x.size[0]+t*(m.y.start[0]+end*m.y.size[0]))
                       /(x.size[0]+t*y.size[0]);
            };
            int l=max(0,int(48*min(pos(r,0),pos(s,0))-1e-7));
            int h=min(47,int(48*max(pos(r,1),pos(s,1))+1e-7));
            for (int j=l; j<=h; j++) buckets[j].push_back(i);
        }
    }
} indexer;

Bits sweep(int g,int k,int q,Bits need,vector<Dependency>& used) {
    const auto &x=axes[g/n][0], &y=axes[g%n][0];
    int low=(k+width)*parts+(q==parts ? 0 : q);
    int high=(k+width)*parts+(q==parts ? parts : q+1);
    double r=(ratios[low]+ratios[high])*0.5;
    auto score=[&](Sample p){return p.x[0]+r*p.y[0];};
    auto ge=[&](Sample a,Sample b) {
        double dx=min(a.x[0]-b.x[0],a.x[1]-b.x[1]);
        double dy=min(a.y[0]-b.y[0],a.y[1]-b.y[1]);
        if (dx+(dy<0 ? ratios[high] : ratios[low])*dy < -eps) return false;
        const Integer u=lower(chart.sides[g/n],a.u,a.j,b.u,b.j);
        const Integer v=lower(chart.sides[g%n],a.v,a.j,b.v,b.j);
        const Integer r=v<0 ? cuts[high+width*parts].upper : cuts[low+width*parts].lower;
        return Wide(u)*unit+Wide(v)*r>=0;
    };
    Bits covered=0, rest=need;
    while (rest) {
        int j=__builtin_ctzll(rest), pos=j;
        auto front=at(x,y,j);
        size_t start=used.size();
        while (pos<atoms && (rest>>pos)) {
            double best=score(front)+eps;
            Dependency chosen{-1,q,0};
            Sample next{};
            int b=int(48*score(front)/(x.size[0]+r*y.size[0]));
            for (int i:indexer.buckets[clamp(b,0,47)]) {
                const auto& m=graph[g][i];
                double l=m.x.start[0]+r*m.y.start[0];
                if (l>score(front)+eps) continue;
                double w=m.x.size[0]+r*m.y.size[0];
                auto val=[&](int j){
                    return l+(fraction(m.x.state,j)*m.x.size[0]+r*fraction(m.y.state,j)*m.y.size[0])/unit;
                };
                if (l+w<=best) continue;
                Bits z=available(m,k,q);
                while (z) {
                    int a=__builtin_ctzll(z);
                    if (val(a)>score(front)+eps) break;
                    Bits stop=(~z)&(~Bits(0)<<a);
                    int h=stop ? __builtin_ctzll(stop) : atoms;
                    Bits run=run_mask(a,h);
                    z ^= run;
                    if (val(h)<=best || !ge(front,at(m.x,m.y,a))) continue;
                    best=val(h);
                    chosen={i,q,run};
                    next=at(m.x,m.y,h);
                    break;
                }
                if (chosen.move>=0 && i>=32) break;
            }
            if (chosen.move<0) break;
            used.push_back(chosen);
            front=next;
            while (pos<atoms && ge(front,at(x,y,pos+1))) pos++;
        }
        if (pos>j) covered |= run_mask(j,pos);
        else used.resize(start);
        rest &= ~run_mask(j,max(pos,j+1));
    }
    return need & covered;
}

int main(int argc,char **argv) {
    require(argc==5, "graph.dat cuts levels out.bin");
    chart=read_input(argv[1]);
    n=chart.states;
    width=chart.last;
    int rounds=stoi(argv[3]);
    require(width==155 && n==26 && rounds>0 && rounds<=60,"bad input");
    ifstream grid(argv[2]);
    int w=0;
    grid >> w >> parts;
    require(grid && w==width && parts>=1 && parts<=8,"wrong cuts");
    for (int i=-2*width*parts; i<=2*width*parts; i++) cuts.push_back(read_range(grid));

    for (int i=0; i<=width*parts; i++) ratios.push_back(mid(cuts[i+width*parts]));
    prepare();
    terminal=initial_levels(chart);
    cache.resize(n*n*width);
    known.emplace_back(n*n*width,~Bits(0));
    ofstream out(argv[4],ios::binary);
    out.write(reinterpret_cast<const char*>(known.back().data()),8*known.back().size());
    // Higher levels have smaller tolerances. Keep a nested family.
    for (level=1;level<=rounds;level++){
        known.push_back(known.back());
        auto& table=known.back();
        long long rows=0;
        int changes=0;
        for (int g=0; g<n*n; g++) for (int first=-width; first<0; first+=40) {
            int stop=min(0,first+40);
            bool ready=false;
            for (int k=first; k<stop; k++) {
                int cell=index_of(g,k);
                auto& bits=table[cell];
                if (!bits) continue;
                if(level<=terminal[cell]) { rows+=64; continue; }
                auto& used=cache[cell];
                bool valid=level>terminal[cell]+1;
                for (auto w:used) {
                    if ((available(graph[g][w.move],k,w.piece)&w.bits)!=w.bits) {
                        valid=false;
                        break;
                    }
                }
                if (!valid) {
                    if (!ready) {
                        indexer.build(g,first,stop);
                        ready=true;
                    }
                    Bits old=bits;
                    used.clear();
                    Bits whole=sweep(g,k,parts,bits,used);
                    bits &= ~whole;
                    for (int q=0; q<parts && bits; q++) bits=sweep(g,k,q,bits,used);
                    bits |= whole;
                    changes += bits!=old;
                }
                rows += __builtin_popcountll(bits);
            }
        }
        cout << level << ' ' << rows << ' ' << changes << endl;
        out.write(reinterpret_cast<const char*>(table.data()),8*table.size());
        out.flush();
        if (!rows) break;
    }
    out.close();
    require(bool(out),"failed to write table");
}
