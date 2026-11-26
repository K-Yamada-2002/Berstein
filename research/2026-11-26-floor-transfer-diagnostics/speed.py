"""Arithmetic-identical fast discovery fork; confirmation stays independent."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
def edit(before,after):
 global s
 assert s.count(before)==1,before
 s=s.replace(before,after)
edit('I difference(const Side&side,const Ext&x,Z tx,const Ext&y,Z ty){','Z diff_lo(const Side&side,const Ext&x,Z tx,const Ext&y,Z ty){')
edit(' I result{0,0};int M=side.tails.size();',' Z result=0;int M=side.tails.size();')
edit('  Z mass=min(coeff[i],-coeff[j]);I v=mul({mass,mass},side.deltas[ids[i]*M+ids[j]]);\n  result.l+=v.l;result.h+=v.h;coeff[i]-=mass;coeff[j]+=mass;',
'''  Z mass=min(coeff[i],-coeff[j]);
  result+=down(W(mass)*side.deltas[ids[i]*M+ids[j]].l,D);
  coeff[i]-=mass;coeff[j]+=mass;''')
edit('    lo=0;while(lo+1<B&&powers[lo+1].h<=mapped.l)lo++;\n    hi=B-1;while(hi>0&&powers[hi].l>=mapped.h)hi--;',
'''    lo=upper_bound(powers.begin()+1,powers.begin()+B,mapped.l,[](Z x,I r){return x<r.h;})-(powers.begin()+1);
    hi=lower_bound(powers.begin()+1,powers.begin()+B,mapped.h,[](I r,Z x){return r.l<x;})-(powers.begin()+1);''')
edit('   auto ge=[&](End x,End y){I aa=difference(sides[a],ext[a][x.u],x.t,ext[a][y.u],y.t),bb=difference(sides[b],ext[b][x.w],x.t,ext[b][y.w],y.t);return aa.l+mul(scale,bb).l>=0;};',
'''   auto ge=[&](End x,End y){
    Z aa=diff_lo(sides[a],ext[a][x.u],x.t,ext[a][y.u],y.t),bb=diff_lo(sides[b],ext[b][x.w],x.t,ext[b][y.w],y.t);
    return W(aa)*D+W(bb)*(bb>=0?scale.l:scale.h)>=0;
   };''')
# Cache exact same floating expressions; controls are used only for sorting.
p=s.index('   auto point=[&]')
q=s.index('   for(const auto&rect:rects[cell])',p)
block=s[p:q].replace('   auto point=[&]',' auto point_raw=[&]')
s=s[:p]+'''   auto point=[&](int side,int e,Z t){
    auto j=t_to_i.find(t);assert(j!=t_to_i.end());
    return point_cache[(size_t(side)*E+e)*knots.size()+j->second];
   };
'''+s[q:]
edit('#include <vector>','#include <vector>\n#include <unordered_map>')
edit(' vector<pair<int,int>> band_indices;',block+'''
 unordered_map<Z,int> t_to_i;
 for(int i=0;i<(int)knots.size();i++)t_to_i.emplace(knots[i],i);
 vector<long double> point_cache(size_t(S)*E*knots.size());
 for(int s=0;s<S;s++)for(int e=0;e<E;e++)if(ext[s][e].child>=0)
  for(int i=0;i<(int)knots.size();i++)point_cache[(size_t(s)*E+e)*knots.size()+i]=point_raw(s,e,knots[i]);
 vector<pair<int,int>> band_indices;''')
Path(sys.argv[2]).write_text(s)
