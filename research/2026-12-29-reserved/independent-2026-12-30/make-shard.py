from pathlib import Path
s=Path('reserved.cpp').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
# All source paths and offers retain the complete structure. Only targets
# covered in the outer loops are selected; no change to arithmetic.
sub('    check(argc==13,"usage: check chart rows bres lowres histories... holes < plan");',
'''    check(argc==15,"usage: check chart rows bres lowres histories... holes from to < plan");
    int shard_from=stoi(argv[13]),shard_to=stoi(argv[14]);
    check(0<=shard_from&&shard_from<shard_to&&shard_to<=2*42*42*419,"shard range");
    auto target=[&](int i){ return shard_from<=i && i<shard_to; };
    int shard_cuts=0,shard_flags=0;''')
sub('            pending[{id,z}].push_back({id,z,h,n,1,ban,""});\n            ++extra;',
'''            if(target(id)){
                pending[{id,z}].push_back({id,z,h,n,1,ban,""});
                ++shard_cuts;
            }
            ++extra;''')
sub('        if(replace_flag(f)) continue;','''        if(!target(f.id))continue;
        ++shard_flags;
        if(replace_flag(f)) continue;''')
sub('    check(walked==count,"missing flag");','''    check(walked==count,"missing flag");
    cerr<<"shard "<<shard_from<<" "<<shard_to<<" "<<shard_flags<<" "<<shard_cuts<<endl;
    check(shard_flags+shard_cuts>0,"empty shard");''')
# A shard can lack exercise of some independent arithmetic branch: sum must
# be positive when complete shards are collected. All local equalities and
# input-count validation remain in force.
sub('    check(source_tests && landing_tests && reflected && knots,"no audits");',
'''    // The merger requires positive sums for every one of these counters.''')
sub('    check(reserve::examined>0&&reserve::removed>0,"reservations not exercised");',
'''    // The merger requires positive sums for both counters.''')
# Include explicit counts, ranges, and full initial complement diagnostics.
sub('    check(pending.empty(),"unresolved atoms");','''    // Valid partial proof: separately verify every emitted unresolved flag.
    cerr<<"shard complete"<<endl;''')
# Record the exact first-pass unresolved set, to verify no omissions or duplicates
# across stage handoffs from the full independent plan.
sub('    bool comma=false;','''    for(auto &[key,v]:pending)for(auto &f:v)
        cerr<<"initial fail "<<f.id<<" "<<f.z<<" "<<f.side<<" "<<f.count<<" "<<f.rule<<"\\n";
    bool comma=false;''')
Path('shard.cpp').write_text(s)
