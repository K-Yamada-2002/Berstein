"""Capture disjoint target-height chunks in a single successful grouped check.

Instead of assigning each donor to the entire parent row's demanded range,
split by fixed height chunks and capture only the child atoms needed by the
portion of the parent residual intersecting each chunk. Every target chunk
then gets its own dependency block (same proof traversal). Invalidating a
child atom no longer discards unrelated target chunks.
"""
from pathlib import Path
h=Path('global_verify.hpp').read_text();s=Path('global.cpp').read_text()
h=h.replace('struct Capture { int row, lo, hi; };','struct Capture { int row, lo, hi, group=-1; };\nint capture_chunk=0;')
a='''                Int pmin=h,pmax=l;
                for(auto z:need) if(z.lo<h && l<z.hi) {
                    pmin=min(pmin,max(l,z.lo));
                    pmax=max(pmax,min(h,z.hi));
                }
'''
assert h.count(a)==1
h=h.replace(a,'''                auto record=[&](Int pmin,Int pmax,int group){''')
a='''                    used_rows.push_back({id,rev?D-bh:al,rev?D-al:bh});
                }
            }
            erase_part'''
assert h.count(a)==1
h=h.replace(a,'''                    used_rows.push_back({id,rev?D-bh:al,rev?D-al:bh,group});
                }
                };
                if(!capture_chunk){
                    Int pmin=h,pmax=l;
                    for(auto z:need) if(z.lo<h && l<z.hi) {
                        pmin=min(pmin,max(l,z.lo));
                        pmax=max(pmax,min(h,z.hi));
                    }
                    record(pmin,pmax,-1);
                }else{
                    // The needed pieces are increasing. Merge overlap ranges
                    // within each fixed chunk, never across different chunks.
                    int group=-1;Int mn=h,mx=l,unit=Int(capture_chunk)*Q;
                    for(auto z:need)if(z.lo<h&&l<z.hi){
                        Int zl=max(z.lo,l),zh=min(z.hi,h);
                        int first=zl/unit,last=(zh-1)/unit;
                        for(int q=first;q<=last;q++){
                            if(q!=group){
                                if(group>=0)record(mn,mx,group);
                                group=q;mn=h;mx=l;
                            }
                            Int a=max(zl,Int(q)*unit),b=min(zh,Int(q+1)*unit);
                            check(a<b,"chunk overlap");
                            mn=min(mn,a);mx=max(mx,b);
                        }
                    }
                    if(group>=0)record(mn,mx,group);
                }
            }
            erase_part''')
s=s.replace('#include "global_verify.hpp"','#include "chunk_verify.hpp"')
start=s.index('void register_block(int row,const Row& target){')
mid=s.index(' int index=blocks.size();',start)
end=s.index('\nvoid invalidate(',mid)
one=s[mid:end] # includes closing brace
a='refresh_proven(row);'
assert one.count(a)==1
one=one.replace(a,'') # refresh at end of all chunks
s=s[:start]+'''void register_one(int row,const Row& target,vector<Capture> raw){
 // Collapse captured donor intervals before building the reverse graph.
 sort(raw.begin(),raw.end(),[](const Capture& a,const Capture& b){
  if(a.row!=b.row)return a.row<b.row;if(a.lo!=b.lo)return a.lo<b.lo;return a.hi<b.hi;});
 vector<Capture> deps;
 for(auto z:raw){
  if(!deps.empty()&&deps.back().row==z.row&&z.lo<=deps.back().hi)deps.back().hi=max(deps.back().hi,z.hi);
  else deps.push_back({z.row,z.lo,z.hi});
 }
'''+one+'''
void register_block(int row,const Row& target){
 if(!capture_chunk){register_one(row,target,move(used_rows));refresh_proven(row);return;}
 int ng=(D+capture_chunk-1)/capture_chunk;
 vector<Row> groups(ng);vector<vector<Capture>> raw(ng);
 for(auto z:used_rows){check(0<=z.group&&z.group<ng,"capture group");raw[z.group].push_back(z);}
 for(auto [l,h]:target)for(int q=l/capture_chunk;q<=(h-1)/capture_chunk;q++){
  int a=max(l,q*capture_chunk),b=min(h,(q+1)*capture_chunk);
  groups[q].push_back({a,b});
 }
 for(int q=0;q<ng;q++)if(!groups[q].empty()){
  check(!raw[q].empty(),"missing target chunk capture");
  register_one(row,groups[q],move(raw[q]));
 }
 refresh_proven(row);
}
'''+s[end:]
a=' if(const char*p=getenv("BERSTEIN_PRIORITY"))global_priority=stoi(p);'
assert s.count(a)==1
s=s.replace(a,a+'''
 if(const char*p=getenv("BERSTEIN_CHUNK"))capture_chunk=stoi(p);
 check(0<=capture_chunk&&capture_chunk<=D,"capture chunk size");
''')
Path('chunk_verify.hpp').write_text(h);Path('chunk.cpp').write_text(s)
