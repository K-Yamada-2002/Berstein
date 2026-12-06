"""Monotone pruning of a bounded OR of fixed witness paths per adopted atom."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub(' struct Frozen {uint32_t parent,bits;vector<Need> requirements;};',
''' uint32_t contains[65][65]{};
 if(knots.size()>65)throw runtime_error("too many atomic knots");
 for(int l=0;l<int(knots.size());l++)for(int h=l;h<int(knots.size());h++)
    for(int t=0;t<T;t++)if(l<=band_indices[t].first&&band_indices[t].second<=h)
       contains[l][h]|=uint32_t(1)<<t;
 struct Frozen {uint32_t parent,bits;vector<Need> requirements;};''')
sub('   if(cell==root){\n    root_certificate=',
'''   // In addition to a full path, keep up to three genuinely distinct
   // single-vertex paths per band. Favor child boxes closer to ratio 1.
   uint32_t parent_bits=0;
   for(auto m:family)parent_bits|=m;
   std::array<std::array<uint64_t,3>,32> used{};
   std::array<unsigned,32> occ{};
   auto alternates=[&](int max_abs){
     for(const auto &v:vertices)if(v.left<=v.right&&max(abs(v.binlo+L),abs(v.binhi+L))<=max_abs){
       uint32_t want=contains[v.left][v.right]&parent_bits,have=0;
       const uint64_t key=1+(uint64_t(v.child)*B+v.binlo)*B+v.binhi;
       while(want){
         const int t=__builtin_ctz(want);const uint32_t bit=uint32_t(1)<<t;want&=~bit;
         if(occ[t]>=3)continue;
         if(std::find(used[t].begin(),used[t].end(),key)!=used[t].end())continue;
         used[t][occ[t]++]=key;have|=bit;
         if(occ[t]==3)parent_bits&=~bit;
       }
       if(have){
         int a=__builtin_ctz(have),b=31-__builtin_clz(have);
         int j=__builtin_ctz(v.bits),z=31-__builtin_clz(v.bits);
         while(j<z&&ge({0,0,bands[a].l},{v.u,v.w,bands[j+1].l}))++j;
         while(j<z&&ge({v.u,v.w,bands[z-1].h},{0,0,bands[b].h}))--z;
         uint32_t deps=0;
         for(int t=j;t<=z;t++)deps|=uint32_t(1)<<t;
         if((deps&v.bits)!=deps)throw runtime_error("non-consecutive child atoms");
         frozen[cell].push_back({uint32_t(cell),have,{{uint32_t(v.child),uint16_t(v.binlo),uint16_t(v.binhi),deps}}});
       }
       if(!parent_bits)break;
     }
   };
   if(parent_bits)alternates(65);
   if(parent_bits)alternates(B);
   if(cell==root){
    root_certificate=''')
sub('  vector<pair<uint32_t,uint32_t>> groups;',
'''  vector<pair<uint32_t,uint32_t>> groups;
  vector<uint16_t> alternatives(size_t(N)*T);
  for(int p=0;p<N;p++)for(auto&f:frozen[p]){
    auto m=f.bits;
    while(m){int t=__builtin_ctz(m);m&=m-1;assert(next[p*T+t]);++alternatives[p*T+t];}
  }
  for(size_t i=0;i<next.size();i++)assert(!next[i]||alternatives[i]);''')
sub('''       auto m=out,old=out;
       out=0;
       while(m){int t=__builtin_ctz(m);m&=m-1;assert(next[parent*T+t]);next[parent*T+t]=0;removed++;}
       fails.emplace_back(parent,old);''',
'''       auto m=out;uint32_t lost=0;
       out=0;
       while(m){
         int t=__builtin_ctz(m);uint32_t bit=uint32_t(1)<<t;m&=~bit;
         const auto off=size_t(parent)*T+t;
         assert(next[off]&&alternatives[off]>0);
         if(--alternatives[off]==0){next[off]=0;lost|=bit;removed++;}
       }
       if(lost)fails.emplace_back(parent,lost);''')
Path(sys.argv[2]).write_text(s)
