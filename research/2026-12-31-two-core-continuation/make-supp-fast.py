"""Independent no-reuse variant: unconditional base-past pruning and
lossless compact storage, bounded pure memo tables, optional explicitly
skipped conservative passes. No change in graph or accepted geometry.
"""
from pathlib import Path
from hashlib import sha256
import json
s=Path('pair-supp-noreuse.cpp').read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,a;s=s.replace(a,b)
rep('struct Band { int a, b; };','struct Band { unsigned char a,b; Band(int x,int y):a(x),b(y){check(0<=x&&x<y&&y<=208,"compact band");} };')
other=Path('../e11/make-packed-grid.py').read_text();a=other.split("a='struct Axis {\\n';b='''",1)[1].split("'''\nassert",1)[0];rep('struct Axis {\n',a);rep('    vector<Segment> segments;','    PackedGrid segments;')
x=json.load(open('base-shape-masks.json'))['masks']
code=['long long empty_physical=0;','bool physical_box(int i,Param p){','check(0<=i&&i<42&&0<=p.a&&p.a<p.b&&p.b<=S,"physical box");','static const uint64_t mask[3][42]={']
for S in (16,32,64):code.append('{'+','.join(str(v)+'ULL' for v in x[str(S)]['intersection'])+'},')
code+=['};','int r=S==16?0:S==32?1:S==64?2:-1;check(r>=0,"physical mesh");','uint64_t lo=p.a==0?0:((uint64_t(1)<<p.a)-1);','uint64_t hi=p.b==64?~uint64_t(0):((uint64_t(1)<<p.b)-1);','return (mask[r][i]&(hi^lo))!=0;','}']
rep('struct Test {','\n'.join(code)+'\nstruct Test {')
rep('      ++boxes;','      ++boxes;\n      if(!physical_box(q.i,q.box.x)||!physical_box(q.j,q.box.y)){++empty_physical;return true;}')
rep('    int first=0,last=int(passes.size());','    int first=getenv("PAIR_FIRST_STAGE")?stoi(getenv("PAIR_FIRST_STAGE")):0,last=int(passes.size());\n    check(0<=first&&first<last,"first stage");cerr<<"starting stage "<<first<<"\\n";')
rep('        for(auto& u:remaining) {\n            enhanced=u.variant;','''        for(auto& u:remaining) {
            if(offers.size()>250000||checked.size()>250000||names.size()>250000||cache.size()>250000){offers.clear();checked.clear();names.clear();cache.clear();certified.clear();solved.clear();}
            enhanced=u.variant;''')
rep('    cout<<"}"<<endl;\n    check(remaining.empty(),"unresolved restarts");','    cout<<",\\\"physical_excluded\\\":"<<empty_physical;\n    cout<<"}"<<endl;\n    check(remaining.empty(),"unresolved restarts");')
p=Path('pair-supp-fast.cpp');p.write_text(s);print(sha256(p.read_bytes()).hexdigest(),p)
