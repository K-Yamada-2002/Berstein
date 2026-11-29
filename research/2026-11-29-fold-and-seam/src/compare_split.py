from pathlib import Path
import sys,json,subprocess,os
N,K=sys.argv[1:3];N=Path(N);K=Path(K)
label=sys.argv[3] if len(sys.argv)>3 else 'first'
m=(N/f'physical/fold-{label}.snapshot.bin').read_bytes()
n,T,B=16,32,281
assert len(m)==n*n*B*T
d=b''.join(m[a:a+T]*2 for a in range(0,len(m),T))
h=N/'physical'/f'lifted-{label}.bin';h.write_bytes(d)
D=N/'audit-delta-safe';G=139
x=[]
for k in (16,32,33):
    fine=k!=16
    lo,b=(-280,562)if fine else(-140,281)
    mask=h if fine else N/'physical'/f'fold-{label}.snapshot.bin'
    dat=N/'fine/candidate.dat' if fine else N/'fold/folded.dat'
    bts=d if fine else m
    mem=bytearray(len(bts));p=(G*b+k-lo)*T
    for t in (6,7,20):
        # Also test cells lacking these parent atoms from the required
        # family: they're still legitimate solely as diagnostic queries.
        mem[p+t]=1
    P=N/'physical'/f'parents-{label}-{k}.bin';P.write_bytes(mem)
    env=dict(os.environ,AUDIT_BIN_LO=str(k),AUDIT_BIN_HI=str(k+1))
    z=subprocess.run([str(D),str(dat),str(mask),str(G),str(G+1),str(P)],env=env,text=True,capture_output=True,timeout=40)
    assert z.returncode in (0,1),z.stderr
    x.append(dict(bin=k,**json.loads(z.stdout.splitlines()[-1]),stderr=z.stderr))
print(json.dumps(x,indent=2))
