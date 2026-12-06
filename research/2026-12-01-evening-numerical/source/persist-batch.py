"""Checkpoint finite exact dependency witnesses; final closure still needs independent replay."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
a='  int checks=0,atomchecks=0,failures=0,reopened=0;'
t=r'''
  int prior_cells=0,prior_atoms=0,prior_fail=0,prior_reopen=0;
  auto put_u=[](std::ostream& out,uint64_t u){
    out.write(reinterpret_cast<const char*>(&u),sizeof(u));
  };
  auto get_u=[&](std::istream& in){
    uint64_t u;in.read(reinterpret_cast<char*>(&u),sizeof(u));audit::require(bool(in),"truncated state");return u;
  };
  auto read_edges=[&](std::istream& in,std::unordered_map<size_t,W>& D,bool positive){
    auto K=get_u(in);audit::require(K<=N,"too many parent records");
    while(K--){
     auto a=get_u(in),k=get_u(in);
     audit::require(a<N&&v.alive[a]&&k<=N&&!D.count(a),"invalid parent record");
     auto& e=D[a];if(positive)audit::require(k>0,"empty witness");
     while(k--){
      auto t=get_u(in);audit::require(t<N,"bad child edge");
      // Stale reverse links are allowed and ignored by the witness test.
      if(positive)audit::require(v.alive[t],"absent witness edge");
      e.push_back(t);
     }
    }
  };
  auto put_edges=[&](std::ostream& out,const std::unordered_map<size_t,W>& D){
    put_u(out,D.size());
    for(auto& [a,ds]:D){put_u(out,a);put_u(out,ds.size());for(auto b:ds)put_u(out,b);}
  };
  const std::string state_out=std::getenv("BATCH_STATE_OUT")?std::getenv("BATCH_STATE_OUT"):"";
  const std::string state_in=std::getenv("BATCH_STATE_IN")?std::getenv("BATCH_STATE_IN"):"";
  if(!state_in.empty()){
   std::ifstream in(state_in,std::ios::binary);
   audit::require(bool(in)&&get_u(in)==0x4252535441544531ULL&&get_u(in)==N,"invalid state header");
   // Caller checks graph, root and bitmap SHA-256s between runs.
   uint64_t nr=get_u(in);audit::require(nr==roots.size(),"root count");
   for(auto a:roots)audit::require(a==get_u(in),"different demanded roots");
   prior_cells=get_u(in);prior_atoms=get_u(in);prior_fail=get_u(in);prior_reopen=get_u(in);
   in.read(reinterpret_cast<char*>(pending.data()),N);
   audit::require(in.gcount()==(std::streamsize)N,"wrong pending vector");
   std::fill(queued.begin(),queued.end(),0);todo.clear();
   auto nq=get_u(in);audit::require(nq<=N/T,"too many cells");
   while(nq--){auto c=get_u(in);audit::require(c<N/T&&!queued[c],"bad cell queue");queued[c]=1;todo.push_back(c);}
   read_edges(in,children,true);read_edges(in,dependents,false);
   for(const auto& [a,ds]:children){
    done[a]=1;
    for(auto child:ds){
     auto it=dependents.find(child);
     audit::require(it!=dependents.end()&&std::find(it->second.begin(),it->second.end(),a)!=it->second.end(),"missing reverse link");
    }
   }
   for(size_t i=0;i<N;i++)audit::require(pending[i]<=1&&(!pending[i]||!v.alive[i]||done[i]||queued[i/T]),"lost queued atom");
   char appendix;audit::require(!in.get(appendix),"trailing state");
  }
'''
assert s.count(a)==1;s=s.replace(a,t+a)
a='  auto st=std::chrono::steady_clock::now();'
assert s.count(a)==1
s=s.replace(a,a+r'''
  auto save=[&](){
    if(state_out.empty()||benchmark)return;
    std::ofstream out(state_out+".tmp",std::ios::binary);
    put_u(out,0x4252535441544531ULL);put_u(out,N);put_u(out,roots.size());for(auto a:roots)put_u(out,a);
    put_u(out,prior_cells+checks);put_u(out,prior_atoms+atomchecks);
    put_u(out,prior_fail+failures);put_u(out,prior_reopen+reopened);
    out.write(reinterpret_cast<const char*>(pending.data()),N);
    put_u(out,todo.size());for(auto c:todo)put_u(out,c);
    put_edges(out,children);put_edges(out,dependents);
    out.close();audit::require(bool(out),"checkpoint error");
    std::ofstream bitmap(state_out+".mask.tmp",std::ios::binary);bitmap.write(reinterpret_cast<const char*>(v.alive.data()),N);
    bitmap.close();audit::require(bool(bitmap),"checkpoint mask error");
    audit::require(std::rename((state_out+".mask.tmp").c_str(),(state_out+".mask").c_str())==0,"checkpoint mask rename");
    audit::require(std::rename((state_out+".tmp").c_str(),state_out.c_str())==0,"checkpoint state rename");
  };
''')
s=s.replace('    if(checks%1000==0)stats();','    if(checks%1000==0){stats();save();}')
s=s.replace('  if(benchmark)return 0;', '  if(benchmark)return 0;\n  save();')
Path(sys.argv[2]).write_text('#include <cstdio>\n'+s)
