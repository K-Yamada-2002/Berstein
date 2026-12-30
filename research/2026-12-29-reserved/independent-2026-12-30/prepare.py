import sys,pathlib,json,hashlib
sys.path.insert(0,str(pathlib.Path('research/2026-12-29-reserved').resolve()))
import importlib.util
spec=importlib.util.spec_from_file_location("reserved_verify", pathlib.Path("research/2026-12-29-reserved/verify.py").resolve())
verify=importlib.util.module_from_spec(spec); spec.loader.exec_module(verify)
root=pathlib.Path('../resrun').resolve()
cache=pathlib.Path('../rescache/state').resolve()
saved,args,_,_=verify.ordinary.scan.pins(root,cache,True)
main,fwd=verify.ordinary.sources(root)
baseline,pending=verify.ordinary.audit(root)
holes,combined,selected=verify.extend.prepare(root,verify.EDITS,pending)
verify.additional(pending,holes,combined,root)
for cross in (False,True):
 p=verify.extend.write(root,combined,selected['histories']['exclusions'],cross)
 (root/('cross.cpp' if cross else 'normal.cpp')).write_bytes(p.read_bytes())
(root/'args').write_text(' '.join(map(str,args)))
(root/'suppargs').write_text(' '.join(map(str,[*args[:-1],holes,combined])))
print('prepared',selected)
