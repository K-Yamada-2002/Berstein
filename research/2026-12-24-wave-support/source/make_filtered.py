"""Intersect a resumed candidate with an independently supplied necessary mask.
Invalidate all affected proof blocks, then existing reachability GC rebuilds
the queue/proven ownership/demand from surviving blocks and roots.
"""
from pathlib import Path
s=Path('gc.cpp').read_text()
i=s.index('template<class T> void put(')
s=s[:i]+r'''
bool apply_filter(const char* path,const vector<pair<int,int>>& roots,long long pops) {
 ifstream f(path);check(bool(f),"necessary mask file");
 long long deleted=0,affected=0,kill=0;
 for(int id=0;id<int(table.size());id++){
   string line;check(bool(getline(f,line)),"necessary mask short");istringstream ss(line);
   Row mask;int a,b;
   while(!(ss>>ws).eof()){ss>>a>>b;check(bool(ss)&&0<=a&&a<b&&b<=D&&(mask.empty()||mask.back().b<a),"necessary mask format");mask.push_back({a,b});}
   Row merged;
   for(auto u:table[id])for(auto v:mask){int l=max(u.a,v.a),h=min(u.b,v.b);if(l<h)merged.push_back({l,h});}
   auto count=[](const Row& r){long long n=0;for(auto u:r)n+=u.b-u.a;return n;};
   int diff=count(table[id])-count(merged);if(diff){deleted+=diff;affected++;table[id]=move(merged);}
 }
 check(f.peek()==EOF,"necessary mask long");
 for(auto [r,a]:roots)if(!present(table[r],a)){
   cout<<"NECESSARY MASK EXCLUDES ROOT "<<r<<" "<<a<<" deleted "<<deleted<<" cells "<<affected<<endl;return false;
 }
 for(auto& b:blocks)if(b.live){
   bool bad=false;
   for(auto [l,h]:b.target)for(int a=l;a<h;a++)if(!present(table[b.row],a)){bad=true;break;}
   if(!bad)for(auto d:b.deps) for(int a=d.lo;a<d.hi;a++)if(!present(table[d.row],a)){bad=true;break;}
   if(bad){b.live=false;kill++;for(auto [l,h]:b.target)for(int a=l;a<h;a++){
     check(bit(proven,b.row,a),"outer invalidate ownership");clearbit(proven,b.row,a);proved_atoms--;
   }Row().swap(b.target);vector<Capture>().swap(b.deps);}
 }
 removed+=deleted;invalidations+=kill;
 cout<<"NECESSARY MASK deleted "<<deleted<<" cells "<<affected<<" invalidated "<<kill<<" blocks residual proved "<<proved_atoms<<endl;
 collect_reachable(roots,pops);return true;
}
'''+s[i:]
a=' if(restore&&gc_every)collect_reachable(roots,restored_pops);'
assert s.count(a)==1
s=s.replace(a,''' const char* filter=getenv("BERSTEIN_OUTER_MASK");
 if(filter){if(!apply_filter(filter,roots,restored_pops))return 2;}
 else if(restore&&gc_every)collect_reachable(roots,restored_pops);
 if(filter&&state)save_active(state,chart_bytes,roots,restored_pops);''')
Path('filtered.cpp').write_text(s)
