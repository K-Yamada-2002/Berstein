"""Add rigorous single-parameter rejection to the exact vertex comparison.
Preserve successful-edge order and do not change the acceptance inequality.
"""
from pathlib import Path
import sys
old=Path(sys.argv[1]).read_text()
old=old.replace('std::vector<Range> normalized_bound;', 'std::vector<Range> normalized_bound, midpoint_bound;')
old=old.replace('sample_cache.resize(std::size_t(data.states)*data.extensions*knots.size());','sample_cache.resize(std::size_t(data.states)*data.extensions*knots.size());\n        midpoint_bound.resize(normalized_bound.size());')
old=old.replace('auto bound=[&](int j){','auto bound=[&](int j,Range R){').replace('product(s.shape,X)','product(R,X)').replace('product(s.shape,y)','product(R,y)')
old=old.replace('auto XL=bound(e[0]),XH=bound(e[1]);','''auto XL=bound(e[0],s.shape),XH=bound(e[1],s.shape);
                auto m=s.shape.lower+(s.shape.upper-s.shape.lower)/2;
                auto ML=bound(e[0],{m,m}),MH=bound(e[1],{m,m});''')
old=old.replace('product({knots[k],knots[k]},XH));','''product({knots[k],knots[k]},XH));
                    midpoint_bound[(std::size_t(i)*data.extensions+j)*knots.size()+k]
                      =sum(product({unit-knots[k],unit-knots[k]},ML),
                           product({knots[k],knots[k]},MH));''')
a=old.index('        // Floating estimates only prioritize edges.')
b=old.index('        errors<<"uncovered adopted row(s)',a)
old=old[:a]+'''        // At one legal choice of real shape parameters and ratio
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
'''+old[b:]
assert old.count('midpoint_bound[')==3
Path(sys.argv[2]).write_text(old)
