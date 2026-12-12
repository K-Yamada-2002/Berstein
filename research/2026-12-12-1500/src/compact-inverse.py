from pathlib import Path
import sys
src,out=map(Path,sys.argv[1:]);s=src.read_text()
site='  int batch=1,par=1;'
assert s.count(site)==1
s=s.replace(site,'''  int compact_interval=0;
  if(const char* z=std::getenv("SCOPE_COMPACT_INVERSE"))compact_interval=std::stoi(z);
  audit::require(compact_interval>=0&&(!compact_interval||cell_inverse),"compact inverse requires the cell inverse");
  auto compact_inverse=[&](){
    const auto old_size=rev.size();
    std::deque<Rev>{{0,0}}.swap(rev);
    std::fill(rev_heads.begin(),rev_heads.end(),0);
    for(const auto& [a,d]:children)index_witness(a,d);
    std::cerr<<"reverse index compacted at "<<checks<<": "<<old_size<<" -> "<<rev.size()<<"\\n";
  };
  int batch=1,par=1;''')
call='    if(every>0&&checks/every>old/every)save();'
assert s.count(call)==1
s=s.replace(call,'    if(compact_interval>0 && checks/compact_interval>old/compact_interval)compact_inverse();\n'+call)
out.write_text(s)
