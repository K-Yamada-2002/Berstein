from pathlib import Path as P
import hashlib,json,re
p=P('.')
sha=lambda x:hashlib.file_digest(P(x).open('rb'),'sha256').hexdigest()
oldp=P('../leanrepo/research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2026-12-31/receipts/rank5/aggregate-rank05-live-final31.json')
old=json.loads(oldp.read_text());assert old['geometry']==655000 and old['selected_safe']==654954 and len(old['remaining'])==46
F=list(map(int,P('rank05.ids').read_text().splitlines()));assert len(F)==766884 and len(set(F))==len(F)
assert sha('rank05.ids')==old['source_sha256']=='e13cde8829d1e05f9f5cd10e3a76a228dfd67cf8b53c2b40e8b3f7f64864abc2'
geometry=[];safe=set();unresolved=set(old['remaining']);clear=bank=0;boxcount=doncount=0;receipts=[]
for rp in sorted(P('.').glob('rank05-*.receipt.json'), key=lambda p:int(p.name.split('-')[1])):
 r=json.loads(rp.read_text());base=rp.name.removesuffix('.receipt.json');a,b=r['start'],r['end']
 assert r['rank']==5 and r['rows']==b-a and r['source_sha256']==old['source_sha256']
 assert a==655000+len(geometry)
 for n,h in r['sha256s'].items():assert sha(n)==h,(n,h)
 ids=list(map(int,P(base+'.ids').read_text().splitlines()));assert ids==F[a:b]
 geometry+=ids;boxcount+=r['boxes'];doncount+=r['donors']
 sp=P('r5safe')/(base+'.safe.json');s=json.loads(sp.read_text())
 assert s['geometry_receipt_sha256']==sha(rp) and s['trace_sha256']==sha(base+'.trace.zst')
 assert s['start']==a and s['end']==b and s['rank']==5
 cid=set()
 for mode in ('clear','bank','repair'):
  ip=P('r5safe')/(base+'.'+mode+'.ids')
  xs=list(map(int,ip.read_text().splitlines()))
  assert len(xs)==len(set(xs))==s['counts'][mode] and cid.isdisjoint(xs)
  cid.update(xs)
  if mode=='repair':unresolved.update(xs)
  else:
   if xs:
    q=P('r5safe')/(base+'.'+mode+'.lean.log')
    assert sha(ip)==s['receipt'][mode]['id_sha256'] and sha(q)==s['receipt'][mode]['log_sha256']
    assert f'{len(xs)} selected rows of {len(ids)} exact original rows' in q.read_text()
   assert safe.isdisjoint(xs);safe.update(xs)
   if mode=='clear':clear+=len(xs)
   else:bank+=len(xs)
 assert cid==set(ids)
 receipts.append(dict(start=a,end=b,receipt_sha256=sha(rp),safety_sha256=sha(sp),clear=s['counts']['clear'],bank=s['counts']['bank'],repair=s['counts']['repair']))
assert geometry==F[655000:]
premissing=unresolved.copy()
repairs=[]
for k in ('a','b'):
 base='rank05-jan1-repair-'+k
 assert P(base+'.lean.exit').read_text().strip()=='0'
 ids=list(map(int,P(base+'.success.ids').read_text().splitlines()))
 req=list(map(int,P(base+'.ids').read_text().splitlines()))
 assert ids==[int(l.split()[1]) for l in P(base+'.trace').read_text().splitlines()if l.startswith('R ')]
 assert len(ids)==len(set(ids)) and set(ids)<=set(req)<=premissing
 assert set(ids)<=unresolved
 assert f'rows := {len(ids)},' in P(base+'.lean.log').read_text()
 unresolved-=set(ids)
 repairs.append(dict(requested=len(req),accepted=len(ids),sha256s={base+s:sha(base+s)for s in ('.ids','.success.ids','.trace','.lean.log','.lean.exit','.emitter.log')}))
assert unresolved=={1118416},unresolved
result=dict(rank=5,source_total=len(F),geometry=len(F),old_geometry=655000,old_safe=654954,old_safe_aggregate_sha256=sha(oldp),
new_geometry=len(geometry),new_boxes=boxcount,new_donors=doncount,new_clear=clear,new_bank=bank,new_original_total=len(safe),
total_repaired=sum(v['accepted']for v in repairs),selected_safe=len(F)-len(unresolved),remaining=sorted(unresolved),full_safe=len(F)-len(unresolved)-1,live_safe=1,
source_sha256=sha('rank05.ids'),geometry_checker_sha256=sha('../newnative/rank-batch-native'),long_hybrid_native_sha256=sha('../stage27/work19/long-hybrid-native'),receipts=receipts,repairs=repairs)
P('rank05-jan1-aggregate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items()if k not in ('receipts','repairs')},indent=2))
