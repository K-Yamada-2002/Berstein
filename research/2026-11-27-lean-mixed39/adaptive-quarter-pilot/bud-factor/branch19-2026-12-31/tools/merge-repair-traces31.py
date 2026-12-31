from pathlib import Path
import sys
out=sys.argv[1];files=sys.argv[2:];traces={}
for b in files:
    s=Path(b+'.trace').read_text().splitlines(keepends=True)
    rs={}
    for l in s:
        if l.startswith('R '):
            i=int(l.split()[1]);assert i not in rs
            rs[i]=[]
        rs[i].append(l)
    assert set(rs)<=set(map(int,Path(b+'.ids').read_text().split()))
    assert not set(rs)&set(traces)
    traces.update(rs)
ids=sorted(traces)
Path(out+'.success.ids').write_text(''.join(f'{i}\n' for i in ids))
Path(out+'.trace').write_text(''.join(''.join(traces[i])for i in ids))
print('merged',len(ids),files)
