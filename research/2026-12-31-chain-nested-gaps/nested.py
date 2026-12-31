from chain_escape import *
from random import Random
L=F('4.12604257882887193417594698759');H=F('4.12604257882887193417594699374')
R=Random(20261231)
for j in range(int(sys.argv[1])):
 q=L+(H-L)*F(R.randrange(1<<50),1<<50);eps=F(1,10**35)
 a,b=q-eps,q+eps
 if a<L or b>H:continue
 z=scan(a,b,7,N=100000,depth=70)
 if not z.get('closed'):continue
 out=dict(j=j,window=[str(a),str(b)],radius7=z)
 for r in range(8,11):
  zz=scan(a,b,r,N=100000,depth=70);out[f'radius{r}']=zz
  if zz.get('found'):break
 print(json.dumps(out),flush=True)
 if any(out.get(f'radius{r}',{}).get('found')for r in range(8,11)):break
