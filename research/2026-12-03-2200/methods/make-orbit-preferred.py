"""Make destination preference respect reflection, then optionally grow it.
This never changes actual masks, exact checking, or the full-mask fallback.
"""
from pathlib import Path
import sys
u=Path(sys.argv[1]).read_text()
k='  v.parents.assign(N,0);'
assert u.count(k)==1
s='''  const bool sym_preference=std::getenv("PREFERENCE_ORBITS")!=nullptr;
  const bool live_preference=std::getenv("PREFERENCE_LIVE")!=nullptr;
  if(live_preference&&v.preferred.empty())v.preferred.resize(N/T,0);
  auto prefer_atom=[&](size_t a) {
    if(v.preferred.empty())return;
    v.preferred[a/T]|=(uint64_t(1)<<(a%T));
    if(sym_preference){auto b=mirror(a);if(b<N)v.preferred[b/T]|=(uint64_t(1)<<(b%T));}
  };
  if(sym_preference&&!v.preferred.empty()){
    for(size_t a=0;a<N;++a)if(v.preferred[a/T]>>(a%T)&1u)prefer_atom(a);
  }
'''
u=u.replace(k,s+k)
k='    auto c=a/T;pending[a]=1;'
assert u.count(k)==1
u=u.replace(k,k+'\n    if(live_preference)prefer_atom(a);')
k='  auto save=[&]()'
assert u.count(k)==1
u=u.replace(k,'''  if(live_preference){
    for(size_t a=0;a<N;++a)if(v.alive[a]&&(pending[a]||done[a]))prefer_atom(a);
  }
'''+k)
Path(sys.argv[2]).write_text(u)
