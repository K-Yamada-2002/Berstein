from pathlib import Path as P
import sys
out=sys.argv[1];args=sys.argv[2:];rows={};live=set()
# Spec base:shape:ratioFactor:full_or_live
for sp in args:
    b,S,F,mode=sp.split(':');S=int(S);F=int(F);assert 512%S==0 and 64%F==0 and mode in ('full','live')
    src=P(b+'.trace');keys=set();line=None
    for l in src.read_text().splitlines():
        if l.startswith('R '):
            rid=int(l.split()[1]);assert rid not in rows
            rows[rid]=[l];keys.add(rid)
            if mode=='live':live.add(rid)
        else:
            if l.startswith('B '):
                a=l.split()
                for i in [4,5,6,7]:a[i]=str(int(a[i])*(512//S))
                for i in [8,9]:a[i]=str(int(a[i])*(64//F))
                l=' '.join(a)
            rows[rid].append(l)
    fp=P(b+'.success.ids')
    if not fp.exists():fp=P(b+'.ids')
    assert keys<=set(map(int,fp.read_text().split()))
ids=sorted(rows)
P(out+'.trace').write_text(''.join('\n'.join(rows[i])+'\n'for i in ids))
P(out+'.success.ids').write_text(''.join(f'{i}\n'for i in ids))
P(out+'.full.ids').write_text(''.join(f'{i}\n'for i in ids if i not in live))
P(out+'.live.ids').write_text(''.join(f'{i}\n'for i in ids if i in live))
print('combined',len(ids),'full',len(ids)-len(live),'live',len(live))
