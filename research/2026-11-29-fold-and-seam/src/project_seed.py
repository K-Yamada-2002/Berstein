from pathlib import Path
import sys,json
a,b,inp,out=sys.argv[1:]
a=json.loads(Path(a).read_text());b=json.loads(Path(b).read_text());s=len(a['geometry']);row=(2*a['width']+1)*len(a['atomic_bands'])
m=Path(inp).read_bytes();assert len(m)==s*s*row and set(m)<={0,1}
assert a['atomic_bands']==b['atomic_bands'] and a['pitch']==b['pitch'] and a['width']==b['width']
ix=[a['geometry'].index(g) for g in b['geometry']]
data=b''.join(m[(i*s+j)*row:(i*s+j+1)*row] for i in ix for j in ix)
Path(out).write_bytes(data)
print(f'{len(data)} bytes, {data.count(1)} live; original side indices {ix}')
