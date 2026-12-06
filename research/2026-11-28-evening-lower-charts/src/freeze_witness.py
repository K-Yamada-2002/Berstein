"""Close a sound, possibly much smaller subfamily for fixed exact graph witnesses.

Do not substitute this for independent replay. Losing a row here is weaker than
normal deletion: alternative witness paths are intentionally not searched.
"""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub(' vector<vector<Need>> proofs(N);',''' struct Frozen {uint32_t parent,bits;vector<Need> requirements;};
 vector<vector<Frozen>> frozen(N);
 if(sampled||verification_only||round_limit!=1)throw runtime_error("freeze requires a full one-pass search");
 vector<vector<Need>> proofs(N);''')
sub('   vector<int> choices;','   vector<int> choices;vector<uint32_t> family(components.size());')
sub('        if(choices.empty()||choices.back()!=j)choices.push_back(j);','        if(!family[j])choices.push_back(j);family[j]|=uint32_t(1)<<t;')
sub('   if(cell!=root&&!choices.empty()){','   if(!choices.empty()){')
sub('     for(int i=b;i>=0;i=pred[i])selected[i]=1;',
'''     Frozen f{uint32_t(cell),family[j],{}};
     for(int i=b;i>=0;i=pred[i]){auto&v=vertices[i];selected[i]=1;
         f.requirements.push_back({uint32_t(v.child),uint16_t(v.binlo),uint16_t(v.binhi),v.bits});}
     frozen[cell].push_back(std::move(f));''')
old='  if(!verification_only){\n   auto checkpoint='
new='''  const int initially_removed=removed;
  struct Back{uint32_t group,bits;};
  vector<vector<Back>> deps(N);
  vector<pair<uint32_t,uint32_t>> groups;
  for(int p=0;p<N;p++)for(auto&f:frozen[p]){
    uint32_t id=uint32_t(groups.size());
    groups.emplace_back(f.parent,f.bits);
    for(auto r:f.requirements)for(unsigned k=r.lo;k<=r.hi;k++)
      deps[r.child*B+k].push_back({id,r.bits});
  }
  vector<pair<uint32_t,uint32_t>> fails;
  for(int p:changed){
    uint32_t mask=0; for(int t=0;t<T;t++)if(alive[p*T+t]&&!next[p*T+t])mask|=uint32_t(1)<<t;
    if(mask)fails.emplace_back(p,mask);
  }
  for(size_t q=0;q<fails.size();q++){
    auto [child,mask]=fails[q];
    for(auto r:deps[child])if(r.bits&mask){
       auto&[parent,out]=groups[r.group];
       if(!out)continue;
       auto m=out,old=out;
       out=0;
       while(m){int t=__builtin_ctz(m);m&=m-1;assert(next[parent*T+t]);next[parent*T+t]=0;removed++;}
       fails.emplace_back(parent,old);
    }
  }
  cerr<<"frozen witnesses groups "<<groups.size()<<" initial removed "<<initially_removed<<" propagated "<<removed-initially_removed<<endl;
  if(!verification_only){
   auto checkpoint='''
sub(old,new)
sub('if(!removed||!total){closure_reached=!sampled&&total>0&&!removed;break;}',
    'closure_reached=total>0;break; // frozen witnesses: still require stock independent replay')
Path(sys.argv[2]).write_text(s)
