"""Instrument the already-checked derivative-free verifier, without altering
acceptance. Print only positively useful donors and closed bisection boxes."""
import sys
from pathlib import Path
s=Path(sys.argv[1]).read_text()
def replace(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
replace('    int partial=-1, second=-1;\n};\nvector<vector<Axis>> tree;',
'''    int partial=-1, second=-1;
    string word;
};
vector<vector<Axis>> tree;''')
replace('{f.b,f.a+k*f.b,f.d,f.c+k*f.d},low,high,{}});',
'''{f.b,f.a+k*f.b,f.d,f.c+k*f.d},low,high,{}});
            nodes.back().word=nodes[u].word+char('0'+k);''')
replace('            erase_part(need,l,h);\n            offered++;',
'''            bool useful=any_of(need.begin(),need.end(),[&](Range p){
                return max(p.lo,l)<min(p.hi,h);
            });
            if(useful) {
                cout<<"D "<<(x.word.empty()?"-":x.word)<<" "<<(y.word.empty()?"-":y.word)
                    <<" "<<x.state<<" "<<y.state<<" "<<first<<" "<<last
                    <<" "<<a<<" "<<b<<" "<<l<<" "<<h<<"\\n";
            }
            erase_part(need,l,h);
            offered++;''')
replace('        low=cut(box.k.a); high=cut(box.k.b);\n        visit(0,0);\n        if (need.empty()) return true;',
'''        low=cut(box.k.a); high=cut(box.k.b);
        cout<<"B "<<i<<" "<<j<<" "<<sign<<" "<<box.x.a<<" "<<box.x.b
            <<" "<<box.y.a<<" "<<box.y.b<<" "<<box.k.a<<" "<<box.k.b;
        for(auto p:need) cout<<" "<<p.lo<<" "<<p.hi;
        cout<<"\\n";
        visit(0,0);
        if (need.empty()){ cout<<"E\\n"; return true; }''')
replace('        return l.proof(level+1) && r.proof(level+1);',
'''        cout<<"S\\n";
        return l.proof(level+1) && r.proof(level+1);''')
replace('        if (!q.proof(0)) {','        cout<<"R "<<id<<"\\n";\n        if (!q.proof(0)) {')
replace('    cout<<"{\\"cells\\":"','    cerr<<"{\\"cells\\":"')
print(s,end='')
