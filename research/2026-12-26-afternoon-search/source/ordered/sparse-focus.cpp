// Exploratory reverse-dependency repair for a fixed physical root.
// A failed sufficient inner-check deletes candidate atoms; this is not
// a necessary exclusion. Only an independently replayed positive closure
// supports the final interval.
#define WIDTH_AS_LIBRARY
#include "partial_reroute_verify.cpp"
#include <chrono>
#include <deque>
#include <cstdint>
#include <numeric>
#include <climits>
#include <functional>
#include "run-mask.hpp"
using Mask=vector<Row>;
Mask wanted,proven;
vector<unsigned char> queued;
deque<int> pending;

struct Block {int row; Row target; vector<Capture> deps; bool live; bool trimmed=false;};
vector<Block> blocks;
vector<vector<int>> reverse_deps,owned;
long long checks=0,invalidations=0,removed=0,proved_atoms=0,deep_tries=0,deep_pass=0;
bool bit(const Mask& v,int row,int a){return row_contains(v[row],a,a+1);}
void setbit(Mask& v,int row,int a){row_add(v[row],a,a+1);}
void clearbit(Mask& v,int row,int a){row_subtract(v[row],a,a+1);}
bool present(const Row& r,int a){return any_of(r.begin(),r.end(),[&](Band b){return b.a<=a&&a<b.b;});}
void enqueue(int id){if(!queued[id]){queued[id]=1;pending.push_back(id);}}
Row bits_row(const Mask& bits,int id,bool need=false){
 Row out=row_intersect(bits[id],table[id]);return need?row_difference(move(out),proven[id]):out;
}
bool prove_one(int id,const Row& bands){
 used_rows.clear();failure_need.clear();checks++;
 int g=id/W,k=id%W-W;Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{}};
 for(auto [a,b]:bands)q.need.push_back({a*Q,b*Q});
 return q.proof(0);
}

long long alternative_tries=0,alternative_wins=0,alternative_saved_missing=0,alternative_saved_volume=0;
using Score=array<long long,4>;
pair<Score,vector<Capture>> score_capture(vector<Capture> v){
 sort(v.begin(),v.end(),[](Capture a,Capture b){return a.row!=b.row?a.row<b.row:a.lo!=b.lo?a.lo<b.lo:a.hi<b.hi;});
 vector<Capture> out;
 for(auto z:v){if(!out.empty()&&out.back().row==z.row&&z.lo<=out.back().hi)out.back().hi=max(out.back().hi,z.hi);else out.push_back(z);}
 Score score{0,0,0,(long long)out.size()};
 for(auto z:out){score[0]+=row_missing(proven[z.row],z.lo,z.hi);score[1]+=row_missing(wanted[z.row],z.lo,z.hi);score[2]+=z.hi-z.lo;}
 return {score,move(out)};
}
bool prove_raw(int id,const Row& bands){
 int fixed=0;if(const char* p=getenv("HAZEL_FIXED_ORDER"))fixed=stoi(p);
 check(0<=fixed&&fixed<=3,"fixed move order");move_order=fixed;
 bool ok=prove_one(id,bands);
 const char* p=getenv("HAZEL_MIN_CAPTURE");
 // No acceptance by candidate score: try the alternate only after an
 // original exact success and keep a complete captured proof.
 if(!p||proved_only||preferred_only||fixed!=0)return ok;
 if(!ok){
   if(!getenv("HAZEL_ORDER_FALLBACK"))return false;
   auto save_need=failure_need;auto save_used=used_rows;
   for(int t=1;t<=3;t++){
     move_order=t;alternative_tries++;
     if(prove_one(id,bands)){alternative_wins++;move_order=fixed;return true;}
   }
   failure_need=move(save_need);used_rows=move(save_used);move_order=fixed;return false;
 }
 auto [best,dep]=score_capture(used_rows);long long threshold=stoll(p);
 if(best[0]<threshold){used_rows=move(dep);return true;}
 // Reverse traversal first; optional menus-first second order.
 auto old=best;int rounds=getenv("HAZEL_MIN_CAPTURE_TWO")?2:1;
 for(int t=0;t<rounds;t++){
  move_order=1+t;alternative_tries++;
  if(prove_one(id,bands)){auto [score,v]=score_capture(used_rows);if(score<best){best=score;dep=move(v);}}
 }
 if(best<old){alternative_wins++;alternative_saved_missing+=old[0]-best[0];alternative_saved_volume+=old[2]-best[2];}
 used_rows=move(dep);failure_need.clear();move_order=fixed;return true;
}

vector<unsigned char> preference_failed;
long long preferred_tries=0,preferred_success=0,hint_splits=0;
void load_preferred(const char* path){
 if(!path||!*path)return;
 check(F==1,"preferred mask F");ifstream f(path);check(bool(f),"preferred mask open");
 preferred.resize(table.size());preference_failed.resize(table.size());
 string line;
 for(int id=0;id<int(table.size());id++){
  check(bool(getline(f,line)),"preferred row count");
  istringstream p(line);int a,b,last=-1;
  while(!(p>>ws).eof()){
   p>>a>>b;check(p && 0<=a&&a<b&&b<=D&&a>last,"preferred run");last=b;
   for(auto [l,h]:table[id]){
    int u=max(a,l),v=min(b,h);
    if(u<v)preferred[id].push_back({u,v});
   }
  }
  check(p.eof(),"preferred parse");
 }
 check(f.peek()==EOF,"preferred trailing");
}
bool prove(int id,const Row& bands){
 if(tiered)return prove_raw(id,bands);
 prefer=false;
 if(!preferred.empty()&&!preference_failed[id]){
  bool present_all=true;
  for(auto [a,b]:bands){
   bool found=false;for(auto [l,h]:preferred[id])if(l<=a&&b<=h){found=true;break;}
   if(!found){present_all=false;break;}
  }
  if(present_all){
   prefer=true;preferred_tries++;
   if(prove_raw(id,bands)){preferred_success++;return true;}
   preference_failed[id]=1;prefer=false;
  }
 }
 return prove_raw(id,bands);
}
void remove_preferred(int row,int a){
 if(preferred.empty())return;
 Row out;
 for(auto [l,h]:preferred[row]){
  if(a<l||a>=h)out.push_back({l,h});
  else{if(l<a)out.push_back({l,a});if(a+1<h)out.push_back({a+1,h});}
 }
 preferred[row]=move(out);
}
void remove_atom(int row,int a){
 Row out;
 for(auto [l,h]:table[row]){
  if(a<l||a>=h)out.push_back({l,h});
  else{if(l<a)out.push_back({l,a});if(a+1<h)out.push_back({a+1,h});}}
 table[row]=move(out);remove_preferred(row,a);if(demanded_view)row_subtract(wanted[row],a,a+1);
}
void refresh_proved(int row){
 if(!tiered)return;
 proved_view[row]=proven[row];
}
void register_block(int row,const Row& target){
 // Collapse captured donor intervals before building the reverse graph.
 sort(used_rows.begin(),used_rows.end(),[](const Capture& a,const Capture& b){
  if(a.row!=b.row)return a.row<b.row;if(a.lo!=b.lo)return a.lo<b.lo;return a.hi<b.hi;});
 vector<Capture> deps;
 for(auto z:used_rows){
  if(!deps.empty()&&deps.back().row==z.row&&z.lo<=deps.back().hi)deps.back().hi=max(deps.back().hi,z.hi);
  else deps.push_back(z);}
 int index=blocks.size();blocks.push_back({row,target,move(deps),true});
 reverse_deps[row].push_back(index);owned[row].push_back(index);
 for(auto [l,h]:target){check(row_contains(wanted[row],l,h)&&row_contains(table[row],l,h)&&!row_overlaps(proven[row],l,h),"target invariant");row_add(proven[row],l,h);proved_atoms+=h-l;}
 refresh_proved(row);
 int last=-1;
 for(auto z:blocks.back().deps){
  if(z.row!=last&&z.row!=row)reverse_deps[z.row].push_back(index);
  last=z.row;
  check(row_contains(table[z.row],z.lo,z.hi),"donor absent");bool change=row_add(wanted[z.row],z.lo,z.hi);
  if(change)enqueue(z.row);}
}
// Discovery-only repair. A failed target is removed from the candidate
// table, but do not blindly discard every captured parent proof. Recheck
// each directly affected block, splitting only a failed parent band.
// This never asserts that failed local sufficient checks imply a global gap.
// Only full replay of a closed fixed table provides a certificate.
long long repair_attempts=0,repair_success=0,repair_saved=0,repair_lost=0;
void invalidate(int row,int atom){
 auto affected=reverse_deps[row]; // new captures may append to reverse indices
 bool selective=getenv("HAZEL_REPAIR_INVALIDATION")!=nullptr;
 int quota=selective?stoi(getenv("HAZEL_REPAIR_INVALIDATION")):0;
 check(quota>=0,"repair quota");
 for(int bid:affected){
  auto &b=blocks[bid];if(!b.live)continue;
  bool bad=b.row==row&&present(b.target,atom);
  if(!bad)for(auto z:b.deps)if(z.row==row&&z.lo<=atom&&atom<z.hi){bad=true;break;}
  if(!bad)continue;
  // Drop the old proof before any new query. No accepted block may still
  // own a target that has become inadmissible. New captures re-register
  // every donor and target exactly as the unchanged capture code does.
  int parent=b.row;Row target=b.target;
  b.live=false;invalidations++;
  for(auto [l,h]:target){check(row_contains(proven[parent],l,h),"live block invariant");row_subtract(proven[parent],l,h);proved_atoms-=h-l;}
  refresh_proved(parent);
  enqueue(parent);
  Row().swap(b.target);vector<Capture>().swap(b.deps);
  if(!selective)continue;
  Row kept;
  for(auto [l,h]:target)for(int a=l;a<h;a++)if(present(table[parent],a)){
    if(!kept.empty()&&kept.back().b==a)kept.back().b++;else kept.push_back({a,a+1});
  }
  function<void(Row)> restore=[&](Row ask){
   if(ask.empty())return;
   int cnt=0;for(auto [l,h]:ask)cnt+=h-l;
   if(quota<=0){repair_lost+=cnt;return;}
   quota--;repair_attempts++;
   if(prove(parent,ask)){
     register_block(parent,ask);repair_success++;repair_saved+=cnt;return;
   }
   if(cnt==1){repair_lost++;return;}
   Row halves[2];int k=0;
   for(auto [l,h]:ask)for(int a=l;a<h;a++){
    auto&dst=halves[k++>=cnt/2];
    if(!dst.empty()&&dst.back().b==a)dst.back().b++;else dst.push_back({a,a+1});
   }
   restore(halves[0]);restore(halves[1]);
  };
  restore(kept);
 }
}
// Garbage-collect proof blocks not transitively demanded by a root.
// A block is retained whole if it proves even one wanted atom.
void collect(const vector<pair<int,int>>& roots) {
 Mask reachable(wanted.size());
 vector<unsigned char> visited(blocks.size()),inq(table.size());
 deque<int> todo;
 auto request=[&](int r,int a,int b){
   bool changed=row_add(reachable[r],a,b);
   if(changed&&!inq[r]){inq[r]=1;todo.push_back(r);}
 };
 for(auto [r,a]:roots)request(r,a,a+1);
 while(!todo.empty()){
   int r=todo.front();todo.pop_front();inq[r]=0;
   for(int bi:owned[r]){
    auto &b=blocks[bi];
    if(!b.live||visited[bi]||b.row!=r)continue;
    bool useful=false;
    for(auto [l,h]:b.target)if(row_overlaps(reachable[r],l,h))useful=true;
    if(!useful)continue;
    visited[bi]=1;
    if(!getenv("HAZEL_TRIM")){for(auto [l,h]:b.target)request(r,l,h);}
    for(auto z:b.deps)request(z.row,z.lo,z.hi);
   }
 }
 long long pruned=0,atoms=0,trimmed=0,trimatoms=0;
 if(getenv("HAZEL_TRIM")){
  // A retained proof of a band also covers every subband with the same
  // dependencies. Compute actual reachable atoms without requesting
  // the whole owner block. Drop only target portions not reached from
  // any root or donor dependency; preserve all original donor captures.
  for(size_t j=0;j<blocks.size();j++){
   auto &b=blocks[j];if(!b.live||!visited[j])continue;
   Row keep=row_intersect(b.target,reachable[b.row]);
   check(!keep.empty(),"live trim nonempty");
   Row drop=row_difference(b.target,keep);
   if(drop.empty())continue;
   for(auto [l,h]:drop){check(row_contains(proven[b.row],l,h),"trim ownership");row_subtract(proven[b.row],l,h);proved_atoms-=h-l;trimatoms+=h-l;}
   b.target=move(keep);b.trimmed=true;trimmed++;refresh_proved(b.row);
  }
 }
 for(size_t j=0;j<blocks.size();j++){
  auto &b=blocks[j]; if(!b.live||visited[j])continue;
  b.live=false;pruned++;
  for(auto [l,h]:b.target){check(row_contains(proven[b.row],l,h),"gc invariant");row_subtract(proven[b.row],l,h);proved_atoms-=h-l;atoms+=h-l;}
  refresh_proved(b.row);
  Row().swap(b.target);vector<Capture>().swap(b.deps);
 }
 wanted.swap(reachable);
 size_t live=0;for(auto &b:blocks)if(b.live)live++;
 bool compact=blocks.size()>live+max(size_t(100000),live/3);
 if(compact){
   size_t j=0;
   for(size_t i=0;i<blocks.size();i++)if(blocks[i].live){
    if(j!=i)blocks[j]=move(blocks[i]);j++;
   }
   check(j==live,"compact size");blocks.resize(j);
   for(auto &v:reverse_deps)v.clear();for(auto &v:owned)v.clear();
   for(int i=0;i<int(blocks.size());i++){
    auto &b=blocks[i];reverse_deps[b.row].push_back(i);owned[b.row].push_back(i);
    int last=-1;for(auto z:b.deps)if(z.row!=last){if(z.row!=b.row)reverse_deps[z.row].push_back(i);last=z.row;}
   }
   cout<<"COMPACT "<<live<<" live blocks"<<endl;
 }
 deque<int> old_pending;old_pending.swap(pending);fill(queued.begin(),queued.end(),0);
 auto needs=[&](int i){
   return !row_subset(wanted[i],proven[i]);
 };
 // Preserve FIFO fairness across collection rather than repeatedly
 // sorting a large pending frontier by row number.
 for(int i:old_pending)if(needs(i))enqueue(i);
 for(int i=0;i<int(table.size());i++){
  auto &deps=reverse_deps[i];
  if(!compact){
   deps.erase(remove_if(deps.begin(),deps.end(),[&](int j){return !blocks[j].live;}),deps.end());
   auto &v=owned[i];v.erase(remove_if(v.begin(),v.end(),[&](int j){return !blocks[j].live;}),v.end());
  }
  if(needs(i))enqueue(i);
 }
 cout<<"GC pruned "<<pruned<<" blocks, "<<atoms<<" atoms; remain "<<proved_atoms
     <<" pending "<<pending.size()<<" trimmed "<<trimmed<<" trimmed atoms "<<trimatoms<<endl;
}

// Rewire an already locally accepted block to a proof which uses only
// currently proved target atoms. This is discovery, not acceptance:
// all new captures are rechecked via the ordinary fixed-table verifier.
// A failed rewiring does NOT delete an atom or invalidate its old proof.
void reroute(const vector<pair<int,int>>& roots,double cap,int quota){
 if(!tiered||cap<=0||quota<=0)return;
 auto t0=chrono::steady_clock::now();
 auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 vector<pair<int,int>> score;
 const int end=int(blocks.size());
 for(int bi=0;bi<end;bi++){
  const auto&b=blocks[bi];if(!b.live)continue;
  int miss=0;
  for(auto z:b.deps)miss+=row_missing(proven[z.row],z.lo,z.hi);
  if(miss)score.emplace_back(-miss,bi);
 }
 sort(score.begin(),score.end());
 long long tried=0,success=0,rewired=0;
 long long oldproved=proved_atoms,oldpending=pending.size();
 proved_only=true;
 for(auto [negative,bi]:score){
  if(tried>=quota||elapsed()>=cap)break;
  if(!blocks[bi].live)continue;
  bool missing=false;
  for(auto z:blocks[bi].deps)if(!row_contains(proven[z.row],z.lo,z.hi)){missing=true;break;}
  if(!missing)continue;
  int row=blocks[bi].row;Row target=blocks[bi].target;tried++;
  if(!prove_raw(row,target))continue;
  // The captured proof was checked in the old live mask. Replacing the
  // owner of these same target atoms preserves that mask.
  blocks[bi].live=false;
  for(auto [l,h]:target){check(row_contains(proven[row],l,h),"reroute ownership");row_subtract(proven[row],l,h);proved_atoms-=h-l;rewired+=h-l;}
  Row().swap(blocks[bi].target);vector<Capture>().swap(blocks[bi].deps);
  register_block(row,target);success++;
 }
 proved_only=false;
 check(proved_atoms==oldproved,"reroute changed proved mask");
 collect(roots);
 cout<<"REROUTE tries "<<tried<<" success "<<success<<" atoms "<<rewired
     <<" pending "<<oldpending<<" -> "<<pending.size()<<" seconds "<<elapsed()<<endl;
}



void recapture_trimmed(const vector<pair<int,int>>& roots,double cap,int quota){
 if(!getenv("HAZEL_TRIM")||!tiered||preferred.empty())return;
 auto t0=chrono::steady_clock::now();
 auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 vector<pair<pair<int,long long>,int>> score;const int end=blocks.size();
 for(int i=0;i<end;i++){auto&b=blocks[i];if(!b.live||!b.trimmed)continue;long long n=0;for(auto z:b.deps)n+=z.hi-z.lo;
   score.push_back({{b.row==roots.front().first?0:1,-n},i});}
 sort(score.begin(),score.end());
 long long tries=0,yes=0,before=0,after=0,baseproved=proved_atoms,oldpending=pending.size();
 for(auto [key,bi]:score){
  if(tries>=quota||elapsed()>=cap)break;
  if(!blocks[bi].live||!blocks[bi].trimmed)continue;
  int r=blocks[bi].row;Row t=blocks[bi].target;
  long long oldn=0,oldmiss=0;for(auto z:blocks[bi].deps){oldn+=z.hi-z.lo;oldmiss+=row_missing(proven[z.row],z.lo,z.hi);}
  tries++;proved_only=true;bool ok=prove_raw(r,t);proved_only=false;
  if(!ok){preferred_only=true;ok=prove_raw(r,t);preferred_only=false;}
  if(!ok)continue;
  // Normalize captured donor runs to compare actual dependency volume.
  sort(used_rows.begin(),used_rows.end(),[](Capture a,Capture b){return a.row!=b.row?a.row<b.row:a.lo!=b.lo?a.lo<b.lo:a.hi<b.hi;});
  vector<Capture> deps;for(auto z:used_rows){if(!deps.empty()&&deps.back().row==z.row&&z.lo<=deps.back().hi)deps.back().hi=max(deps.back().hi,z.hi);else deps.push_back(z);}
  long long n=0,miss=0;for(auto z:deps){n+=z.hi-z.lo;miss+=row_missing(proven[z.row],z.lo,z.hi);}
  if(miss>oldmiss||n>=oldn)continue;
  blocks[bi].live=false;
  for(auto [l,h]:t){check(row_contains(proven[r],l,h),"recapture ownership");row_subtract(proven[r],l,h);proved_atoms-=h-l;}
  Row().swap(blocks[bi].target);vector<Capture>().swap(blocks[bi].deps);
  used_rows=move(deps);register_block(r,t);yes++;before+=oldn;after+=n;
 }
 check(proved_atoms==baseproved,"trim recapture size");
 collect(roots);
 cout<<"TRIM_RECAPTURE tries "<<tries<<" success "<<yes<<" donor width "<<before<<" -> "<<after<<" pending "<<oldpending<<" -> "<<pending.size()<<" seconds "<<elapsed()<<endl;
}
// A discovery-only partial rewire: split a target block if the whole fails
// with proved-only donors. Try to recapture the residual with proved +
// preferred (the old frozen wanted set, minus all deletions). Never discard
// an existing capture merely because this alternative is not found.
void partial_rewire(const vector<pair<int,int>>& roots,double cap,int quota){
 if(!tiered||preferred.empty()||cap<=0||quota<=0)return;
 auto t0=chrono::steady_clock::now();
 auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 vector<pair<int,int>> score;
 const int end=blocks.size();
 for(int bi=0;bi<end;bi++)if(blocks[bi].live){
  int hard=0;for(auto z:blocks[bi].deps)hard+=row_missing(proven[z.row],z.lo,z.hi);
  if(hard)score.emplace_back(-hard,bi);
 }
 sort(score.begin(),score.end());
 long long oldp=proved_atoms,oldpending=pending.size(),attempt=0,replaced=0,splitok=0,hardok=0,lost=0;
 for(auto [key,bi]:score){
  if(attempt>=quota||elapsed()>=cap)break;
  if(!blocks[bi].live)continue;
  int actual=0;for(auto z:blocks[bi].deps)actual+=row_missing(proven[z.row],z.lo,z.hi);
  if(!actual)continue;
  int row=blocks[bi].row;Row target=blocks[bi].target;
  vector<Capture> olddeps=blocks[bi].deps;
  struct Trial {Row band;vector<Capture> deps;};
  vector<Trial> good;Row hard;
  auto add=[](Row& v,int a){if(!v.empty()&&v.back().b==a)v.back().b++;else v.push_back({a,a+1});};
  auto append=[&](Row& dst,const Row& src){for(auto [a,b]:src)for(int i=a;i<b;i++)add(dst,i);};
  proved_only=true;
  function<void(Row,int)> trial=[&](Row t,int level){
   if(t.empty())return;
   if(attempt>=quota||elapsed()>=cap){append(hard,t);return;}
   attempt++;
   if(prove_raw(row,t)){good.push_back({t,used_rows});return;}
   vector<int>a;for(auto [l,h]:t)for(int i=l;i<h;i++)a.push_back(i);
   if(a.size()==1||level==4){append(hard,t);return;}
   Row halves[2];for(size_t j=0;j<a.size();j++)add(halves[j>=a.size()/2],a[j]);
   trial(halves[0],level+1);trial(halves[1],level+1);
  };
  trial(target,0);proved_only=false;
  // A reproof of the hard residue can use old wanted atoms, but not
  // unrelated broad candidates. A failed alternate preserves old deps.
  bool changedHard=false;
  if(!hard.empty()&&attempt<quota&&elapsed()<cap){
   preferred_only=true;attempt++;
   if(prove_raw(row,hard)){
    int misses=0;for(auto z:used_rows)misses+=row_missing(proven[z.row],z.lo,z.hi);
    if(misses<actual||!good.empty()){
      good.push_back({hard,used_rows});hard.clear();changedHard=true;hardok++;
    }
   }
   preferred_only=false;
  }
  if(good.empty())continue;
  if(!hard.empty()){good.push_back({hard,olddeps});lost++;}
  if(good.size()>1)splitok++;
  // All original target atoms remain proved, owned by the new blocks.
  blocks[bi].live=false;
  for(auto [l,h]:target){check(row_contains(proven[row],l,h),"partial ownership");row_subtract(proven[row],l,h);proved_atoms-=h-l;}
  Row().swap(blocks[bi].target);vector<Capture>().swap(blocks[bi].deps);
  for(auto &tr:good){used_rows=move(tr.deps);register_block(row,tr.band);}
  replaced++;
 }
 proved_only=false;preferred_only=false;
 check(proved_atoms==oldp,"partial rewire changed proved set size");
 collect(roots);
 cout<<"PARTIAL_REROUTE tries "<<attempt<<" replaced "<<replaced<<" split "<<splitok<<" new-residual "<<hardok<<" inherited-residual "<<lost<<" pending "<<oldpending<<" -> "<<pending.size()<<" seconds "<<elapsed()<<endl;
}

// Saturate the existing donor graph before allowing new unproved donors.
// A failed proved-only atom is left pending, NEVER deleted by this pass.
// Repeated passes can exploit newly certified targets; only the unchanged
// independent fixed-table verifier may accept a finished table.
void saturate(const vector<pair<int,int>>& roots,double cap){
 if(!tiered || cap<=0)return;
 auto t0=chrono::steady_clock::now();
 auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 for(int pass=0;pass<8 && elapsed()<cap;pass++){
   auto rows=pending;long long before=proved_atoms,oldpending=pending.size(),attempts=0;
   proved_only=true;
   for(int id:rows){
    if(elapsed()>=cap)break;
    Row need=bits_row(wanted,id,true);
    function<void(Row)> cover=[&](Row ask){
      if(elapsed()>=cap||ask.empty())return;
      Row current; vector<int> atoms;
      for(auto [l,h]:ask)for(int a=l;a<h;a++)if(present(table[id],a)&&!bit(proven,id,a)){
        atoms.push_back(a);if(!current.empty()&&current.back().b==a)current.back().b++;else current.push_back({a,a+1});
      }
      if(atoms.empty())return;
      attempts++;
      if(prove_raw(id,current)){register_block(id,current);return;}
      if(atoms.size()==1)return;
      Row halves[2];
      for(size_t z=0;z<atoms.size();z++){auto &r=halves[z>=atoms.size()/2];int a=atoms[z];if(!r.empty()&&r.back().b==a)r.back().b++;else r.push_back({a,a+1});}
      cover(halves[0]);cover(halves[1]);
    };
    cover(need);
   }
   proved_only=false;
   long long gain=proved_atoms-before;
   collect(roots);
   cout<<"SATURATE pass "<<pass<<" attempts "<<attempts<<" added atoms "<<gain<<" pending "<<oldpending<<" -> "<<pending.size()<<" seconds "<<elapsed()<<endl;
   if(!gain||pending.empty())break;
 }
}
// Extract any already closed root suffix, without requiring unrelated demands.
// Each requested atom must already be proven and every live block's entire
// donor list is transitively requested. The resulting table is separately replayed.
bool extract(const vector<pair<int,int>>& roots,const string& path) {
 Mask reached(wanted.size());
 vector<unsigned char> seen(blocks.size()),inq(table.size());
 deque<int> todo;bool all=true;
 auto request=[&](int r,int a,int b){
   if(!row_contains(proven[r],a,b)||!row_contains(table[r],a,b)){all=false;return;}bool changed=row_add(reached[r],a,b);
   if(changed&&!inq[r]){inq[r]=1;todo.push_back(r);}
 };
 for(auto [r,a]:roots)request(r,a,a+1);
 while(all&&!todo.empty()){
  int r=todo.front();todo.pop_front();inq[r]=0;
  for(int bi:owned[r]){
   auto &b=blocks[bi];
   if(!b.live||seen[bi]||b.row!=r)continue;
   bool used=false;
   for(auto [l,h]:b.target)if(row_overlaps(reached[r],l,h))used=true;
   if(!used)continue;
   seen[bi]=1;
   for(auto [l,h]:b.target)request(r,l,h);
   for(auto z:b.deps)request(z.row,z.lo,z.hi);
   if(!all)return false;
  }
 }
 if(!all)return false;
 ofstream out(path);long long atoms=0;
 for(int id=0;id<int(table.size());id++){
  for(auto [l,h]:bits_row(reached,id)){out<<l<<" "<<h<<" ";atoms+=h-l;}
  out<<"\n";
 }
 check(bool(out),"partial write");
 cout<<"PARTIAL CLOSED root "<<roots.front().first<<" "<<roots.front().second<<" "
     <<roots.back().second+1<<" atoms "<<atoms<<endl;
 return true;
}
void partial(const vector<pair<int,int>>& roots,const string& output) {
 for(size_t k=0;k<roots.size();k++){
  vector<pair<int,int>> suffix(roots.begin()+k,roots.end());
  if(extract(suffix,output+".partial.rows")){
    ofstream f(output+".partial.meta");
    f<<suffix.front().first<<" "<<suffix.front().second<<" "<<suffix.back().second+1<<"\n";
    break;
  }
 }
}

// A live-block checkpoint is *exploratory state*, not proof evidence.
// Resume reconstructs reverse indices and root reachability, and later
// accepts a result only via independent fixed-table replay.
void save_checkpoint(const char* path) {
 if(!path||!*path)return;
 string tmp=string(path)+".tmp";
 ofstream out(tmp,ios::binary);check(bool(out),"checkpoint open");
 auto put=[&](uint32_t v){out.write(reinterpret_cast<const char*>(&v),4);};
 put(0x48475a31);put(N);put(W);put(D);put(S);put(depth);
 uint32_t live=0;for(auto&b:blocks)if(b.live)live++;put(live);
 for(auto &b:blocks)if(b.live){
  put(b.row);put(b.target.size());put(b.deps.size());
  for(auto [l,h]:b.target){put(l);put(h);}
  for(auto z:b.deps){put(z.row);put(z.lo);put(z.hi);}
 }
 out.close();check(bool(out),"checkpoint write");
 check(rename(tmp.c_str(),path)==0,"checkpoint rename");
 cout<<"CHECKPOINT "<<live<<" live blocks"<<endl;
}
void restore_checkpoint(const char* path,const vector<pair<int,int>>& roots) {
 if(!path||!*path)return;
 ifstream in(path,ios::binary);check(bool(in),"checkpoint read");
 auto get=[&](){uint32_t v;in.read(reinterpret_cast<char*>(&v),4);check(bool(in),"checkpoint truncation");return v;};
 check(get()==0x48475a31&&get()==uint32_t(N)&&get()==uint32_t(W)&&get()==uint32_t(D)&&get()==uint32_t(S)&&get()==uint32_t(depth),"checkpoint binding");
 uint32_t count=get(),accepted=0;check(uint64_t(count)<=uint64_t(table.size())*D,"checkpoint count");
 for(uint32_t k=0;k<count;k++){
  int row=get(),nt=get(),nd=get();
  check(0<=row&&row<int(table.size())&&1<=nt&&nt<=D&&0<=nd&&nd<=1000000,"checkpoint block");
  Row target;vector<Capture> deps;bool valid=true;
  for(int j=0;j<nt;j++){
   int l=get(),h=get();check(0<=l&&l<h&&h<=D&&(target.empty()||target.back().b<l),"checkpoint target");
   target.push_back({l,h});
   if(!row_contains(table[row],l,h)||row_overlaps(proven[row],l,h))valid=false;
  }
  for(int j=0;j<nd;j++){
   int r=get(),l=get(),h=get();
   check(0<=r&&r<int(table.size())&&0<=l&&l<h&&h<=D,"checkpoint donor");
   deps.push_back({r,l,h});
   if(!row_contains(table[r],l,h))valid=false;
  }
  if(!valid)continue;
  for(auto [l,h]:target)row_add(wanted[row],l,h);
  used_rows=move(deps);register_block(row,target);accepted++;
 }
 check(in.peek()==EOF,"checkpoint trailing data");
 collect(roots);
 cout<<"RESTORE "<<accepted<<"/"<<count<<" live blocks, "<<proved_atoms<<" retained atoms"<<endl;
}
int main(int argc,char**argv)try{
 check(argc==7||argc==8,"chart rows S depth seconds output [previous-deletions]");
 S=stoi(argv[3]);depth=stoi(argv[4]);double seconds=stod(argv[5]);
 load(argv[1],argv[2]);load_shape_mask();
 if(argc==8){ifstream f(argv[7]);check(bool(f),"resume deletions");int r,u;long long n=0;
  if(getenv("HAZEL_RANGE_DELETIONS")){
   string line;while(getline(f,line)){if(line.empty())continue;istringstream ss(line);int l,h;
    check(bool(ss>>r>>l),"resume pair");if(!(ss>>h)){check(ss.eof(),"resume range");h=l+1;ss.clear();}
    check((ss>>ws).eof()&&0<=r&&r<int(table.size())&&0<=l&&l<h&&h<=D,"resume range");
    n+=h-l-row_missing(table[r],l,h);row_subtract(table[r],l,h);
   }
  }else while(f>>r>>u){check(0<=r&&r<int(table.size())&&0<=u&&u<D,"resume atom");if(present(table[r],u)){remove_atom(r,u);n++;}}
  check(f.eof(),"resume format");cout<<"resumed "<<n<<" deleted atoms"<<endl;}
 load_preferred(getenv("HAZEL_PREFERRED"));
 wanted.resize(table.size());proven.resize(wanted.size());
 if(getenv("HAZEL_DEMAND_TIER"))demanded_view=&wanted;
 queued.resize(table.size());reverse_deps.resize(table.size());owned.resize(table.size());
 tiered=getenv("HAZEL_TIERED")!=nullptr;
 frontier_tier=getenv("HAZEL_NO_FRONTIER_TIER")==nullptr;
 if(tiered)proved_view.resize(table.size());
 vector<pair<int,int>> roots;int row,a,b;
 while(cin>>row>>a>>b){check(0<=row&&row<int(table.size())&&0<=a&&a<b&&b<=D,"root");
 for(int i=a;i<b;i++)roots.push_back({row,i});}
 check(!roots.empty(),"root empty");
 for(size_t z=1;z<roots.size();z++)check(roots[z].first==roots[0].first&&roots[z].second==roots[z-1].second+1,"single ascending root band");
 int missing=-1;for(auto [r,a]:roots)if(!present(table[r],a))missing=max(missing,a);
 if(missing>=0){roots.erase(remove_if(roots.begin(),roots.end(),[&](auto z){return z.second<=missing;}),roots.end());cout<<"resume drops root prefix through "<<missing<<endl;}
 if(roots.empty())return 2;
 for(auto [r,a]:roots){setbit(wanted,r,a);enqueue(r);}
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);capture=true;
 restore_checkpoint(getenv("HAZEL_RESTART"),roots);
 if(const char* f=getenv("HAZEL_FORCE_DELETE")){
  istringstream ss(f);int r,a;ss>>r>>a;
  check(ss && r>=0 && r<int(table.size()) && a>=0 && a<D,"forced deletion binding");
  check(present(table[r],a)&&!present(proven[r],a)&&present(wanted[r],a),"forced donor must be pending");
  for(auto [x,y]:roots)check(x!=r||y!=a,"forced root");
  int count=0;for(int bi:reverse_deps[r])if(blocks[bi].live && any_of(blocks[bi].deps.begin(),blocks[bi].deps.end(),[&](auto z){return z.row==r && z.lo<=a && a<z.hi;}))count++;
  check(count>0,"forced donor must have live consumers");
  cout<<"FORCED_DELETE "<<r<<" "<<a<<" live consumers "<<count<<" prior proved "<<proved_atoms<<endl;
  remove_atom(r,a);invalidate(r,a);collect(roots);cout<<"AFTER_FORCE proved "<<proved_atoms<<" pending "<<pending.size()<<endl;
 }
 recapture_trimmed(roots,120,50000);
 if(getenv("HAZEL_SATURATE"))saturate(roots,150);if(getenv("HAZEL_REROUTE"))reroute(roots,75,40000);if(getenv("HAZEL_PARTIAL"))partial_rewire(roots,180,80000);recapture_trimmed(roots,90,30000);
 auto start=chrono::steady_clock::now();auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
 ofstream log(string(argv[6])+".deletions");check(bool(log),"deletion log");
 long long pops=0;
 long long pop_limit=getenv("HAZEL_POP_LIMIT")?stoll(getenv("HAZEL_POP_LIMIT")):LLONG_MAX;
 while(!pending.empty()&&elapsed()<seconds&&pops<pop_limit){
  // Fair dependency-priority scheduling: alternate strict FIFO
  // with choosing a more widely shared dependency among the next
  // at most 48 rows. Reverse-list size is a cheap priority heuristic;
  // stale edges may affect order but not any geometric test.
  int id=pending.front();
  if(getenv("HAZEL_PRIORITY") && (pops&1) && pending.size()>1){
   auto best=pending.begin();size_t score=reverse_deps[*best].size();
   for(auto q=pending.begin();q!=pending.end()&&q-pending.begin()<48;q++){
    size_t z=reverse_deps[*q].size();if(z>score){score=z;best=q;}
   }
   id=*best;pending.erase(best);
  }else pending.pop_front();
  queued[id]=0;
  Row need=bits_row(wanted,id,true);if(need.empty())continue;pops++;
  bool root_removed=false;int removed_root=-1;
  function<void(Row)> repair=[&](Row ask){
   if(root_removed)return;
   Row current;vector<int> atoms;
   for(auto [l,h]:ask)for(int i=l;i<h;i++)
    if(present(table[id],i)&&!bit(proven,id,i)){
     atoms.push_back(i);
     if(!current.empty()&&current.back().b==i)current.back().b++;
     else current.push_back({i,i+1});}
   if(atoms.empty())return;
   if(prove(id,current)){register_block(id,current);return;}
   if(atoms.size()==1){
    // Deepen only a failed terminal atom. The tree already contains all
    // per-arm prefixes to min(original_depth,8); at depth8 this supports
    // total 10/12 without regenerating any axes. Restore the checkpoint
    // depth parameter immediately; final fixed-table replay must use the
    // maximum allowed total depth if any fallback was accepted.
    if(const char* env=getenv("HAZEL_DEEP_LIMIT")){
      int cap=stoi(env),olddepth=depth;check(olddepth==8&&cap>=8&&cap<=12,"deep limit");
      for(int dd=olddepth+2;dd<=cap;dd+=2){depth=dd;deep_tries++;bool ok=prove(id,current);depth=olddepth;if(ok){deep_pass++;register_block(id,current);return;}}
    }
    int i=atoms[0];remove_atom(id,i);invalidate(id,i);removed++;log<<id<<" "<<i<<"\n";log.flush();
    for(auto [r,u]:roots)if(r==id&&u==i){root_removed=true;removed_root=i;}
    return;
   }
   Row halves[2];auto append=[](Row& v,int i){
    if(!v.empty()&&v.back().b==i)v.back().b++;else v.push_back({i,i+1});};
   for(int i:atoms){
    bool suspect=any_of(failure_need.begin(),failure_need.end(),[&](Range r){
     return r.lo<(i+1)*Q&&i*Q<r.hi;});
    append(halves[!suspect],i);
   }
   if(halves[0].empty()||halves[1].empty()){
    halves[0].clear();halves[1].clear();
    for(size_t k=0;k<atoms.size();k++)append(halves[k>=atoms.size()/2],atoms[k]);
   }else hint_splits++;
   repair(halves[0]);repair(halves[1]);
  };
  repair(need);
  if(root_removed){
   cout<<"root atom removed "<<id<<" "<<removed_root<<" pops "<<pops<<" checks "<<checks<<" hints "<<hint_splits<<" pref "<<preferred_success<<"/"<<preferred_tries<<" deep "<<deep_pass<<"/"<<deep_tries<<" alt "<<alternative_wins<<"/"<<alternative_tries<<" saved_missing "<<alternative_saved_missing<<" saved_volume "<<alternative_saved_volume<<" elapsed "<<elapsed()<<endl;
   roots.erase(remove_if(roots.begin(),roots.end(),[&](pair<int,int> r){return r.first==id&&r.second<=removed_root;}),roots.end());
   if(roots.empty())return 2;
   collect(roots);continue;
  }
  if(pops%16384==0){
   collect(roots);
   if(getenv("HAZEL_SATURATE"))saturate(roots,70);if(getenv("HAZEL_REROUTE"))reroute(roots,45,20000);if(getenv("HAZEL_PARTIAL"))partial_rewire(roots,90,40000);recapture_trimmed(roots,60,15000);
  }
  if(pops%262144==0)partial(roots,argv[6]);
  if(pops%65536==0)save_checkpoint(getenv("HAZEL_CHECKPOINT"));
  if(pops%4096==0)cout<<"repair "<<repair_attempts<<" "<<repair_success<<" "<<repair_saved<<" "<<repair_lost<<" pops "<<pops<<" checks "<<checks<<" removed "<<removed<<" active atoms "<<proved_atoms<<" pending "<<pending.size()<<" blocks "<<blocks.size()<<" invalidations "<<invalidations<<" hints "<<hint_splits<<" pref "<<preferred_success<<"/"<<preferred_tries<<" deep "<<deep_pass<<"/"<<deep_tries<<" alt "<<alternative_wins<<"/"<<alternative_tries<<" saved_missing "<<alternative_saved_missing<<" saved_volume "<<alternative_saved_volume<<" elapsed "<<elapsed()<<endl;
 }
 log.flush();
 cout<<"INVALIDATION_REPAIR attempts "<<repair_attempts<<" success "<<repair_success<<" saved "<<repair_saved<<" lost "<<repair_lost<<endl;
 collect(roots);
 if(!pending.empty()){partial(roots,argv[6]);save_checkpoint(getenv("HAZEL_CHECKPOINT"));cout<<"CAPPED pops "<<pops<<" checks "<<checks<<" removed "<<removed<<" active atoms "<<proved_atoms<<" pending "<<pending.size()<<" blocks "<<blocks.size()<<" invalidations "<<invalidations<<" hints "<<hint_splits<<" pref "<<preferred_success<<"/"<<preferred_tries<<" deep "<<deep_pass<<"/"<<deep_tries<<" alt "<<alternative_wins<<"/"<<alternative_tries<<" saved_missing "<<alternative_saved_missing<<" saved_volume "<<alternative_saved_volume<<" elapsed "<<elapsed()<<endl;return 2;}
 for(int i=0;i<int(table.size());i++)check(bits_row(wanted,i,true).empty(),"unproved final atom");
 // Final check of each retained dependency, prior to whole-table replay.
 for(auto &b:blocks)if(b.live)for(auto z:b.deps)check(row_contains(proven[z.row],z.lo,z.hi)&&row_contains(table[z.row],z.lo,z.hi),"unproved final donor");
 ofstream out(argv[6]);for(int id=0;id<int(table.size());id++){for(auto [l,h]:bits_row(proven,id))out<<l<<" "<<h<<" ";out<<"\n";}
 check(bool(out),"write");
 save_checkpoint(getenv("HAZEL_CHECKPOINT"));
 cout<<"ROOT RUN "<<roots.front().first<<" "<<roots.front().second<<" "<<roots.back().second+1<<endl;
 cout<<"CLOSED atoms "<<proved_atoms<<" pops "<<pops<<" checks "<<checks<<" removed "<<removed<<" blocks "<<blocks.size()<<" invalidations "<<invalidations<<" hints "<<hint_splits<<" pref "<<preferred_success<<"/"<<preferred_tries<<" deep "<<deep_pass<<"/"<<deep_tries<<" alt "<<alternative_wins<<"/"<<alternative_tries<<" saved_missing "<<alternative_saved_missing<<" saved_volume "<<alternative_saved_volume<<" elapsed "<<elapsed()<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
