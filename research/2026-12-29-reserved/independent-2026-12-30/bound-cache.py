from pathlib import Path
for n in ('shard','shard-resume'):
 s=Path(n+'.cpp').read_text()
 # Clear only at outer-call boundaries, never while a reference to an offer is active.
 a='        if(replace_flag(f)) continue;'
 if n=='shard':
  assert s.count(a)==1
  s=s.replace(a,'        if(offers.size()>300000){cerr<<"evict offers "<<offers.size()<<" at "<<walked<<endl;offers.clear();}\n'+a)
 a='            auto [i,z]=it->first;'
 assert s.count(a)==1
 s=s.replace(a,a+'\n            if(offers.size()>300000){cerr<<"evict stage offers "<<offers.size()<<" at "<<i<<" "<<z<<endl;offers.clear();}')
 Path(n+'-bounded.cpp').write_text(s)
