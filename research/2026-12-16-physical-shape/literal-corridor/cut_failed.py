"""Exclude failed provisional rows and try a different proof search route.

A deleted bit is only disallowed for this pilot; no nonmembership result.
"""
from pathlib import Path
import re, sys, subprocess, struct
G=sys.argv[1]
n,root,ratio,sl,atom,rounds=map(int,sys.argv[2:8])
source=sys.argv[8] if len(sys.argv)>8 else ("five-seed.bin" if n==34 else "edge-seed.bin")
seed=bytearray(Path(source).read_bytes())
lim=int(sys.argv[9]) if len(sys.argv)>9 else 4000
for i in range(rounds):
 Path("feedback-seed.bin").write_bytes(seed)
 p=subprocess.run(["./physical-root",G,"five-cuts16" if n==34 else "cuts16","feedback-seed.bin",str(root),str(ratio),str(atom),str(lim),"feedback-closed.bin",str(sl)],capture_output=True,text=True,timeout=65)
 print(i,p.returncode,p.stdout.strip().replace('\n',' | '),flush=True)
 if p.returncode!=2:break
 m=re.search(r'^uncovered (\d+) (-\d+) (\d+) (\d+) rows ',p.stdout,re.M)
 if m is None:break
 j,k,q,x=map(int,m.groups())
 off=((j*155)+(k+155))*8
 old,=struct.unpack_from('<Q',seed,off)
 assert old&x==x and x
 struct.pack_into('<Q',seed,off,old&~x)
 Path('feedback-next.bin').write_bytes(seed)
