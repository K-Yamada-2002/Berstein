from pathlib import Path
import json,sys
N,K=map(Path,sys.argv[1:]);A=json.loads((N/'fold/plain.json').read_text());B=json.loads((N/'fold/folded.json').read_text())
ix=[A['geometry'].index(g) for g in B['geometry']]
s=len(A['geometry']); stride=281*32
def proj(b):return b''.join(b[(i*s+j)*stride:(i*s+j+1)*stride] for i in ix for j in ix)
def both(u,v):
 same=sum(a&b for a,b in zip(u,v,strict=True));return dict(common=same,left_only=u.count(1)-same,right_only=v.count(1)-same)
prior=['first-focus.snapshot.bin','second-focus.snapshot.bin','third-focus.snapshot.bin','after-normal.snapshot.bin','late-focus.snapshot.bin','final-focus.snapshot.bin']
out=[]
for i in range(1,25):
 old=proj((K/'scan-41-3'/prior[i-1]).read_bytes()) if i<=len(prior) else None
 c=N/'checkpoints'/f'fold-p{i}.bin';f=N/'checkpoints'/f'fine-p{i}.bin'
 coarse=c.read_bytes() if c.exists() else None
 fine=f.read_bytes() if f.exists() else None
 def join(b):return bytes(a&d for j in range(0,len(b),64)for a,d in zip(b[j:j+32],b[j+32:j+64]))
 if coarse or fine:
  row=dict(pass_count=i,old_projected=old.count(1) if old is not None else None,
  coarse=coarse.count(1) if coarse is not None else None,fine=fine.count(1) if fine is not None else None)
  if old is not None and coarse is not None:row['old_vs_fold']=both(old,coarse)
  if fine is not None:
   c2=join(fine)
   row['fine_accepted_in_both_halves']=c2.count(1)
   if coarse is not None:row['fold_vs_both_fine']=both(coarse,c2)
  out.append(row)
print(json.dumps(out,indent=2))
