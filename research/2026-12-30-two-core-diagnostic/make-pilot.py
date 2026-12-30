from pathlib import Path
s=Path('../reserved/research/2026-12-28-escape/check.cpp').read_text()
def rep(a,b):
    global s
    assert s.count(a)==1,a;s=s.replace(a,b)
rep('int start;\n    string core, post;', 'int start;\n    char trigger;\n    string core, post;')
rep("if(w[k]=='2' && sides[t].next[1]==17) {", "if(w[k]=='1'||w[k]=='2') {")
rep('if(!rules[j].activated || !possible(rules[j],t))continue;', 'if(!rules[j].activated || !possible(rules[j],t) || w[k]!=rules[j].trigger)continue;')
rep('const Row& escape_row(int id,int bin,const Axis& x,const Axis& y) {', '''// Complete activated core inside a single long replacement move is forbidden.
// The old policy uses at most 8 total digits and cannot contain the 9-digit pattern.
bool safe_word(int t,const string& w) {
    for(size_t k=0;k<w.size();++k) {
        for(const auto &r:rules) if(w[k]==r.trigger && possible(r,t) &&
            w.compare(k+1,r.core.size(),r.core)==0) return false;
        t=sides[t].next[w[k]-'1'];
    }
    return true;
}
const Row& escape_row(int id,int bin,const Axis& x,const Axis& y) {''')
rep('static const Row blank;\n    if(x.length+y.length>8', 'static const Row blank;\n    if(!safe_word(isrc,word[isrc][u])||!safe_word(jsrc,word[jsrc][v])) return blank;\n    if(x.length+y.length>8')
rep('(start=="-" || start=="2")','(start=="1" || start=="2")')
rep('r.activated=start=="2";','r.activated=true; r.trigger=start[0];')
rep('r.start=17;\n            for(int t:r.source)check(sides[t].next[1]==17,"activation state");','r.start=(start=="2"?17:21);\n            for(int t:r.source)check(sides[t].next[r.trigger-\'1\']==r.start,"activation state");')
rep('check(10<=r.core.size()&&r.core.size()<=18,"core length");','check(r.core.size()==8&&r.post.empty(),"two eight-digit cores");')
rep('check(argc==5,"usage: check chart rows bres lowres < plan");','check(argc==7,"usage: check chart rows bres lowres lo hi < plan");\n    int LO=stoi(argv[5]),HI=stoi(argv[6]);check(0<=LO&&LO<HI&&HI<=2*42*42*419,"row range");')
rep('int refused=0,walked=0;', 'int refused=0,walked=0,selected=0;')
rep('if(replace_flag(f)) continue;\n        pending', 'if(f.id<LO||f.id>=HI) continue;\n        ++selected;\n        if(replace_flag(f)) continue;\n        pending')
rep('cout<<"{\\\"flags\\\":"<<count', 'cout<<"{\\\"selected\\\":"<<selected<<",\\\"flags\\\":"<<count')
Path('pair-pilot.cpp').write_text(s)
