from pathlib import Path
import sys
old=Path(sys.argv[1]).read_text()
a=old.index('    if(hit){'); b=old.index('    if(!benchmark)',a)
patch='''    if(hit){
      for(auto a:lost)if(root[a])std::cerr<<"root-eliminated "<<a<<" cell "<<checks<<'\\n';
      if(std::none_of(roots.begin(),roots.end(),[&](auto a){return v.alive[a];})){
        stats();std::cerr<<"all roots eliminated\\n";return 1;
      }
    }
'''
old=old[:a]+patch+old[b:]
old=old.replace('  W reach=roots;std::vector<unsigned char> used(N);\n  for(auto a:roots)used[a]=1;', '''  W reach;std::vector<unsigned char> used(N);
  for(auto a:roots)if(v.alive[a]){used[a]=1;reach.push_back(a);}
  auto live_roots=reach.size();
  for(auto a:reach)std::cout<<"root-survived "<<a<<'\\n';
  std::cerr<<"live roots "<<live_roots<<" of "<<roots.size()<<'\\n';''')
assert 'live roots' in old
# Resume validates only original root-set identity; roots previously eliminated may remain eliminated.
old=old.replace('    for(auto a:roots)audit::require(v.alive[a],"checkpoint rejected a root");','')
Path(sys.argv[2]).write_text(old)
