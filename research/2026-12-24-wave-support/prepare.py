"""Regenerate exact Wave A/B and alternate13 chart and full candidate masks.
The chart generator is the existing pinned public Berstein implementation.
No active HINT2 checkpoint or private state is necessary for outer tests.
"""
import argparse,json,hashlib,sys
from pathlib import Path
def main():
 p=argparse.ArgumentParser()
 p.add_argument('repo',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
 sys.path.insert(0,str(a.repo/'research/2026-12-20-width'))
 from chart import Chart,ratio_cuts,UNIT
 here=Path(__file__).resolve().parent
 for name in ['alternate13','mixed7_13']:
  cfg=json.loads((here/'config'/f'{name}.json').read_text());d=a.out/name;d.mkdir(parents=True,exist_ok=True)
  if name=='alternate13':
   W,D,T=cfg['width'],cfg['grid'],cfg['ratio_parts']
   c=Chart(tuple(cfg['bans']),W,D,cfg['scale'],memory=cfg['memory'],group=cfg['group'])
   c.write(d/'chart',T);(d/'full.rows').write_text(f'0 {D}\n'*(2*c.n*c.n*W))
  else:
   W,D,T=cfg['W'],cfg['D'],64
   A=Chart(tuple(cfg['A']),W,D,'2.42',memory=1,group='23+12')
   B=Chart(tuple(cfg['B']),W,D,'2.42',memory=1,group='23+12')
   off=A.n;N=A.n+B.n;assert off==cfg['split'] and N==cfg['N']
   rows=[]
   for c,shift in ((A,0),(B,off)):
    def move(k):return k+shift if k>=0 else -1
    for i,(t,r,e)in enumerate(zip(c.edges,c.shapes,c.ends)):
     q=move(c.partial[i]);s=move(c.second[i])if i<len(c.second)else -1
     rows.append((tuple(move(k)for k in t),r,e,q,s))
   with (d/'chart').open('w')as f:
    print(N,W,D,T,UNIT,file=f)
    for t,r,e,_,_ in rows:print(*t,*r,*e,file=f)
    print(*ratio_cuts(W,T,'2.42'),file=f);print(*(q for _,_,_,q,_ in rows),file=f);print(*(s for _,_,_,_,s in rows),file=f)
   with (d/'full.rows').open('w')as f:
    for i in range(N):
     for j in range(N):
      keep=(i<off)!=(j<off)
      f.write((f'0 {D}\n' if keep else '\n')*(2*W))
  print(name,*(hashlib.sha256((d/f).read_bytes()).hexdigest()for f in ('chart','full.rows')))
if __name__=='__main__':main()
