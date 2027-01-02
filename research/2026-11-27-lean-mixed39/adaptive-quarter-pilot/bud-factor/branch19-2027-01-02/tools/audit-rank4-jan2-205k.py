from pathlib import Path as P
import hashlib,json,re
sha=lambda x:hashlib.file_digest(P(x).open('rb'),'sha256').hexdigest()
F=list(map(int,P('rank04.ids').read_text().splitlines()))
assert len(F)==929167 and len(set(F))==len(F)
source=sha('rank04.ids');assert source=='18d523696ef837643d1518e9072e03cf31f60065d39cc201c29d2faf77550660'
geo=[];safe=set();need=set();clear=bank=boxes=donors=0;receipts=[]
for rp in sorted(P('.').glob('rank04-*.receipt.json'),key=lambda p:int(p.name.split('-')[1])):
 r=json.loads(rp.read_text());a,b=r['start'],r['end'];base=rp.name.removesuffix('.receipt.json')
 if b>205000:continue
 assert r['rank']==4 and r['rows']==b-a and r['source_sha256']==source
 assert (not geo or a>=geo[-1][1])
 for name,h in r['sha256s'].items():assert sha(name)==h,name
 ids=list(map(int,P(base+'.ids').read_text().splitlines()));assert ids==F[a:b]
 geo.append((a,b));boxes+=r['boxes'];donors+=r['donors']
 sp=P('r4safe')/(base+'.safe.json')
 if not sp.is_file():continue
 s=json.loads(sp.read_text());assert s['geometry_receipt_sha256']==sha(rp) and s['trace_sha256']==sha(base+'.trace.zst')
 assert s['start']==a and s['end']==b and s['rank']==4
 allset=set()
 for mode in ('clear','bank','repair'):
  ip=P('r4safe')/(base+'.'+mode+'.ids');xs=list(map(int,ip.read_text().splitlines()))
  assert len(xs)==len(set(xs))==s['counts'][mode] and allset.isdisjoint(xs)
  allset.update(xs)
  if mode=='repair':assert need.isdisjoint(xs);need.update(xs)
  else:
   if xs:
    log=P('r4safe')/(base+'.'+mode+'.lean.log')
    assert sha(ip)==s['receipt'][mode]['id_sha256'] and sha(log)==s['receipt'][mode]['log_sha256']
    assert f'{len(xs)} selected rows of {len(ids)} exact original rows' in log.read_text()
   assert set(xs).isdisjoint(safe);safe.update(xs)
   if mode=='clear':clear+=len(xs)
   else:bank+=len(xs)
 assert allset==set(ids)
 receipts.append({'start':a,'end':b,'geometry':r,'safety':s,'receipt_sha256':sha(rp),'safety_sha256':sha(sp)})
repair=[]
for base in ['rank04-jan1-repair','rank04-jan1-repair-c','rank04-jan1-repair-d']+['rank04-jan2-repair-old-a','rank04-jan2-repair-old-b','rank04-jan2-repair-old-c']:
 if not P(base+'.lean.exit').is_file()or P(base+'.lean.exit').read_text().strip()!='0':continue
 xs=list(map(int,P(base+'.success.ids').read_text().splitlines()))
 assert xs==[int(l.split()[1])for l in P(base+'.trace').read_text().splitlines()if l.startswith('R ')]
 assert set(xs)<=need and set(xs).isdisjoint(safe) and len(xs)==len(set(xs))
 assert f'rows := {len(xs)},' in P(base+'.lean.log').read_text()
 need-=set(xs);safe.update(xs);repair.append({'accepted':len(xs),'hashes':{base+s:sha(base+s)for s in ['.ids','.success.ids','.trace','.lean.log','.lean.exit','.emitter.log']}})
result={'rank':4,'source_total':len(F),'source_sha256':source,'geometry_ranges':geo,'geometry_rows':sum(b-a for a,b in geo),'geometry_boxes':boxes,'geometry_donors':donors,'safe_rows':len(safe),'clear':clear,'bank':bank,'repair':repair,'unresolved_safe_ids':sorted(need),'receipts':receipts}
P('rank04-jan2-205k-aggregate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items()if k not in ['receipts','geometry_ranges','repair','unresolved_safe_ids']},indent=2));print('unresolved',len(need))
