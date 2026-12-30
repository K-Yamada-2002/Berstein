#!/usr/bin/env python3
"""Clean source build of the Dec29 certified branch-19 implications."""
import argparse,hashlib,json,os,shutil,subprocess,time
from collections import defaultdict
from pathlib import Path

PIN_UPSTREAM="3d149dc34f94e67fee0bd2a9a51642a9ba8fd537"
PIN_MATHLIB="520045ab14e26149ee970e2e617ca04b09bde5d6"
PIN_LEAN="f054605aea4b840552cca2e725580bffd1e1b704"
ap=argparse.ArgumentParser()
for key in ("repo","upstream","mathlib","lean-bin","build"):
    ap.add_argument("--"+key,required=True,type=Path)
ap.add_argument("--threads",default=1,type=int)
ap.add_argument("--target",action="append",help="Override the default proof modules; repeat for multiple targets.")
a=ap.parse_args()
a.repo=a.repo.resolve();a.upstream=a.upstream.resolve();a.mathlib=a.mathlib.resolve()
a.lean_bin=a.lean_bin.resolve();a.build=a.build.resolve()
package=Path(__file__).resolve().parents[1]
source=package/"source"
adapters=package/"tools/import-adapters"
lookup=defaultdict(list)
for f in (a.repo/"research/2026-11-27-lean-mixed39").rglob("*.lean"):
    # Import-only adapters are selected explicitly below, not candidate originals.
    if "import-adapters" in f.parts:
        continue
    lookup[f.stem].append(f)
for f in (a.upstream/"Lean").rglob("*.lean"):
    lookup[".".join(f.relative_to(a.upstream/"Lean").with_suffix("").parts)].append(f)
for f in source.glob("*.lean"):
    lookup[f.stem]=[f]
for root,pin in ((a.upstream,PIN_UPSTREAM),(a.mathlib,PIN_MATHLIB)):
    got=subprocess.check_output(["git","rev-parse","HEAD"],cwd=root,text=True).strip()
    assert got==pin,(root,got,pin)
env=os.environ.copy();env["PATH"]=str(a.lean_bin)+":"+env["PATH"];env["LEAN_NUM_THREADS"]=str(a.threads)
lean=subprocess.check_output(["lean","--version"],env=env,text=True).strip()
assert PIN_LEAN in lean,lean
print(lean,flush=True)
src=a.build/"src";out=a.build/"lib";logs=a.build/"logs"
for p in (src,out,logs):p.mkdir(exist_ok=True,parents=True)
assert not any(out.rglob("*.olean")),"use an empty build directory"
mathpath=subprocess.check_output(["lake","env","printenv","LEAN_PATH"],cwd=a.mathlib,env=env,text=True).strip()
env["LEAN_PATH"]=str(out)+":"+mathpath
order=[];seen=set()
def visit(m):
    if m in seen:return
    seen.add(m)
    if m=="Mathlib" or m.startswith(("Mathlib.","Lean","Std","Init")): return
    assert len(lookup[m])==1,(m,lookup[m])
    original=lookup[m][0];rel=Path(*m.split(".")).with_suffix(".lean")
    f=original
    if m in ("HallRay.Basic","AdaptiveWidthProjection"):
        f=adapters/rel
        if m=="AdaptiveWidthProjection":
            strip=lambda p:"\n".join(l for l in p.read_text().splitlines() if not l.startswith("import "))
            assert strip(f)==strip(original),"adapter must change imports only"
        else:
            assert original.read_text().startswith("import Mathlib\n"),"unexpected upstream Basic source"
    for line in f.read_text().splitlines():
        if line.startswith("import "):
            for dep in line.removeprefix("import ").split("--",1)[0].split():visit(dep)
    order.append((m,original,f))
for m in (a.target or ["HazelGroupedCertificate19","HazelReceiptTransport19"]):visit(m)
manifest=[]
for i,(m,original,f) in enumerate(order):
    rel=Path(*m.split(".")).with_suffix(".lean")
    dst=src/rel;dst.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(f,dst)
    target=out/rel.with_suffix(".olean");target.parent.mkdir(exist_ok=True,parents=True)
    start=time.monotonic()
    with open(logs/(m+".log"),"w") as log:
        proc=subprocess.run(["lean","-o",str(target),str(rel)],cwd=src,env=env,stdout=log,stderr=subprocess.STDOUT)
    print(i+1,len(order),m,proc.returncode,round(time.monotonic()-start,1),flush=True)
    if proc.returncode:
        print((logs/(m+".log")).read_text()[-8000:]);raise SystemExit(proc.returncode)
    manifest.append(dict(module=m,source_sha256=hashlib.sha256(dst.read_bytes()).hexdigest(),
        original_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),
        olean_sha256=hashlib.sha256(target.read_bytes()).hexdigest()))
(a.build/"source-build-manifest.json").write_text(json.dumps(manifest,indent=2))
print("all",len(order),"custom proof modules built",flush=True)
