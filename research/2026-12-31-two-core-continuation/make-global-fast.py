"""Full-active-set exact same-stage slices with positive prior responses.
Uses pair-specific finite-past verifier, compact exact storage and base
shape pruning. Unlike the no-reuse variant, the full active file must be
the exact union of *all* prior unproved flags, not just this slice.
"""
from pathlib import Path
from hashlib import sha256
s=Path('pair-supp-fast.cpp').read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,a;s=s.replace(a,b)
rep('      if(false && !q.need.empty()){\n          int prev=depth;depth=8;reuse_old=true;','      if(!q.need.empty()){\n          int prev=depth;depth=8;reuse_old=true;')
rep('    int first=getenv("PAIR_FIRST_STAGE")?stoi(getenv("PAIR_FIRST_STAGE")):0,last=int(passes.size());\n    check(0<=first&&first<last,"first stage");cerr<<"starting stage "<<first<<"\\n";', '''    check(getenv("PAIR_STAGE")&&getenv("PAIR_SLICE_LO")&&getenv("PAIR_SLICE_HI"),"slice config");
    int first=stoi(getenv("PAIR_STAGE")),last=first+1;
    int lo=stoi(getenv("PAIR_SLICE_LO")),hi=stoi(getenv("PAIR_SLICE_HI"));
    check(0<=first&&last<=int(passes.size())&&0<=lo&&lo<hi&&hi<=int(remaining.size()),"slice bounds");
    cerr<<"slice "<<first<<" "<<lo<<" "<<hi<<" "<<remaining.size()<<"\\n";''')
rep('        for(auto& u:remaining) {\n            if(offers.size()', '''        for(int k=lo;k<hi;++k) {
            auto& u=remaining.at(k);check(u.line==k+1&&u.variant==0,"pair job order");
            if(offers.size()''')
rep('    check(remaining.empty(),"unresolved restarts");','    cerr<<"slice complete\\n";')
p=Path('pair-global-fast.cpp');p.write_text(s);print(sha256(p.read_bytes()).hexdigest(),p)
