"""Recreate independent sharded exact pair monitor; only scheduling/storage changes."""
from pathlib import Path
from shutil import copyfile
src=Path('../reserved/research');dst=Path('full-tree/research')
for name in ('2026-12-25-revisable/reroute/routes.hpp','2026-12-25-revisable/reroute/replace.hpp','2026-12-20-width/verify.cpp'):
 p=dst/name;p.parent.mkdir(parents=True,exist_ok=True);copyfile(src/name,p)
p=dst/'2026-12-20-width/verify.cpp';s=p.read_text();a='struct Band { int a, b; };';assert s.count(a)==1;s=s.replace(a,'struct Band { unsigned char a,b; Band(int x,int y):a(x),b(y){check(0<=x&&x<y&&y<=208,"compact band");} };');a='max(l,a), end=min(h,b)';assert s.count(a)==1;s=s.replace(a,'max<int>(l,a), end=min<int>(h,b)')
# Reuse exact lossless packed-grid engineering verified in #191; same source generator.
other=Path('../e11/make-packed-grid.py').read_text();a=other.split("a='struct Axis {\\n';b='''",1)[1].split("'''\nassert",1)[0];assert s.count('struct Axis {\n')==1;s=s.replace('struct Axis {\n',a);assert s.count('    vector<Segment> segments;')==1;s=s.replace('    vector<Segment> segments;','    PackedGrid segments;');p.write_text(s)
s=Path('pair-pilot.cpp').read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,a;s=s.replace(a,b)
rep('    bool comma=false;','    cout<<flush;bool comma=false;')
# Evict only at top-level calls (no stored row reference or recursive duty active).
rep('int good=0, cutoff=6;', '''int good=0, cutoff=6; long long evictions=0;
void trim_memo() {
 if(offers.size()>300000 || checked.size()>300000 || names.size()>300000){offers.clear();checked.clear();names.clear();++evictions;}
}''')
rep('    int refused=0,walked=0,selected=0;', '''    int refused=0,walked=0,selected=0;
    // Optional cold resume uses an exact independently frozen residual list.
    int resume=0;set<array<int,5>> active;
    if(const char* rf=getenv("PAIR_RESUME_FILE")) {
        check(bool(getenv("PAIR_RESUME_FROM")),"resume stage missing");resume=stoi(getenv("PAIR_RESUME_FROM"));check(0<=resume&&resume<=6,"resume stage");
        ifstream f(rf);check(bool(f),"resume file");int i,z,h,a,j;
        while(f>>i>>z>>h>>a>>j)check(active.insert({i,z,h,a,j}).second,"duplicate resume record");
        check(f.eof()&&!active.empty(),"invalid resume list");
        cerr<<"resume from "<<resume<<" flags "<<active.size()<<"\\n";
    }''')
rep('        if(replace_flag(f)) continue;\n        pending', '''        if(active.empty() && !getenv("PAIR_RESUME_FILE")) {trim_memo();if(replace_flag(f)) continue;}
        else if(!active.erase({f.id,f.z,f.side,f.count,f.rule})) continue;
        cerr<<"initial fail "<<f.id<<" "<<f.z<<" "<<f.side<<" "<<f.count<<" "<<f.rule<<"\\n";
        pending''')
rep('    check(walked==count,"missing flag");','    check(walked==count&&active.empty(),"missing flag");\n    cerr<<"initial complete "<<LO<<" "<<HI<<" "<<selected<<" "<<refused<<"\\n";')
rep('    for(auto [res,limit,stop,local]:vector<array<int,4>>{','    int pass=-1;for(auto [res,limit,stop,local]:vector<array<int,4>>{')
rep('        cerr<<res<<" "<<limit','        ++pass;if(pass<resume)continue;\n        cerr<<res<<" "<<limit')
rep('            auto [i,z]=it->first;','            auto [i,z]=it->first;trim_memo();')
rep('            cout<<"]";\n            it=pending.erase(it);','            cout<<"]"<<flush;\n            it=pending.erase(it);')
# Cache evictions can invalidate the retained counter baseline; mathematical counters unaffected.
rep('checked.size()-retained','(checked.size()>=retained?checked.size()-retained:0)')
rep('    for(auto &[key,v]:pending) cerr<<"unresolved "<<key.first<<" "<<key.second<<"\\n";','    for(auto &[key,v]:pending) for(const auto& f:v) cerr<<"fail "<<f.id<<" "<<f.z<<" "<<f.side<<" "<<f.count<<" "<<f.rule<<"\\n";\n    cerr<<"pair complete "<<evictions<<" memo evictions\\n";')
p=dst/'2026-12-28-escape/pair-full.cpp';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
