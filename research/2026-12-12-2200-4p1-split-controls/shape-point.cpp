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
constexpr int parts=8;
int fdiv(int z) { return z<0 ? -1-((-1-z)/parts) : z/parts; }
using Table = std::vector<Range>;
struct Matrix {
    Integer a=1,b=0,c=0,d=1;
    Matrix push(int j) const { return {b,a+b*j,d,c+d*j}; }
};
Range point_derivative(const Side& x, const Side& y, Matrix m) {
    Integer v=(x.shape.lower+x.shape.upper)/2;
    Wide u=unit, r=v;
    auto A=x.tails[x.anchor], Y=y.tails[y.anchor];
    Wide nl=u+r*A.lower/u, nh=u+(r*A.upper+u-1)/u;
    Wide dl=m.d*u+r*m.b+(m.c*u+r*m.a)*Y.lower/u;
    Wide dh=m.d*u+r*m.b+((m.c*u+r*m.a)*Y.upper+u-1)/u;
    Range q={floor_quotient(nl*u,dh),ceil_quotient(nh*u,dl)};
    auto z=product(q,q);
    assert(z.lower>=0 && z.lower<=z.upper);
    return z;
}
struct Move {
    const Range *left, *right;
    int base, offset, span;
};
struct Cover {
    Table parts;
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
Table coordinates(const Side& s, int e, int n) {
    auto t = s.transitions[e];
    if (t.state < 0) return {};
    Integer r = (s.shape.lower+s.shape.upper)/2;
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

// If the stock mapped_bins accepts, its inclusive child indices necessarily
// contain [k+l,k+h]. powers[i+bins] encloses pitch^i in dyadic units.
std::pair<int,int> shifts(const Transition& x,const Transition& y,
                          const Table& powers,int bins) {
    if (x.constant && x.constant==y.constant) return {0,0};
    const auto a=x.derivative,b=y.derivative;
    auto low=std::upper_bound(powers.begin(),powers.end(),Wide(b.lower)*unit,
        [&](Wide z,Range p){return z<Wide(a.upper)*p.upper;});
    auto high=std::lower_bound(powers.begin(),powers.end(),Wide(b.upper)*unit,
        [&](Range p,Wide z){return Wide(a.lower)*p.lower<z;});
    return {int(low-powers.begin())-bins-1,int(high-powers.begin())-bins};
}

Mask probe(const std::vector<Move>& moves,const Range* parent,int n,int k,
           int bins,int phase,Range ratio,const std::vector<Mask>& rows,Mask old,Cover& cover) {
    auto lower=[&](Range a,Range b) {
        return a.lower+Integer(Wide(ratio.lower)*b.lower/unit);
    };
    auto upper=[&](Range a,Range b) {
        return a.upper+Integer((Wide(ratio.upper)*b.upper+unit-1)/unit);
    };
    auto& parts=cover.parts;
    parts.clear();
    // The two consecutive blocks in parent are the two axes.
    const auto* right=parent+n+1;
    auto full=lower(parent[n],right[n]);
    for (auto m:moves) {
        int first=std::max(0,k+fdiv(phase+m.offset-1));
        int last=std::min(bins-1,k+fdiv(phase+m.span));
        Mask bits=0;
        // At a sample point allow a donor if its bin could contain the
        // exact ratio. The union enrolls incompatible donors if rounding
        // leaves ambiguity, which only weakens the necessary test.
        for(int j=first;j<=last;j++) bits |= rows[m.base+j];
        while(bits) {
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
    while(old) {
        int i=__builtin_ctzll(old);
        old &= old-1;
        auto a=upper(parent[i],right[i]);
        auto b=lower(parent[i+1],right[i+1]);
        assert(a<b);
        while(it!=parts.end() && it->upper<a) ++it;
        if(it==parts.end()) break;
        if(it->lower<=a && it->upper>=b) keep |= Mask(1)<<i;
    }
    return keep;
}


int main(int argc,char **argv) {
    require(argc==4 || argc==5,"input.dat powers.dat rounds [positive-control.bin]");
    auto d=read_input(argv[1]);
    const int bins=d.bins(),s=d.states,n=d.types;
    int rounds=std::stoi(argv[3]);
    assert(rounds>0 && s<=100 && bins<=1000);
    assert(n<=64 && unit%n==0 && d.grid.back().upper<32*unit);
    for(int i=0;i<n;i++) assert(d.bands[i].lower==unit*i/n &&
                                 d.bands[i].upper==unit*(i+1)/n);
    std::ifstream file(argv[2]);
    int width, np; file >> width >> np;
    assert(width == -d.first && width == d.last && np == parts);
    const int rad=2*width*parts;
    Table powers;
    for (int j=-rad;j<=rad;j++) powers.push_back(read_range(file));
    for (int k = 0; k < 2*width+1; ++k) {
        auto a=powers[rad+(k-width)*parts], b=d.grid[k];
        assert(a.lower==b.lower && a.upper==b.upper);
    }
    std::ifstream exts("exts");
    std::vector<Matrix> mat(d.extensions);
    for(int e=0;e<d.extensions;e++) {
        std::string v; exts>>v; assert(exts && (e==0)==(v=="_"));
        if(e==0) continue;
        for(char c:v) { assert('1'<=c&&c<='3'); mat[e]=mat[e].push(c-'0'); }
    }
    std::vector<std::vector<Range>> der(s,std::vector<Range>(d.extensions));
    for(int i=0;i<s;i++) for(int e=0;e<d.extensions;e++) {
      const auto& x=d.sides[i].transitions[e];
      if(x.state>=0) der[i][e]=e==0 ? Range{unit,unit} : point_derivative(d.sides[i],d.sides[x.state],mat[e]);
    }
    std::vector<std::vector<Table>> axes(s);
    for(int i=0;i<s;i++) for(int j=0;j<d.extensions;j++)
        axes[i].push_back(coordinates(d.sides[i],j,n));
    std::vector<std::vector<Move>> moves(s*s);
    std::vector<Table> parents(s*s);
    for(int g=0;g<s*s;g++) {
        int a=g/s,b=g%s;
        parents[g]=axes[a][0];
        parents[g].insert(parents[g].end(),axes[b][0].begin(),axes[b][0].end());
        for(auto p:d.pairs) {
            auto x=d.sides[a].transitions[p.left],y=d.sides[b].transitions[p.right];
            if(x.state<0 || y.state<0 || (p.spine && !(x.spine && y.spine))) continue;
            x.derivative=der[a][p.left];
            y.derivative=der[b][p.right];
            auto [l,h]=shifts(x,y,powers,rad);

            assert(l<=h);
            moves[g].push_back({axes[a][p.left].data(),axes[b][p.right].data(),
                               (x.state*s+y.state)*bins,l,h});
        }
    }
    std::vector<Mask> rows(s*s*bins,~Mask(0)>>(64-n));
    Cover cover;
    long long total=1LL*s*s*bins*n;
    if(argc==5) {
        std::ifstream mask(argv[4],std::ios::binary);
        total=0;
        for(auto& bits:rows) {
            bits=0;
            for(int i=0;i<n;i++) {
                int bit=mask.get();
                assert(bit==0 || bit==1);
                bits |= Mask(bit)<<i;
                total+=bit;
            }
        }
        assert(mask.get()==EOF && total>0 && rounds==1);
    }
    for(int step=1;step<=rounds;step++) {
        long long before=total;
        for(int cell=0;cell<int(rows.size());cell++) {
            if(!rows[cell]) continue;
            int k=cell%bins, g=cell/bins;
            Mask keep=rows[cell];
            for(int q : {1,3,5,7}) {
                const int w=rad+(k-width)*parts+q;
                keep=probe(moves[g],parents[g].data(),n,k,bins,q,powers.at(w),rows,keep,cover);
                if(!keep) break;
            }
            total-=__builtin_popcountll(rows[cell]^keep);
            rows[cell]=keep;
        }
        std::cout<<step<<" "<<total<<std::endl;
        if (argc==5) {
            require(total==before,"positive control lost rows");
            return 0;
        }
        if (!total) return 0;
        if (before==total) break;
    }
    std::cerr<<"UNKNOWN: necessary conditions alone leave candidates\n";
    return 3;
}
