from pathlib import Path
import sys
a,b=map(Path,sys.argv[1:]);s=a.read_text()
sites=['        Range ratio{data.grid[parent].lower,data.grid[parent+1].upper};','        Range ratio{data.grid[k].lower,data.grid[k+1].upper};']
for x in sites:
 assert s.count(x)==1
 s=s.replace(x,x+'\n        if(const char* p=std::getenv("AUDIT_POINT_RATIO")) {\n            const auto gap=ratio.upper-ratio.lower; const int q=std::stoi(p);\n            require(q>=0&&q<=16,"bad diagnostic ratio fraction");\n            const auto mid=ratio.lower+gap*q/16; ratio={mid,mid};\n        }')
site='        errors<<"uncovered adopted row(s): geometry="'
assert s.count(site)==1
s=s.replace(site,'''        errors.precision(18);
        errors<<"diagnostic_ratio "<<ratio.lower<<' '<<ratio.upper<<'\\n';
        for(int t:adopted) {
            Vertex parent{0,0,0,0,0,0};
            const long double lo=at(parent,knots[band_knots[t].first]),hi=at(parent,knots[band_knots[t].second]);
            auto ranges=sample;std::sort(ranges.begin(),ranges.end());
            long double end=lo,largest=0,position=lo;
            auto gap=[&](long double a,long double b) {
                if(b-a>largest){largest=b-a;position=a;}
            };
            for(auto [a,b]:ranges){
              if(b<=lo)continue;
              if(a>hi)break;
              if(a>end)gap(end,std::min(a,hi));
              end=std::max(end,b);
            }
            if(end<hi)gap(end,hi);
            errors<<"diagnostic_point "<<t<<" band "<<lo<<' '<<hi<<" gap "<<largest<<" starts "<<position<<'\\n';
        }
'''+site)
b.write_text(s)
