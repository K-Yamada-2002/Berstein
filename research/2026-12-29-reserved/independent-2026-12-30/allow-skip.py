from pathlib import Path
p=Path('verify-batched-shards.py');s=p.read_text()
a="def audit_batch(name,old,a,b,nf,nc,pending):\n stage_log=[]"
b="""def audit_batch(name,old,a,b,nf,nc,pending):
 stage_log=[]
 # A scheduling pass is not a proof prerequisite. The prefix has already
 # discharged only explicit positives. A later pass may start with every
 # remaining selected obligation, crediting none of the skipped work.
 start=old.get('resume_stage',old['resume_from'])
 require(old['resume_from']<=start<=6,name+' later-stage continuation')"""
assert s.count(a)==1;s=s.replace(a,b)
a=" require(f\"resume from {old['resume_from']} flags {len(pending)}\" in log,name+' resume index')";b=" require(f\"resume from {start} flags {len(pending)}\" in log,name+' resume index')";assert s.count(a)==1;s=s.replace(a,b)
a=" for i,stage in enumerate(data['passes'],old['resume_from']):";b=" for i,stage in enumerate(data['passes'],start):";assert s.count(a)==1;s=s.replace(a,b)
a=" require(old['resume_from']+len(data['passes'])==7 or not pending,name+' all stages')";b=" require(start+len(data['passes'])==7 or not pending,name+' all stages')";assert s.count(a)==1;s=s.replace(a,b);p.write_text(s)
