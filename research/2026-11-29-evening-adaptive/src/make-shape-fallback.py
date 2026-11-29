"""Proof-search fallback: on an explicit cell, cover the entire parent shape box."""
from pathlib import Path
import sys
s='#include <sstream>\n'+Path(sys.argv[1]).read_text()
s=s.replace('        for(auto& side:data.sides)prepare_differences(side);\n','',1)
key='''        auto mid=[](Range v){return (v.lower+v.upper)/(2.0L*unit);};
        for(int i=0;i<data.states;++i){'''
x=s.index(key);y=s.index('    std::size_t index(',x)
body=s[x:y]
assert body.endswith('        }\n    }\n')
body=body.replace(key,'',1)[:-len('        }\n    }\n')]
s=s[:x]+'''        for(int i=0;i<data.states;++i)prepare_side(i);
    }
    void prepare_side(int i){
        prepare_differences(data.sides[i]);
        auto mid=[](Range v){return (v.lower+v.upper)/(2.0L*unit);};
'''+body+'    }\n'+s[y:]
x=s.index('    bool verify_cell(int ')
s=s[:x]+'''    bool witness_or_shape(int g,int k,std::ostream& err) {
        const char* chosen=std::getenv("SHAPE_CELL");
        if(!chosen)return verify_cell(g,k,err);
        std::string key=std::to_string(g)+"/"+std::to_string(k+data.first);
        if(key!=chosen)return verify_cell(g,k,err);
        std::ostringstream broad;
        if(verify_cell(g,k,broad))return true;
        const int bad=failed_type;
        const auto l=g/data.states, r=g%data.states;
        if(l==r){err<<broad.str();return false;}
        auto L=data.sides[l].shape, R=data.sides[r].shape;
        auto part=[](Range z,int i){
            Integer a=z.lower+Wide(z.upper-z.lower)*i/4, b=z.lower+Wide(z.upper-z.lower)*(i+1)/4;
            return Range{a,b};
        };
        bool ok=true;
        std::vector<std::size_t> need;
        for(int i=0;i<4&&ok;i++)for(int j=0;j<4&&ok;j++){
            data.sides[l].shape=part(L,i); data.sides[r].shape=part(R,j);
            prepare_side(l);prepare_side(r);
            deps.clear();failed_type=-1;
            std::ostringstream fine;
            ok=verify_cell(g,k,fine);
            if(ok)need.insert(need.end(),deps.begin(),deps.end());
            else err<<"shape probe failed at "<<i<<","<<j<<"\n";
        }
        data.sides[l].shape=L;data.sides[r].shape=R;
        prepare_side(l);prepare_side(r);
        if(ok){
           deps=std::move(need);failed_type=-1;
           err<<"shape fallback passed: "<<key<<" all 16 subboxes\n";
        } else {
           deps.clear();failed_type=bad;err<<broad.str();
        }
        return ok;
    }
'''.replace('","<<j<<"\n"','","<<j<<"\\n"').replace('subboxes\n"','subboxes\\n"')+s[x:]
s=s.replace('ok=v.verify_cell(g,k,std::cerr);++checked_exact;','ok=v.witness_or_shape(g,k,std::cerr);++checked_exact;',1)
Path(sys.argv[2]).write_text(s)
