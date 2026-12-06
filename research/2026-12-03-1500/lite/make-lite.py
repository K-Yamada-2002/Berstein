"""Loss-free demand frontier replay. No predecessor graph is stored.
If any atom fails, stop. An empty queue is only an audit candidate.
"""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
a=s.index('    audit::require(read_int(in)==')
b=s.index('  auto st=',a)
part='''    audit::require(read_int(in)==0x53434f504c495431ull && read_int(in)==N && read_int(in)==T,"thin checkpoint shape mismatch");
    auto rr=read_int(in);audit::require(rr==roots.size(),"thin checkpoint root count");
    for(auto a:roots)audit::require(read_int(in)==a,"thin checkpoint root mismatch");
    checks=read_int(in);atomchecks=read_int(in);failures=read_int(in);reopened=read_int(in);
    audit::require(!failures&&!reopened,"not a loss-free checkpoint");
    todo.clear();std::fill(queued.begin(),queued.end(),0);
    auto nt=read_int(in);audit::require(nt<=N/T,"bad queue size");
    for(size_t i=0;i<nt;i++){auto c=read_int(in);audit::require(c<N/T&&!queued[c],"bad queued cell");queued[c]=1;todo.push_back(c);}
    for(auto* bits:{&pending,&done}){
      in.read(reinterpret_cast<char*>(bits->data()),N);
      audit::require(in.gcount()==std::streamsize(N),"short thin checkpoint bits");
    }
    audit::require(in.peek()==std::char_traits<char>::eof(),"trailing thin checkpoint bytes");
    for(size_t a=0;a<N;a++) {
      audit::require(pending[a]<=1 && done[a]<=1 && (!done[a]||v.alive[a]),"inconsistent thin bits");
      if(pending[a]&&v.alive[a]&&!done[a])audit::require(queued[a/T],"unqueued active pending atom");
    }
  }
  auto save=[&](){
    if(!checkpoint||benchmark)return;
    audit::require(!failures&&!reopened,"refusing to checkpoint after a loss");
    const std::string fn=std::string(checkpoint)+".tmp";
    std::ofstream out(fn,std::ios::binary);
    write_int(out,0x53434f504c495431ull);write_int(out,N);write_int(out,T);
    write_int(out,roots.size());for(auto a:roots)write_int(out,a);
    for(auto v:{checks,atomchecks,failures,reopened})write_int(out,v);
    write_int(out,todo.size());for(auto c:todo)write_int(out,c);
    for(auto x:{&pending,&done})out.write(reinterpret_cast<const char*>(x->data()),x->size());
    out.close();audit::require(bool(out),"cannot save thin checkpoint");
    audit::require(std::rename(fn.c_str(),checkpoint)==0,"cannot finalize thin checkpoint");
  };
'''
s=s[:a]+part+s[b:]
a=s.index('    W lost;bool hit=false;');b=s.index('    if(checks%1000',a)
s=s[:a]+'''    if(!result.failed_atoms.empty()){
      std::cerr<<"first failure: thin frontier not closed, use full replay before any deletion\\n";
      failures+=result.failed_atoms.size();
      for(int t:result.failed_atoms)std::cerr<<"failed atom "<<c*T+t<<"\\n";
      stats();return 1;
    }
    for(auto a:atoms){
      auto& d=job.result.per_atom[a%T];
      std::sort(d.begin(),d.end());d.erase(std::unique(d.begin(),d.end()),d.end());
      audit::require(!d.empty(),"missing successful witness");
      for(auto b:d)add(b);
      done[a]=1;
    }
'''+s[b:]
s=s.replace('<<children.size()', '<<(atomchecks-failures)')
a=s.index('  W reach=roots;');b=s.index(' }catch',a)
s=s[:a]+'''  size_t upto=std::count(done.begin(),done.end(),1);
  std::cout<<"{\\"done_atoms\\":"<<upto<<",\\"status\\":\\""<<(todo.empty()?"needs_full_independent_audit":"capped")<<"\\"}"<<std::endl;
  if(!todo.empty())return 3;
  const auto filename=std::string(argv[5]);
  std::ofstream out(filename,std::ios::binary);out.write(reinterpret_cast<const char*>(done.data()),N);
  audit::require(bool(out),"failed thin snapshot");return 0;
'''+s[b:]
if 'auto canon=' in s:
    s=s.replace('      auto& d=job.result.per_atom[a%T];','      auto& d=job.result.per_atom[a%T];\n      for(auto& b:d)b=canon(b);')
    s=s.replace('  std::ofstream out(filename,std::ios::binary);','  for(size_t a=0;a<N;++a)if(done[a]){auto b=mirror(a);audit::require(b<N,"bad mirror");done[b]=1;}\n  std::ofstream out(filename,std::ios::binary);')
Path(sys.argv[2]).write_text(s)
