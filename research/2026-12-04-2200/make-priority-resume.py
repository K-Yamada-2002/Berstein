from pathlib import Path
s=Path('sparse.cpp').read_text()
needle='''  if(live_preference){
    for(size_t a=0;a<N;++a)if(v.alive[a]&&(pending[a]||done[a]))prefer_atom(a);
  }'''
assert s.count(needle)==1
s=s.replace(needle,'''  if(const char* a=std::getenv("ROOT_CONE_PRIORITY")){
    audit::require(resume!=nullptr,"root cone priority is a restart-only control");
    std::ifstream f(a,std::ios::binary);
    std::vector<unsigned char> used(N);
    f.read(reinterpret_cast<char*>(used.data()),N);
    audit::require(f.gcount()==std::streamsize(N)&&f.peek()==std::char_traits<char>::eof(),"bad cone priority mask");
    auto near=[&](size_t cell){
     for(size_t a=cell*T;a<(cell+1)*T;++a)
      if(used[a]&&pending[a]&&v.alive[a]&&!done[a])return true;
     return false;
    };
    const auto at=std::stable_partition(todo.begin(),todo.end(),near);
    std::cout<<"root-cone-priority "<<std::distance(todo.begin(),at)<<" of "<<todo.size()<<"\\n";
  }
'''+needle)
Path('priority.cpp').write_text(s)
