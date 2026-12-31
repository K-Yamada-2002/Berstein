#!/usr/bin/env python3
from aggregate31 import *
import sys
rank=int(sys.argv[1]); name=f'rank{rank:02d}'
src=ids(name+'.ids')
active=P(f'r{rank}safe')
checked=set(); clear=set(); bank=set(); repair=set(); batches=[]
fixed,rep=repair_receipts(name+'-repair-*.lean.log')
for f in sorted(active.glob(name+'-*.safe.json')):
    j=read(f); b=f.name.removesuffix('.safe.json')
    assert j['rank']==rank
    g=receipt(b+'.receipt.json')
    assert g['rank']==rank and g['source_sha256']==sha(name+'.ids')
    assert sha(b+'.receipt.json')==j['geometry_receipt_sha256']
    assert sha(b+'.trace.zst')==j['trace_sha256']
    ii=ids(b+'.ids');assert ii==src[j['start']:j['end']]
    sets=[set(ids(active/(b+'.'+k+'.ids'))) for k in ['clear','bank','repair']]
    for k in ['clear','bank']:
        p=active/(b+'.'+k)
        if not ids(str(p)+'.ids'):
            assert k not in j['receipt'];continue
        assert sha(str(p)+'.ids')==j['receipt'][k]['id_sha256']
        assert sha(str(p)+'.lean.log')==j['receipt'][k]['log_sha256']
    assert disjoint(*sets) and set(ii)==set.union(*sets)
    assert not checked.intersection(ii)
    checked.update(ii);clear.update(sets[0]);bank.update(sets[1]);repair.update(sets[2])
    batches.append(dict(start=j['start'],end=j['end'],geometry_sha256=sha(b+'.receipt.json'),safe_sha256=sha(f),counts=j['counts']))
assert disjoint(clear,bank,repair)
assert checked==clear|bank|repair
accepted=clear|bank|(repair&fixed)
assert fixed<=repair
data=dict(source_total=len(src),source_sha256=sha(name+'.ids'),geometry=len(checked),selected_safe=len(accepted),clear=len(clear),bank=len(bank),repairs=len(repair&fixed),unresolved=sorted(repair-fixed),batches=sorted(batches,key=lambda x:x['start']),repair_receipts=rep)
P(f'aggregate-rank{rank:02d}-31.json').write_text(json.dumps(data,indent=2)+'\n')
print({k:v for k,v in data.items() if k not in ('batches','repair_receipts','unresolved')}|{'unresolved':len(data['unresolved'])})
