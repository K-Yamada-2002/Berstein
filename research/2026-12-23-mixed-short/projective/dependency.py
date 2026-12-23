"""Reachable exact subtable extraction; no claim when any dependency fails."""
from collections import deque
from pathlib import Path
import json,sys,time
from certify import Graph,Table,prove
def main():
    G=Graph(sys.argv[1]);T=Table(sys.argv[2],G)
    root=tuple(map(int,sys.argv[3].split(':')))
    out=Path(sys.argv[4]);cap=int(sys.argv[5]);seconds=int(sys.argv[6])
    Q=deque([root]);seen={root};done={};start=time.monotonic()
    import hashlib
    digest=hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest()
    graphdigest=hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()
    checkpoint=out.with_suffix('.checkpoint.json')
    if checkpoint.exists():
        data=json.loads(checkpoint.read_text())
        assert tuple(data['root'])==root and data['mask']==digest and data['graph']==graphdigest
        Q=deque(map(tuple,data['queue']));seen=set(map(tuple,data['seen']))
        done={tuple(k):n for k,n in data['done']}
    def save():
        checkpoint.write_text(json.dumps({'root':root,'mask':digest,'graph':graphdigest,
                                  'queue':list(Q),'seen':sorted(seen),'done':list(done.items())}))
    while Q:
        if len(done)>=cap or time.monotonic()-start>=seconds:
            save();print('cap',len(done),'queued',len(Q));return 2
        key=Q.popleft();dep=set()
        ok,tested,missing=prove(G,T,key,collect=dep)
        if not ok:
            print('first failure',key,tested,missing,'after',len(done),'queued',len(Q),flush=True)
            out.with_suffix('.fail.json').write_text(json.dumps({'root':root,'failed':key,'checked':len(done),'queue':len(Q)},indent=2))
            return 2
        done[key]=len(dep)
        for k in sorted(dep):
            assert T.data[T.idx(*k)]
            if k not in seen:seen.add(k);Q.append(k)
        if len(done)%100==0:
            save()
            print('checked',len(done),'queued',len(Q),'elapsed',round(time.monotonic()-start,3),flush=True)
            out.with_suffix('.partial.json').write_text(json.dumps({'root':root,'checked':len(done),'queued':len(Q)},indent=2))
    # Every referenced box from every visited box was accepted; the set is closed.
    with out.open('w') as f:
        json.dump({'root':root,'rows':sorted(seen),'checked':len(done)},f,indent=2)
    print('closed',len(done),round(time.monotonic()-start,3))
    return 0
if __name__=='__main__':raise SystemExit(main())
