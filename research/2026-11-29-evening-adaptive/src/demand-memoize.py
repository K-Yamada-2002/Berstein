"""Memoize strictly verified path dependencies across demand-search repairs."""
from pathlib import Path
import sys
source=Path(sys.argv[1]).read_text()
if '#include <unordered_map>' not in source:
 source='#include <unordered_map>\n'+source
old='      std::vector<std::size_t> parent_of(size,0);'
new=old+'''
      struct Memo { std::vector<std::size_t> needs; };
      std::vector<std::unordered_map<uint32_t,Memo>> verified(v.elementary.size());
      uint64_t reuse=0,checked_exact=0,invalidated=0;
'''
assert old in source;source=source.replace(old,new,1)
old='''             for(size_t o=l;o<l+32;o++)v.parents[o]=adopt[o]&&!done[o];
             v.deps.clear();v.failed_type=-1;
             bool ok=v.verify_cell(g,k,std::cerr);++checked;'''
new='''             uint32_t bits=0;
             for(size_t o=l;o<l+32;o++){
                 v.parents[o]=adopt[o]&&!done[o];
                 if(v.parents[o])bits|=uint32_t(1)<<(o-l);
             }
             v.deps.clear();v.failed_type=-1;
             auto& bucket=verified[cell];
             auto memo=bucket.find(bits);
             const bool hits=memo!=bucket.end()&&std::all_of(memo->second.needs.begin(),memo->second.needs.end(),
                          [&](size_t i){return bool(v.alive[i]);});
             bool ok;
             if(hits){v.deps=memo->second.needs;++reuse;ok=true;}
             else{
                if(memo!=bucket.end()){bucket.erase(memo);++invalidated;}
                ok=v.verify_cell(g,k,std::cerr);++checked_exact;
                if(ok){
                  std::sort(v.deps.begin(),v.deps.end());
                  v.deps.erase(std::unique(v.deps.begin(),v.deps.end()),v.deps.end());
                  bucket.emplace(bits,Memo{v.deps});
                }
             }
             ++checked;'''
# Preserve queue order: duplication is harmless; deduplicate only if stable.
new=new.replace('''                  std::sort(v.deps.begin(),v.deps.end());
                  v.deps.erase(std::unique(v.deps.begin(),v.deps.end()),v.deps.end());
''','')
assert old in source;source=source.replace(old,new,1)
old='''if(checked%250==0)std::cout'''
new='''if(checked%250==0){
               std::cerr<<"memo_exact="<<checked_exact<<" reuse="<<reuse<<" invalidated="<<invalidated<<"\\n";
               std::cout'''
assert old in source;source=source.replace(old,new,1)
old='''<<q.size()<<"}"<<std::endl;
         }
         if(!failed)'''
new='''<<q.size()<<"}"<<std::endl;}
         }
         if(!failed)'''
assert old in source;source=source.replace(old,new,1)
Path(sys.argv[2]).write_text(source)
