"""Generate cold continuation of the same proof from a validated initial/passed-stage prefix."""
from pathlib import Path
s=Path('shard.cpp').read_text()
a='''    int refused=0,walked=0;
    for(const auto &v:flags) for(const auto &f:v) {'''
b='''    int refused=0,walked=0;
    int resume_from=stoi(getenv("SHARD_RESUME_FROM"));
    check(0<=resume_from&&resume_from<7,"resume stage");
    const char* file=getenv("SHARD_RESUME_FILE");check(file,"resume input");
    auto full_cuts=std::move(pending);pending.clear();
    ifstream resume(file);
    int ii,zz,hh,cc,jj;
    set<array<int,5>> seen;
    while(resume>>ii>>zz>>hh>>cc>>jj){
        check(target(ii)&&seen.insert({ii,zz,hh,cc,jj}).second,"resume row");
        const auto& pool=jj==ban?full_cuts.at({ii,zz}):flags.at(ii);
        int match=0;
        for(auto &f:pool)if(f.z==zz&&f.side==hh&&f.count==cc&&f.rule==jj){
            pending[{ii,zz}].push_back(f);++match;
        }
        check(match==1,"resume match");
    }
    check(resume.eof()&&!seen.empty(),"resume list");
    cerr<<"resume from "<<resume_from<<" flags "<<seen.size()<<endl;
    for(const auto &v:flags) for(const auto &f:v) {'''
assert s.count(a)==1;s=s.replace(a,b)
a='''        ++shard_flags;
        if(replace_flag(f)) continue;
        pending[{f.id,f.z}].push_back(f);
        ++refused;'''
b='''        ++shard_flags;
        // Prior independently validated proof prefix discharges the complement.
        // Do not remove any global alarm or cut from donation restrictions.
        continue;'''
assert s.count(a)==1;s=s.replace(a,b)
a='''    for(auto [res,limit,stop,local]:vector<array<int,4>>{'''
b='''    int stage_index=0;
    for(auto [res,limit,stop,local]:vector<array<int,4>>{'''
assert s.count(a)==1;s=s.replace(a,b)
a='''        cerr<<res<<" "<<limit<<" "<<stop<<" "<<local<<" pending "<<pending.size()<<" t "'''
b='''        if(stage_index++<resume_from)continue;
        cerr<<res<<" "<<limit<<" "<<stop<<" "<<local<<" pending "<<pending.size()<<" t "'''
assert s.count(a)==1;s=s.replace(a,b)
Path('shard-resume.cpp').write_text(s)
