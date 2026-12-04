from pathlib import Path
s=Path('literal.cpp').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('std::unordered_map<size_t,W> children,dependents;', '''std::unordered_map<size_t,W> children,dependents;
  // The restored state has millions of parents. Stable edges need no
  // per-child vector or hash node; deltas after this epoch stay separate.
  std::vector<uint32_t> start,static_parents;''')
sub('    auto m=read_int(in);audit::require(m<=N,"bad witness count");', '''    auto m=read_int(in);audit::require(m<=N,"bad witness count");
    start.assign(N+1,0);''')
sub('c.push_back(b);dependents[b].push_back(a);','c.push_back(b);audit::require(start[b]<UINT32_MAX,"reverse degree overflow");++start[b];')
sub('    audit::require(m==std::count(done.begin(),done.end(),1)&&in.peek()==std::char_traits<char>::eof(),"trailing or missing witnesses");', '''    audit::require(m==std::count(done.begin(),done.end(),1)&&in.peek()==std::char_traits<char>::eof(),"trailing or missing witnesses");
    uint64_t count=0;
    for(size_t a=0;a<N;a++){
      count+=start[a];audit::require(count<=UINT32_MAX,"reverse edge count exceeds compact range");start[a]=count;
    }
    start[N]=count;static_parents.resize(count);
    for(const auto& [a,row]:children)for(auto b:row)static_parents[--start[b]]=a;
    audit::require(start.front()==0,"invalid reverse base range");''')
sub('''      auto it=dependents.find(a);
      if(it!=dependents.end()){
       // Canonicalize requeue order: a restart only reconstructs recorded
       // live dependencies, not stale historical hints.
       std::sort(it->second.begin(),it->second.end());
       it->second.erase(std::unique(it->second.begin(),it->second.end()),it->second.end());
       for(auto p:it->second)if(done[p]){''','''      auto it=dependents.find(a);
      const bool old=!start.empty()&&start[a]<start[a+1];
      if(old||it!=dependents.end()){
       W parents;
       if(it!=dependents.end()){
         parents=std::move(it->second);dependents.erase(it);
       }
       if(old)parents.insert(parents.end(),static_parents.begin()+start[a],static_parents.begin()+start[a+1]);
       // Match canonical queue order and check against current children.
       std::sort(parents.begin(),parents.end());
       parents.erase(std::unique(parents.begin(),parents.end()),parents.end());
       for(auto p:parents)if(done[p]){''')
sub('       dependents.erase(it);\n      }','      }')
Path('csr.cpp').write_text(s)
