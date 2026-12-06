from pathlib import Path
import sys
x=Path(sys.argv[1]).read_text()
s='''Range parent_ratio(int k) const {
        Range r{data.grid[k].lower,data.grid[k+1].upper};
        if(const char* L=std::getenv("PARENT_ONLY_RHO_LO")){
            r.lower=std::stoll(L);r.upper=std::stoll(std::getenv("PARENT_ONLY_RHO_HI"));
            require(data.grid[k].lower<=r.lower&&r.lower<=r.upper&&r.upper<=data.grid[k+1].upper,
                    "invalid parent-only ratio");
        }
        return r;
    }
    '''
x=x.replace('    bool mapped_bins(', '    '+s+'bool mapped_bins(')
x=x.replace('Range ratio{data.grid[parent].lower,data.grid[parent+1].upper};','Range ratio=parent_ratio(parent);')
x=x.replace('Range ratio{data.grid[k].lower,data.grid[k+1].upper};','Range ratio=parent_ratio(k);')
Path(sys.argv[2]).write_text(x)
