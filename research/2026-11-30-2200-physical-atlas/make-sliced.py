"""Extend exact successor certification by a proof cover of the parent ratio box."""
from pathlib import Path
# Generated C++ needs std::ostringstream.
import sys
source,out=sys.argv[1:]
s="#include <sstream>\n"+Path(source).read_text()
a='bool mapped_bins(int parent,const Transition& left,const Transition& right,int& first,int& last) const {'
b='bool mapped_bins(int parent,const Transition& left,const Transition& right,int& first,int& last,Range ratio) const {'
assert s.count(a)==1
s=s.replace(a,b)
old='        Range ratio{data.grid[parent].lower,data.grid[parent+1].upper};\n'
assert s.count(old)==1
s=s.replace(old,'')
m='    bool verify_cell(int geometry,int k,std::ostream& errors) {'
assert s.count(m)==1
s=s.replace(m,'    bool verify_cell_box(int geometry,int k, std::ostream& errors,Range ratio) {')
old='        Range ratio{data.grid[k].lower,data.grid[k+1].upper};\n'
assert s.count(old)==1
s=s.replace(old,'')
old='if(!mapped_bins(k,x,y,first,last))continue;'
assert s.count(old)==1
s=s.replace(old,'if(!mapped_bins(k,x,y,first,last,ratio))continue;')
m='    bool run(int begin,int end) {'
assert s.count(m)==1
s=s.replace(m,r'''
    int split_depth=0;
    std::uint64_t ratio_inner_attempts=0, ratio_rescues=0;
    bool verify_cell(int geometry,int k,std::ostream& errors) {
        const Range full{data.grid[k].lower,data.grid[k+1].upper};
        if(!split_depth)return verify_cell_box(geometry,k,errors,full);
        auto run_split=[&](auto&& self,Range box,int remaining)->bool{
            auto sz=deps.size();
            std::ostringstream ignored;
            if(verify_cell_box(geometry,k,ignored,box))return true;
            deps.resize(sz);
            if(!remaining||box.upper-box.lower<2)return false;
            auto mid=box.lower+(box.upper-box.lower)/2;
            ratio_inner_attempts+=2;
            if(self(self,{box.lower,mid},remaining-1)&&self(self,{mid,box.upper},remaining-1))return true;
            deps.resize(sz);return false;
        };
        const auto before=ratio_inner_attempts;
        if(run_split(run_split,full,split_depth)){
            failed_type=-1;
            if(ratio_inner_attempts>before)++ratio_rescues;
            return true;
        }
        // The incremental deletion driver always requests a single atom.
        failed_type=-1;
        for(int t=0;t<data.types;t++)if(parents[index(geometry,k,t)]){failed_type=t;break;}
        errors<<"sliced successor failure: geometry="<<geometry<<" bin="<<k+data.first<<" type="<<failed_type<<'\n';
        return false;
    }
'''+m)
s=s.replace('audit::Verifier v(argv[1],argv[2]);\n  const size_t n', 'audit::Verifier v(argv[1],argv[2]);\n  v.split_depth=std::getenv("SPLIT_DEPTH")?std::stoi(std::getenv("SPLIT_DEPTH")):1;\n  audit::require(0<=v.split_depth&&v.split_depth<=4,"depth");\n  const size_t n')
s=s.replace('<<reopened<<",\\\"','<<reopened<<",\\\"ratio_rescues\\\":"<<v.ratio_rescues<<",\\\"ratio_attempts\\\":"<<v.ratio_inner_attempts<<",\\\"')
Path(out).write_text(s)
