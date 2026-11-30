from pathlib import Path
import base64,lzma,sys,hashlib,json
data,chart,name,*info=sys.argv[1:]
a=Path(data).read_bytes(); blocks=[base64.b64encode(lzma.compress(a,preset=3))]
assert lzma.decompress(base64.b64decode(blocks[0]))==a
for i,j in enumerate(range(0,len(blocks[0]),32000)):
 Path(f'archive-data/{name}.b64.part-{i:02}').write_bytes(blocks[0][j:j+32000]+b'\n')
meta=dict(name=name,byte_count=len(a),adopted=a.count(1),mask_sha256=hashlib.sha256(a).hexdigest(),
 graph_sha256=hashlib.sha256(Path(chart).read_bytes()).hexdigest(),parts=(len(blocks[0])+31999)//32000,
 info=' '.join(info),status='provisional_not_closed')
Path(f'archive-data/{name}.json').write_text(json.dumps(meta,indent=2)+'\n');print(json.dumps(meta))
