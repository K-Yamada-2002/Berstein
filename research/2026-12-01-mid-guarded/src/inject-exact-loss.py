"""Let a discovery checkpoint incorporate audited edge/mask losses without reusing invalid witnesses."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
m='  int checks=0,atomchecks=0,failures=0,reopened=0;'
assert s.count(m)==1
s=s.replace(m,r'''
  if(auto path=std::getenv("BATCH_EXCLUDE")){
    std::ifstream f(path);audit::require(bool(f),"missing exclusion file");
    std::size_t deleted=0,affected=0, a;
    while(f>>a){
      audit::require(a<N,"exclusion out of bounds");
      if(!v.alive[a])continue;
      audit::require(!root[a],"external loss of demanded root");
      v.alive[a]=0;v.elementary[a/T]&=~(uint64_t(1)<<(a%T));pending[a]=0;
      if(done[a]){children.erase(a);done[a]=0;}
      ++deleted;
      if(auto i=dependents.find(a);i!=dependents.end()){
        for(auto p:i->second)if(done[p]&&v.alive[p]){
          const auto j=children.find(p);
          audit::require(j!=children.end(),"missing old witness");
          if(std::binary_search(j->second.begin(),j->second.end(),a)){
            children.erase(j);done[p]=0;add(p);++affected;
          }
        }
        dependents.erase(i);
      }
    }
    audit::require(f.eof(),"invalid exclusion list");
    std::cout<<"{\"external_deleted\":"<<deleted<<",\"invalidated\":"<<affected<<"}"<<std::endl;
  }
'''+m)
Path(sys.argv[2]).write_text(s)
