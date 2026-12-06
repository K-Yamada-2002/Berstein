from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
s='#include <sstream>\n#include <thread>\n#include <atomic>\n#include <exception>\n'+s
a=s.index('    bool verify_cell(int geometry')
b=s.index('    bool run(',a)
h=s[a:b]
i=h.index('        if(adopted.empty())')
h='''    struct CellResult {
        Counts counts{};
        std::vector<std::vector<std::size_t>> per_atom;
        std::vector<int> failed_atoms;
        std::string errors;
        int failed_type=-1;
    };
    bool check(int geometry,int k,const std::vector<int>& adopted,std::ostream& errors,CellResult& result) const {
        auto& [counts,per_atom,failed_atoms,diagnostic,failed_type]=result;
'''+h[i:]
h+='''    bool verify_cell(int geometry,int k,std::ostream& errors) {
        std::vector<int> adopted;
        for(int t=0;t<data.types;++t)if(parents[index(geometry,k,t)])adopted.push_back(t);
        CellResult x;
        bool ok=check(geometry,k,adopted,errors,x);
        counts.cells+=x.counts.cells;counts.rows+=x.counts.rows;counts.vertices+=x.counts.vertices;
        counts.endpoint_tests+=x.counts.endpoint_tests;counts.pair_tests+=x.counts.pair_tests;counts.unions+=x.counts.unions;
        per_atom=std::move(x.per_atom);failed_atoms=std::move(x.failed_atoms);failed_type=x.failed_type;
        return ok;
    }
'''
s=s[:a]+h+s[b:]
a=s.index('  while(!todo.empty()&&checks<maxcells){')
b=s.index('    checks++;atomchecks+=atoms.size();',a)
s=s[:a]+'''  int batch=1,par=1;
  if(const char* z=std::getenv("SCOPE_BATCH"))batch=std::stoi(z);
  if(const char* z=std::getenv("SCOPE_THREADS"))par=std::stoi(z);
  audit::require(batch>=1&&batch<=256&&par>=1&&par<=8,"invalid batch/threads");
  audit::require(!benchmark,"parallel scope currently supports regular only");
  while(!todo.empty()&&checks<maxcells){
    const auto old=checks;
    struct Job {size_t cell; W atoms; std::vector<int> types; audit::Verifier::CellResult result;};
    std::vector<Job> jobs;
    while(!todo.empty()&&jobs.size()<size_t(batch)&&size_t(checks)+jobs.size()<size_t(maxcells)){
      auto c=todo.front();todo.pop_front();queued[c]=0;
      Job j{c,{},{},{}};
      for(size_t a=c*T;a<(c+1)*T;a++)
        if(pending[a]&&v.alive[a]&&!done[a]){j.atoms.push_back(a);j.types.push_back(a%T);pending[a]=0;}
      if(!j.atoms.empty())jobs.push_back(std::move(j));
    }
    if(jobs.empty())continue;
    // Exact one-step work in a read-only snapshot; only this thread
    // may change alive bits after every worker has joined.
    std::atomic<size_t> work{0};
    std::vector<std::exception_ptr> errs(jobs.size());
    auto worker=[&](){
      for(size_t i=work++;i<jobs.size();i=work++){
        auto& j=jobs[i];auto c=j.cell;
        try{
          std::ostringstream errors;
          v.check(c/stride,c%stride,j.types,errors,j.result);
          j.result.errors=errors.str();
        }catch(...){errs[i]=std::current_exception();}
      }
    };
    std::vector<std::thread> threads;
    for(int i=1;i<std::min<int>(par,jobs.size());i++)threads.emplace_back(worker);
    worker();for(auto& thread:threads)thread.join();
    for(const auto& err:errs)if(err)std::rethrow_exception(err);
    for(auto& job:jobs){
      auto c=job.cell;auto& atoms=job.atoms;const auto& result=job.result;
      std::cerr<<result.errors;
'''+s[b:]
s=s.replace('for(auto t:v.failed_atoms){','for(auto t:result.failed_atoms){')
s=s.replace('      auto& d=v.per_atom[a%T];','      auto& d=job.result.per_atom[a%T];')
s=s.replace('    if(every>0&&checks%every==0)save();','    } // commit job in stable order\n    if(every>0&&checks/every>old/every)save();')
Path(sys.argv[2]).write_text(s)
