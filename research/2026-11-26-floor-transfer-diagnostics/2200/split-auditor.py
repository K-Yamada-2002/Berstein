from pathlib import Path
s=Path('union-audit.cpp').read_text()
s="#include <sstream>\n"+s
s=s.replace('bool mapped_bins(int parent,const Transition& left,const Transition& right,int& first,int& last) const {','bool mapped_bins(int parent,Range ratio,const Transition& left,const Transition& right,int& first,int& last) const {')
s=s.replace('        Range ratio{data.grid[parent].lower,data.grid[parent+1].upper};\n','')
s=s.replace('    bool verify_cell(int geometry,int k,std::ostream& errors) {','    bool verify_cell_on(int geometry,int k,Range ratio,std::ostream& errors) {')
s=s.replace('        Range ratio{data.grid[k].lower,data.grid[k+1].upper};\n','')
s=s.replace('if(!mapped_bins(k,x,y,first,last))','if(!mapped_bins(k,ratio,x,y,first,last))')
p=s.index('    bool run(')
s=s[:p]+'''    bool verify_cell(int geometry,int k,std::ostream& errors) {
        Range ratio{data.grid[k].lower,data.grid[k+1].upper};
        std::ostringstream coarse;
        if(verify_cell_on(geometry,k,ratio,coarse))return true;
        Integer m=ratio.lower+(ratio.upper-ratio.lower)/2;
        std::ostringstream lower,upper;
        bool l=verify_cell_on(geometry,k,{ratio.lower,m},lower);
        bool u=verify_cell_on(geometry,k,{m,ratio.upper},upper);
        if(l&&u)return true;
        errors<<coarse.str()<<"left-half: "<<lower.str()<<"right-half: "<<upper.str();
        return false;
    }
'''+s[p:]
Path('split-audit.cpp').write_text(s)
