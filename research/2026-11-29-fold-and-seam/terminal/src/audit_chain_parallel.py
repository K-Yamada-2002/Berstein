from pathlib import Path
from collections import defaultdict
import sys,json,subprocess,os
audit,dat,meta,mask,chain,output=sys.argv[1:]
out=Path(output);out.mkdir(exist_ok=True,parents=True)
header=Path(dat).read_text().splitlines()[0].split()
N,T,L,H=map(int,[header[1],header[5],header[3],header[4]]);B=H-L+1
m=Path(mask).read_bytes();assert len(m)==N*N*B*T
parents=bytearray(len(m));bygeo=defaultdict(set)
for u,w,l,r,g,k,i,off,*tail in json.load(open(chain))['chain']:
 j=tail[0] if tail else i
 assert off==(g*B+k-L)*T+i and 0<=i<=j<T
 assert all(m[a] for a in range(off,off+j-i+1))
 parents[off:off+j-i+1]=bytes([1])*(j-i+1)
 bygeo[g].add(k)
p=out/'parents.bin';p.write_bytes(parents)
from concurrent.futures import ThreadPoolExecutor
def test(item):
    g,k=item
    env=dict(os.environ,AUDIT_BIN_LO=str(k),AUDIT_BIN_HI=str(k+1))
    x=subprocess.run([audit,dat,mask,str(g),str(g+1),str(p)],env=env,text=True,capture_output=True,timeout=60)
    assert x.returncode in (0,1), x.stderr
    return [g,k,json.loads(x.stdout.splitlines()[-1]),x.stderr]
with ThreadPoolExecutor(max_workers=6) as q:
    done=list(q.map(test,[(g,k)for g,ks in sorted(bygeo.items())for k in sorted(ks)]))
(out/'result.json').write_text(json.dumps(done,indent=2)+'\n')
print(json.dumps(dict(cells=len(done),pass_cells=sum(row[2]['passed'] for row in done),failed=[(g,k,e)for g,k,d,e in done if not d['passed']])))
