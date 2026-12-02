from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
p=s.index("  v.parents.assign(N,0);")
s=s[:p]+'''  auto mirror=[&](size_t a)->size_t{
    size_t c=a/T;int k=c%stride+v.data.first;const size_t g=c/stride;
    const int r=-k-1-v.data.first;const size_t S=v.data.states;
    if(r<0||r>=stride)return N;
    return (((g%S)*S+g/S)*stride+r)*T+a%T;
  };
  auto canon=[&](size_t a){return std::min<size_t>(a,mirror(a));};
  for(size_t a=0;a<N;a++){
    auto b=mirror(a);
    if(b==N||!v.alive[b])v.alive[a]=0;
  }
  // The untouched caller's bitmap is copied into a symmetric subfamily,
  // and the ordinary verifier is still applied on every checked representative.
  // The exact reflection theorem, not rounded dyadic inversion, justifies
  // using the representative's path for the reflected real state.
  auto original_root=root;
  std::fill(root.begin(),root.end(),0);std::fill(v.elementary.begin(),v.elementary.end(),0);
  for(size_t a=0;a<N;a++){
    if(v.alive[a])v.elementary[a/T]|=uint64_t(1)<<(a%T);
    if(original_root[a]){
      audit::require(v.alive[a]&&mirror(a)!=N,"root disappeared in symmetric input");
      root[canon(a)]=1;
    }
  }
'''+s[p:]
s=s.replace('v.alive[a]=0;v.elementary[c]&=~(uint64_t(1)<<t);hit|=root[a];','''v.alive[a]=0;v.elementary[c]&=~(uint64_t(1)<<t);
      const size_t ra=mirror(a);
      audit::require(ra<N,"missing reflected live atom");
      v.alive[ra]=0;v.elementary[ra/T]&=~(uint64_t(1)<<(ra%T));
      hit|=root[a];''')
s=s.replace('      auto& d=job.result.per_atom[a%T];','      auto& d=job.result.per_atom[a%T];\n      for(auto& b:d)b=canon(b);')
s=s.replace('  std::ofstream out(filename,std::ios::binary);out.write(reinterpret_cast<const char*>(used.data()),N);','''  for(auto a:reach){auto r=mirror(a);audit::require(r<N,"missing reflected endpoint");used[r]=1;}
  std::ofstream out(filename,std::ios::binary);out.write(reinterpret_cast<const char*>(used.data()),N);''')
Path(sys.argv[2]).write_text(s)
