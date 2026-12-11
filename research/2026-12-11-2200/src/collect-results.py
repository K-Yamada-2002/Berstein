from pathlib import Path
import json
B=Path('charts');R=Path('local-receipts'); D=Path('deliver/receipts')
def read(p,default=''):
 return p.read_text().strip() if p.is_file() else default
def rows(p):
 return list(map(json.loads,p.read_text().splitlines())) if p.is_file() and p.stat().st_size else []
def sel(q):return {k:v for k,v in q.items()if k!='seconds'}
cases=[('edge-context','resume22',''),('edge-alternate','resume22','.stage1'),
  ('edge-alternate','resume22','.shared-failed'),('edge-alternate','resume22',''),
  ('q-and','scope',''),('q-majority','scope',''),('q-or','scope',''),('rare-predecessor','scope',''),('rare-predecessor','resume22','')]
out=[]
for n,l,tag in cases:
 root=B/n
 def p(s):return root/(l+s+tag)
 j=rows(p('.jsonl')); status=read(p('.exit'),None)
 end=[x for x in j if 'reachable' in x]
 if not j and status is None:continue
 out.append(dict(chart=n,stage=l+tag,exit=status,tail=[sel(x)for x in j[-3:]],
  reach=end[-1] if end else None,time=read(p('.time')).splitlines()[-1:],start=read(p('.start.utc')),
  end=read(p('.end.utc'))))
f=dict(scopes=out,first_alternate_stock=rows(B/'edge-alternate/first-loss.stock.jsonl')[-1:],
 alt_single_restoration=rows(B/'edge-alternate/first-loss.restore-one.jsonl')[-1:],
 alt_wide=rows(B/'edge-alternate/first-loss.widened.jsonl')[-1:],
 alt_depth=rows(B/'edge-alternate/first-loss.matched-deeper.jsonl')[-1:],
 cutoff=Path('deliver/receipt-utc.txt').read_text().strip())
(D/'run-status.json').write_text(json.dumps(f,indent=2)+'\n')
