import json,hashlib,sys,shutil
from pathlib import Path
D,W=map(Path,sys.argv[1:]); S=D/'spine-stage'/'receipts'
A=W/'lean_20261206_1900'; B=W/'lean_20261208_1900'
tests={
 'annulus':(A/'annulus-data',D/'replay',900,5851660, D/'joined-io.log',"all covers accepted"),
 'nine':(D/'nine',D/'nine'/'replay',900,6545435,D/'nine'/'actual-ordered.log',"8 grafts passed"),
 'atomic':(D/'atomic',D/'atomic'/'replay',1156,7890579,D/'atomic'/'actual-ordered.log',"7 grafts passed"),
 'short':(B/'short313-data',D/'short'/'replay',324,2131652,D/'short'/'actual.log',"126 actual short-313 grafts accepted"),
 'upper':(D/'upper',D/'upper'/'replay',676,4260954,D/'upper'/'actual.log',"3 grafts cover up to 4.52"),
}
O={}; h=lambda q:hashlib.sha256(q.read_bytes()).hexdigest()
for k,(data,r,N,M,log,ok) in tests.items():
 assert ok in log.read_text() and 'rejected' in log.read_text(), k
 v=json.loads((r/'verification.json').read_text())
 assert (v['full_successor_replay'],v['geometry_count'],v['scope'],v['adopted_rows_accepted'],v['adopted_rows_total'],v['full_kernel_reduction'])==(True,N,N,M,M,False),k
 m=(data/'adopted.bin').read_bytes(); assert len(m)==N*281*32 and set(m)=={0,1} and sum(m)==M
 covered=0
 for x in sorted(v['shards'],key=lambda x:x['geometry_range'][0]):
  lo,hi=x['geometry_range']; assert lo==covered and lo<hi<=N
  assert x['rows']==sum(m[lo*281*32:hi*281*32])
  covered=hi
 assert covered==N
 shutil.copyfile(r/'verification.json',S/(k+'-replay.json'));shutil.copyfile(log,S/(k+'-entry.log'))
 c=D/k/'deletion-control.log'
 if c.is_file():
  assert 'rejected geometry ' in c.read_text() and 'unchanged tape accepted' in c.read_text(),k
  shutil.copyfile(c,S/(k+'-deletion-control.log'))
 O[k]=dict(geometry=N,adopted_rows=M,scope_complete=True,
    input_sha256={f:h(data/f)for f in ('candidate.dat','atlas.dat','adopted.bin')},
    replay_sha256=h(r/'verification.json'),entry_sha256=h(log))
for k,expected in [('upper/attach.log','5 grafts cover [4.52,4.52074150]'),
 ('bridge/actual.log','9 grafts cover [4.52074150,4.52074679392250]')]:
 log=D/k; assert expected in log.read_text() and 'rejected' in log.read_text()
 shutil.copyfile(log,S/(k.replace('/','-')))
for k,symbols in [('end-to-end.log',['to452','exact53_to452']),('beyond-452.log',['beyond452'])]:
 log=D/k
 text=log.read_text()
 assert 'error:' not in text and 'sorryAx' not in text and all(f".{f}' depends on axioms: [propext, Classical.choice, Quot.sound]" in text for f in symbols)
 shutil.copyfile(log,S/k)
out=dict(lean_version="4.32.1",lean_revision="f054605aea4b840552cca2e725580bffd1e1b704",
 mathlib_revision="520045ab14e26149ee970e2e617ca04b09bde5d6",
 full_kernel_reduction=False,fresh_cases=O,total_fresh_rows=sum(x['adopted_rows']for x in O.values()),
 upper="4.52074679392250",lower="exact floor from PR #53")
(S/'manifest.json').write_text(json.dumps(out,indent=2)+'\n')
print(out['total_fresh_rows'])
