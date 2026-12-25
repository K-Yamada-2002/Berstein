import concurrent.futures as cf, glob, json, os, subprocess, sys
from pathlib import Path
p=Path(sys.argv[1]).resolve(); core=p/'restore/lean-core-restart'; rank=p/'restore/rank-restart/proofs'; new=p/'newproof'; out=p/'native-first'
tool=p/'toolchain/lean-4.32.1-linux/bin'
mods=['HazelPeriodPilot','HazelDonorWitness','HazelRankPilot','HazelRankSound','HazelRankPath','HazelRankMono','HazelRankFirstBound','HazelRankPartition','HazelRankPackIO','HazelRankCached','HazelRankFirstReplay']
def build(m):
    s=(rank if (rank/(m+'.lean')).is_file() else new)/(m+'.lean')
    c=out/(m+'.c'); o=out/(m+'.o')
    with open(out/(m+'.log'),'w') as f:
        subprocess.run([tool/'lean','-c',c,s.name],cwd=s.parent,stdout=f,stderr=subprocess.STDOUT,check=True)
    subprocess.run([tool/'leanc','-c','-O2','-DLEAN_EXPORTING','-fPIC',c,'-o',o],check=True)
    return o
with cf.ThreadPoolExecutor(max_workers=3)as pool:
    objs=list(pool.map(build,mods))
dep=[core/x[1] for x in json.loads((core/'native-objs/objects.json').read_text())]
custom=[]
for f in sorted((core/'native-custom').glob('*.json')):
    d=json.loads(f.read_text())
    if isinstance(d,dict) and d['module']!='HazelStreamReplay':
        custom.append(core/d['object'])
subprocess.run([tool/'leanc','-O2','-o',out/'first-native',*dep,*custom,*objs],check=True)
print('native first-rank checker built')
