"""Use existing proved arbitrary dyadic knots + rooted past support in
run-compressed discovery. Original projection/capture arithmetic unchanged.
Do not restore a checkpoint formed with a different support atlas."""
from pathlib import Path
import sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
s=(src/'partial_reroute_verify.cpp').read_text()
p='Int shape(const Side& s, int i) {\n    return s.shape.lo + (s.shape.hi-s.shape.lo)*i/S;\n}'
assert s.count(p)==1
s=s.replace(p,'''vector<vector<Int>> knots;
int parts(int i){return knots.empty()?S:int(knots[i].size())-1;}
Int shape(const Side& s,int j){
 if(knots.empty())return s.shape.lo+(s.shape.hi-s.shape.lo)*j/S;
 int i=int(&s-sides.data());check(0<=i&&i<N&&0<=j&&j<int(knots[i].size()),"atlas knot index");return knots[i][j];
}''')
s=s.replace('x.segments.reserve(S+1);','x.segments.reserve(parts(i)+1);').replace('for (int j=0;j<=S;j++)','for (int j=0;j<=parts(i);j++)')
p='vector<vector<int>> shape_support;\n'
assert s.count(p)==1
s=s.replace(p,p+'''void load_atlas(const char*path) {
 ifstream in(path);int n;in>>n;check(in&&n==N,"atlas states");
 knots.resize(N);shape_support.resize(N);
 for(int i=0;i<N;i++){
  int k;in>>k;check(in&&2<=k&&k<=513,"atlas knot count");
  knots[i].resize(k);Int last=-1;
  for(Int& x:knots[i]){in>>x;check(in&&last<x&&0<=x&&x<=Q,"atlas ordered knots");last=x;}
  check(knots[i].front()==sides[i].shape.lo&&knots[i].back()==sides[i].shape.hi,"atlas hull endpoints");
  string b;in>>b;check(in&&int(b.size())==k-1,"atlas bits");
  shape_support[i].assign(k,0);
  for(int j=0;j<k-1;j++){check(b[j]=='0'||b[j]=='1',"atlas bit");shape_support[i][j+1]=shape_support[i][j]+(b[j]=='1');}
  check(shape_support[i].back()>0,"atlas empty support");
 }
 check((in>>ws).eof(),"atlas trailing data");
}
''')
p='const char* path=getenv("WAVE_SHAPE_MASK");'
assert s.count(p)==1;s=s.replace(p,'''const char* path=getenv("WAVE_SHAPE_MASK");
    if(const char* a=getenv("WAVE_SHAPE_ATLAS")){
      check(!path,"atlas and uniform support both supplied");load_atlas(a);return;
    }''')
s=s.replace('{{0,S},{0,S},{start*(T/F),k*(T/F)}}','{{0,parts(g/2/N)},{0,parts((g/2)%N)},{start*(T/F),k*(T/F)}}')
(out/'partial_reroute_verify.cpp').write_text(s)
s=(src/'sparse-focus.cpp').read_text()
s=s.replace('{{0,S},{0,S},{k*T,(k+1)*T}}','{{0,parts(g/2/N)},{0,parts((g/2)%N)},{k*T,(k+1)*T}}')
# Nonuniform checkpoint magic differs from uniform; atlas path recording is
# external exact receipt. A versioned new support needs a fresh checkpoint.
s=s.replace('0x48475a31','0x48324131') # H2A1; never mix with uniform HGZ1
(out/'sparse-focus.cpp').write_text(s);(out/'run-mask.hpp').write_bytes((src/'run-mask.hpp').read_bytes())
