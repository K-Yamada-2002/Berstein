#include <map>
#include <optional>
#include <unordered_map>
#include <sstream>
#include <thread>
#include <atomic>
#include <exception>
#include <cstdio>
#include <ctime>
#include <deque>
#include <unordered_set>
#include <unordered_map>
// Independent fixed-family verifier for the invariant partial-interval table.
//
// This file does not include or call the production verifier.  The .dat input
// is a mathematical certificate: its semantic connection to continued
// fractions must be checked separately.  Here all adopted rows are verified
// without deleting any of them.  No floating-point arithmetic is used.
//
// Endpoints have the form (1-t) F(u.lower) + t F(u.upper), on each side.
// Their differences are bounded by transport between positive and negative
// endpoint coefficients.  Both extreme 2-by-2 transports are evaluated and
// their rigorous bounds are intersected.  Connectivity is computed by a
// disjoint-set forest retaining every child vertex, augmented by certified
// common parent knots.  There is no bounded frontier or candidate truncation.
#include <algorithm>
#include <array>
#include <chrono>
#include <bit>
#include <cstdlib>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

namespace audit {
using Integer = std::int64_t;
using Wide = __int128_t;
constexpr Integer unit = Integer(1) << 48;

[[gnu::cold,gnu::noinline,noreturn]] void fail(const char* message) {
    throw std::runtime_error(message);
}
inline void require(bool condition,const char* message) {
    if (__builtin_expect(!condition,0)) fail(message);
}
Integer narrow(Wide n) {
    require(n >= std::numeric_limits<Integer>::min() &&
            n <= std::numeric_limits<Integer>::max(), "integer range exceeded");
    return static_cast<Integer>(n);
}
Integer floor_quotient(Wide n, Wide d) {
    require(d > 0, "nonpositive divisor");
    Wide q = n / d;
    if (n - q*d < 0) --q;
    return narrow(q);
}
Integer ceil_quotient(Wide n, Wide d) {
    require(d > 0, "nonpositive divisor");
    Wide q = n / d;
    if (n - q*d > 0) ++q;
    return narrow(q);
}
struct Range {
    Integer lower, upper;
};
Range sum(Range a, Range b) {
    return {narrow(Wide(a.lower)+b.lower), narrow(Wide(a.upper)+b.upper)};
}
Range negative(Range a) { return {narrow(-Wide(a.upper)), narrow(-Wide(a.lower))}; }
Range product(Range a, Range b) {
    const std::array<Wide,4> values = {
        Wide(a.lower)*b.lower, Wide(a.lower)*b.upper,
        Wide(a.upper)*b.lower, Wide(a.upper)*b.upper};
    const auto bounds = std::minmax_element(values.begin(), values.end());
    return {floor_quotient(*bounds.first,unit), ceil_quotient(*bounds.second,unit)};
}
Range quotient(Range a, Range b) {
    require(b.lower > 0, "divisor interval crosses zero");
    Integer lo=std::numeric_limits<Integer>::max();
    Integer hi=std::numeric_limits<Integer>::min();
    for (Integer x : {a.lower,a.upper}) for (Integer y : {b.lower,b.upper}) {
        lo=std::min(lo,floor_quotient(Wide(x)*unit,y));
        hi=std::max(hi,ceil_quotient(Wide(x)*unit,y));
    }
    return {lo,hi};
}

struct Transition {
    int state=-1, constant=0;
    bool spine=false;
    Range derivative{};
    std::array<int,2> endpoint{};
};
struct Side {
    int parity=0, anchor=0;
    Range shape{};
    std::vector<Range> tails, ratios;
    std::vector<Transition> transitions;
    Range delta(int x, int y) const {
        if(x==y)return {0,0};
        Range z=product(sum(tails[x],negative(tails[y])),product(ratios[x],ratios[y]));
        return parity?negative(z):z;
    }
};
struct Pair { int left,right; bool spine; };
struct Input {
    int states=0, extensions=0, first=0, last=0, types=0, root=0;
    std::vector<Range> bands, grid;
    std::vector<Pair> pairs;
    std::vector<Side> sides;
    int bins() const { return last-first+1; }
};

Range read_range(std::istream& stream) {
    Range value{}; stream >> value.lower >> value.upper;
    require(bool(stream) && value.lower<=value.upper,"malformed interval");
    return value;
}
Input read_input(const std::string& name) {
    std::ifstream stream(name);
    require(bool(stream),"cannot open input");
    Input data; std::string magic; int pairs;
    stream >> magic >> data.states >> data.extensions >> data.first >> data.last
           >> data.types >> pairs >> data.root;
    require(bool(stream) && magic=="FREIMAN_DYADIC_GRAPH_V1","invalid input header");
    require(data.states>0 && data.extensions>0 && data.types>0 && pairs>0 &&
            data.last>=data.first,"invalid input dimensions");
    for(int t=0;t<data.types;++t) {
        Range b=read_range(stream);
        require(0<=b.lower && b.lower<b.upper && b.upper<=unit,"invalid band");
        data.bands.push_back(b);
    }
    for(int p=0;p<pairs;++p) {
        int a,b,flag; stream>>a>>b>>flag;
        require(bool(stream) && a>=0 && a<data.extensions && b>=0 &&
                b<data.extensions && (flag==0 || flag==1),"invalid successor pair");
        require(a!=0 || b!=0,"zero-length successor pair");
        data.pairs.push_back({a,b,flag==1});
    }
    for(int k=0;k<=data.bins();++k) data.grid.push_back(read_range(stream));
    require(data.grid.front().lower>0,"nonpositive ratio grid");
    for(int k=0;k<data.bins();++k)
        require(data.grid[k].upper < data.grid[k+1].lower,"grid boundaries unordered");
    for(int s=0;s<data.states;++s) {
        Range width=read_range(stream);
        require(width.lower>0,"nonpositive cylinder width");
        Side side; int count;
        stream>>side.parity;
        side.shape=read_range(stream);
        stream>>side.anchor>>count;
        require(bool(stream) && (side.parity==0 || side.parity==1) &&
                side.shape.lower>=0 && count>0 && side.anchor>=0 && side.anchor<count,
                "malformed side");
        for(int j=0;j<count;++j) side.tails.push_back(read_range(stream));
        for(int e=0;e<data.extensions;++e) {
            Transition transition;
            stream>>transition.state;
            require(bool(stream),"missing transition");
            if(transition.state>=0) {
                int flag; stream>>flag>>transition.constant;
                require(bool(stream) && transition.state<data.states &&
                        (flag==0 || flag==1) && transition.constant>=0,
                        "invalid transition fields");
                transition.spine=flag==1;
                transition.derivative=read_range(stream);
                require(transition.derivative.lower>0,"nonpositive derivative");
                (void)read_range(stream); (void)read_range(stream); // redundant eta data
                stream>>transition.endpoint[0]>>transition.endpoint[1];
                require(bool(stream),"missing transition endpoint");
                for(int index:transition.endpoint)
                    require(index>=0 && index<count,"invalid tail index");
            }
            side.transitions.push_back(transition);
        }
        require(side.transitions[0].state==s,"empty extension changes state");
        require(side.transitions[0].endpoint[0]==side.anchor,"empty lower endpoint mismatch");
        data.sides.push_back(std::move(side));
    }
    std::string extra; require(!(stream>>extra),"extra input token");
    return data;
}

// F(x)-F(y), divided by the magnitude of the parent's derivative at its
// lower-endpoint tail, equals sign*(x-y)*(1+r*anchor)^2/((1+r*x)*(1+r*y)).
// Each positive linear-fractional ratio is monotone in r; enclose its values
// at both shape endpoints. Identical arguments are cancelled symbolically.
void prepare_differences(Side& side) {
    const int count=static_cast<int>(side.tails.size());
    std::vector<Range> ratios;
    for(int i=0;i<count;++i) {
        if(i==side.anchor) { ratios.push_back({unit,unit}); continue; }
        Range bound{std::numeric_limits<Integer>::max(),std::numeric_limits<Integer>::min()};
        for(Integer r:{side.shape.lower,side.shape.upper}) {
            Range numerator=sum({unit,unit},product({r,r},side.tails[side.anchor]));
            Range denominator=sum({unit,unit},product({r,r},side.tails[i]));
            Range value=quotient(numerator,denominator);
            bound.lower=std::min(bound.lower,value.lower);
            bound.upper=std::max(bound.upper,value.upper);
        }
        ratios.push_back(bound);
    }
    side.ratios=std::move(ratios);
}

struct Endpoint { int extension; Integer proportion; };
Range endpoint_difference(const Side& side,Endpoint left,Endpoint right) {
    std::array<int,4> id{};
    std::array<Integer,4> coefficient{};
    int used=0;
    auto append=[&](int index,Integer value) {
        for(int j=0;j<used;++j) if(id[j]==index) {coefficient[j]+=value;return;}
        id[used]=index; coefficient[used]=value; ++used;
    };
    const auto& a=side.transitions[left.extension].endpoint;
    const auto& b=side.transitions[right.extension].endpoint;
    append(a[0],unit-left.proportion); append(a[1],left.proportion);
    append(b[0],right.proportion-unit); append(b[1],-right.proportion);
    std::array<int,2> positive{},negative_ids{};
    std::array<Integer,2> supply{},demand{};
    int positives=0,negatives=0;
    for(int j=0;j<used;++j) {
        if(coefficient[j]>0) { positive[positives]=id[j]; supply[positives++]=coefficient[j]; }
        if(coefficient[j]<0) { negative_ids[negatives]=id[j]; demand[negatives++]=-coefficient[j]; }
    }
    if(!positives) { require(!negatives,"coefficient imbalance");return {0,0}; }
    require(positives<=2 && negatives<=2,"unexpected endpoint expression");
    Range result{std::numeric_limits<Integer>::min(),std::numeric_limits<Integer>::max()};
    for(int reverse=0;reverse<(negatives==2?2:1);++reverse) {
        auto remaining_supply=supply,remaining_demand=demand;
        Wide lower=0,upper=0;
        int i=0,j=0;
        while(i<positives && j<negatives) {
            int n=reverse?negatives-1-j:j;
            Integer amount=std::min(remaining_supply[i],remaining_demand[n]);
            Range d=side.delta(positive[i],negative_ids[n]);
            lower+=Wide(amount)*d.lower; upper+=Wide(amount)*d.upper;
            remaining_supply[i]-=amount;remaining_demand[n]-=amount;
            if(!remaining_supply[i])++i;
            if(!remaining_demand[n])++j;
        }
        require(i==positives && j==negatives,"unbalanced endpoint transport");
        result.lower=std::max(result.lower,floor_quotient(lower,unit));
        result.upper=std::min(result.upper,ceil_quotient(upper,unit));
    }
    require(result.lower<=result.upper,"inconsistent endpoint bounds");
    return result;
}

struct Vertex {
    int left_extension,right_extension;
    Integer lower,upper;
    int left_knot,right_knot,child,first,last;
};
struct Forest {
    std::vector<int> parent,size,left,right;
    explicit Forest(const std::vector<Vertex>& vertices) {
        const int n=static_cast<int>(vertices.size());
        parent.resize(n);std::iota(parent.begin(),parent.end(),0);
        size.assign(n,1);
        for(const auto& v:vertices) {left.push_back(v.left_knot);right.push_back(v.right_knot);}
    }
    int find(int i) { while(parent[i]!=i) {parent[i]=parent[parent[i]];i=parent[i];}return i; }
    bool join(int i,int j) {
        i=find(i);j=find(j);if(i==j)return false;
        if(size[i]<size[j])std::swap(i,j);
        parent[j]=i;size[i]+=size[j];left[i]=std::min(left[i],left[j]);right[i]=std::max(right[i],right[j]);
        return true;
    }
};

struct Counts {
    std::uint64_t cells=0,rows=0,vertices=0,endpoint_tests=0,pair_tests=0,unions=0;
};
struct Verifier {
    Input data;
    int left_count=0,right_count=0,right_start=0;
    int left_index(int geometry) const { return geometry/right_count; }
    int right_index(int geometry) const { return right_start+geometry%right_count; }
    int child_index(int l,int r) const {
        require(0<=l&&l<left_count&&right_start<=r&&r<right_start+right_count,"move crosses orientation partition");
        return l*right_count+r-right_start;
    }
    std::vector<unsigned char> alive;
    std::vector<Integer> knots;
    std::vector<std::pair<int,int>> band_knots;
    Counts counts;
    std::vector<uint64_t> elementary,preferred,verified_preferred;
    std::vector<unsigned char> parents;
    std::vector<std::size_t> deps;
    std::vector<std::vector<std::size_t>> per_atom;
    std::vector<int> failed_atoms;
    bool tighten=true, prune_only=false;
    int knot_shift=-1;
    size_t knotidx(Integer t) const {
        if(knot_shift>=0) return (t-knots.front())>>knot_shift;
        return std::lower_bound(knots.begin(),knots.end(),t)-knots.begin();
    }
    int failed_type=-1;
    std::vector<long double> sample_cache;
    std::vector<Range> normalized_bound, midpoint_bound;
    std::vector<std::vector<uint16_t>> legal_menu;
    explicit Verifier(const std::string& input,const std::string& bits):data(read_input(input)) {
        left_count=right_count=data.states;
        if(const char* flag=std::getenv("LEFT_COUNT")){
            left_count=right_start=std::stoi(flag);
            require(0<left_count&&left_count<data.states,"bad orientation partition");
            right_count=data.states-left_count;
            for(int i=0;i<data.states;++i)for(const auto& q:data.sides[i].transitions)if(q.state>=0)
                require((i<left_count)==(q.state<left_count),"orientation partition not invariant");
        }
        for(auto& side:data.sides)prepare_differences(side);
        require(data.pairs.size()<=UINT16_MAX,"legal menu too large for packed index");
        legal_menu.resize(std::size_t(left_count)*right_count);
        for(std::size_t g=0;g<legal_menu.size();++g) {
            const auto& l=data.sides[left_index(g)];
            const auto& r=data.sides[right_index(g)];
            auto& q=legal_menu[g];
            for(std::size_t p=0;p<data.pairs.size();++p){
                const auto move=data.pairs[p];
                const auto& x=l.transitions[move.left];
                const auto& y=r.transitions[move.right];
                if(x.state>=0&&y.state>=0&&(!move.spine||(x.spine&&y.spine)))q.push_back(p);
            }
        }
        const std::size_t size=std::size_t(left_count)*right_count*data.bins()*data.types;
        std::ifstream binary(bits,std::ios::binary);require(bool(binary),"cannot open adopted table");
        alive.resize(size);
        binary.read(reinterpret_cast<char*>(alive.data()),static_cast<std::streamsize>(size));
        require(binary.gcount()==static_cast<std::streamsize>(size),"adopted table size mismatch");
        char extra;require(!binary.get(extra),"adopted table contains trailing bytes");
        for(auto value:alive)require(value==0 || value==1,"adopted table is not Boolean");
        require(std::count(alive.begin(),alive.end(),1)>0,"empty adopted table");
        for(auto band:data.bands) {knots.push_back(band.lower);knots.push_back(band.upper);}
        std::sort(knots.begin(),knots.end());knots.erase(std::unique(knots.begin(),knots.end()),knots.end());
        for(auto band:data.bands)
            band_knots.push_back({std::lower_bound(knots.begin(),knots.end(),band.lower)-knots.begin(),
                                  std::lower_bound(knots.begin(),knots.end(),band.upper)-knots.begin()});
        require(knots.size()>=2 && knots.size()<=65,"unsupported knots");
        if(auto d=std::uint64_t(knots[1]-knots[0]); std::has_single_bit(d)){
            bool even=true;
            for(size_t i=1;i<knots.size();++i)if(knots[i]-knots[i-1]!=Integer(d))even=false;
            if(even)knot_shift=std::countr_zero(d);
        }
        std::vector<uint64_t> band_flags;
        for(auto [first,last]:band_knots) {
            uint64_t z=0;
            for(int j=first;j<last;++j)z|=uint64_t(1)<<j;
            band_flags.push_back(z);
        }
        elementary.resize(std::size_t(left_count)*right_count*data.bins(),0);
        for(std::size_t i=0;i<elementary.size();++i)
            for(int t=0;t<data.types;++t)
                if(alive[i*data.types+t])elementary[i]|=band_flags[t];
        if(const char* f=std::getenv("PREFER_ATOMS")){
            std::ifstream input(f,std::ios::binary);
            std::vector<unsigned char> q(size);
            input.read(reinterpret_cast<char*>(q.data()),size);
            require(input.gcount()==std::streamsize(size)&&input.peek()==std::char_traits<char>::eof(),"bad preference mask");
            preferred.resize(elementary.size(),0);
            for(size_t a=0;a<size;++a){
                require(q[a]<=1,"bad preference bit");
                if(q[a])preferred[a/data.types]|=band_flags[a%data.types];
            }
        }
        normalized_bound.resize(std::size_t(data.states)*data.extensions*knots.size());
        sample_cache.resize(std::size_t(data.states)*data.extensions*knots.size());
        midpoint_bound.resize(normalized_bound.size());
        auto mid=[](Range v){return (v.lower+v.upper)/(2.0L*unit);};
        for(int i=0;i<data.states;++i){
            const auto& s=data.sides[i];
            long double r=mid(s.shape), a=mid(s.tails[s.anchor]);
            auto z=[&](int id){const auto x=mid(s.tails[id]);
                return (s.parity?-1.L:1.L)*(x-a)*(1+r*a)/(1+r*x);};
            const Range X=s.tails[s.anchor];
            auto bound=[&](int j,Range R){
                if(j==s.anchor)return Range{0,0};
                auto y=s.tails[j];
                auto w=product(sum(y,negative(X)),
                    quotient(sum({unit,unit},product(R,X)),
                             sum({unit,unit},product(R,y))));
                return s.parity?negative(w):w;
            };
            for(int j=0;j<data.extensions;++j) if(s.transitions[j].state>=0){
                auto e=s.transitions[j].endpoint;
                auto l=z(e[0]),h=z(e[1]);
                auto XL=bound(e[0],s.shape),XH=bound(e[1],s.shape);
                auto m=s.shape.lower+(s.shape.upper-s.shape.lower)/2;
                auto ML=bound(e[0],{m,m}),MH=bound(e[1],{m,m});
                for(int k=0;k<(int)knots.size();++k){
                    auto t=knots[k]/(long double)unit;
                    sample_cache[(std::size_t(i)*data.extensions+j)*knots.size()+k]=l*(1-t)+h*t;
                    normalized_bound[(std::size_t(i)*data.extensions+j)*knots.size()+k]
                      =sum(product({unit-knots[k],unit-knots[k]},XL),
                           product({knots[k],knots[k]},XH));
                    midpoint_bound[(std::size_t(i)*data.extensions+j)*knots.size()+k]
                      =sum(product({unit-knots[k],unit-knots[k]},ML),
                           product({knots[k],knots[k]},MH));
                }
            }
        }
    }
    std::size_t index(int geometry,int k,int type) const {
        return (std::size_t(geometry)*data.bins()+k)*data.types+type;
    }
    uint64_t common_bits(int geometry,int first,int last,int lean) const {
        require(first>=0 && first<=last && last<data.bins(),"invalid child-bin range");
        const auto* row=&elementary[std::size_t(geometry)*data.bins()];
        uint64_t z=row[first];
        const auto off=std::size_t(geometry)*data.bins();
        const auto* P=lean==2?&verified_preferred[off]:lean==1?&preferred[off]:nullptr;
        if(P)z&=P[first];
        for(int g=first+1;g<=last&&z;++g){z&=row[g];if(P)z&=P[g];}
        return z;
    }
    bool mapped_bins_range(int parent,const Transition& left,const Transition& right,int& first,int& last,Range ratio) const {
        if (left.constant!=0 && left.constant==right.constant) {first=last=parent;return true;}
        const auto L=ratio.lower,H=ratio.upper;
        const auto a=left.derivative.lower,b=left.derivative.upper,
                   c=right.derivative.lower,d=right.derivative.upper;
        const auto Glo=data.grid.front().upper,Ghi=data.grid.back().lower;
        if (Wide(L)*c<Wide(Glo)*b || Wide(H)*d>Wide(Ghi)*a) return false;
        // These are the extremal corners of a quotient of positive intervals.
        // Image rounding is identical to comparing unrounded wide integer
        // products against each grid endpoint multiplied by unit.
        const Wide x=Wide(L)*floor_quotient(Wide(c)*unit,b);
        const Wide y=Wide(H)*ceil_quotient(Wide(d)*unit,a);
        if (x<Wide(Glo)*unit || y>Wide(Ghi)*unit) return false;
        auto l=std::upper_bound(data.grid.begin(),data.grid.end(),x,
            [](Wide k,const Range& s){return k<Wide(unit)*s.upper;});
        auto h=std::lower_bound(data.grid.begin(),data.grid.end(),y,
            [](const Range& s,Wide k){return Wide(unit)*s.lower<k;});
        first=std::min(int(l-data.grid.begin())-1,data.bins()-1);
        last=std::max(int(h-data.grid.begin())-1,first);
        require(first>=0 && last<data.bins() &&
                Wide(data.grid[first].upper)*unit<=x &&
                y<=Wide(data.grid[last+1].lower)*unit,"non-covering ratio range");
        return true;
    }
    bool mapped_bins(int parent,const Transition& left,const Transition& right,int& first,int& last) const {
        return mapped_bins_range(parent,left,right,first,last,
                                 {data.grid[parent].lower,data.grid[parent+1].upper});
    }
    bool reference_mapped_bins(int parent,const Transition& left,const Transition& right,int& first,int& last) const {
        if(left.constant!=0 && left.constant==right.constant) {first=last=parent;return true;}
        Range ratio{data.grid[parent].lower,data.grid[parent+1].upper};
        // Compare the rational factor with the grid before scaling it to
        // a dyadic integer. The previous check after quotient remains.
        // If this rejects, even the unrounded factor enclosure violates
        // the grid boundary test, so the prior rejection was necessary.
        if(Wide(ratio.lower)*right.derivative.lower<Wide(data.grid.front().upper)*left.derivative.upper ||
           Wide(ratio.upper)*right.derivative.upper>Wide(data.grid.back().lower)*left.derivative.lower)return false;
        Range factor=quotient(right.derivative,left.derivative);
        // Reject certainly unsuitable scales without constructing an overflowing
        // intermediate dyadic integer. Subsequent checks use outward bounds.
        if(Wide(ratio.lower)*factor.lower < Wide(unit)*data.grid.front().upper ||
           Wide(ratio.upper)*factor.upper > Wide(unit)*data.grid.back().lower)return false;
        Range image=product(ratio,factor);
        if(image.lower<data.grid.front().upper || image.upper>data.grid.back().lower)return false;
        // Pick a contiguous cover. Its outside endpoints lie beyond the entire
        // image even at the worst permitted positions of uncertain grid cuts.
        auto a=std::upper_bound(data.grid.begin(),data.grid.end(),image.lower,
                               [](Integer value,const Range& cut){return value<cut.upper;});
        auto b=std::lower_bound(data.grid.begin(),data.grid.end(),image.upper,
                               [](const Range& cut,Integer value){return cut.lower<value;});
        first=static_cast<int>(a-data.grid.begin())-1;
        last=static_cast<int>(b-data.grid.begin())-1;
        first=std::min(first,data.bins()-1);last=std::max(last,first);
        require(first>=0 && last<data.bins(),"destination image not covered by grid");
        require(data.grid[first].upper<=image.lower && image.upper<=data.grid[last+1].lower,
                "incorrect destination-bin enclosure");
        return true;
    }
    struct ActivePair { Pair pair; int first; int last; int child; };
    std::vector<ActivePair> layout(int geometry,int k) const {
        const auto& left=data.sides[left_index(geometry)];
        const auto& right=data.sides[right_index(geometry)];
        std::vector<ActivePair> active;
        for(uint16_t key:legal_menu[geometry]){
            const auto p=data.pairs[key];
            const auto& x=left.transitions[p.left];
            const auto& y=right.transitions[p.right];
            int first,last;
            if(mapped_bins(k,x,y,first,last))
                active.push_back({p,first,last,child_index(x.state,y.state)});
        }
        return active;
    }
    struct CellResult {
        Counts counts{};
        std::vector<std::vector<std::size_t>> per_atom;
        std::vector<int> failed_atoms;
        std::string errors;
        int failed_type=-1;
    };
    bool check_using(int geometry,int k,const std::vector<int>& adopted,std::ostream& errors,CellResult& result,int lean,const std::vector<ActivePair>& layout,Range override_ratio={0,0}) const {
        auto& [counts,per_atom,failed_atoms,diagnostic,failed_type]=result;
        if(adopted.empty())return true;
        ++counts.cells;counts.rows+=adopted.size();
        const auto& left=data.sides[left_index(geometry)];
        const auto& right=data.sides[right_index(geometry)];
        Range ratio{data.grid[k].lower,data.grid[k+1].upper};
        if(override_ratio.lower>0)ratio=override_ratio;
        auto greater_equal=[&](int au,int av,Integer at,int bu,int bv,Integer bt) {
            ++counts.endpoint_tests;
            const auto l=left_index(geometry), r=right_index(geometry);
            auto z=[&](int s,int e,Integer t) {
                auto i=knotidx(t);
                return normalized_bound[(std::size_t(s)*data.extensions+e)*knots.size()+i];
            };
            auto h=sum(z(l,au,at),negative(z(l,bu,bt)));
            auto p=sum(z(r,av,at),negative(z(r,bv,bt)));
            auto lo=Wide(h.lower)*unit+std::min(Wide(ratio.lower)*p.lower,Wide(ratio.upper)*p.lower);
            if(lo>=0)return true;
            auto hi=Wide(h.upper)*unit+std::max(Wide(ratio.lower)*p.upper,Wide(ratio.upper)*p.upper);
            if(hi<0)return false;
            Range a=endpoint_difference(left,{au,at},{bu,bt});
            Range b=endpoint_difference(right,{av,at},{bv,bt});
            Wide lower=Wide(a.lower)*unit+std::min(Wide(ratio.lower)*b.lower,Wide(ratio.upper)*b.lower);
            return lower>=0;
        };
        std::vector<Vertex> vertices;
        for(const auto& slot:layout) {
            const auto& [pair,first,last,child]=slot;
            auto mask=common_bits(child,first,last,lean);
            while (mask) {
                const int a0=std::countr_zero(mask),b0=a0+std::countr_one(mask>>a0);
                const Range band{knots[a0],knots[b0]};
                if(b0==64)mask=0;else mask&=(~std::uint64_t(0))<<b0;
                // Find two explicitly certified anchor knots. Binary search is
                // only a search heuristic: stored indices always had a true
                // inequality, and later knots are ordered mathematically.
                int lower=static_cast<int>(knots.size()),upper=-1;
                int a=0,b=static_cast<int>(knots.size());
                while(a<b) {
                    int mid=a+(b-a)/2;
                    if(greater_equal(0,0,knots[mid],pair.left,pair.right,band.lower)) {lower=mid;b=mid;}
                    else a=mid+1;
                }
                a=0;b=static_cast<int>(knots.size());
                while(a<b) {
                    int mid=a+(b-a)/2;
                    if(greater_equal(pair.left,pair.right,band.upper,0,0,knots[mid])) {upper=mid;a=mid+1;}
                    else b=mid;
                }
                vertices.push_back({pair.left,pair.right,band.lower,band.upper,lower,upper,child,first,last});
            }
        }
        counts.vertices+=vertices.size();
        Forest forest(vertices);
        std::vector<unsigned char> solved(data.types,0);
        int need=static_cast<int>(adopted.size());
        std::vector<std::pair<int,int>> trace;
        per_atom.assign(data.types,{});failed_atoms.clear();
        auto success=[&](bool partial=false){
          if(prune_only)return true;
          std::vector<std::vector<int>> adj(vertices.size());
          for(auto e:trace){adj[e.first].push_back(e.second);adj[e.second].push_back(e.first);}
          for(int t:adopted){
            if(partial&&!solved[t])continue;
            std::vector<int> prev(vertices.size(),-2),q;
            for(int i=0;i<(int)vertices.size();i++)
             if(vertices[i].left_knot<=band_knots[t].first){prev[i]=-1;q.push_back(i);}
            int finish=-1;
            for(size_t j=0;j<q.size();j++){int i=q[j];
              if(vertices[i].right_knot>=band_knots[t].second){finish=i;break;}
              for(int n:adj[i])if(prev[n]==-2){prev[n]=i;q.push_back(n);}
            }
            require(finish>=0,"missing audit trace");
            std::vector<int> path;
            for(int i=finish;i>=0;i=prev[i])path.push_back(i);
            std::reverse(path.begin(),path.end());
            std::vector<std::pair<int,int>> kept;
            for(int i:path){
                const auto& v=vertices[i];
                auto l=std::lower_bound(knots.begin(),knots.end(),v.lower)-knots.begin();
                auto h=std::lower_bound(knots.begin(),knots.end(),v.upper)-knots.begin();
                kept.push_back({int(l),int(h)});
            }
            // Greedy shrinking; retain the original exact attachments and
            // both inequalities for each adjacent overlap.
            for(size_t j=0;tighten&&j<path.size();j++){
                const auto& v=vertices[path[j]];
                auto& p=kept[j];
                auto valid=[&](int lo,int hi){
                    if(lo>=hi)return false;
                    if(!j&&!greater_equal(0,0,knots[band_knots[t].first],v.left_extension,v.right_extension,knots[lo]))return false;
                    if(j+1==path.size()&&!greater_equal(v.left_extension,v.right_extension,knots[hi],0,0,knots[band_knots[t].second]))return false;
                    if(j){
                        const auto& w=vertices[path[j-1]];
                        const auto& c=kept[j-1];
                        if(!greater_equal(w.left_extension,w.right_extension,knots[c.second],v.left_extension,v.right_extension,knots[lo])||
                           !greater_equal(v.left_extension,v.right_extension,knots[hi],w.left_extension,w.right_extension,knots[c.first]))return false;
                    }
                    if(j+1<path.size()){
                        const auto& w=vertices[path[j+1]];
                        const auto& c=kept[j+1];
                        if(!greater_equal(w.left_extension,w.right_extension,knots[c.second],v.left_extension,v.right_extension,knots[lo])||
                           !greater_equal(v.left_extension,v.right_extension,knots[hi],w.left_extension,w.right_extension,knots[c.first]))return false;
                    }
                    return true;
                };
                while(valid(p.first+1,p.second))p.first++;
                while(valid(p.first,p.second-1))p.second--;
            }
            for(size_t j=0;j<path.size();j++){
                const auto& v=vertices[path[j]];
                for(int k=v.first;k<=v.last;k++)for(int a=kept[j].first;a<kept[j].second;a++){
                    auto id=index(v.child,k,a);require(alive[id],"unseeded child dependency");
                    per_atom[t].push_back(id);
                }
            }
          }
          return true;
        };
        auto contribute=[&](int i){
            int k=forest.find(i);
            for(int t:adopted)if(!solved[t]&&
               forest.left[k]<=band_knots[t].first && forest.right[k]>=band_knots[t].second){
                solved[t]=1;--need;
            }
        };
        // A shared parent knot supplies a rigorous intersection.
        std::vector<int> owner(knots.size(),-1);
        for(int i=0;i<static_cast<int>(vertices.size());++i) {
            contribute(i);
            for(int knot=vertices[i].left_knot;knot<=vertices[i].right_knot;++knot) {
                if(owner[knot]<0)owner[knot]=i;
                else if(forest.join(i,owner[knot])){++counts.unions;trace.push_back({i,owner[knot]});contribute(i);}
            }
            if(!need)return success();
        }
        std::vector<std::pair<long double,long double>> sample;
        const auto R=(ratio.lower+ratio.upper)/(2.L*unit);
        auto at=[&](const Vertex& v,Integer knot){
            const auto t=knotidx(knot);
            const auto i=left_index(geometry), j=right_index(geometry);
            return sample_cache[(std::size_t(i)*data.extensions+v.left_extension)*knots.size()+t]
              +R*sample_cache[(std::size_t(j)*data.extensions+v.right_extension)*knots.size()+t];
        };
        for(const auto& v:vertices)sample.push_back({at(v,v.lower),at(v,v.upper)});
        auto overlap=[&](int i,int j){
            if(forest.find(i)==forest.find(j))return;
            const auto& v=vertices[i];const auto& w=vertices[j];
            ++counts.pair_tests;
            if(greater_equal(v.left_extension,v.right_extension,v.upper,
                             w.left_extension,w.right_extension,w.lower) &&
               greater_equal(w.left_extension,w.right_extension,w.upper,
                             v.left_extension,v.right_extension,v.lower)) {
                if(forest.join(i,j)){++counts.unions;trace.push_back({i,j});contribute(i);}
            }
        };
        // At one legal choice of real shape parameters and ratio
        // any uniformly certified edge must overlap. Its enclosure here
        // uses the same checked dyadic arithmetic and both tail endpoints.
        const auto rho=ratio.lower+(ratio.upper-ratio.lower)/2;
        auto mid_endpoint=[&](const Vertex& v,Integer knot) {
            const auto t=knotidx(knot);
            int i=left_index(geometry),j=right_index(geometry);
            auto a=midpoint_bound[(std::size_t(i)*data.extensions+v.left_extension)*knots.size()+t];
            auto b=midpoint_bound[(std::size_t(j)*data.extensions+v.right_extension)*knots.size()+t];
            return std::pair<Wide,Wide>{Wide(a.lower)*unit+Wide(rho)*b.lower,
                                        Wide(a.upper)*unit+Wide(rho)*b.upper};
        };
        std::vector<std::pair<Wide,Wide>> projected;
        for(const auto& v:vertices)
            projected.push_back({mid_endpoint(v,v.lower).first,mid_endpoint(v,v.upper).second});
        std::vector<int> ordered(vertices.size()),active;
        std::iota(ordered.begin(),ordered.end(),0);
        std::sort(ordered.begin(),ordered.end(),[&](int i,int j){
            return std::tie(projected[i].first,i)<std::tie(projected[j].first,j);
        });
        std::vector<std::vector<int>> neighbours(vertices.size());
        for(int i:ordered){
            active.erase(std::remove_if(active.begin(),active.end(),[&](int j){
                return projected[j].second<projected[i].first;
            }),active.end());
            for(int j:active)neighbours[std::max(i,j)].push_back(std::min(i,j));
            active.push_back(i);
        }
        for(auto& row:neighbours)std::sort(row.begin(),row.end());
        for(int i=0;i<(int)vertices.size();++i)for(int j:neighbours[i]){
            if(sample[i].first>sample[j].second+1e-12L||
               sample[j].first>sample[i].second+1e-12L)continue;
            overlap(i,j);
            if(!need)return success();
        }
        // Floating estimates only prioritize edges; this complete exact
        // fallback retains every pair that could pass the proof predicate.
        for(int i=0;i<(int)vertices.size();++i)for(int j:neighbours[i]){
            overlap(i,j);
            if(!need)return success();
        }
        errors<<"uncovered adopted row(s): geometry="<<geometry<<" bin="<<k+data.first<<" types=";
        for(int type:adopted) {
            bool ok=false;
            for(int i=0;i<static_cast<int>(vertices.size());++i)if(forest.find(i)==i &&
               forest.left[i]<=band_knots[type].first && forest.right[i]>=band_knots[type].second)ok=true;
            if(!ok){failed_atoms.push_back(type);errors<<type<<','; if(failed_type<0)failed_type=type;}
        }
        errors<<" vertices="<<vertices.size()<<'\n';
        success(true);
        return false;
    }
    bool check(int geometry,int k,const std::vector<int>& adopted,std::ostream& errors,CellResult& result) const {
        const auto structure=layout(geometry,k);
        std::vector<int> missing=adopted;
        std::vector<std::vector<std::size_t>> prior(data.types);
        for(int tier:{2,1}){
            if(tier==2?verified_preferred.empty():preferred.empty())continue;
            std::ostringstream discarded;
            CellResult tmp;
            bool ok=check_using(geometry,k,missing,discarded,tmp,tier,structure);
            for(auto t:missing)if(!tmp.per_atom[t].empty())prior[t]=std::move(tmp.per_atom[t]);
            if(ok){result=std::move(tmp);result.per_atom=std::move(prior);return true;}
            missing=std::move(tmp.failed_atoms);
        }
        bool ok=check_using(geometry,k,missing,errors,result,0,structure);
        for(auto t:adopted)if(!prior[t].empty())result.per_atom[t]=std::move(prior[t]);
        return ok;
    }
    bool verify_cell(int geometry,int k,std::ostream& errors) {
        std::vector<int> adopted;
        for(int t=0;t<data.types;++t)if(parents[index(geometry,k,t)])adopted.push_back(t);
        CellResult x;
        bool ok=check(geometry,k,adopted,errors,x);
        counts.cells+=x.counts.cells;counts.rows+=x.counts.rows;counts.vertices+=x.counts.vertices;
        counts.endpoint_tests+=x.counts.endpoint_tests;counts.pair_tests+=x.counts.pair_tests;counts.unions+=x.counts.unions;
        per_atom=std::move(x.per_atom);failed_atoms=std::move(x.failed_atoms);failed_type=x.failed_type;
        return ok;
    }
    bool run(int begin,int end) {
        require(begin>=0 && end<=left_count*right_count && begin<end,"invalid geometry range");
        auto start=std::chrono::steady_clock::now();
        std::uint64_t failures=0;
        int l=0,h=data.bins();
        if(const char *v=std::getenv("AUDIT_BIN_LO")){l=std::stoi(v)-data.first;h=std::stoi(std::getenv("AUDIT_BIN_HI"))-data.first;}
        require(0<=l&&l<h&&h<=data.bins(),"invalid diagnosis bin range");
        for(int geometry=begin;geometry<end;++geometry) {
            for(int bin=l;bin<h;++bin)
                if(!verify_cell(geometry,bin,std::cerr))++failures;
            if((geometry-begin+1)%11==0 || geometry+1==end) {
                std::cout<<"{\"geometry_finished\":"<<geometry<<",\"rows\":"<<counts.rows
                         <<",\"vertices\":"<<counts.vertices<<",\"pair_tests\":"<<counts.pair_tests
                         <<",\"failures\":"<<failures<<",\"seconds\":"
                         <<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"}\n"<<std::flush;
            }
        }
        std::cout<<"{\"passed\":"<<(failures?"false":"true")
                 <<",\"geometry_range\":["<<begin<<','<<end<<"],\"adopted_rows\":"<<counts.rows
                 <<",\"adopted_cells\":"<<counts.cells<<",\"child_vertices\":"<<counts.vertices
                 <<",\"endpoint_tests\":"<<counts.endpoint_tests<<",\"pair_tests\":"<<counts.pair_tests
                 <<",\"certified_unions\":"<<counts.unions<<",\"failed_cells\":"<<failures<<"}\n";
        return failures==0;
    }
};
} // namespace audit



struct InheritedTape {
 using U=uint32_t;
 struct V{U pair,first,last,mask;};
 struct Path{U type;std::vector<U> vs;};
 struct Cell{std::vector<V> v;std::vector<Path> p;};
 std::vector<U> back;
 std::vector<std::unordered_map<U,Cell>> geom;
 U oldn=62;
 InheritedTape(const char* folder,const char* path,U states,U bins){
   std::ifstream source(path);U a;while(source>>a){audit::require(a<oldn,"bad old-side index");back.push_back(a);}
   audit::require(back.size()==states,"wrong suffix projection size");
   geom.resize(oldn*oldn);size_t rows=0;
   for(U g=0;g<oldn*oldn;g++){
     std::ifstream in(std::string(folder)+"/geometry_"+std::to_string(g)+".bin",std::ios::binary);
     audit::require(bool(in),"missing tape file");
     std::vector<unsigned char> b((std::istreambuf_iterator<char>(in)),{});
     size_t pos=0;auto rd=[&](){audit::require(pos+4<=b.size(),"truncated tape");U r=0;for(int i=0;i<4;i++)r|=U(b[pos++])<<(8*i);return r;};
     audit::require(rd()==0x3143474c&&rd()==g,"bad tape header");
     for(U bin=rd();bin!=0xffffffff;bin=rd()){
       audit::require(bin<bins&&!geom[g].count(bin),"bad repeated bin");
       auto& c=geom[g][bin];U n=rd();c.v.reserve(n);
       for(U i=0;i<n;i++){U a=rd();pos+=16;U l=rd(),h=rd(),m=rd();pos+=8;
         audit::require(l<=h&&h<bins&&m!=0,"bad tape vertex");c.v.push_back({a,l,h,m});}
       n=rd();audit::require(n<=32,"too many tape paths");
       for(U i=0;i<n;i++){U type=rd(),k=rd();audit::require(type<32&&k,"bad path");c.p.push_back({type,{}});
         auto& vs=c.p.back().vs;for(U j=0;j<k;j++){U v=rd();audit::require(v<c.v.size(),"vertex out of range");vs.push_back(v);}
         pos+=4*(k-1);rows++;}
     }
     audit::require(pos==b.size(),"trailing tape data");
   }
   audit::require(rows==2428141,"old tape row count mismatch");
 }
 uint64_t transported(const audit::Verifier& v,U g,U k,uint64_t selected) const {
   U n=back.size(),old=back[g/n]*oldn+back[g%n];
   const auto entry=geom[old].find(k);if(entry==geom[old].end())return 0;
   const auto& c=entry->second;const auto& L=v.data.sides[g/n];const auto& R=v.data.sides[g%n];
   uint64_t passes=0;
   for(const auto& p:c.p){
    if(!(selected>>p.type&1))continue;
    bool ok=true;
    for(U vi:p.vs){
      const auto& s=c.v[vi];
      audit::require(s.pair<v.data.pairs.size(),"bad pair");
      const auto m=v.data.pairs[s.pair];
      const auto& a=L.transitions[m.left];const auto& b=R.transitions[m.right];
      if(a.state<0||b.state<0||(m.spine&&(!a.spine||!b.spine))){ok=false;break;}
      size_t child=(a.state*n+b.state)*size_t(v.data.bins());
      for(U x=s.first;x<=s.last;x++)if((v.elementary[child+x]&s.mask)!=s.mask){ok=false;break;}
      if(!ok)break;
    }
    if(ok)passes|=uint64_t(1)<<p.type;
   }
   return passes;
 }
};


int main(int argc,char**argv) {
 try{
  using namespace audit;
  require(argc==5,"split-cell-probe graph seed demand maxdepth");
  Verifier v(argv[1],argv[2]);v.prune_only=true;
  std::ifstream input(argv[3],std::ios::binary);
  int depth=std::stoi(argv[4]),P=v.data.bins(),T=v.data.types;
  require(depth>=0&&depth<=10,"invalid depth");
  require(bool(input),"missing demand");
  std::map<std::pair<int,int>,std::vector<int>> roots;
  for(size_t i=0;i<v.alive.size();++i){
   char c;require(bool(input.get(c))&&(c==0||c==1),"bad demand bit");
   if(c){require(v.alive[i],"unadopted demand");roots[{(i/T)/P,(i/T)%P}].push_back(i%T);}
  }
  require(input.peek()==EOF&&!roots.empty(),"demand shape");
  for(const auto& [q,ts]:roots){
   auto [gi,k]=q;
   const auto& A=v.data.sides[v.left_index(gi)];const auto& B=v.data.sides[v.right_index(gi)];
   auto a=v.data.grid[k].lower,b=v.data.grid[k+1].upper;
   if(const char* lo=std::getenv("ROOT_RATIO_LO")){
    const char* hi=std::getenv("ROOT_RATIO_HI");require(hi!=nullptr,"incomplete physical ratio range");
    auto x=std::stoll(lo),y=std::stoll(hi);require(a<=x&&x<y&&y<=b,"physical ratio outside cell");
    a=x;b=y;
   }
   for(int t=0;t<=depth;++t){
    int m=1<<t;std::vector<int> hits(T),holes(T);
    for(int j=0;j<m;++j){
     Range R{a+Integer((Wide(b)-a)*j/m),a+Integer((Wide(b)-a)*(j+1)/m)};
     require(R.lower<R.upper,"degenerate subrange");
     std::vector<Verifier::ActivePair> M;
     for(uint16_t tag:v.legal_menu[gi]){
      const auto p=v.data.pairs[tag];const auto& l=A.transitions[p.left];const auto& r=B.transitions[p.right];
      int first,last;
      if(v.mapped_bins_range(k,l,r,first,last,R))M.push_back({p,first,last,v.child_index(l.state,r.state)});
     }
     std::ostringstream discard;
     Verifier::CellResult z;
     v.check_using(gi,k,ts,discard,z,0,M,R);
     for(const auto i:ts)if(std::find(z.failed_atoms.begin(),z.failed_atoms.end(),i)==z.failed_atoms.end())++hits[i];
     for(int i:z.failed_atoms)++holes[i];
    }
    std::cout<<"{\"geometry\":"<<gi<<",\"bin\":"<<k+v.data.first<<",\"ratio_cuts\":"<<m<<",\"counts\":[";
    bool first=true,all=true;
    for(int i:ts){
     require(hits[i]+holes[i]==m,"did not account all atoms");
     if(!first)std::cout<<",";first=false;
     std::cout<<"["<<i<<","<<hits[i]<<","<<holes[i]<<"]";
     if(holes[i])all=false;
    }
    std::cout<<"],\"certified_local_cover\":"<<(all?"true":"false")<<"}"<<std::endl;
    if(all)break;
   }
  }
 }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 2;}
}
