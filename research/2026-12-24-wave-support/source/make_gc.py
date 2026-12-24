"""Reachability garbage collection of candidate demands.
Keep exact proof blocks only when reachable from current root demands.
Rebuild reverse edges and queue without discarding reachable proofs.
All output still requires the original fixed-table replay.
"""
from pathlib import Path
s=Path('resume.cpp').read_text()
start=s.index('template<class T> void put(')
gc=r'''
void collect_reachable(const vector<pair<int,int>>& roots,long long pops){
 Mask newwant(wanted.size(),0);
 vector<unsigned char> seen(blocks.size(),0), inqueue(table.size(),0);
 deque<int> q;
 auto add=[&](int id,int a,int b){
  bool changed=false;
  for(int i=a;i<b;i++){
   check(present(table[id],i)&&bit(wanted,id,i),"GC absent old demand");
   if(!bit(newwant,id,i)){setbit(newwant,id,i);changed=true;}
  }
  if(changed&&!inqueue[id]){inqueue[id]=1;q.push_back(id);}
 };
 for(auto [r,a]:roots)add(r,a,a+1);
 while(!q.empty()){
  int id=q.front();q.pop_front();inqueue[id]=0;
  for(int bid:reverse_deps[id]){
   const auto& b=blocks[bid];
   if(!b.live||b.row!=id||seen[bid])continue;
   bool touches=false;
   for(auto [l,h]:b.target)for(int a=l;a<h;a++)if(bit(newwant,id,a)){touches=true;break;}
   if(!touches)continue;
   seen[bid]=1;
   // A successful block may have proved more atoms than this path demands.
   // Keeping the block intact avoids narrowing its captured dependency list.
   for(auto [l,h]:b.target)add(id,l,h);
   for(auto z:b.deps)add(z.row,z.lo,z.hi);
  }
 }
 auto count=[](const Mask& m){long long n=0;for(auto v:m)n+=__builtin_popcountll(v);return n;};
 long long oldwanted=count(wanted),newwanted=count(newwant),oldproved=proved_atoms;
 size_t oldpending=pending.size(), oldblocks=blocks.size();
 wanted=move(newwant);
 fill(proven.begin(),proven.end(),0);proved_atoms=0;
 vector<Block> compact;
 compact.reserve(count_if(seen.begin(),seen.end(),[](auto x){return x!=0;}));
 // Free stale reverse-index vectors, rather than retaining old capacity.
 for(auto& r:reverse_deps)vector<int>().swap(r);
 for(size_t id=0;id<blocks.size();id++)if(seen[id]){
  auto& b=blocks[id];
  int bid=compact.size();reverse_deps[b.row].push_back(bid);
  for(auto [l,h]:b.target)for(int a=l;a<h;a++){
   check(bit(wanted,b.row,a)&&!bit(proven,b.row,a),"GC parent invariant");
   setbit(proven,b.row,a);proved_atoms++;
  }
  int last=-1;for(auto z:b.deps){if(z.row!=last&&z.row!=b.row)reverse_deps[z.row].push_back(bid);last=z.row;}
  compact.push_back(move(b));
 }
 blocks=move(compact);
 // Preserve FIFO ordering for still-live pending rows; append any unproved
 // reachable row omitted from the old queue (this should be rare).
 deque<int> old=move(pending);pending.clear();fill(queued.begin(),queued.end(),0);
 vector<unsigned char> needed(table.size(),0);
 for(int i=0;i<int(table.size());i++){
  for(int k=0;k<stride;k++)if(wanted[size_t(i)*stride+k]&~proven[size_t(i)*stride+k]){needed[i]=1;break;}
  refresh(i);
 }
 for(int id:old)if(needed[id])enqueue(id);
 for(int id=0;id<int(table.size());id++)if(needed[id])enqueue(id);
 cout<<"GC pops "<<pops<<" wanted "<<oldwanted<<" -> "<<newwanted<<" proved "<<oldproved<<" -> "<<proved_atoms
     <<" pending "<<oldpending<<" -> "<<pending.size()<<" blocks "<<oldblocks<<" -> "<<blocks.size()<<endl;
}
'''
s=s[:start]+gc+s[start:]
a=' long long restored_pops=restore?restore_active(restore,chart_bytes,roots):0;'
assert s.count(a)==1
s=s.replace(a,a+'''
 int gc_every=getenv("BERSTEIN_GC_EVERY")?stoi(getenv("BERSTEIN_GC_EVERY")):32768;
 check(gc_every>=0,"GC interval");
 if(restore&&gc_every)collect_reachable(roots,restored_pops);
''')
a='  if(state&&pops%every==0)save_active(state,chart_bytes,roots,pops);'
assert s.count(a)==1
s=s.replace(a,'''  if(gc_every&&pops%gc_every==0)collect_reachable(roots,pops);
'''+a)
Path('gc.cpp').write_text(s)
