from pathlib import Path
s=Path('verify-mixed-shards.py').read_text()
a='def cold(name,prefix):';b='def cold(name,prefix,select=False):';assert s.count(a)==1;s=s.replace(a,b)
a=" require(len(pending)==old['remaining_count'],name+' cold count')\n require((root/(name+'.status')).read_text().strip()=='0',name+' status')"
b=""" require(len(pending)==old['remaining_count'],name+' cold count')
 # It is unnecessary to repeat jobs already discharged by the complete,
 # fixed supplementary replay. Keep whole cells whenever any obligation
 # of the cell is not on that supplementary input list.
 omitted=set()
 if select:
  backing=set(rows(root/'pending'))
  extras=pending-backing
  require(bool(extras),name+' no selective work needed')
  cells={q[:2] for q in extras}
  active={q for q in pending if q[:2] in cells}
  omitted=pending-active
  require(omitted<=backing and active|omitted==pending and active.isdisjoint(omitted),name+' exact selective partition')
  pending=active
 require((root/(name+'.status')).read_text().strip()=='0',name+' status')"""
assert s.count(a)==1;s=s.replace(a,b)
a="return dict(name=name,range=[a,b],flags=nf,cuts=nc,stages=stage_log,remaining=len(pending),cross=cross,reserved=res,raw_sha256=sha256(raw).hexdigest(),prefix_sha256=sha256(old_bytes).hexdigest()),pending"
b="""return dict(name=name,range=[a,b],flags=nf,cuts=nc,stages=stage_log,remaining=len(pending)+len(omitted),selected=select,supplement_omitted=len(omitted),cross=cross,reserved=res,raw_sha256=sha256(raw).hexdigest(),prefix_sha256=sha256(old_bytes).hexdigest()),pending|omitted"""
assert s.count(a)==1;s=s.replace(a,b)
a=" if ':' in n:r,pending=cold(*n.split(':',1))\n else:r,pending=verify(n)"
b=""" if n.count(':')==2:
  name,prefix,mode=n.split(':');require(mode=='select',name+' select mode');r,pending=cold(name,prefix,True)
 elif ':' in n:r,pending=cold(*n.split(':',1))
 else:r,pending=verify(n)"""
assert s.count(a)==1;s=s.replace(a,b)
Path('verify-selective-shards.py').write_text(s)
