"""Generate independent exact width verifier with only the reachable-shape
premise, preserving the original integer successor geometry."""
import sys
from pathlib import Path
s=Path(sys.argv[1]).read_text()
needle='Int calls=0, tested=0, offered=0, peak=0;'
insert=r'''
// Only use this mask with a separately audited rooted shape-support lemma.
vector<vector<int>> supported;
void load_support(const char*path){
 ifstream in(path);int n,k;in>>n>>k;check(in&&n==N&&k==S,"shape support dimensions");
 supported.assign(N,vector<int>(S+1));
 for(int i=0;i<N;i++){string bits;in>>bits;check(in&&int(bits.size())==S,"shape support row");for(int j=0;j<S;j++){check(bits[j]=='0'||bits[j]=='1',"shape support digit");supported[i][j+1]=supported[i][j]+(bits[j]=='1');}check(supported[i][S]>0,"empty support state");}
 check((in>>ws).eof(),"shape support trailing data");
}
bool allowed(int i,int a,int b){return supported.empty()||supported[i][b]>supported[i][a];}
Int skipped=0;
'''
assert s.count(needle)==1;s=s.replace(needle,needle+insert)
needle='bool proof(int level) {\n        calls++;';assert s.count(needle)==1;s=s.replace(needle,'bool proof(int level) {\n        if(!allowed(i,box.x.a,box.x.b)||!allowed(j,box.y.a,box.y.b)){skipped++;return true;}\n        calls++;')
# Original CLI: exactly same checker; support is an explicit extra argument.
s=s.replace('check(argc==5 || argc==6,"usage: verify chart rows shape_parts max_digits [ratio_slots]");','check(argc==6,"usage: conditional chart rows shape_parts max_digits shape_support");').replace('if (argc==6) F=stoi(argv[5]);','').replace('load(argv[1],argv[2]);\n    tree.resize(N);','load(argv[1],argv[2]);\n    load_support(argv[5]);\n    tree.resize(N);')
s=s.replace('<<",\\\"failures\\\":"<<failed', '<<",\\\"unsupported_boxes_skipped\\\":"<<skipped<<",\\\"failures\\\":"<<failed')
Path(sys.argv[2]).write_text(s)
