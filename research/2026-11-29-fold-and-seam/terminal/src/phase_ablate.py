from pathlib import Path
import sys
p,q=map(Path,sys.argv[1:]);s=p.read_text()
i=s.index(' vector<int> history;')
s=s[:i]+''' if(const char *v=getenv("V1_CELL_ONLY")){
    assert(round_limit==1&&!verification_only);
    int g=stoi(v),k=stoi(getenv("V1_CELL_BIN"));
    assert(0<=g&&g<S*S&&L<=k&&k<=H);
    work={g*B+k-L};sampled=true;
 }
 const bool no_cap=getenv("V1_FULL_FRONT")!=nullptr;
 const bool no_skip=getenv("V1_FULL_NEIGHBORS")!=nullptr;
'''+s[i:]
s=s.replace('if(vertices[c.front[0]].mh+1e-12L<v.ml)continue;', 'if(!no_skip&&vertices[c.front[0]].mh+1e-12L<v.ml)continue;')
s=s.replace('if(current.front.size()>8)current.front.resize(8);','if(!no_cap&&current.front.size()>8)current.front.resize(8);')
Path(q).write_text(s)
