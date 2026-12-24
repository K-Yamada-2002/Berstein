"""Replace equal shape cuts by ordered state-specific dyadic knots. Every
ordinary integer CF projection and width-ratio check is unchanged. Requires
separate rooted-past support audit for skipped shape cells."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
needle='Int shape(const Side& s, int i) {\n    return s.shape.lo + (s.shape.hi-s.shape.lo)*i/S;\n}'
assert s.count(needle)==1
s=s.replace(needle,'''vector<vector<Int>> knots;
vector<vector<int>> shape_support;
int parts(int i){return knots.empty()?S:int(knots[i].size())-1;}
Int shape(const Side& s, int i) {
    if(knots.empty())return s.shape.lo + (s.shape.hi-s.shape.lo)*i/S;
    int id=int(&s-sides.data());check(0<=id&&id<N&&0<=i&&i<int(knots[id].size()),"atlas knot index");return knots[id][i];
}
void load_atlas(const char*path){
 ifstream in(path);int n;in>>n;check(in&&n==N,"atlas states");knots.resize(N);shape_support.resize(N);
 for(int i=0;i<N;i++){
  int k;in>>k;check(in&&2<=k&&k<=513,"atlas knot count");knots[i].resize(k);Int last=-1;
  for(Int& x:knots[i]){in>>x;check(in&&last<x&&0<=x&&x<=Q,"atlas ordered knots");last=x;}
  check(knots[i].front()==sides[i].shape.lo&&knots[i].back()==sides[i].shape.hi,"atlas hull endpoints");
  string b;in>>b;check(in&&int(b.size())==k-1,"atlas bits");shape_support[i].assign(k,0);
  for(int j=0;j<k-1;j++){check(b[j]=='0'||b[j]=='1',"atlas bit");shape_support[i][j+1]=shape_support[i][j]+(b[j]=='1');}
  check(shape_support[i].back()>0,"atlas empty state");
 }
 check((in>>ws).eof(),"atlas trailing data");
}
bool supported(int i,int a,int b){return shape_support.empty()||shape_support[i][b]>shape_support[i][a];}
Int skipped=0;''')
s=s.replace('x.segments.reserve(S+1);','x.segments.reserve(parts(i)+1);').replace('for (int j=0;j<=S;j++)','for (int j=0;j<=parts(i);j++)')
needle='bool proof(int level) {\n        calls++;';assert s.count(needle)==1;s=s.replace(needle,'bool proof(int level) {\n        if(!supported(i,box.x.a,box.x.b)||!supported(j,box.y.a,box.y.b)){skipped++;return true;}\n        calls++;')
s=s.replace('check(argc==5 || argc==6,"usage: verify chart rows shape_parts max_digits [ratio_slots]");','check(argc==5,"usage: verify-atlas chart rows atlas max_digits");').replace('if (argc==6) F=stoi(argv[5]);','').replace('S=stoi(argv[3]); depth=stoi(argv[4]);','S=1; depth=stoi(argv[4]);').replace('load(argv[1],argv[2]);\n    tree.resize(N);','load(argv[1],argv[2]);\n    load_atlas(argv[3]);\n    tree.resize(N);').replace('{{0,S},{0,S},{start*(T/F),k*(T/F)}}','{{0,parts(g/2/N)},{0,parts((g/2)%N)},{start*(T/F),k*(T/F)}}')
Path(sys.argv[2]).write_text(s)
