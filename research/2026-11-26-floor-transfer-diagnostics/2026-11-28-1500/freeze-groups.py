"""Attempt a sufficient frozen closure by removing only types whose grouped proofs failed."""
from pathlib import Path
s=Path('cached-sweep.cpp').read_text()
s=s.replace(' bool verification_only=argc==4;', ''' bool verification_only=argc==4;
 const bool freeze_groups=getenv("V1_GROUP_FREEZE")!=nullptr;
 assert(!freeze_groups||(!verification_only&&argc==7));''')
s=s.replace(' vector<vector<Need>> proofs(N);',''' vector<vector<Need>> proofs(N);
 struct GroupWitness {uint64_t types;vector<Need> deps;};
 vector<vector<GroupWitness>> groups(freeze_groups?N:0);''')
s=s.replace('   vector<int> group(components.size(),0);','''   vector<int> group(components.size(),0);
   vector<uint64_t> covered_types(components.size(),0);
   vector<int> alternatives(T,0);''')
s=s.replace('      m.second=max(m.second,band_indices[t].second);++group[j];','''      m.second=max(m.second,band_indices[t].second);++group[j];
      covered_types[j]|=uint64_t(1)<<t;alternatives[t]=1;
      if(freeze_groups)
       for(int k=j+1;k<int(components.size())&&alternatives[t]<2;++k){
        const auto&c=components[k];
        if(c.left<=band_indices[t].first&&band_indices[t].second<=c.right){
         auto& d=desired[k];d.first=min(d.first,band_indices[t].first);
         d.second=max(d.second,band_indices[t].second);++group[k];
         covered_types[k]|=uint64_t(1)<<t;++alternatives[t];
        }
       }''')
s=s.replace('       assert(f>=0);\n       for(int i=f;', '''       assert(f>=0);
       if(freeze_groups)groups[cell].push_back({covered_types[j],{}});
       for(int i=f;''')
s=s.replace('          cache.push_back({uint32_t(v.child),uint16_t(v.binlo),uint16_t(v.binhi),bits});','''          Need need{uint32_t(v.child),uint16_t(v.binlo),uint16_t(v.binhi),bits};
          if(freeze_groups)groups[cell].back().deps.push_back(need);
          else cache.push_back(need);''')
a=s.index('  if(!verification_only){\n   auto checkpoint=')
s=s[:a]+'''  if(freeze_groups){
   vector<int> candidates;
   for(int cell=0;cell<N;++cell)if(!groups[cell].empty())candidates.push_back(cell);
   int pass=0;
   while(true){
    for(int cell=0;cell<N;++cell){
     uint64_t flags=0;for(int t=0;t<T;++t)if(next[cell*T+t])flags|=bandflags[t];
     span[0][cell]=flags;
    }
    for(int lev=1;lev<=lg[B];++lev)for(int g=0;g<S*S;++g)
      for(int k=0;k+(1<<lev)<=B;++k)
       span[lev][g*B+k]=span[lev-1][g*B+k]&span[lev-1][g*B+k+(1<<(lev-1))];
    int changed=0;
    vector<int> active;
    for(int cell:candidates){
      uint64_t supports=0;auto& gs=groups[cell];
      gs.erase(remove_if(gs.begin(),gs.end(),[&](const GroupWitness& g){
       bool bad=any_of(g.deps.begin(),g.deps.end(),[&](const Need& n){
        const int lev=lg[n.hi-n.lo+1];
        auto x=span[lev][n.child*B+n.lo]&span[lev][n.child*B+n.hi-(1<<lev)+1];
        return (x&n.bits)!=n.bits;
       });
       if(!bad)supports|=g.types;
       return bad;
      }),gs.end());
      if(!gs.empty())active.push_back(cell);
      for(int t=0;t<T;++t)if(next[cell*T+t]&&!(supports&(uint64_t(1)<<t))){
        next[cell*T+t]=0;++changed;
      }
    }
    cerr<<"group-freeze pass "<<pass++<<" removed "<<changed<<" cells "<<active.size()
        <<" alive "<<accumulate(next.begin(),next.end(),0)<<endl;
    candidates.swap(active);
    removed+=changed;
    if(!changed)break;
    if(ifstream(string(argv[2])+".stop"))break;
   }
   round_limit=1;
  }
'''+s[a:]
assert 'groups[cell].back()' in s and 'group-freeze pass' in s
Path('cached-group-freeze.cpp').write_text(s)
