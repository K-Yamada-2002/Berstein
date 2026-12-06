from pathlib import Path
import sys
p=Path(sys.argv[1]); s=p.read_text()
s=s.replace('    bool tighten=true;', '''    bool tighten=true;
    int split_depth=0;
    std::uint64_t partition_attempts=0, partition_rescues=0;
''')
s=s.replace('bool mapped_bins(int parent,const Transition& left,const Transition& right,int& first,int& last) const {','bool mapped_bins(int parent,Range ratio,const Transition& left,const Transition& right,int& first,int& last) const {')
s=s.replace('        Range ratio{data.grid[parent].lower,data.grid[parent+1].upper};\n','')
s=s.replace('bool verify_cell(int geometry,int k,std::ostream& errors) {','bool verify_cell_raw(int geometry,int k,Range ratio,std::ostream& errors) {')
s=s.replace('        Range ratio{data.grid[k].lower,data.grid[k+1].upper};\n','')
s=s.replace('mapped_bins(k,x,y,first,last)','mapped_bins(k,ratio,x,y,first,last)')
n=s.index('    bool run(int begin,int end)')
s=s[:n]+'''    bool verify_cell(int geometry,int k,std::ostream& errors) {
        Range ratio{data.grid[k].lower,data.grid[k+1].upper};
        if(!split_depth)return verify_cell_raw(geometry,k,ratio,errors);
        std::ostringstream first;
        if(verify_cell_raw(geometry,k,ratio,first))return true;
        auto lost=failed_atoms;
        auto result=std::move(per_atom);
        const size_t i=index(geometry,k,0);
        std::vector<unsigned char> demand(parents.begin()+i,parents.begin()+i+data.types);
        std::fill(parents.begin()+i,parents.begin()+i+data.types,0);
        auto prove=[&](auto&& self,int t,Range q,int depth,std::vector<std::size_t>& d)->bool{
          std::ostringstream sink;
          if(verify_cell_raw(geometry,k,q,sink)){
            const auto& v=per_atom[t];
            d.insert(d.end(),v.begin(),v.end());
            return true;
          }
          if(!depth||q.upper-q.lower<=1)return false;
          Integer mid=q.lower+(q.upper-q.lower)/2;
          return self(self,t,{q.lower,mid},depth-1,d)&&self(self,t,{mid,q.upper},depth-1,d);
        };
        std::vector<int> final;
        for(int t:lost){
          ++partition_attempts;
          auto& d=result[t];d.clear();parents[i+t]=1;
          Integer mid=ratio.lower+(ratio.upper-ratio.lower)/2;
          if(prove(prove,t,{ratio.lower,mid},split_depth-1,d)&&
             prove(prove,t,{mid,ratio.upper},split_depth-1,d)){++partition_rescues;}
          else {final.push_back(t);d.clear();}
          parents[i+t]=0;
        }
        std::copy(demand.begin(),demand.end(),parents.begin()+i);
        per_atom=std::move(result);failed_atoms=std::move(final);
        failed_type=failed_atoms.empty()?-1:failed_atoms[0];
        if(!failed_atoms.empty()){
          errors<<"still uncovered after ratio partition: geometry="<<geometry<<" bin="<<k+data.first<<" types=";
          for(auto t:failed_atoms)errors<<t<<',';
          errors<<'\\n';
        }
        return failed_atoms.empty();
    }
'''+s[n:]
s='#include <sstream>\n'+s
s=s.replace('const int stride=v.data.bins();','if(const char* z=std::getenv("SCOPE_RATIO_DEPTH"))v.split_depth=std::stoi(z);\n  audit::require(0<=v.split_depth&&v.split_depth<=5,"invalid ratio split depth");\n  const int stride=v.data.bins();')
s=s.replace('<<",\\\"witnesses\\\":"<<children.size()', '<<",\\\"partition_tests\\\":"<<v.partition_attempts<<",\\\"partition_rescues\\\":"<<v.partition_rescues<<",\\\"witnesses\\\":"<<children.size()')
assert 'partition_tests' in s and 'mapped_bins(k,ratio' in s
Path(sys.argv[2]).write_text(s)
