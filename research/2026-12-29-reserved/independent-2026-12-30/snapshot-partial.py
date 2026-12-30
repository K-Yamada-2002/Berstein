"""Capture complete positive cells from an unfinished pass. No failed/unemitted cell is credited."""
from pathlib import Path
import sys,json,re,hashlib
name,prefix=sys.argv[1:]
root=Path('.');p=json.loads(Path(prefix).read_bytes());assert 'partial_stage' not in p
pending={tuple(f) for f in p['initial_pending']}
for st in p['complete_stages']:
 for i,z,*v in st['stage']['verified']:
  got={(i,z,*f) for f in v};assert len(got)==len(v) and got=={f for f in pending if f[:2]==(i,z)}
  pending-=got
 assert len(pending)==st['remaining_flags']
assert len(pending)==p['remaining_count']
raw=(root/(name+'.raw')).read_bytes();log=(root/(name+'.log')).read_text().splitlines()
start=next((int(l.split()[2]) for l in log if l.startswith('resume from ')),0)
text=raw.decode('ascii');m=re.match(r'^(.*?),"passes":\[',text);assert m
pos=m.end();n=0;dec=json.JSONDecoder()
while pos<len(text):
 try: ob,end=dec.raw_decode(text,pos)
 except json.JSONDecodeError:break
 n+=1;pos=end
 if pos<len(text) and text[pos]==',':pos+=1
 else:break
assert start+n==p['resume_from'],(start,n,p['resume_from'])
m=re.match(r'\{"resolution":(\d+),"depth":(\d+),"cutoff":(\d+),"local":([01]),"verified":\[',text[pos:]);assert m
params=list(map(int,m.groups()));expected=[[16,8,6,0],[16,12,6,0],[16,12,5,0],[16,12,5,1],[16,12,4,0],[32,14,4,1],[64,16,4,1]]
assert params==expected[p['resume_from']]
start_entries=pos+m.end();pos=start_entries;positive=[];before=len(pending)
while pos<len(text):
 try: cell,end=dec.raw_decode(text,pos)
 except json.JSONDecodeError:break
 i,z,*fs=cell; got={(i,z,*f) for f in fs}
 assert got and len(got)==len(fs) and got=={f for f in pending if f[:2]==(i,z)}
 pending-=got;positive.append(cell);pos=end
 if pos<len(text) and text[pos]==',':pos+=1
 else:break
snap=name+'-partial-raw.txt';(root/snap).write_bytes(raw)
p['partial_stage']=dict(params=params,verified=positive,raw_file=snap,raw_sha256=hashlib.sha256(raw).hexdigest(),entries_offset=start_entries,discharged=before-len(pending),remaining_flags=len(pending));p['remaining_count']=len(pending)
(root/(name+'-partial-prefix.json')).write_text(json.dumps(p,indent=2)+'\n')
(root/(name+'-partial-resume.txt')).write_text(''.join(' '.join(map(str,r))+'\n'for r in sorted(pending)))
owner={tuple(map(int,l.split()))for l in (root/'pending').read_text().splitlines()};cells={r[:2]for r in pending-owner};active={r for r in pending if r[:2]in cells};omitted=pending-active;assert omitted<=owner
(root/(name+'-partial-select.txt')).write_text(''.join(' '.join(map(str,r))+'\n'for r in sorted(active)))
print(name,'stage',p['resume_from'],'explicit positive cells',len(positive),'discharged',before-len(pending),'active',len(active),'omitted',len(omitted),'outside cells',len(cells))
