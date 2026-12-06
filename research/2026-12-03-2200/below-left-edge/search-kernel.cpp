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

void require(bool condition, const std::string& message) {
    if (!condition) throw std::runtime_error(message);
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
    std::vector<unsigned char> alive;
    std::vector<Integer> knots;
    std::vector<std::pair<int,int>> band_knots;
    Counts counts;
    std::vector<uint64_t> elementary,preferred,verified_preferred;
    std::vector<unsigned char> parents;
    std::vector<std::size_t> deps;
    std::vector<std::vector<std::size_t>> per_atom;
    std::vector<int> failed_atoms;
    bool tighten=true;
    int failed_type=-1;
    std::vector<long double> sample_cache;
    std::vector<Range> normalized_bound, midpoint_bound;
    explicit Verifier(const std::string& input,const std::string& bits):data(read_input(input)) {
        for(auto& side:data.sides)prepare_differences(side);
        const std::size_t size=std::size_t(data.states)*data.states*data.bins()*data.types;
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
        std::vector<uint64_t> band_flags;
        for(auto [first,last]:band_knots) {
            uint64_t z=0;
            for(int j=first;j<last;++j)z|=uint64_t(1)<<j;
            band_flags.push_back(z);
        }
        elementary.resize(std::size_t(data.states)*data.states*data.bins(),0);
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
    std::vector<Range> common_bands(int geometry,int first,int last,int lean) const {
        require(first>=0 && first<=last && last<data.bins(),"invalid child-bin range");
        const auto* row=&elementary[std::size_t(geometry)*data.bins()];
        uint64_t z=row[first];
        const auto off=std::size_t(geometry)*data.bins();
        const auto* P=lean==2?&verified_preferred[off]:lean==1?&preferred[off]:nullptr;
        if(P)z&=P[first];
        for(int g=first+1;g<=last&&z;++g){z&=row[g];if(P)z&=P[g];}
        std::vector<Range> result;
        const auto n=int(knots.size())-1;
        for(int a=0;a<n;){
            if(!((z>>a)&uint64_t(1))){++a;continue;}
            int b=a+1;
            while(b<n&&((z>>b)&uint64_t(1)))++b;
            result.push_back({knots[a],knots[b]});a=b;
        }
        return result;
    }
    bool mapped_bins(int parent,const Transition& left,const Transition& right,int& first,int& last) const {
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
    struct CellResult {
        Counts counts{};
        std::vector<std::vector<std::size_t>> per_atom;
        std::vector<int> failed_atoms;
        std::string errors;
        int failed_type=-1;
    };
    bool check_using(int geometry,int k,const std::vector<int>& adopted,std::ostream& errors,CellResult& result,int lean) const {
        auto& [counts,per_atom,failed_atoms,diagnostic,failed_type]=result;
        if(adopted.empty())return true;
        ++counts.cells;counts.rows+=adopted.size();
        const auto& left=data.sides[geometry/data.states];
        const auto& right=data.sides[geometry%data.states];
        Range ratio{data.grid[k].lower,data.grid[k+1].upper};
        auto greater_equal=[&](int au,int av,Integer at,int bu,int bv,Integer bt) {
            ++counts.endpoint_tests;
            const auto l=geometry/data.states, r=geometry%data.states;
            auto z=[&](int s,int e,Integer t) {
                auto i=std::lower_bound(knots.begin(),knots.end(),t)-knots.begin();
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
        for(auto pair:data.pairs) {
            const auto& x=left.transitions[pair.left];
            const auto& y=right.transitions[pair.right];
            if(x.state<0 || y.state<0 || (pair.spine && (!x.spine || !y.spine)))continue;
            int first,last;
            if(!mapped_bins(k,x,y,first,last))continue;
            auto merged=common_bands(x.state*data.states+y.state,first,last,lean);
            for(Range band:merged) {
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
                vertices.push_back({pair.left,pair.right,band.lower,band.upper,lower,upper,x.state*data.states+y.state,first,last});
            }
        }
        counts.vertices+=vertices.size();
        Forest forest(vertices);
        std::vector<unsigned char> solved(data.types,0);
        int need=static_cast<int>(adopted.size());
        std::vector<std::pair<int,int>> trace;
        per_atom.assign(data.types,{});failed_atoms.clear();
        auto success=[&](bool partial=false){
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
            const auto t=std::lower_bound(knots.begin(),knots.end(),knot)-knots.begin();
            const auto i=geometry/data.states, j=geometry%data.states;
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
        for(int i=0;i<(int)vertices.size();++i)for(int j=0;j<i;++j){
            if(sample[i].first>sample[j].second+1e-12L||
               sample[j].first>sample[i].second+1e-12L)continue;
            overlap(i,j);
            if(!need)return success();
        }
        // At one legal choice of real shape parameters and ratio
        // any uniformly certified edge must overlap. Its enclosure here
        // uses the same checked dyadic arithmetic and both tail endpoints.
        const auto rho=ratio.lower+(ratio.upper-ratio.lower)/2;
        auto mid_endpoint=[&](const Vertex& v,Integer knot) {
            const auto t=std::lower_bound(knots.begin(),knots.end(),knot)-knots.begin();
            int i=geometry/data.states,j=geometry%data.states;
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
        std::vector<int> missing=adopted;
        std::vector<std::vector<std::size_t>> prior(data.types);
        for(int tier:{2,1}){
            if(tier==2?verified_preferred.empty():preferred.empty())continue;
            std::ostringstream discarded;
            CellResult tmp;
            bool ok=check_using(geometry,k,missing,discarded,tmp,tier);
            for(auto t:missing)if(!tmp.per_atom[t].empty())prior[t]=std::move(tmp.per_atom[t]);
            if(ok){result=std::move(tmp);result.per_atom=std::move(prior);return true;}
            missing=std::move(tmp.failed_atoms);
        }
        bool ok=check_using(geometry,k,missing,errors,result,0);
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
        require(begin>=0 && end<=data.states*data.states && begin<end,"invalid geometry range");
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


int main(int argc,char**argv) {
 try {
  audit::require(argc==7,"usage batch-deps graph seed roots max-cells output [regular|benchmark|singles]");
  audit::Verifier v(argv[1],argv[2]);
  const int stride=v.data.bins();const size_t N=v.alive.size();const int T=v.data.types;
  audit::require(T>0&&T<=64&&v.knots.size()==T+1,"invalid atoms");
  for(int i=0;i<T;i++)audit::require(v.band_knots[i]==std::pair<int,int>{i,i+1},"non-atomic");
  std::ifstream f(argv[3],std::ios::binary);
  std::vector<unsigned char> root(N),pending(N),done(N),queued(N/T);
  char x;f.read(reinterpret_cast<char*>(root.data()),N);
  audit::require(f.gcount()==(std::streamsize)N&&!f.get(x),"bad demand length");
  auto mirror=[](size_t a){return a;};
  const bool sym_preference=std::getenv("PREFERENCE_ORBITS")!=nullptr;
  const bool live_preference=std::getenv("PREFERENCE_LIVE")!=nullptr;
  if(live_preference&&v.preferred.empty())v.preferred.resize(N/T,0);
  auto prefer_atom=[&](size_t a) {
    if(v.preferred.empty())return;
    v.preferred[a/T]|=(uint64_t(1)<<(a%T));
    if(sym_preference){auto b=mirror(a);if(b<N)v.preferred[b/T]|=(uint64_t(1)<<(b%T));}
  };
  if(sym_preference&&!v.preferred.empty()){
    for(size_t a=0;a<N;++a)if(v.preferred[a/T]>>(a%T)&1u)prefer_atom(a);
  }
  const bool verified_first=std::getenv("PREFERENCE_VERIFIED")!=nullptr;
  if(verified_first)v.verified_preferred.resize(N/T,0);
  auto solved_prefer=[&](size_t a,bool yes){
    if(!verified_first)return;
    auto change=[&](size_t z){
      if(z>=N)return;
      auto x=uint64_t(1)<<(z%T);
      if(yes)v.verified_preferred[z/T]|=x;else v.verified_preferred[z/T]&=~x;
    };
    change(a);change(mirror(a));
  };
  v.parents.assign(N,0);
  std::deque<size_t> todo;
  std::vector<uint32_t> roots;
  audit::require(N<=std::numeric_limits<uint32_t>::max(),"too many atoms for compact dependencies");
  using W=std::vector<uint32_t>;
  std::unordered_map<size_t,W> children,dependents;
  auto add=[&](size_t a){
    if(!v.alive[a]||done[a])return;
    auto c=a/T;pending[a]=1;
    if(live_preference)prefer_atom(a);
    if(!queued[c]){queued[c]=1;todo.push_back(c);}
  };
  for(size_t a=0;a<N;++a){
    audit::require(root[a]<=1,"bad demand atom");
    if(root[a]){audit::require(v.alive[a],"root unavailable");roots.push_back(a);add(a);}
  }
  audit::require(!roots.empty(),"no roots");
  int checks=0,atomchecks=0,failures=0,reopened=0;
  const auto maxcells=std::stoi(argv[4]);std::string mode=argv[6];
  bool benchmark=mode!="regular";
  const char* resume=std::getenv("SCOPE_RESUME");
  const char* checkpoint=std::getenv("SCOPE_CHECKPOINT");
  int every=0;if(const char* z=std::getenv("SCOPE_CHECKPOINT_EVERY"))every=std::stoi(z);
  auto write_int=[](std::ostream& out,uint64_t a){out.write(reinterpret_cast<const char*>(&a),sizeof(a));};
  auto read_int=[](std::istream& in){uint64_t a;in.read(reinterpret_cast<char*>(&a),sizeof(a));audit::require(bool(in),"truncated checkpoint");return a;};
  if(resume) {
    audit::require(!benchmark,"cannot resume benchmark");
    std::ifstream in(resume,std::ios::binary);
    audit::require(read_int(in)==0x53434f5045303031ull && read_int(in)==N && read_int(in)==T,"checkpoint shape mismatch");
    auto buf=[&](auto& x){in.read(reinterpret_cast<char*>(x.data()),x.size());audit::require(bool(in),"incomplete mask");};
    auto old_seed=v.alive;
    buf(v.alive);buf(pending);buf(done);
    for(size_t a=0;a<N;a++){
      audit::require(v.alive[a]<=old_seed[a] && pending[a]<=1 && done[a]<=1 &&
                      (!done[a]||v.alive[a]),"inconsistent checkpoint bits");
    }
    for(auto a:roots)audit::require(v.alive[a],"checkpoint rejected a root");
    auto rr=read_int(in);audit::require(rr==roots.size(),"checkpoint root count");
    for(auto a:roots)audit::require(read_int(in)==a,"checkpoint root mismatch");
    checks=read_int(in);atomchecks=read_int(in);failures=read_int(in);reopened=read_int(in);
    std::fill(v.elementary.begin(),v.elementary.end(),0);
    for(size_t a=0;a<N;a++) if(v.alive[a])v.elementary[a/T]|=(uint64_t(1)<<(a%T));
    todo.clear();std::fill(queued.begin(),queued.end(),0);
    auto nt=read_int(in);audit::require(nt<=N/T,"bad queue size");
    for(size_t i=0;i<nt;i++){auto c=read_int(in);audit::require(c<N/T&&!queued[c],"bad queued cell");queued[c]=1;todo.push_back(c);}
    auto m=read_int(in);audit::require(m<=N,"bad witness count");
    for(size_t i=0;i<m;i++){
      auto a=read_int(in),d=read_int(in);
      audit::require(a<N&&done[a]&&d>0&&d<=N&&!children.count(a),"bad checkpoint witness");
      auto& c=children[a];c.reserve(d);
      for(size_t j=0;j<d;j++){auto b=read_int(in);audit::require(b<N&&v.alive[b]&&(!j||c.back()<b),"bad checkpoint dependency");c.push_back(b);dependents[b].push_back(a);}
    }
    audit::require(m==std::count(done.begin(),done.end(),1)&&in.peek()==std::char_traits<char>::eof(),"trailing or missing witnesses");
    for(size_t a=0;a<N;a++) if(pending[a]&&v.alive[a]&&!done[a])audit::require(queued[a/T],"unqueued active pending atom");
  }
  if(live_preference){
    for(size_t a=0;a<N;++a)if(v.alive[a]&&(pending[a]||done[a]))prefer_atom(a);
  }
  if(verified_first)for(size_t a=0;a<N;++a)if(done[a])solved_prefer(a,true);
  auto save=[&](){
    if(!checkpoint||benchmark)return;
    const std::string fn=std::string(checkpoint)+".tmp";
    std::ofstream out(fn,std::ios::binary);
    write_int(out,0x53434f5045303031ull);write_int(out,N);write_int(out,T);
    for(auto x:{&v.alive,&pending,&done})out.write(reinterpret_cast<const char*>(x->data()),x->size());
    write_int(out,roots.size());for(auto a:roots)write_int(out,a);
    for(auto v:{checks,atomchecks,failures,reopened})write_int(out,v);
    write_int(out,todo.size());for(auto c:todo)write_int(out,c);
    std::vector<size_t> ordering;for(const auto& [a,_]:children)ordering.push_back(a);
    std::sort(ordering.begin(),ordering.end());write_int(out,ordering.size());
    for(auto a:ordering){const auto& c=children.at(a);write_int(out,a);write_int(out,c.size());for(auto b:c)write_int(out,b);}
    out.close();audit::require(bool(out),"cannot save scope checkpoint");
    audit::require(std::rename(fn.c_str(),checkpoint)==0,"cannot finalize scope checkpoint");
  };
  auto st=std::chrono::steady_clock::now();
  auto stats=[&](){
    std::cout<<"{\"cells\":"<<checks<<",\"atoms\":"<<atomchecks<<",\"failed\":"<<failures<<",\"reopened\":"<<reopened<<",\"witnesses\":"<<children.size()<<",\"queued_cells\":"<<todo.size()<<",\"seconds\":"<<std::chrono::duration<double>(std::chrono::steady_clock::now()-st).count()<<"}"<<std::endl;
  };
  int batch=1,par=1;
  if(const char* z=std::getenv("SCOPE_BATCH"))batch=std::stoi(z);
  if(const char* z=std::getenv("SCOPE_THREADS"))par=std::stoi(z);
  audit::require(batch>=1&&batch<=256&&par>=1&&par<=8,"invalid batch/threads");
  audit::require(!benchmark,"parallel scope currently supports regular only");
  while(!todo.empty()&&checks<maxcells){
    const auto old=checks;
    struct Job {size_t cell; W atoms; std::vector<int> types; audit::Verifier::CellResult result;};
    std::vector<Job> jobs;
    while(!todo.empty()&&jobs.size()<size_t(batch)&&size_t(checks)+jobs.size()<size_t(maxcells)){
      auto c=todo.front();todo.pop_front();queued[c]=0;
      Job j{c,{},{},{}};
      for(size_t a=c*T;a<(c+1)*T;a++)
        if(pending[a]&&v.alive[a]&&!done[a]){j.atoms.push_back(a);j.types.push_back(a%T);pending[a]=0;}
      if(!j.atoms.empty())jobs.push_back(std::move(j));
    }
    if(jobs.empty())continue;
    // Exact one-step work in a read-only snapshot; only this thread
    // may change alive bits after every worker has joined.
    std::atomic<size_t> work{0};
    std::vector<std::exception_ptr> errs(jobs.size());
    auto worker=[&](){
      for(size_t i=work++;i<jobs.size();i=work++){
        auto& j=jobs[i];auto c=j.cell;
        try{
          std::ostringstream errors;
          v.check(c/stride,c%stride,j.types,errors,j.result);
          j.result.errors=errors.str();
        }catch(...){errs[i]=std::current_exception();}
      }
    };
    std::vector<std::thread> threads;
    for(int i=1;i<std::min<int>(par,jobs.size());i++)threads.emplace_back(worker);
    worker();for(auto& thread:threads)thread.join();
    for(const auto& err:errs)if(err)std::rethrow_exception(err);
    for(auto& job:jobs){
      auto c=job.cell;auto& atoms=job.atoms;const auto& result=job.result;
      std::cerr<<result.errors;
    checks++;atomchecks+=atoms.size();
    W lost;bool hit=false;
    for(auto t:result.failed_atoms){
      auto a=c*T+t;lost.push_back(a);
      failures++;
      if(benchmark){std::cout<<"lost "<<a<<"\n";continue;}
      v.alive[a]=0;v.elementary[c]&=~(uint64_t(1)<<t);hit|=root[a];
      auto it=dependents.find(a);
      if(it!=dependents.end()){
       // Canonicalize requeue order: a restart only reconstructs recorded
       // live dependencies, not stale historical hints.
       std::sort(it->second.begin(),it->second.end());
       it->second.erase(std::unique(it->second.begin(),it->second.end()),it->second.end());
       for(auto p:it->second)if(done[p]){
        auto j=children.find(p);audit::require(j!=children.end(),"missing witness");
        if(std::binary_search(j->second.begin(),j->second.end(),a)){
          done[p]=0;solved_prefer(p,false);children.erase(j);reopened++;add(p);
        }
       }
       dependents.erase(it);
      }
    }
    if(hit){
      stats();std::cerr<<"root-eliminated";for(auto a:lost)if(root[a])std::cerr<<' '<<a;
      std::cerr<<'\n';return 1;
    }
    if(!benchmark)for(auto a:atoms)if(v.alive[a]){
      auto& d=job.result.per_atom[a%T];
      std::sort(d.begin(),d.end());d.erase(std::unique(d.begin(),d.end()),d.end());
      audit::require(!d.empty(),"missing successful witness");
      if(std::any_of(d.begin(),d.end(),[&](size_t b){return !v.alive[b];})){add(a);continue;}
      for(auto b:d){dependents[b].push_back(a);add(b);}
      children.emplace(a,W(d.begin(),d.end()));done[a]=1;solved_prefer(a,true);
    }
    if(checks%1000==0)stats();
    } // commit job in stable order
    if(every>0&&checks/every>old/every)save();
  }
  stats();
  if(benchmark)return 0;
  save();
  W reach=roots;std::vector<unsigned char> used(N);
  for(auto a:roots)used[a]=1;
  size_t unset=0;
  for(size_t k=0;k<reach.size();k++){
    auto a=reach[k];
    if(!done[a]||!v.alive[a]){unset++;continue;}
    for(auto b:children.at(a))if(!used[b]){used[b]=1;reach.push_back(b);}
  }
  std::cout<<"{\"reachable\":"<<reach.size()<<",\"unset\":"<<unset<<"}"<<std::endl;
  const auto filename=std::string(argv[5]);
  if(unset){
    std::ofstream out(filename+".partial",std::ios::binary);out.write(reinterpret_cast<const char*>(v.alive.data()),N);
    audit::require(bool(out),"failed snapshot");return 3;
  }
  std::ofstream out(filename,std::ios::binary);out.write(reinterpret_cast<const char*>(used.data()),N);
  audit::require(bool(out),"failed snapshot");return 0;
 }catch(const std::exception& e){std::cerr<<e.what()<<std::endl;return 2;}
}

