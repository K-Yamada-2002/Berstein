#!/usr/bin/env python3
"""Exact extraction of queried row bands for local inverse interval proof.
Store original mask SHA and all relevant q-slab rows; sparse replay writes
only those rows into a temporary rect mask, no global proof.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse,json,hashlib,subprocess,sys
SOURCE='25a969209ae164d6ced816bf09ebc440c634770ff1680dbeb8be9932ff74c2f2'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def menuread(graph):
 with open(graph)as f:
    N,U=map(int,next(f).split());G=[]
    for i in range(N):
       name,a,b,r,s,n=next(f).split();V=[]
       for _ in range(int(n)):
          j,w,*M=next(f).split();V.append((int(j),w))
       V.append((i,'-'));G.append(V)
    assert not f.read().strip()
 return G
def queried(graph,proof):
 G=menuread(graph);N=len(G);seen=set()
 def dec(g):g,s=divmod(g,2);i,j=divmod(g,N);return i,j,s
 def gid(i,j,s):return (i*N+j)*2+s
 def parity(w):return 0 if w in ('-','~')else len(w)%2
 with open(proof)as f:
    n,seg=map(int,next(f).split())
    for _ in range(n):
       g,q,nd=map(int,next(f).split());seen.add((g,q));i,j,s=dec(g)
       for _ in range(nd):
          a,b,x0,x1,y0,y1,t,*_=next(f).split();a,b,x0,x1=map(int,(a,b,x0,x1))
          u,w=G[i][a];v,z=G[j][b];gg=gid(u,v,s^parity(w)^parity(z))
          seen.update((gg,x)for x in range(x0,x1))
 return seen
def extract(graph,proof,mask):
 assert sha(mask)==SOURCE
 with open(mask,'rb')as f:
    header=f.readline().decode().strip();A,K,Q,Z,*_=header.split();A,K,Q,Z=map(int,(A,K,Q,Z));B=f.read()
 assert K==1 and len(B)==2*A*A*Q*Z and set(B)<={0,1}
 rows=[]
 for g,q in sorted(queried(graph,proof)):
    assert 0<=g<2*A*A and 0<=q<Q
    k=(g*Q+q)*Z;rows.append((g,q,B[k:k+Z].hex()))
 return {'source_sha256':SOURCE,'graph_sha256':sha(graph),'proof_sha256':sha(proof),'header':header,'rows':rows}
def replay(graph,proof,data):
 assert data['source_sha256']==SOURCE and data['graph_sha256']==sha(graph) and data['proof_sha256']==sha(proof)
 h=data['header'];A,K,Q,Z,*_=h.split();A,K,Q,Z=map(int,(A,K,Q,Z));assert K==1
 B=bytearray(2*A*A*Q*Z);seen=set()
 for g,q,v in data['rows']:
    assert (g,q)not in seen and 0<=g<2*A*A and 0<=q<Q;seen.add((g,q))
    V=bytes.fromhex(v);assert len(V)==Z and set(V)<={0,1};i=(g*Q+q)*Z;B[i:i+Z]=V
 assert seen==queried(graph,proof)
 with TemporaryDirectory()as td:
    p=Path(td)/'rect';p.write_bytes((h+'\n').encode()+B)
    subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('band_exact.py')),graph,str(p),proof,'--local'],check=True)
 print(json.dumps({'source_rows':len(seen),'source_sha256':SOURCE,'local_only':True}))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('proof');p.add_argument('projection');p.add_argument('--extract')
 a=p.parse_args()
 if a.extract:Path(a.projection).write_text(json.dumps(extract(a.graph,a.proof,a.extract),sort_keys=True,indent=2)+'\n')
 replay(a.graph,a.proof,json.loads(Path(a.projection).read_text()))
