from pathlib import Path
import json
def parse(p):
    return [json.loads(s) for s in p.read_text().splitlines() if s.startswith('{')]
names=['edge-context','edge-long','mid-r13','short-deep','short-mid-cap']
results={}
for l in names:
    D=Path('charts',l); r={}
    for name in ['entry-5.audit.json','deep-entry.audit.json','entry.audit.json','transfer.json','fail-overlap.json','final-entry.audit.json','final-stock.json']:
        f=D/name
        if f.exists() and f.stat().st_size:
            r[name]=json.loads(f.read_text())
    for name in ('changed0','stock'):
        p=D/(name+'.receipt.json')
        if p.exists() and p.stat().st_size:
            a=json.loads(p.read_text())
            r[name+'.receipt']={k:v for k,v in a.items() if k!='fail'}|{'failed_rows':len(a['fail'])}
    for name in ('scope','resume','long-resume'):
        p=D/(name+'.jsonl')
        if not p.exists():continue
        z=parse(p)
        last={}; counts={}; 
        for v in z:
            if 'cells'in v:counts=v
            else:last.update(v)
        e=D/(name+'.exit')
        r[name]={'counts':counts,'extra':last,'exit':int(e.read_text()) if e.exists() else None}
        p=D/(name+'.time')
        if p.exists() and p.stat().st_size:r[name]['timing']=p.read_text().splitlines()[-1]
    results[l]=r
print(json.dumps(results,indent=2))
