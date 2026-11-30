from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
needle=' vector<int> history;vector<Z> knots;string root_certificate="null";'
add='''
 bool folded=getenv("V1_FOLD")!=nullptr;
 auto swapcell=[&](int cell){int g=cell/B, a=g/S, b=g%S, k=cell%B;
  return (b*S+a)*B+(B-1-k);};
 if(const char *geoms=getenv("V1_PAIR_GEOMS")){
  assert(B%2==0&&L==-H-1&&round_limit==1&&!verification_only);
  sampled=true;work.clear();
  istringstream in(geoms);int g;set<int> gs;
  while(in>>g){assert(0<=g&&g<S*S);gs.insert(g);gs.insert((g%S)*S+g/S);}
  assert(!gs.empty());
  for(int g:gs)for(int k=0;k<B;k++){
   int index=g*B+k;
   if(!folded||index<=swapcell(index))work.push_back(index);
  }
 } else assert(!folded);
'''
assert s.count(needle)==1;s=s.replace(needle,add+needle)
needle='  if(!verification_only){\n   auto checkpoint='
add='''
  if(folded){
   for(int cell:work){
    int other=swapcell(cell);
    if(other!=cell)for(int t=0;t<T;t++){
     assert(alive[other*T+t]==alive[cell*T+t]);
     next[other*T+t]=next[cell*T+t];
    }
   }
   removed=0;
   for(size_t i=0;i<alive.size();i++)removed+=bool(alive[i]&&!next[i]);
  }
'''
assert s.count(needle)==1;s=s.replace(needle,add+needle)
if '#include <set>' not in s:s='#include <set>\n'+s
Path(sys.argv[2]).write_text(s)
