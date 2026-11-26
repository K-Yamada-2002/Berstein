from pathlib import Path
s=Path('shape-audit.cpp').read_text()
s=s.replace('    Counts counts;', '    Counts counts;\n    std::vector<std::vector<Range>> domain;')
p=s.index('        for(auto& side:data.sides)')
s=s[:p]+'''        std::ifstream box(input+".shapes");
        int n=0;box>>n;require(bool(box)&&n==data.states,"bad domain count");
        for(int i=0;i<n;++i){
           int c;box>>c;require(bool(box)&&c>0,"empty domain");
           std::vector<Range> u;
           for(int j=0;j<c;++j){
             Range r=read_range(box), parent=data.sides[i].shape;
             require(parent.lower<=r.lower&&r.upper<=parent.upper,"invalid shape box");
             u.push_back(r);
           }
           domain.push_back(u);
        }
'''+s[p:]
p=s.index('        std::ostringstream here;')
s=s[:p]+'''        auto admissible=[&](Range r,int i){
            for(auto v:domain[i])if(std::max(v.lower,r.lower)<=std::min(v.upper,r.upper))return true;
            return false;
        };
        if(!admissible(left.shape,g/data.states)||!admissible(right.shape,g%data.states))return true;
'''+s[p:]
Path('shape-filter-audit.cpp').write_text(s)
