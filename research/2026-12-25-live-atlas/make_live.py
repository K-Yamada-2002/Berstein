"""Port the already established live-wanted donor priority to the
run-compressed order/atlas engine. Add exact wanted-only recapture of
high missing-volume proof blocks. Search only; final verifier unchanged.
"""
from pathlib import Path
import sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
s=(src/'partial_reroute_verify.cpp').read_text()
s=s.replace('vector<Row> proved_view;','vector<Row> proved_view,wanted_view;\nbool live_wanted=false,wanted_only=false;')
s=s.replace('if(donor_mode==2)return proved_view[id];','if(donor_mode==2)return proved_view[id];\n  if(donor_mode==3)return wanted_view[id];')
a='''            if(!proved_only&&!need.empty()&&frontier_tier&&!preferred.empty()){'''
assert s.count(a)==1
s=s.replace(a,'''            if(!proved_only&&!preferred_only&&!need.empty()&&live_wanted){
                donor_mode=3;
                visit(0,0);
            }
            if(!proved_only&&!wanted_only&&!need.empty()&&frontier_tier&&!preferred.empty()){''')
s=s.replace('if(!proved_only&&!preferred_only&&!need.empty()){','if(!proved_only&&!preferred_only&&!wanted_only&&!need.empty()){')
(out/'partial_reroute_verify.cpp').write_text(s)
s=(src/'sparse-focus.cpp').read_text()
a='void enqueue(int id){if(!queued[id]){queued[id]=1;pending.push_back(id);}}'
assert s.count(a)==1
s=s.replace(a,a+'\nvoid refresh_wanted(int id){if(live_wanted)wanted_view[id]=row_intersect(wanted[id],table[id]);}')
s=s.replace('table[row]=move(out);remove_preferred(row,a);','table[row]=move(out);remove_preferred(row,a);refresh_wanted(row);')
s=s.replace('if(change)enqueue(z.row);','if(change){refresh_wanted(z.row);enqueue(z.row);}')
s=s.replace('wanted.swap(reachable);','wanted.swap(reachable);if(live_wanted)for(int i=0;i<int(table.size());i++)refresh_wanted(i);')
s=s.replace('for(auto [l,h]:target)row_add(wanted[row],l,h);','for(auto [l,h]:target)row_add(wanted[row],l,h);refresh_wanted(row);')
s=s.replace('if(tiered)proved_view.resize(table.size());','if(tiered)proved_view.resize(table.size());\n live_wanted=tiered&&getenv("HAZEL_LIVE_WANTED");if(live_wanted)wanted_view.resize(table.size());')
s=s.replace('for(auto [r,a]:roots){setbit(wanted,r,a);enqueue(r);}','for(auto [r,a]:roots){setbit(wanted,r,a);refresh_wanted(r);enqueue(r);}')
# Inserting a new exact recapture pass. Existing target set remains owned;
# choose smaller lexicographic score, no proof accepted by heuristic score.
idx=s.index('// A discovery-only partial rewire:')
s=s[:idx]+'''
void relink_wanted(const vector<pair<int,int>>& roots,double cap,int quota){
 if(!live_wanted||!getenv("HAZEL_RELINK_WANTED"))return;
 auto t0=chrono::steady_clock::now();auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 vector<pair<long long,int>> order;
 const int end=blocks.size();
 for(int bi=0;bi<end;bi++)if(blocks[bi].live){
  long long miss=0;for(auto z:blocks[bi].deps)miss+=row_missing(proven[z.row],z.lo,z.hi);
  if(miss>0)order.push_back({-miss,bi});
 }
 sort(order.begin(),order.end());
 long long tries=0,success=0,oldvolume=0,newvolume=0,oldmissing=0,newmissing=0,oldpending=pending.size(),oldproved=proved_atoms;
 for(auto [_,bi]:order){
  if(tries>=quota||elapsed()>=cap)break;
  if(!blocks[bi].live)continue;
  int row=blocks[bi].row;Row target=blocks[bi].target;
  auto [old,discard]=score_capture(blocks[bi].deps);
  if(old[0]==0)continue;
  tries++;wanted_only=true;bool ok=prove_raw(row,target);wanted_only=false;
  if(!ok)continue;
  auto [now,dep]=score_capture(used_rows);
  check(now[1]==0,"wanted-only captured outside demand");
  if(!(now<old))continue;
  blocks[bi].live=false;
  for(auto [l,h]:target){check(row_contains(proven[row],l,h),"wanted relink ownership");row_subtract(proven[row],l,h);proved_atoms-=h-l;}
  Row().swap(blocks[bi].target);vector<Capture>().swap(blocks[bi].deps);
  used_rows=move(dep);register_block(row,target);
  success++;oldvolume+=old[2];newvolume+=now[2];oldmissing+=old[0];newmissing+=now[0];
 }
 check(proved_atoms==oldproved,"wanted relink ownership count");
 collect(roots);
 cout<<"WANTED_RELINK tries "<<tries<<" success "<<success<<" missing "<<oldmissing<<" -> "<<newmissing<<" width "<<oldvolume<<" -> "<<newvolume<<" pending "<<oldpending<<" -> "<<pending.size()<<" seconds "<<elapsed()<<endl;
}
'''+s[idx:]
s=s.replace('recapture_trimmed(roots,90,30000);','recapture_trimmed(roots,90,30000);relink_wanted(roots,60,20000);')
s=s.replace('recapture_trimmed(roots,60,15000);','recapture_trimmed(roots,60,15000);relink_wanted(roots,45,10000);')
s=s.replace('while(!pending.empty()&&elapsed()<seconds){','long long popcap=getenv("HAZEL_MAX_POPS")?stoll(getenv("HAZEL_MAX_POPS")):0;\n while(!pending.empty()&&elapsed()<seconds&&(!popcap||pops<popcap)){')
s=s.replace('if(pops%262144==0)partial(roots,argv[6]);','if(const char* p=getenv("HAZEL_EARLY_RELINK")){int every=stoi(p);check(every>0,"relink cadence");if(pops%every==0&&pops%16384!=0)relink_wanted(roots,5,1000);}\n  if(pops%262144==0)partial(roots,argv[6]);')
(out/'sparse-focus.cpp').write_text(s);(out/'run-mask.hpp').write_bytes((src/'run-mask.hpp').read_bytes())
