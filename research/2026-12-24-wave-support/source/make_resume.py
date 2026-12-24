"""Add exact active search checkpointing to failure-hinted repair.
A checkpoint is exploratory, not a proof. Resume verifies the same chart
byte-for-byte, same root list, candidate subset, and all stored dependency
invariants; the final closure is replayed by the original verifier."""
from pathlib import Path
s=Path('hint.cpp').read_text()
start=s.index('int main(int argc,char**argv)try{')
# Insert helpers before main, using existing types / globals.
helpers=r'''
template<class T> void put(ostream& f,const T& x){f.write(reinterpret_cast<const char*>(&x),sizeof(x));check(bool(f),"checkpoint write");}
template<class T> T get(istream& f){T x{};f.read(reinterpret_cast<char*>(&x),sizeof(x));check(bool(f),"checkpoint read");return x;}
void putrow(ostream& f,const Row& r){put<uint32_t>(f,r.size());for(auto [a,b]:r){put<int>(f,a);put<int>(f,b);}}
Row getrow(istream& f){
 uint32_t n=get<uint32_t>(f);check(n<=uint32_t(D),"checkpoint band count");
 Row r;int end=0;for(uint32_t k=0;k<n;k++){int a=get<int>(f),b=get<int>(f);check(0<=a&&end<=a&&a<b&&b<=D,"checkpoint band");r.push_back({a,b});end=b;}return r;
}
string bytes(const char* name){ifstream f(name,ios::binary);check(bool(f),"chart file");return string(istreambuf_iterator<char>(f),{});}
void save_active(const char* name,const string& chart,const vector<pair<int,int>>& roots,long long pops){
 string tmp=string(name)+".tmp";ofstream f(tmp,ios::binary);check(bool(f),"active checkpoint open");
 f<<"HINT2\n";
 for(int x:{N,W,D,T,S,depth})put<int>(f,x);
 put<uint64_t>(f,chart.size());f.write(chart.data(),chart.size());
 put<uint32_t>(f,roots.size());for(auto [r,a]:roots){put<int>(f,r);put<int>(f,a);}
 for(long long x:{pops,checks,invalidations,removed,proved_atoms,hinted,hint_pass,hint_fail})put<long long>(f,x);
 put<uint64_t>(f,table.size());for(auto& row:table)putrow(f,row);
 // Preserve wanted/queue order; proven bits are recomputed from live blocks.
 put<uint64_t>(f,wanted.size());f.write(reinterpret_cast<const char*>(wanted.data()),wanted.size()*sizeof(uint64_t));
 put<uint64_t>(f,pending.size());for(int i:pending)put<int>(f,i);
 uint64_t live=0;for(auto& b:blocks)if(b.live)live++;put<uint64_t>(f,live);
 for(auto& b:blocks)if(b.live){
   put<int>(f,b.row);putrow(f,b.target);put<uint64_t>(f,b.deps.size());
   for(auto z:b.deps){put<int>(f,z.row);put<int>(f,z.lo);put<int>(f,z.hi);}
 }
 f.close();check(bool(f)&&rename(tmp.c_str(),name)==0,"active checkpoint save");cout<<"active checkpoint "<<pops<<" "<<live<<" blocks"<<endl;
}
long long restore_active(const char* name,const string& chart,const vector<pair<int,int>>& roots){
 ifstream f(name,ios::binary);check(bool(f),"active checkpoint open");string magic;getline(f,magic);check(magic=="HINT2","active checkpoint magic");
 for(int x:{N,W,D,T,S,depth})check(get<int>(f)==x,"checkpoint chart parameters");
 check(get<uint64_t>(f)==chart.size(),"checkpoint chart length");string other(chart.size(),'\0');f.read(other.data(),other.size());check(bool(f)&&chart==other,"checkpoint chart bytes");
 check(get<uint32_t>(f)==roots.size(),"checkpoint roots count");
 for(auto [r,a]:roots){check(get<int>(f)==r&&get<int>(f)==a,"checkpoint roots");}
 long long pops=get<long long>(f);checks=get<long long>(f);invalidations=get<long long>(f);removed=get<long long>(f);long long saved_proved=get<long long>(f);hinted=get<long long>(f);hint_pass=get<long long>(f);hint_fail=get<long long>(f);
 check(get<uint64_t>(f)==table.size(),"checkpoint candidate size");
 for(auto& row:table){Row r=getrow(f);for(auto [a,b]:r)for(int i=a;i<b;i++)check(present(row,i),"checkpoint candidate not subset");row=move(r);}
 check(get<uint64_t>(f)==wanted.size(),"checkpoint wanted size");f.read(reinterpret_cast<char*>(wanted.data()),wanted.size()*sizeof(uint64_t));check(bool(f),"checkpoint wanted");
 pending.clear();fill(queued.begin(),queued.end(),0);fill(proven.begin(),proven.end(),0);proved_atoms=0;
 uint64_t npend=get<uint64_t>(f);check(npend<=table.size(),"checkpoint queue count");
 for(uint64_t j=0;j<npend;j++){int i=get<int>(f);check(0<=i&&i<int(table.size())&&!queued[i],"checkpoint queue");enqueue(i);}
 uint64_t nblock=get<uint64_t>(f);check(nblock<=uint64_t(table.size())*D,"checkpoint block count");
 blocks.reserve(nblock);
 for(uint64_t k=0;k<nblock;k++){
   int id=get<int>(f);check(0<=id&&id<int(table.size()),"checkpoint parent row");Row target=getrow(f);check(!target.empty(),"checkpoint empty block");
   uint64_t nd=get<uint64_t>(f);check(nd<=uint64_t(table.size())*D,"checkpoint dependency count");vector<Capture> deps;deps.reserve(nd);
   int prev=-1;
   for(uint64_t j=0;j<nd;j++){int r=get<int>(f),a=get<int>(f),b=get<int>(f);check(0<=r&&r<int(table.size())&&prev<=r&&0<=a&&a<b&&b<=D,"checkpoint dependency");deps.push_back({r,a,b});
     for(int i=a;i<b;i++)check(bit(wanted,r,i)&&present(table[r],i),"checkpoint absent donor");
     prev=r;
   }
   int bid=blocks.size();blocks.push_back({id,target,move(deps),true});reverse_deps[id].push_back(bid);
   for(auto [a,b]:target)for(int i=a;i<b;i++){check(bit(wanted,id,i)&&present(table[id],i)&&!bit(proven,id,i),"checkpoint parent invariant");setbit(proven,id,i);proved_atoms++;}
   int last=-1;for(auto z:blocks.back().deps){if(z.row!=last&&z.row!=id)reverse_deps[z.row].push_back(bid);last=z.row;}
 }
 check(f.peek()==EOF&&proved_atoms==saved_proved,"checkpoint size or counts");
 for(auto [r,a]:roots)check(present(table[r],a)&&bit(wanted,r,a),"checkpoint root dropped");
 for(int i=0;i<int(table.size());i++){
   // Every pending valid demand must either be proven or be queued.
   for(int a=0;a<D;a++)if(bit(wanted,i,a)&&present(table[i],a)&&!bit(proven,i,a))check(queued[i],"checkpoint unqueued demand");
   refresh(i);
 }
 cout<<"restored active checkpoint "<<pops<<" "<<proved_atoms<<" atoms "<<nblock<<" blocks pending "<<pending.size()<<endl;
 return pops;
}
'''
s=s[:start]+helpers+s[start:]
# Add restore after roots loaded
a=' check(!roots.empty(),"root empty");for(auto [rr,aa]:roots)refresh(rr);'
assert s.count(a)==1
s=s.replace(a,a+'''
 const char* state=getenv("BERSTEIN_ACTIVE_STATE");const char* restore=getenv("BERSTEIN_RESTORE_STATE");
 int every=getenv("BERSTEIN_ACTIVE_EVERY")?stoi(getenv("BERSTEIN_ACTIVE_EVERY")):65536;
 check(every>0&&!(restore&&argc==8),"checkpoint arguments");
 string chart_bytes=(state||restore)?bytes(argv[1]):string();
 long long restored_pops=restore?restore_active(restore,chart_bytes,roots):0;
''')
assert s.count(' long long pops=0;')==1
s=s.replace(' long long pops=0;',' long long pops=restored_pops;')
mark='  if(pops%4096==0)cout<<"pops "'
i=s.index(mark);j=s.index('\n',i)
s=s[:j]+'''
  if(state&&pops%every==0)save_active(state,chart_bytes,roots,pops);'''+s[j:]
a=' if(!pending.empty()){cout<<"CAPPED pops "'
assert s.count(a)==1
s=s.replace(a,' if(!pending.empty()){if(state)save_active(state,chart_bytes,roots,pops);cout<<"CAPPED pops "')
Path('resume.cpp').write_text(s)
