// Derived from 950b9d24, research/2026-12-12-direct-41/necessary.cpp.
// Necessary conditions only. A surviving mask is never an inclusion proof.
#define main fixed_auditor_main
#include "audit-closure.cpp"
#undef main
#include <cassert>
#ifdef NDEBUG
#error Keep integer range and grid checks enabled
#endif

using namespace audit;
using Mask = uint64_t;
using Table = std::vector<Range>;
struct Move {
    const Range *left, *right;
    int child, offset, span;
};
struct Cover {
    Table parts;
    bool contains(Integer lo, Integer hi) const {
        auto it = std::lower_bound(parts.begin(),parts.end(),lo,
            [](Range a,Integer x){return a.upper<x;});
        return it!=parts.end() && it->lower<=lo && hi<=it->upper;
    }
    void add(Integer lo, Integer hi) {
        auto it = std::lower_bound(parts.begin(), parts.end(), lo,
            [](Range a, Integer x){return a.upper < x;});
        if (it == parts.end() || hi < it->lower) {
            parts.insert(it, {lo,hi});
            return;
        }
        it->lower = std::min(it->lower,lo);
        it->upper = std::max(it->upper,hi);
        auto end = it+1;
        while (end != parts.end() && end->lower <= it->upper) {
            it->upper = std::max(it->upper,end->upper);
            ++end;
        }
        if (it+1 != end) parts.erase(it+1,end);
    }
};

// Project every extension knot to one fixed parent shape. Use the same
// normalized endpoint identity as the independent verifier.
Table coordinates(const Side& s, int e, int n, Integer r) {
    auto t = s.transitions[e];
    if (t.state < 0) return {};
    auto value = [&](int index) {
        if (index==s.anchor) return Range{0,0};
        Range x=s.tails[index], a=s.tails[s.anchor];
        auto den = [&](Range z) {return sum({unit,unit},product({r,r},z));};
        auto y=product(sum(x,negative(a)),quotient(den(a),den(x)));
        return s.parity ? negative(y) : y;
    };
    auto a=value(t.endpoint[0]), b=value(t.endpoint[1]);
    Table knots;
    for (int i=0;i<=n;i++) {
        auto lo=floor_quotient(Wide(n-i)*a.lower+Wide(i)*b.lower,n);
        auto hi=ceil_quotient(Wide(n-i)*a.upper+Wide(i)*b.upper,n);
        assert(0<=lo && lo<=hi && hi<unit);
        knots.push_back({lo,hi});
    }
    return knots;
}

// Mandatory bins for a single parent ratio pitch^(k+phase/8).
// cuts[j+bins-1] encloses pitch^(j-phase/8) for 1-bins <= j <= bins.
std::pair<int,int> shifts(const Transition& x, const Transition& y,
                          const Table& cuts, int bins) {
    if (x.constant && x.constant==y.constant) return {0,0};
    const auto a=x.derivative, b=y.derivative;
    assert(a.lower>0 && b.lower>0);
    auto low=std::upper_bound(cuts.begin(),cuts.end(),Wide(b.lower)*unit,
        [&](Wide z,Range p){return z<Wide(a.upper)*p.lower;});
    auto high=std::lower_bound(cuts.begin(),cuts.end(),Wide(b.upper)*unit,
        [&](Range p,Wide z){return Wide(a.lower)*p.upper<z;});
    int first=int(low-cuts.begin())-bins;
    int last=int(high-cuts.begin())-bins;
    // An ambiguous equality would require a separate boundary rule.
    assert(first<=last);
    return {first,last};
}

struct Stock {
    int n, width;
    std::vector<Mask> rows;
    Mask get(int g,int k) const {
        if (k>=0) {g=(g%n)*n+g/n; k=-1-k;}
        return rows.at(g*width+k+width);
    }
};

Mask probe(const std::vector<Move>& moves, const Range* left, const Range* right,
           int k, Range ratio, const Stock& stock, Mask old, Cover& cover) {
    auto lower=[&](Range a,Range b) {
        return a.lower+Integer(Wide(ratio.lower)*b.lower/unit);
    };
    auto upper=[&](Range a,Range b) {
        return a.upper+Integer((Wide(ratio.upper)*b.upper+unit-1)/unit);
    };
    auto& parts=cover.parts;
    parts.clear();
    auto full=lower(left[64],right[64]);
    for (const auto& m:moves) {
        int first=k+m.offset,last=k+m.span;
        if (first < -stock.width || last >= stock.width) continue;
        if (cover.contains(lower(m.left[0],m.right[0]),upper(m.left[64],m.right[64]))) continue;
        auto bits=stock.get(m.child,first);
        for (int j=first+1;bits && j<=last;j++) bits &= stock.get(m.child,j);
        while (bits) {
            int lo=__builtin_ctzll(bits);
            Mask end=(~bits)&(~Mask(0)<<lo);
            int hi=end ? __builtin_ctzll(end) : 64;
            bits=hi==64 ? 0 : bits&(~Mask(0)<<hi);
            cover.add(lower(m.left[lo],m.right[lo]),upper(m.left[hi],m.right[hi]));
        }
        if (parts.size()==1 && parts[0].lower<=0 && parts[0].upper>=full) return old;
    }
    Mask keep=0;
    auto it=parts.begin();
    while (old) {
        int i=__builtin_ctzll(old);
        old &= old-1;
        auto a=upper(left[i],right[i]);
        auto b=lower(left[i+1],right[i+1]);
        assert(a<b);
        while (it!=parts.end() && it->upper<a) ++it;
        if (it==parts.end()) break;
        if (it->lower<=a && it->upper>=b) keep |= Mask(1)<<i;
    }
    return keep;
}

int main(int argc,char **argv) {
    require(argc==4 || argc==5,"graph.dat cuts rounds [known-good-mask]");
    auto d=read_input(argv[1]);
    const int n=d.states,w=d.last,bins=2*w;
    int rounds=std::stoi(argv[3]);
    assert(rounds>0 && n<=100 && w>0 && w<=500 && d.first==-w && d.types==64);
    for (int i=0;i<64;i++)
        assert(d.bands[i].lower==unit*i/64 && d.bands[i].upper==unit*(i+1)/64);
    std::ifstream file(argv[2]);
    int width,parts;
    file>>width>>parts;
    assert(file && width==w && parts==8);
    Table grid;
    for (int j=-parts*bins;j<=parts*bins;j++) {
        auto r=read_range(file);
        assert(0<r.lower && r.lower<=r.upper && r.upper<1024*unit);
        assert(grid.empty() || grid.back().upper<r.lower);
        grid.push_back(r);
        if (j%parts==0 && -w<=j/parts && j/parts<=w) {
            auto original=d.grid[w+j/parts];
            assert(original.lower==r.lower && original.upper==r.upper);
        }
    }
    Stock stock{n,w,std::vector<Mask>(n*n*w,~Mask(0))};
    Cover cover;
    long long total=64LL*n*n*w;
    if (argc==5) {
        std::ifstream mask(argv[4],std::ios::binary);
        total=0;
        for (auto& bits:stock.rows) {
            unsigned char bytes[8];
            mask.read(reinterpret_cast<char*>(bytes),8);
            assert(mask);
            bits=0;
            for (int i=0;i<8;i++) bits |= Mask(bytes[i])<<(8*i);
            total+=__builtin_popcountll(bits);
        }
        assert(mask.peek()==EOF && total>0 && rounds==1);
    }

    // Any point of the closed parameter box gives a necessary test.
    // Change one such point at each pass. No convergence test is needed.
    constexpr int phases[]={0,8,4,2,6,1,7,3,5};
    using Axes = std::vector<std::vector<Table>>;
    Axes axes[2]={Axes(n),Axes(n)};
    for (int side=0;side<2;side++) for (int i=0;i<n;i++) {
        auto& s=d.sides[i];
        Integer r=side ? s.shape.upper : s.shape.lower;
        for (int j=0;j<d.extensions;j++)
            axes[side][i].push_back(coordinates(s,j,64,r));
    }
    for (int step=1;step<=rounds;step++) {
        int phase=phases[(step-1)%9];
        auto& left=axes[(step-1)%2];
        auto& right=axes[((step-1)/2)%2];
        Table cuts;
        for (int j=1-bins;j<=bins;j++)
            cuts.push_back(grid[(bins+j)*parts-phase]);
        long long before=total;
        std::vector<Move> moves;
        for (int g=0;g<n*n;g++) {
            int a=g/n,b=g%n;
            moves.clear();
            for (auto p:d.pairs) {
                auto x=d.sides[a].transitions[p.left],y=d.sides[b].transitions[p.right];
                if (x.state<0 || y.state<0 || (p.spine && !(x.spine && y.spine))) continue;
                auto [l,h]=shifts(x,y,cuts,bins);
                if (l<=-bins || h>=bins) continue;
                moves.push_back({left[a][p.left].data(),right[b][p.right].data(),
                                 x.state*n+y.state,l,h});
            }
            for (int k=-w;k<0;k++) {
                auto& row=stock.rows[g*w+w+k];
                if (!row) continue;
                Range ratio=grid[(k+bins)*parts+phase];
                assert(0<ratio.lower && ratio.upper<=unit);
                auto keep=probe(moves,left[a][0].data(),right[b][0].data(),
                                k,ratio,stock,row,cover);
                total-=__builtin_popcountll(row^keep);
                row=keep;
            }
        }
        std::cout<<step<<" "<<total<<std::endl;
        if (argc==5) {
            require(total==before,"positive control lost rows");
            return 0;
        }
        if (!total) return 0;
    }
    std::cerr<<"UNKNOWN: necessary conditions alone leave candidates\n";
    return 3;
}
