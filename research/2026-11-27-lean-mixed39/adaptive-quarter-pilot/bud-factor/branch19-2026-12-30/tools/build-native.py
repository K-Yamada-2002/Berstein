#!/usr/bin/env python3
"""Compile the two new streaming native checkers using the pinned
previous native object cache and the verified Lean import path. Every
object and source must be checked against the prior archive manifests."""
from pathlib import Path
import argparse, json, os, shutil, subprocess
a=argparse.ArgumentParser()
a.add_argument('--mode',choices=['batch','ordinary','sparse','id'],required=True)
for k in ('repo','lean-bin','core','rank','branch','out'):
    a.add_argument('--'+k,required=True,type=Path)
a.add_argument('--lean-path',required=True)
v=a.parse_args()
for k in ('repo','lean_bin','core','rank','branch','out'):
    setattr(v,k,getattr(v,k).resolve())
env=dict(os.environ, PATH=str(v.lean_bin)+':'+os.environ['PATH'],
         LEAN_PATH=v.lean_path, LEAN_NUM_THREADS='1')
assert 'f054605aea4b840552cca2e725580bffd1e1b704' in subprocess.check_output(
    [str(v.lean_bin/'lean'),'--version'],env=env,text=True)
v.out.mkdir(parents=True,exist_ok=True)
base=v.repo/'research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor'
src=Path(__file__).resolve().parents[1]/'source'
mode=v.mode
def compile_module(name,source,olean=False):
    f=v.out/(name+'.lean');shutil.copyfile(source,f)
    cmd=[str(v.lean_bin/'lean')]
    if olean:cmd+=['-o',name+'.olean']
    cmd+=['-c',name+'.c',f.name]
    subprocess.run(cmd,env=env,cwd=v.out,check=True)
    subprocess.run([str(v.lean_bin/'leanc'),'-c','-O2','-DLEAN_EXPORTING','-fPIC',
                    name+'.c','-o',name+'.o'],cwd=v.out,check=True)
    return v.out/(name+'.o')
dep=[v.core/x[1] for x in json.loads((v.core/'native-objs/objects.json').read_text())]
custom=[]
for f in sorted((v.core/'native-custom').glob('*.json')):
    d=json.loads(f.read_text())
    if isinstance(d,dict) and d['module']!='HazelStreamReplay':
        custom.append(v.core/d['object'])
old=[v.rank/'native-first'/(m+'.o') for m in
     ['HazelPeriodPilot','HazelDonorWitness','HazelRankPilot','HazelRankSound','HazelRankPath','HazelRankMono','HazelRankFirstBound']]
extra=[v.branch/(m+'.o') for m in
       ['HazelBranch19','HazelBranchPartition19','HazelBranchPackIO19','HazelBranchCached19']]
if mode=='batch':
    new=[compile_module('HazelRankBatchReplay19',src/'HazelRankBatchReplay19.lean',True)]
    target='rank-batch-native'
elif mode=='id':
    new=[compile_module('HazelOrdinaryIdReplay19',src/'HazelOrdinaryIdReplay19.lean',True)]
    target='ordinary-id-native'
elif mode=='ordinary':
    extra += [v.branch/(m+'.o') for m in ['HazelDuties35','HazelProtectOne19',
        'HazelProtectRecursive19','HazelLongDonor','HazelLongTerminal19',
        'HazelAtomRank19','HazelBranchMarks','HazelActiveRun19',
        'HazelProtectRecursiveCached19','HazelBranchProgress19']]
    extra += [v.rank/'native-reach'/(m+'.o') for m in
              ['HazelRankArm','HazelRankPhysical','HazelRankExitReach','HazelRankStartReach']]
    new=[compile_module(m,base/'branch19-2026-12-27/source'/(m+'.lean'))
         for m in ['HazelDirectSafe19','HazelHybridCore19','HazelHybridLong19']]
    new.append(compile_module('HazelOrdinaryHybridReplay19',src/'HazelOrdinaryHybridReplay19.lean',True))
    target='ordinary-hybrid-native'
else:
    extra += [v.branch/(m+'.o') for m in ['HazelDuties35','HazelProtectOne19',
        'HazelLongDonor','HazelAtomRank19','HazelBranchMarks','HazelActiveRun19',
        'HazelBranchProgress19','HazelBranchWidth19','HazelFlagCensus19',
        'HazelFlagHeight19','HazelLocalArrival35','HazelRankExitPhysical',
        'HazelRankStartPhysical']]
    extra += [v.rank/'native-reach'/(m+'.o') for m in
              ['HazelRankArm','HazelRankPhysical','HazelRankExitReach','HazelRankStartReach']]
    extra.append(v.rank/'native-first'/'HazelRankPartition.o')
    new=[compile_module(m,src/(m+'.lean'),True)
         for m in ['HazelSparseCensusCore19','HazelSparseCensusReplay19']]
    target='sparse-census-native'
subprocess.run([str(v.lean_bin/'leanc'),'-O2','-o',str(v.out/target),
                *map(str,dep+custom+old+extra+new)],cwd=v.out,check=True)
