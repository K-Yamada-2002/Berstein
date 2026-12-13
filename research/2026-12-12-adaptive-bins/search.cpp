// Bounded discovery only. A fixed point of this greedy search is not a proof.
// Use verify.cpp on a frozen bitmap, then check the roots and the guards.
#define main original_auditor_main
#include "audit-closure.cpp"
#undef main
#include <cmath>

using namespace std;
using namespace audit;
using Bits = uint64_t;
constexpr int atoms=64;
constexpr double eps=1e-12;
struct Axis { int ext; double start[2], size[2]; };
struct Move { int child, lo, hi; Axis x,y; };
struct Dependency { int move, piece; Bits bits; };
struct Sample { int u,v,j; double x[2],y[2]; };

Input chart;
int n,width,parts;
double pitch_log;
vector<Range> cuts;
vector<double> ratios, knots;
vector<vector<Axis>> axes;
vector<vector<Move>> graph;
vector<Bits> table;
vector<vector<Dependency>> cache;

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
    int a=k+int(floor(double(m.lo+(q==parts ? 0 : q))/parts));
    int b=k+int(floor(double(m.hi+(q==parts ? parts-1 : q))/parts));
    if (a < -width || b >= width) return 0;
    Bits z=table[index_of(m.child,a)];
    for (int i=a+1; i<=b && z; i++) z &= table[index_of(m.child,i)];
    return z;
}

pair<int,int> shifts(const Transition& x,const Transition& y) {
    if (x.constant && x.constant==y.constant) return {0,0};
    auto l=x.derivative, r=y.derivative;
    if (cuts.empty()) {
        double a=log(double(r.lower)/l.upper)/pitch_log;
        double b=log(double(r.upper)/l.lower)/pitch_log;
        return {int(floor(a*parts+1e-9)),int(ceil(b*parts-1e-9))};
    }
    auto a=upper_bound(cuts.begin(),cuts.end(),Wide(r.lower)*unit,
        [&](Wide z,Range v){return z<Wide(v.upper)*l.upper;});
    auto b=lower_bound(cuts.begin(),cuts.end(),Wide(r.upper)*unit,
        [&](Range v,Wide z){return Wide(v.lower)*l.lower<z;});
    return {int(a-cuts.begin())-2*width*parts-1,int(b-cuts.begin())-2*width*parts};
}

void prepare() {
    for (auto& side:chart.sides) {
        if (!cuts.empty()) prepare_differences(side);
        axes.emplace_back();
        for (auto& u:side.transitions) {
            Axis a{};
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
            moves.push_back({x.state*n+y.state,lo,hi,axes[a][p.left],axes[b][p.right]});
        }
        stable_sort(moves.begin(),moves.end(),[](const Move& a,const Move& b) {
            return a.x.size[0]*a.y.size[0] > b.x.size[0]*b.y.size[0];
        });
        graph.push_back(std::move(moves));
    }
}

Sample at(const Axis& a,const Axis& b,int j) {
    double t=knots[j];
    return {a.ext,b.ext,j,
            {a.start[0]+t*a.size[0],a.start[1]+t*a.size[1]},
            {b.start[0]+t*b.size[0],b.start[1]+t*b.size[1]}};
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
        if (cuts.empty()) return true;
        Integer t=unit/atoms*a.j, s=unit/atoms*b.j;
        Integer u=endpoint_difference(chart.sides[g/n],{a.u,t},{b.u,s}).lower;
        Integer v=endpoint_difference(chart.sides[g%n],{a.v,t},{b.v,s}).lower;
        Integer lo=cuts[low+width*parts].lower, hi=cuts[high+width*parts].upper;
        return Wide(u)*unit+Wide(v)*(v<0 ? hi : lo)>=0;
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
                if (l+w<=best) continue;
                Bits z=available(m,k,q);
                while (z) {
                    int a=__builtin_ctzll(z);
                    if (l+knots[a]*w>score(front)+eps) break;
                    Bits stop=(~z)&(~Bits(0)<<a);
                    int h=stop ? __builtin_ctzll(stop) : atoms;
                    Bits run=run_mask(a,h);
                    z ^= run;
                    if (l+knots[h]*w<=best || !ge(front,at(m.x,m.y,a))) continue;
                    best=l+knots[h]*w;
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
    require(argc==9 || argc==11,
            "graph.dat out.bin pitch width parts skew rounds stop_fraction [cuts seed.bin]");
    chart=read_input(argv[1]);
    n=chart.states;
    pitch_log=log(stod(argv[3]));
    width=stoi(argv[4]);
    parts=stoi(argv[5]);
    double skew=stod(argv[6]), threshold=stod(argv[8]);
    int rounds=stoi(argv[7]);
    require(n<=100 && pitch_log>0 && width>0 && width<=500 &&
            parts>=1 && parts<=16 && skew>-1 && skew<0.5 && rounds>0, "bad parameters");
    table.resize(n*n*width,~Bits(0));
    cache.resize(table.size());
    if (argc==11) {
        require(skew==0 && width==chart.last && chart.types==atoms, "wrong chart for repair");
        ifstream grid(argv[9]), seed(argv[10],ios::binary);
        int w,p;
        grid >> w >> p;
        require(grid && w==width && p==parts,"wrong cuts");
        for (int i=-2*width*parts; i<=2*width*parts; i++) cuts.push_back(read_range(grid));
        seed.read(reinterpret_cast<char*>(table.data()),8*table.size());
        require(bool(seed) && seed.peek()==EOF,"wrong seed length");
    }
    for (int i=0; i<=atoms; i++) {
        double x=2.*i/atoms-1;
        knots.push_back((x*(1+skew*(1-x*x))+1)/2);
    }
    for (int i=0; i<=width*parts; i++)
        ratios.push_back(cuts.empty() ? exp((i-width*parts)*pitch_log/parts)
                                      : mid(cuts[i+width*parts]));
    prepare();
    for (int it=1; it<=rounds; it++) {
        long long rows=0;
        int changes=0;
        for (int g=0; g<n*n; g++) for (int first=-width; first<0; first+=40) {
            int stop=min(0,first+40);
            bool ready=false;
            for (int k=first; k<stop; k++) {
                int cell=index_of(g,k);
                auto& bits=table[cell];
                if (!bits) continue;
                auto& used=cache[cell];
                bool valid=it>1;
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
        cout << it << ' ' << rows << ' ' << changes << endl;
        if (!changes || !rows || double(rows)/table.size()/atoms<threshold) break;
    }
    ofstream out(argv[2],ios::binary);
    out.write(reinterpret_cast<const char*>(table.data()),8*table.size());
    out.close();
    require(bool(out),"failed to write candidate");
}
