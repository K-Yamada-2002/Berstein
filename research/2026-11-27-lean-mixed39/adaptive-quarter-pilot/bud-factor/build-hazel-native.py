#!/usr/bin/env python3
"""Compile the exact kernel-built replay source to a native executable.

This uses the pinned Lean compiler and official mathlib cache's C files.
Execution is still in the runtime trust boundary, not kernel reduction of
all row certificates. Compare native and interpreter receipts on controls
before bulk execution. No proof theorem or new axiom is introduced here.

Usage: build-hazel-native.py build mathlib lean_bin_directory out [jobs]
"""
from pathlib import Path
import concurrent.futures,hashlib,json,os,subprocess,sys
build,mathlib,tool,out=[Path(x).resolve()for x in sys.argv[1:5]]
jobs=int(sys.argv[5])if len(sys.argv)>5 else 5
assert jobs>0
assert subprocess.check_output(['git','-C',str(mathlib),'rev-parse','HEAD'],text=True).strip()=='520045ab14e26149ee970e2e617ca04b09bde5d6'
assert 'commit f054605aea4b840552cca2e725580bffd1e1b704' in subprocess.check_output([str(tool/'lean'),'--version'],text=True)
out.mkdir(exist_ok=False,parents=True)
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
path='.:'+':'.join(map(str,[mathlib/'.lake/build/lib/lean',*sorted((mathlib/'.lake/packages').glob('*/.lake/build/lib/lean'))]))
env=dict(os.environ,LEAN_PATH=path)
files=[p for p in (mathlib/'.lake/build/ir').rglob('*.c')if 'Cache' not in p.parts]
for p in (mathlib/'.lake/packages').iterdir():files.extend((p/'.lake/build/ir').rglob('*.c'))
files=sorted(set(files))
# The exact targeted cache list recorded in native-mathlib-modules.txt
# is needed to match the reported dependency set. Other caches may have
# more files; avoid silently including programs with a C entry point.
assert all(b'\nint main(' not in p.read_bytes()for p in files)
def dep(p):
 rel=str(p.relative_to(mathlib));o=out/('dep-'+hashlib.sha256(rel.encode()).hexdigest()[:24]+'.o')
 subprocess.run([str(tool/'leanc'),'-c','-O1','-DLEAN_EXPORTING','-fPIC',str(p),'-o',str(o)],check=True)
 return dict(relative=rel,source_sha256=sha(p),object=o.name,object_sha256=sha(o))
def local(p):
 rel=str(p.relative_to(build).with_suffix(''));src=p.with_suffix('.lean')
 key=hashlib.sha256(rel.encode()).hexdigest()[:20];c=out/('local-'+key+'.c');o=out/('local-'+key+'.o')
 with (out/f'{key}.lean.log').open('w')as f:
  subprocess.run([str(tool/'lean'),'-c',str(c),str(src.relative_to(build))],cwd=build,env=env,stdout=f,stderr=subprocess.STDOUT,check=True)
 subprocess.run([str(tool/'leanc'),'-c','-O2','-DLEAN_EXPORTING','-fPIC',str(c),'-o',str(o)],check=True)
 return dict(module=rel,source_sha256=sha(src),olean_sha256=sha(p),c_sha256=sha(c),object=o.name,object_sha256=sha(o))
with concurrent.futures.ThreadPoolExecutor(max_workers=jobs)as ex:
 deps=list(ex.map(dep,files))
with concurrent.futures.ThreadPoolExecutor(max_workers=min(jobs,2))as ex:
 custom=list(ex.map(local,sorted(build.rglob('*.olean'))))
assert any(x['module']=='HazelStreamReplay'for x in custom)
objects=[str(out/r['object'])for r in deps+custom]
# Use the same Lean compiler driver as the interpreted replay.
subprocess.run([str(tool/'leanc'),'-O2','-o',str(out/'hazel-native'),*objects],check=True)
(out/'native-build-manifest.json').write_text(json.dumps(dict(mathlib_count=len(deps),dependencies=deps,custom=custom,
 native_sha256=sha(out/'hazel-native')),indent=2)+'\n')
print('native executable',out/'hazel-native','sha256',sha(out/'hazel-native'))
