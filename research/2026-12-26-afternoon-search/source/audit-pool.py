"""Split a completed pool, independently replay raw blocks, retain only accepted."""
import sys,struct,subprocess,os,json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
pool,output,chart,geometry,shape,checker,n=sys.argv[1:];n=int(n)
H=struct.Struct('<7I');B=struct.Struct('<3I')
data=Path(pool).read_bytes();h=H.unpack_from(data);assert h[0]==0x48475a31
parts=[[]for _ in range(n)];p=28
for i in range(h[-1]):
    r,nt,nd=B.unpack_from(data,p);end=p+12+8*nt+12*nd;assert end<=len(data)
    parts[i%n].append(data[p:end]);p=end
assert p==len(data)
env=os.environ.copy();env['HAZEL_GEOMETRY_MASK']=str(Path(geometry).resolve())
if shape!='-':env['WAVE_SHAPE_MASK']=str(Path(shape).resolve())
else:env.pop('WAVE_SHAPE_MASK',None)
check=Path(checker).resolve();empty=Path(output+'.empty.rows').resolve();empty.write_bytes(b'\n'*(2*h[1]*h[1]*h[2]))
def one(i):
    fp=Path(output+f'.shard{i}.bin');fp.write_bytes(H.pack(*h[:6],len(parts[i]))+b''.join(parts[i]))
    with open(output+f'.shard{i}.txt','w') as f,open(output+f'.shard{i}.err','w') as e:
        subprocess.run([str(check),chart,str(empty),str(h[4]),str(h[5]),str(fp),'0'],env=env,stdout=f,stderr=e,check=True)
    lines=Path(output+f'.shard{i}.txt').read_text().splitlines();assert len(lines)==len(parts[i])
    good=[]
    for k,(line,block) in enumerate(zip(lines,parts[i])):
        idx,r,ok,nt,nd=map(int,line.split());assert idx==k and B.unpack_from(block)==(r,nt,nd) and ok in (0,1)
        if ok:good.append(block)
    fp.unlink()
    return good,len(lines)
with ThreadPoolExecutor(n) as ex:res=list(ex.map(one,range(n)))
good=[b for a,_ in res for b in a]
with open(output,'wb')as f:
    f.write(H.pack(*h[:6],len(good)))
    for b in good:f.write(b)
empty.unlink()
print(json.dumps(dict(original=h[-1],accepted=len(good),rejected=h[-1]-len(good),shards=[(len(a),n)for a,n in res])))
