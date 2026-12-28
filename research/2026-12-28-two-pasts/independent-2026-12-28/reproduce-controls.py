"""Generate two deliberately invalid source copies for the semantic audit."""
from pathlib import Path
import sys
source=Path(sys.argv[1]).read_text()
target=Path(sys.argv[2]);target.mkdir(exist_ok=True)
for name,a,b in [
 ("missing-budget","for(int j=1;j<=len;j++)l[j]=min<int>(l[j],h);","/* deliberately omitted weak suffix budget update */"),
 ("missing-activation","if(w[k]=='2' && sides[t].next[1]==17)","if(false && w[k]=='2' && sides[t].next[1]==17)"),
]:
 assert source.count(a)==1
 folder=target/name;folder.mkdir(exist_ok=True)
 (folder/"main.cpp").write_text(source.replace(a,b))
