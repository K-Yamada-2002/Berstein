from pathlib import Path
import re,hashlib,json,sys
P=Path(sys.argv[1] if len(sys.argv)>1 else 'independent')
expected=0;rows=atoms=0;seconds=0;receipts=[]
rx=re.compile(r'^FINAL nonempty (\d+) selected (\d+) checked (\d+) passed (\d+) atoms (\d+) bad_atoms (\d+) singleton_queries (\d+) seconds ([0-9.e+-]+)$',re.M)
paths=sorted((p for p in P.glob('*.log')if re.fullmatch(r'\d+-\d+\.log',p.name)),key=lambda p:int(p.stem.split('-')[0]))
for p in paths:
 a,b=map(int,p.stem.split('-'));assert a==expected and a<b<=2627968
 t=p.read_text();assert f'RANGE {a} {b}\n' in t
 m=rx.findall(t);assert len(m)==1
 x,y,z,w,n,bad,single=map(int,m[0][:7]);sec=float(m[0][7])
 assert x==y==z==w==b-a and bad==single==0
 out=p.with_suffix('.out');assert out.exists() and out.stat().st_size==0
 receipts.append(dict(begin=a,end=b,rows=z,atoms=n,bad_atoms=bad,seconds=sec,log_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),out_sha256=hashlib.sha256(out.read_bytes()).hexdigest()))
 expected=b;rows+=z;atoms+=n;seconds+=sec
assert expected==rows==2627968 and atoms==468046689
print(json.dumps(dict(rows=rows,atoms=atoms,bad_atoms=0,batches=len(receipts),sum_reported_kernel_wall_seconds=seconds,receipts=receipts,status='PASS complete independent frozen-table replay'),indent=2))
