"""Independent literal scan for pair occurrence inside each old monitored rule."""
import sys,json
from pathlib import Path
root=Path('../reserved/research').resolve();sys.path.insert(0,str(root/'2026-12-28-run'))
from marks import RULES
chart=Path('../rescache/state/chart').read_text().splitlines();adj=[tuple(map(int,l.split()[:3])) for l in chart[1:35]]
pair=[(17,'11312112'),(21,'21311231')];records=[]
for n,(sources,trigger,core,post) in enumerate(RULES):
    word=trigger+core+post;hits=[]
    for source in sources:
        state=source;found=[]
        for k,d in enumerate(word):
            for j,(s,w) in enumerate(pair):
                if state==s and word[k:k+len(w)]==w:found.append((j,k))
            state=adj[state][int(d)-1];assert state>=0
        assert found
        hits.append([source,found])
    records.append(dict(old_rule=n,old_word=word,hits=hits))
print(json.dumps(records,indent=2))
