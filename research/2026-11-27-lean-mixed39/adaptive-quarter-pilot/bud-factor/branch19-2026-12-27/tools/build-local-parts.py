import json,os,subprocess,sys
from pathlib import Path
p=Path(__file__).resolve().parent.parent; src=p/'new36'; out=p/'work19'
core=p/'restore/lean-core-restart';tool=p/'toolchain/lean-4.32.1-linux/bin'
dep=[core/x[1] for x in json.loads((core/'native-objs/objects.json').read_text())]
custom=[]
for f in sorted((core/'native-custom').glob('*.json')):
 d=json.loads(f.read_text())
 if isinstance(d,dict) and d['module']!='HazelStreamReplay':custom.append(core/d['object'])
old=[p/'restore/native-first'/(m+'.o') for m in ['HazelPeriodPilot','HazelDonorWitness','HazelRankPilot','HazelRankSound','HazelRankPath','HazelRankMono','HazelRankFirstBound','HazelRankPartition']]
def build(m,source):
 c=out/(m+'.c');o=out/(m+'.o')
 with open(out/(m+'.native-build.log'),'w') as f:
  subprocess.run([tool/'lean','-j','1','-c',c,m+'.lean'],cwd=source,stdout=f,stderr=subprocess.STDOUT,check=True)
 subprocess.run([tool/'leanc','-c','-O2','-DLEAN_EXPORTING','-fPIC',c,'-o',o],check=True)
 return o
if sys.argv[1] in ('local','cached'):
 mods='HazelBranch19 HazelBranchPartition19 HazelBranchPackIO19 HazelBranchProgress19 HazelBranchCached19 HazelLongDonor HazelDuties35 HazelProtectOne19 HazelAtomRank19 HazelProtectRecursive19 HazelProtectRecursiveCached19 HazelActiveRun19 HazelLongTerminal19 HazelLongRecursiveCached19'.split()
 obj=[p/'restored/native19'/(m+'.o')for m in mods]
 extra=[p/'restore/native-reach/HazelRankPhysical.o']
 mode=sys.argv[1]; mod='HazelProtectLocalParts19' if mode=='local' else 'HazelProtectLocalPartsCached19'
 obj.append(build(mod,src)); name='local-parts-native' if mode=='local' else 'local-parts-cached-native'
elif sys.argv[1] in ('direct','hybrid','flag-only','mixed','long-hybrid'):
 mods='HazelBranch19 HazelBranchPartition19 HazelBranchPackIO19 HazelBranchProgress19 HazelBranchCached19 HazelLongDonor HazelDuties35 HazelProtectOne19'.split()
 obj=[p/'restored/native19'/(m+'.o')for m in mods]
 mode=sys.argv[1]
 if mode=='direct':
  obj.extend([build(m,src)for m in ['HazelDirectSafe19','HazelDirectReplay19']]);name='direct-native'
 elif mode in ('mixed','flag-only'):
  obj.append(out/'HazelDirectSafe19.o')
  mods2=['HazelDirectMixedReplay19'] if mode=='mixed' else ['HazelFlagOnly19','HazelFlagOnlyReplay19']
  obj.extend([build(m,src)for m in mods2]);name='direct-mixed-native' if mode=='mixed' else 'flag-only-native'
 elif mode=='hybrid':
  obj.append(out/'HazelDirectSafe19.o');obj.extend([build(m,src)for m in ['HazelHybridCore19','HazelHybridReplay19']]);name='hybrid-native'
 else:
  obj.extend([out/'HazelDirectSafe19.o',out/'HazelHybridCore19.o']);obj.extend([p/'restored/native19'/(m+'.o')for m in ['HazelAtomRank19','HazelProtectRecursive19','HazelProtectRecursiveCached19','HazelActiveRun19','HazelLongTerminal19']]);obj.append(p/'restore/native-reach/HazelRankPhysical.o');obj.extend([build(m,src)for m in ['HazelHybridLong19','HazelHybridLongReplay19']]);name='long-hybrid-native'
 extra=[]
else:
 obj=[p/'restored/native19'/(m+'.o')for m in 'HazelBranch19 HazelBranchProgress19 HazelBranchWidth19 HazelBranchMarks HazelLocalArrival35 HazelFlagHeight19 HazelRankExitPhysical HazelRankStartPhysical'.split()]
 for m,where in [('HazelArrivalReceipt19',p/'restored/new35'),('HazelArrivalParts19',src)]:
  obj.append(out/(m+'.o') if (out/(m+'.o')).exists() else build(m,where))
 extra=[p/'restore/native-reach'/(m+'.o')for m in 'HazelRankPhysical HazelRankArm HazelRankExitReach HazelRankStartReach'.split()];name='arrival-parts-native'
subprocess.run([tool/'leanc','-O2','-o',out/name,*dep,*custom,*old,*extra,*obj],check=True)
print('built',name,flush=True)
