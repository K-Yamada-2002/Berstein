"""Instrument the pinned numeric verifier for a tiny stratified replay.
Run from the numeric working directory: python3 ../triage-next.py verify.cpp [--wide].
Only chains that pass the underlying C++ checks are written out. Diagnostic
candidate selection only; no Lean claims or changes to acceptance.
"""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
s=s[:s.index("int main(int argc,char **argv)")]
anchor='        return span_mask(a,b);'
assert s.count(anchor)==1
s=s.replace(anchor,r'''
        bool spine=false, common=false;
        for (auto h : path) {
            Pair p=c.data.pairs[h.pair_id];
            auto x=left.transitions[p.left], y=right.transitions[p.right];
            spine |= p.spine;
            common |= x.constant && x.constant==y.constant && p.left && p.right;
        }
        cout << g << ' ' << k << ' ' << start << ' ' << stop << ' ' << a << ' ' << b
             << ' ' << path.size() << ' ' << spine << ' ' << common << '\n';
'''+anchor)
print(s)
if '--wide' in sys.argv[2:]:
    print(r'''int main(int argc,char **argv) {
    require(argc==4,"graph powers mask");
    Chart c(argv[1],argv[2],argv[3]); require(c.parts==4,"quarter pieces");
    int nonzero=0, report=0;
    for(int x=0;x<c.n*c.n;x++){
        int g=(x*127+58)%(c.n*c.n);
        vector<int> ks;
        for(int k=-c.width;k<0;k+=7) if(c.row(g,k))ks.push_back(k);
        if(ks.empty())continue;
        if(nonzero++==96)break;
        auto offers=menu(c,g);
        for(int k:ks){
            Mask want=c.row(g,k);
            Mask rest=want & ~cover(Box(c,g,k,0,c.parts),offers,want);
            for(int i=0;rest && i<c.parts;i++){
                Box box(c,g,k,i,i+1);
                Mask miss=rest & ~cover(box,offers,rest);
                for(;miss;miss&=miss-1)
                    require(retry(box,offers,__builtin_ctzll(miss)),"uncovered stratified row");
            }
        }
    }
}
''')
else:
    print(r'''
int main(int argc,char **argv) {
    require(argc==4,"graph powers mask");
    Chart c(argv[1],argv[2],argv[3]); require(c.parts==4,"quarter pieces");
    for(auto root : vector<pair<int,int>>{{0,-102},{58,-2},{1371,-64},{1125,-89}}) {
        auto [g,base]=root;
        auto offers=menu(c,g);
        for(int k=base-2;k<=base+2 && k<0;k++){
            Mask want=c.row(g,k);
            if(!want)continue;
            Mask rest=want & ~cover(Box(c,g,k,0,c.parts),offers,want);
            for(int i=0;rest && i<c.parts;i++){
                Box box(c,g,k,i,i+1);
                Mask miss=rest & ~cover(box,offers,rest);
                for(;miss;miss&=miss-1)
                    require(retry(box,offers,__builtin_ctzll(miss)),"uncovered stratified row");
            }
        }
    }
}
''')
