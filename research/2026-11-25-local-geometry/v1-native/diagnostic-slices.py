"""Generate a local independent exact ratio-slice audit from frozen V1."""
import sys
from pathlib import Path
s=Path(sys.argv[1]).read_text()
def sub(a,b):
 global s
 assert s.count(a)==1
 s=s.replace(a,b)
sub('bool mapped_bins(int parent,const Transition& left','bool mapped_bins(int parent,Range ratio,const Transition& left')
sub('        Range ratio{data.grid[parent].lower,data.grid[parent+1].upper};\n','')
sub('bool verify_cell(int geometry,int k,std::ostream& errors)','bool verify_cell(int geometry,int k,std::ostream& errors,Range ratio,int wanted)')
sub('if(alive[index(geometry,k,t)])adopted.push_back(t);','if(t==wanted && alive[index(geometry,k,t)])adopted.push_back(t);')
sub('        Range ratio{data.grid[k].lower,data.grid[k+1].upper};\n','')
sub('mapped_bins(k,x,y,first,last)','mapped_bins(k,ratio,x,y,first,last)')
i=s.index('    bool run(int begin,int end)')
s=s[:i]+'''
    int one(int g,int k,int t,int N) {
        require(0<=g && g<data.states*data.states,"geometry");
        k-=data.first;
        require(0<=k && k<data.bins() && 0<=t && t<data.types && N>=1 && N<=2048,"cell or subbins");
        require(alive[index(g,k,t)],"wanted row must be adopted by input");
        Range r{data.grid[k].lower,data.grid[k+1].upper};
        auto at=[&](int i){return narrow(Wide(r.lower)+Wide(i)*(r.upper-r.lower)/N);};
        int passes=0;std::vector<int> failed;
        for(int i=0;i<N;++i) {
            std::ostringstream err;
            bool passed=verify_cell(g,k,err,{at(i),at(i+1)},t);
            passes+=passed;if(!passed)failed.push_back(i);
        }
        std::cout<<g<<' '<<k+data.first<<' '<<t<<' '<<passes<<'/'<<N<<' '
                 <<counts.vertices<<' '<<counts.pair_tests;
        if(failed.size()<=24){std::cout<<" failed:";for(int v:failed)std::cout<<' '<<v;}
        std::cout<<'\\n';
        return passes;
    }
};
}
int main(int argc,char** argv){
    if(argc<7) return 2;
    audit::Verifier v(argv[1],argv[2]);
    int g=std::stoi(argv[3]), k=std::stoi(argv[4]), t=std::stoi(argv[5]);
    for(int i=6;i<argc;++i){v.counts={};v.one(g,k,t,std::stoi(argv[i]));}
}
'''
s=s.replace('#include <string>','#include <string>\n#include <sstream>')
Path(sys.argv[2]).write_text(s)
