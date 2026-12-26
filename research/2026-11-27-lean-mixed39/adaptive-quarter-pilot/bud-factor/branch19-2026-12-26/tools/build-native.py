"""Build the native CLI(s) from the kernel-elaborated source in a prepared
workspace. Layout is identical to previous rank-13 restart: native-first,
native-reach, restore/lean-core-restart + newproof. No new proof is inferred
from the link step; native acceptance and kernel soundness are separate.
Usage: build-native.py PREPARED_ROOT SOURCE_DIRECTORY CLI [CLI ...]
"""
import concurrent.futures as cf
import json,os,subprocess,sys
from pathlib import Path
p=Path(sys.argv[1]).resolve(); src=Path(sys.argv[2]).resolve()
out=p/'native19';out.mkdir(exist_ok=True)
core=p/'restore/lean-core-restart';tool=p/'toolchain/lean-4.32.1-linux/bin'
base='HazelBranch19 HazelBranchPartition19 HazelBranchPackIO19'.split()
prog='HazelBranchProgress19'.split()
w=base[:1]+prog+'HazelBranchWidth19'.split()
prot=base+prog+'HazelBranchCached19 HazelLongDonor HazelDuties35 HazelProtectOne19 HazelAtomRank19'.split()
rec=prot+'HazelProtectRecursive19'.split()
long=rec+'HazelProtectRecursiveCached19 HazelActiveRun19 HazelLongTerminal19 HazelLongRecursiveCached19'.split()
modes={
 'progress':base[:1]+prog+['HazelBranchProgressReplay19'],
 'partition':base+['HazelBranchPartitionReplay19'],
 'first':base+['HazelBranchCached19','HazelBranchReplay19'],
 'residual':base+['HazelBranchResidual19'],
 'width':w+['HazelBranchWidthReplay19'],
 'flags':w+base[1:]+'HazelBranchMarks HazelLocalArrival35 HazelFlagHeight19 HazelFlagCensus19 HazelFlagReplay19'.split(),
 'protect':prot+['HazelProtectReplay19'],
 'protect-recursive':rec+['HazelProtectRecursiveReplay19'],
 'protect-phase':rec+['HazelProtectRecursiveCached19','HazelProtectPhaseReplay19'],
 'protect-long':long+['HazelProtectLongReplay19'],
 'protect-local':long+['HazelProtectLocalReplay19'],
}
def build(m,source=src):
 c=out/(m+'.c');o=out/(m+'.o')
 with open(out/(m+'.log'),'w') as f:
  subprocess.run([tool/'lean','-c',c,m+'.lean'],cwd=source,stdout=f,stderr=subprocess.STDOUT,check=True)
 subprocess.run([tool/'leanc','-c','-O2','-DLEAN_EXPORTING','-fPIC',c,'-o',o],check=True)
 return o
mods=sorted(set(m for mode in sys.argv[3:] for m in modes[mode]))
with cf.ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(build,mods))
dep=[core/x[1] for x in json.loads((core/'native-objs/objects.json').read_text())]
custom=[]
for f in sorted((core/'native-custom').glob('*.json')):
 d=json.loads(f.read_text())
 if isinstance(d,dict) and d['module']!='HazelStreamReplay':custom.append(core/d['object'])
old=[p/'native-first'/(m+'.o') for m in ['HazelPeriodPilot','HazelDonorWitness','HazelRankPilot','HazelRankSound','HazelRankPath','HazelRankMono','HazelRankFirstBound','HazelRankPartition']]
for mode in sys.argv[3:]:
 extra=[]
 if mode in ('width','flags'):
  extra += [p/'native-reach'/(m+'.o') for m in ['HazelRankPhysical','HazelRankArm','HazelRankExitReach','HazelRankStartReach']]
  extra += [build(m,p/'newproof') for m in ['HazelRankExitPhysical','HazelRankStartPhysical']]
 if mode in ('protect-long','protect-local'):
  extra += [p/'native-reach'/'HazelRankPhysical.o']
 subprocess.run([tool/'leanc','-O2','-o',out/(mode+'-native'),*dep,*custom,*old,*extra,*[out/(m+'.o') for m in modes[mode]]],check=True)
 print('built',mode,flush=True)
