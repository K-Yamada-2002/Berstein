from pathlib import Path
s=Path('repo/research/2026-12-03-2200/below-left-edge/search-kernel.cpp').read_text()
hook='''            for(size_t j=0;j<path.size();j++){
                const auto& v=vertices[path[j]];
                for(int k=v.first;'''
assert s.count(hook)==1
s=s.replace(hook,'''            errors<<"CERT ["<<geometry<<","<<k+data.first<<","<<t<<",[";
            for(size_t j=0;j<path.size();j++){
              const auto& v=vertices[path[j]];
              if(j)errors<<",";
              errors<<"["<<v.left_extension<<","<<v.right_extension<<","<<kept[j].first<<","<<kept[j].second
                    <<","<<v.first+data.first<<","<<v.last+data.first<<"]";
            }
            errors<<"]]\\n";
'''+hook)
s=s.split('int main(int argc,char**argv) {')[0]+"""
int main(int argc,char** argv){
 try{
  audit::require(argc==4,"source graph, fixed bits, query rows");
  audit::Verifier v(argv[1],argv[2]);
  std::ifstream q(argv[3]);
  std::map<std::pair<int,int>,std::vector<int>> ask;
  int g,k,t; while(q>>g>>k>>t){auto i=v.index(g,k-v.data.first,t);audit::require(v.alive[i],"query must be adopted");ask[{g,k}].push_back(t);}
  for(const auto& z:ask){
    audit::Verifier::CellResult r;
    audit::require(v.check_using(z.first.first,z.first.second-v.data.first,z.second,std::cout,r,0),"source fixed proof did not replay");
  }
  return 0;
 }catch(const std::exception& e){std::cerr<<e.what()<<'\\n';return 2;}
}
"""
if '#include <map>' not in s:s='#include <map>\n'+s
Path('donor/driver.cpp').write_text(s)
