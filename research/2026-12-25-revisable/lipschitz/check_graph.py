"""Verify the nine-word right language by synchronizing it with order/x2."""
from pathlib import Path
from collections import deque


def verify():
    bans='121321 123121 131 21322 21323 22312 2313 3132 32312'.split()
    prefixes={w[:i] for w in bans for i in range(len(w))}
    def move(s,d):
        w=s+str(d)
        if any(w.endswith(b) for b in bans):
            return None
        return max((p for p in prefixes if w.endswith(p)), key=len)
    live=set(prefixes)
    while True:
        new={w for w in live if any(move(w,d) in live for d in (1,2,3))}
        if live==new:
            break
        live=new
    table=Path(__file__).resolve().parents[1]/'order'/'x2'
    lines=table.read_text().splitlines()
    assert lines[0].split()==['17','17'] and len(lines)==18
    out=[]
    for i,line in enumerate(lines[1:]):
        v=line.split()
        assert int(v[0])==i
        out.append(list(map(int,v[2:5])))
    o=next(p for p in live if move(p,2)==p)
    assert out[12][1]==12
    todo=deque([(o,12)])
    visited=set()
    while todo:
        s,i=todo.popleft()
        if (s,i) in visited:
            continue
        visited.add((s,i))
        for d,j in enumerate(out[i],1):
            v=move(s,d)
            assert (v in live)==(j>=0)
            if j>=0:
                todo.append((v,j))
    assert {i for _,i in visited}==set(range(17))
    print('suffix origin',o,'table origin',12,'reachable pairs',len(visited))


if __name__=='__main__':
    verify()
