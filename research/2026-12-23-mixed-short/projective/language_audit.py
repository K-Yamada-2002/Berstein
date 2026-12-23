"""Independent check: the ordinary projective graph has exactly the raw
bi-extendable suffix follower languages, and the designated all-2 hub agrees."""
import sys,json
from pathlib import Path
from certify import Graph
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from independent import raw,A,B

def compare(G,bans,indices,hub):
    if bans:
        raw_graph=raw(bans);raw_hub='2'*(max(map(len,bans))-1)
    else:
        raw_graph={'':{d:'' for d in '123'}};raw_hub=''
    R=list(raw_graph);rd={w:i for i,w in enumerate(R)};n=len(R)
    partial={j for i in indices for j in G.parts[i] if j>=0}
    ordinary=sorted(set(indices)-partial);jd={j:n+i for i,j in enumerate(ordinary)}
    assert hub in jd
    ed=[tuple(rd[raw_graph[w][d]] if d in raw_graph[w] else -1 for d in '123') for w in R]
    for i in ordinary:
        assert all(j<0 or j in jd for j in G.rows[i])
        ed.append(tuple(jd[j] if j>=0 else -1 for j in G.rows[i]))
    labels=[0]*len(ed)
    for k in range(len(ed)+1):
        mp={};new=[mp.setdefault(tuple(-1 if j<0 else labels[j] for j in row),len(mp)) for row in ed]
        if new==labels:break
        labels=new
    else:raise RuntimeError('partition did not stabilize')
    assert set(labels[:n])==set(labels[n:])
    assert labels[rd[raw_hub]]==labels[jd[hub]]
    return {'raw':n,'ordinary':len(ordinary),'partial':len(partial),'language_classes':len(set(labels)),'rounds':k+1}

if __name__=='__main__':
    G=Graph(sys.argv[1]);name=sys.argv[2]
    if name=='AB':
        out={'A':compare(G,A,range(G.split),G.hi),'B':compare(G,B,range(G.split,G.N),G.hj)}
    else:
        here=Path(__file__).resolve().parent
        bans={'full':[],'petal':['1313','3131','21312'],'mix1317':json.loads((here/'mix1317-bans.json').read_text())}[name]
        # petal language is not reversal-symmetric? 21312 is a palindrome and 1313/3131 reverse.
        out={name:compare(G,bans,range(G.N),G.hi)}
    print(json.dumps(out,indent=2))
