"""Close the bounded-run ledger from completed checkpoint records."""
from pathlib import Path
from hashlib import sha256
import json,subprocess,sys
P=Path('.')
sha=lambda p:sha256(Path(p).read_bytes()).hexdigest()
runs=[
 ('seven.search.log','seven','seven.run',0,1800,'fresh'),
 ('seven.resume.log','seven','seven.resume',34,470,'continued'),
 ('seven.tail.log','seven','seven.tail',38,530,'continued'),
 ('eleven.search.log','eleven','eleven.run',0,1800,'fresh'),
 ('eleven.resume.log','eleven','eleven.resume',20,1250,'continued'),
 ('eleven.final.log','eleven','eleven.final',31,300,'same checkpoint after killed process'),
 ('lift7.search.log','lift7','lift7.run',0,1820,'lift seed'),
 ('lift7.tail.log','lift7','lift7.tail',24,530,'continued'),
 ('lift11.search.log','lift11','lift11.run',0,1430,'lift seed'),
 ('bonus7.test.log','bonus7','bonus7.test',27,600,'extra-pair seed at seven r26'),
 ('bonus7.resume.log','bonus7','bonus7.resume',29,700,'extra-pair continued'),
 ('pairq.search.log','pairq','pairq.run',0,850,'fresh'),
]
latest={}
all=[]
for log,data,stem,off,limit,scope in runs:
 rows=[json.loads(l) for l in Path(log).read_text().splitlines() if l.startswith('{"round"')]
 if not rows:continue
 z=rows[-1];fn=Path(stem+'.checkpoint.bin');b=fn.read_bytes()
 assert b.count(1)==z['alive'],(log,z,b.count(1))
 rec=dict(stem=stem,data=data,input_sha256=sha(data+'.dat'),run_seconds_last_complete=z['seconds'],
          cap_seconds=limit,discovery=scope,absolute_index=off+z['round'],round_local=z['round'],
          dimensions=len(b),rows=z['alive'],removed=z['removed'],mask_sha256=sha(fn),
          switched_from_earlier_graph=data=='bonus7')
 for k in ('root_types',):rec[k]=z[k]
 rec['state']='empty' if not z['alive'] else 'unclosed' if z['removed'] else 'search-only closed; independent audit required'
 all.append(rec);latest[data]=rec
for data in ('eleven','lift11'):
 rec=latest[data];fn=rec['stem']+'.checkpoint.bin';f=f'{data}.mask.xz.b64'
 put=Path('diag')/f
 subprocess.run([sys.executable,'pack.py','pack',fn,str(put)],check=True)
 subprocess.run([sys.executable,'pack.py','unpack',str(put),f'{data}.roundtrip.verify.bin',rec['mask_sha256']],check=True)
 rec.update(archive=f,archive_sha256=sha(put))
Path('diag/snapshots.json').write_text(json.dumps({'runs':all},indent=2)+'\n')
for a in all:print(a['stem'],a['absolute_index'],a['rows'],a['state'])
