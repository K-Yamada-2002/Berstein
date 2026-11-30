from pathlib import Path
import sys,lzma,base64,json,hashlib
name,file,graph,msg=sys.argv[1:]
d=Path('staged-masks');d.mkdir(exist_ok=True)
m=Path(file).read_bytes()
assert m.count(0)+m.count(1)==len(m)
chunks=base64.b64encode(lzma.compress(m,preset=6)).decode()
step=32000
parts=[chunks[i:i+step]for i in range(0,len(chunks),step)]
for n,p in enumerate(parts):Path(d,f'{name}.b64.part-{n:02}').write_text(p+'\n')
x=dict(name=name,byte_count=len(m),adopted=m.count(1),mask_sha256=hashlib.sha256(m).hexdigest(),graph_sha256=hashlib.sha256(Path(graph).read_bytes()).hexdigest(),parts=len(parts),status='provisional_not_closed',info=msg)
Path(d,name+'.json').write_text(json.dumps(x,indent=2)+'\n')
print(json.dumps(x))
