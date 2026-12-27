from pathlib import Path
import json,re,csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
records=[]
for p in sorted((root/'early').glob('*core.json')):
 m=re.fullmatch(r'W(\d+)p(\d+).core.json',p.name);assert m
 x=json.load(open(p));w,pops=map(int,m.groups())
 records.append((w,pops,x['proved_atoms'],x['wanted_atoms'],x['missing_atoms']))
records.sort()
with open(root/'early-frontiers.csv','w',newline='') as f:
 wr=csv.writer(f);wr.writerow(['ratio_slots','pops','proved','wanted','missing']);wr.writerows(records)
fig,ax=plt.subplots(figsize=(7,4))
for w in (160,80):
 r=[x for x in records if x[0]==w]
 ax.loglog([x[1]for x in r],[x[4]for x in r],'-o',label=f'R26 / W{w}')
ax.set(xlabel='Cold queue pops',ylabel='Missing donor atoms after final GC',title='Early frontier census, bridge atom 24')
ax.grid(alpha=.3);ax.legend();fig.tight_layout();fig.savefig(root/'early-frontiers.svg')
fig,ax=plt.subplots(figsize=(7,4))
for stem,label in [('row25374_a24','Order0'),('bridge-supported','Support only'),('bridge-order2','Order2')]:
 pairs=[];n=0
 for l in (root/(stem+'.log')).read_text().splitlines():
  if l.startswith('pops '):n=int(l.split()[1])
  elif l.startswith('GC pruned '):pairs.append((n,int(l.split()[-1])))
 ax.plot([x[0]for x in pairs],[x[1]for x in pairs],'-o',label=label)
ax.set(xlabel='Queue pops',ylabel='Missing atom census',title='R26 W160 bridge: GC trace')
ax.grid(alpha=.3);ax.legend();fig.tight_layout();fig.savefig(root/'bridge-gc.svg')
