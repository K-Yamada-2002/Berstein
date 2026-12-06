"""Memoize only exact one-side comparisons, identical to diff_lo for every key."""
from pathlib import Path
import sys
source=Path(sys.argv[1]).read_text()
old="""    Z aa=diff_lo(sides[a],ext[a][x.u],x.t,ext[a][y.u],y.t),bb=diff_lo(sides[b],ext[b][x.w],x.t,ext[b][y.w],y.t);"""
new="""    const auto i=t_to_i.at(x.t),j=t_to_i.at(y.t);
    Z aa=memo_diff(a,x.u,i,y.u,j),bb=memo_diff(b,x.w,i,y.w,j);"""
assert source.count(old)==1
source=source.replace(old,new)
old=' vector<vector<Need>> proofs(N);'
new=''' // Collision replaces work only; it can never change a comparison.
 struct DiffSlot{uint64_t tagged=0;Z value=0;};
 if(W(S)*E*E*knots.size()*knots.size()>=W(numeric_limits<uint64_t>::max()))
   throw runtime_error("exact memo key overflow");
 auto memo_diff=[&](int side,int e1,int i,int e2,int j){
   constexpr unsigned n=18;
   static thread_local vector<DiffSlot> table(size_t{1}<<n);
   const uint64_t code=1+((((uint64_t(side)*E+e1)*E+e2)*knots.size()+i)*knots.size()+j);
   uint64_t h=code;
   h=(h^(h>>30))*UINT64_C(0xbf58476d1ce4e5b9);
   h=(h^(h>>27))*UINT64_C(0x94d049bb133111eb);
   auto &slot=table[(h^(h>>31))&((size_t{1}<<n)-1)];
   if(slot.tagged==code)return slot.value;
   const Z z=diff_lo(sides[side],ext[side][e1],knots[i],ext[side][e2],knots[j]);
   slot={code,z};
   return z;
 };
 vector<vector<Need>> proofs(N);'''
assert source.count(old)==1
Path(sys.argv[2]).write_text(source.replace(old,new))
