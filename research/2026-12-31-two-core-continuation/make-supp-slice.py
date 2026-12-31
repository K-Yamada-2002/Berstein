"""One exact frozen stage/slice of pair supplement. The full active input
is used to construct open_flags; the selected disjoint slice changes only
which targets are tested. All successes use only prior-stage responses.
"""
from pathlib import Path
from hashlib import sha256
s=Path('pair-supplement.cpp').read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,a;s=s.replace(a,b)
rep('    int first=0,last=int(passes.size());','''    check(getenv("PAIR_STAGE")&&getenv("PAIR_SLICE_LO")&&getenv("PAIR_SLICE_HI"),"slice config");
    int first=stoi(getenv("PAIR_STAGE")),last=first+1;
    int lo=stoi(getenv("PAIR_SLICE_LO")),hi=stoi(getenv("PAIR_SLICE_HI"));
    check(0<=first&&last<=int(passes.size())&&0<=lo&&lo<hi&&hi<=int(remaining.size()),"slice bounds");
    cerr<<"slice "<<first<<" "<<lo<<" "<<hi<<" "<<remaining.size()<<"\\n";
''')
rep('        for(auto& u:remaining) {\n            enhanced=u.variant;','''        for(int k=lo;k<hi;++k) {
            auto& u=remaining.at(k);
            check(u.line==k+1&&u.variant==0,"pair job order");
            enhanced=u.variant;''')
rep('    check(remaining.empty(),"unresolved restarts");','    cerr<<"slice complete\\n";')
# counter "tested" reflects executed slice only; full active size unchanged
p=Path('pair-supp-slice.cpp');p.write_text(s);print(sha256(p.read_bytes()).hexdigest(),p)
