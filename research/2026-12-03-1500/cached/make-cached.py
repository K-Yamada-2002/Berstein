"""Move-list preprocessing for the exact child-bin calculation.
Never changes candidate derivative factors or mask entries.
"""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
loc=s.index('    std::vector<Range> normalized_bound')
s=s[:loc]+'''    struct Move {
        Range factor;
        std::uint16_t left,right,child;
        bool same;
    };
    std::vector<std::vector<Move>> moves;
'''+s[loc:]
loc=s.index('        normalized_bound.resize(')
s=s[:loc]+'''        require(data.extensions<=65536 && std::uint64_t(data.states)*data.states<=65536,"cached move index overflow");
        moves.resize(std::size_t(data.states)*data.states);
        const auto mid_hi=data.grid[0+1].upper,mid_lo=data.grid[data.bins()-1].lower;
        const auto grid_lo=data.grid.front().upper,grid_hi=data.grid.back().lower;
        for(int i=0;i<data.states;++i)for(int j=0;j<data.states;++j) {
            auto& out=moves[i*data.states+j];
            const auto& l=data.sides[i]; const auto& r=data.sides[j];
            for(auto p:data.pairs) {
                const auto& x=l.transitions[p.left]; const auto& y=r.transitions[p.right];
                if(x.state<0 || y.state<0 || (p.spine && (!x.spine || !y.spine)))continue;
                bool same=x.constant && x.constant==y.constant;
                Range fac{unit,unit};
                if(!same) {
                    // Same exact raw necessary conditions as before, weakened
                    // across all candidate parent bins before taking a quotient.
                    if(Wide(mid_lo)*y.derivative.lower<Wide(grid_lo)*x.derivative.upper ||
                       Wide(mid_hi)*y.derivative.upper>Wide(grid_hi)*x.derivative.lower) continue;
                    fac=quotient(y.derivative,x.derivative);
                    if(Wide(mid_lo)*fac.lower<Wide(unit)*grid_lo ||
                       Wide(mid_hi)*fac.upper>Wide(unit)*grid_hi) continue;
                }
                out.push_back({fac,(std::uint16_t)p.left,(std::uint16_t)p.right,
                               (std::uint16_t)(x.state*data.states+y.state),same});
            }
        }
'''+s[loc:]
a=s.index('    bool mapped_bins(');b=s.index('        if(image.lower',a)
s=s[:a]+'''    bool mapped_bins(int parent,const Move& move,int& first,int& last) const {
        if(move.same) {first=last=parent;return true;}
        const Range ratio{data.grid[parent].lower,data.grid[parent+1].upper};
        const Wide lo=Wide(ratio.lower)*move.factor.lower,hi=Wide(ratio.upper)*move.factor.upper;
        if(lo<Wide(unit)*data.grid.front().upper || hi>Wide(unit)*data.grid.back().lower)return false;
        // With strictly positive values the two extreme products are
        // sufficient. unit == 2^48, so rounding is exact bit arithmetic.
        const Range image{narrow(lo>>48),narrow((hi+unit-1)>>48)};
'''+s[b:]
a=s.index('        for(auto pair:data.pairs)');b=s.index('            for(Range band:merged)',a)
s=s[:a]+'''        for(const auto& pair:moves[geometry]) {
            int first,last;
            if(!mapped_bins(k,pair,first,last))continue;
            auto merged=common_bands(pair.child,first,last);
'''+s[b:]
s=s.replace('lower,upper,x.state*data.states+y.state,first,last','lower,upper,pair.child,first,last')
Path(sys.argv[2]).write_text(s)
