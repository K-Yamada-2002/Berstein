from pathlib import Path
import json,sys
D=[
 ('X5 sparse resume','x-long',True),
 ('Y5 projected only','y-projected-run',True),
 ('Y5 ratio plus/minus 48','bounded48-run',True),
 ('A6 short pair','a6-run',True),
 ('C6 short pair','c6-run',True),
 ('B6 direct normalized scout','b6direct-run',True),
 ('A6 hold-in-cone priority','a6-priority',True),
 ('A6 control','a6-control',True),
 ('A6 lower conditioned start','a6lower-run',True),
 ('A6 plus 313','a6short-run',True),
 ('Near 4.1 four bans','near41-run',True),
 ('Middle six bans','mid6-run',True),
 ('Middle five bans single atom','mid5single-run',False),
 ('Middle five bans balanced atom','mid5balance-run',False),
 ('Middle five bans focused children','mid5focused-run',True),
 ('Middle five bans focused micro-band','mid5micro-run',True),
 ('Middle five bans direct first descendant','mid5four-run',True)]
def row(t,d,capped):
 p=Path(d,'stream.log')
 if not p.exists():return dict(name=t,missing=True)
 S=[]
 for l in p.read_text().splitlines():
  if l[:1]!='{':continue
  try:S.append(json.loads(l))
  except ValueError:pass
 m=[r for r in S if 'cells'in r]
 s=[r for r in S if 'unset'in r]
 e=Path(d,'errors.log').read_text().splitlines()[-1:]
 if not m:return dict(name=t,rows=m,errors=e)
 r=dict(name=t,**m[-1])
 if s:r|=s[-1];r['outcome']='bounded-open-search' if s[-1]['unset'] else 'only candidate fixed mask, release verification required'
 elif not capped and e and 'root-eliminated' in e[0]:r['outcome']='required atom eliminated in fixed grammar';r['atom']=int(e[0].split()[-1])
 else:r['outcome']='not yet supplied in this receipt';r['errors']=e
 return r
o=dict(started_substantive_utc="2026-12-04T13:04:40Z",
  proof=dict(pr=49,merge='7b76e815972c9a1eca45f0bbe38c8147dcb451f1',r7_rows=2428141,w13_rows=6787597,
  r7_geometries=3844,w13_geometries=6400,rational_radius=20,integer_radius=20,range_changed=False),
  certified_left_reach='4.373476835167',new_spectral_gap=False,runs=[row(*q)for q in D])
if len(sys.argv)>1:o['finished_substantive_utc']=sys.argv[1]
print(json.dumps(o,indent=2))
