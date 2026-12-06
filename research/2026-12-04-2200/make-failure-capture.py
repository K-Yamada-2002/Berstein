from pathlib import Path
s=Path('scope.cpp').read_text()
old='''    for(const auto& err:errs)if(err)std::rethrow_exception(err);
    for(auto& job:jobs){'''
new='''    for(const auto& err:errs)if(err)std::rethrow_exception(err);
    if(const char* fn=std::getenv("CAPTURE_ROOT_FAILURE")){
      for(const auto& job:jobs)for(int t:job.result.failed_atoms)if(root[job.cell*T+t]){
        std::ofstream out(fn,std::ios::binary);
        out.write(reinterpret_cast<const char*>(v.alive.data()),v.alive.size());
        audit::require(bool(out),"failed root snapshot capture");
        std::cout << "captured rejected root " << job.cell*T+t << " before batch " << checks << std::endl;
      }
    }
    for(auto& job:jobs){'''
assert s.count(old)==1
Path('capture.cpp').write_text(s.replace(old,new))
