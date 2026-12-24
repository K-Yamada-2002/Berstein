#!/usr/bin/env python3
"""Extract and independently replay the exact queried projection of a frozen
HSHP1 adaptive mask for the natural row. Sparse lookups are total ONLY on
the recorded queries: an unrecorded query raises. This includes actual
alive bytes and membership/nonmembership of splits and dead leaves plus
ancestor queries. The result is a fixed projection of the old full mask,
NOT a mask consisting only of the 21 positive dependencies.
Source authentication: rerun extract with the archived SHA256-bound file,
and compare exact bytes. Replay itself uses only the sparse data.
"""
from pathlib import Path
import argparse,json,hashlib
from inverse_frozen_audit import Frozen,compare
BAD=[73133651975,0,0,2,1636]
STATE_SHA='c2a46ae15c8e9e53bc0f62bcec4c5b19c0a773ab10fddcf8080d5f55b04b6d67'
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
class TraceBytes:
 def __init__(self,B):self.B=B;self.use={}
 def __len__(self):return len(self.B)
 def __getitem__(self,k):
    v=self.B[k];assert v in (0,1);self.use[k]=v;return v
class TraceSet:
 def __init__(self,S):self.S=S;self.use={}
 def __contains__(self,k):
    v=k in self.S;self.use[k]=v;return v
class FrozenTrace(Frozen):
 def __init__(self,path):
    super().__init__(path)
    self.B=TraceBytes(self.B);self.splits=TraceSet(self.splits);self.dead=TraceSet(self.dead)
class SparseBytes:
 def __init__(self,n,items):
    self.n=n;self.D=dict(items);assert len(self.D)==len(items)
    assert all(0<=k<n and v in (0,1)for k,v in items);self.used=set()
 def __len__(self):return self.n
 def __getitem__(self,k):
    assert k in self.D,('unrecorded base-mask query',k)
    self.used.add(k);return self.D[k]
 def covered(self):return self.used==set(self.D)
class SparseSet:
 def __init__(self,items):
    self.D=dict(items);assert len(self.D)==len(items) and all(type(v)==bool for v in self.D.values());self.used=set()
 def __contains__(self,k):
    assert k in self.D,('unrecorded membership query',k)
    self.used.add(k);return self.D[k]
 def covered(self):return self.used==set(self.D)
class Projected:
 active=Frozen.active;check=Frozen.check
 def __init__(self,D):
    self.K,self.A,self.Q,self.Z=D['K'],D['A'],D['Q'],D['Z'];self.q,self.z=D['q'],D['z']
    assert D['n']==4*self.A*self.A*self.Q*self.Z
    self.B=SparseBytes(D['n'],D['base'])
    self.splits=SparseSet(D['splits']);self.dead=SparseSet(D['dead'])
def extract(graph,proof,state):
 assert sha(state)==STATE_SHA
 f=FrozenTrace(state);result=compare(f,graph,proof,BAD)
 return {'source_state_sha256':STATE_SHA,'graph_sha256':sha(graph),'proof_sha256':sha(proof),'bad':BAD,
   'K':f.K,'A':f.A,'Q':f.Q,'Z':f.Z,'q':f.q,'z':f.z,'n':len(f.B),
   'base':sorted(f.B.use.items()),'splits':sorted(f.splits.use.items()),'dead':sorted(f.dead.use.items()),'full_audit':result}
def replay(graph,proof,D):
 assert D['source_state_sha256']==STATE_SHA and D['graph_sha256']==sha(graph) and D['proof_sha256']==sha(proof) and D['bad']==BAD
 f=Projected(D);R=compare(f,graph,proof,BAD)
 assert R==D['full_audit']
 assert f.B.covered() and f.splits.covered() and f.dead.covered()
 print(json.dumps({'exact_projected_full_mask_comparison':True,'base_queries':len(f.B.D),'split_queries':len(f.splits.D),'dead_queries':len(f.dead.D),'parent':R['parent'],'old_leaf_counts':R['old_leaf_counts'],'polygons':R['polygons'],'constraints':R['constraints'],'deps':R['deps'],'source_state_sha256':STATE_SHA},sort_keys=True))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('proof');p.add_argument('projection');p.add_argument('--extract')
 a=p.parse_args()
 if a.extract:Path(a.projection).write_text(json.dumps(extract(a.graph,a.proof,a.extract),sort_keys=True,indent=2)+'\n')
 replay(a.graph,a.proof,json.loads(Path(a.projection).read_text()))
