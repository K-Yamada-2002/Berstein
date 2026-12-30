"""Freeze a further positive prefix after a verified selected chain, then split remaining outside-backed groups."""
from pathlib import Path
from hashlib import sha256
import json,re,sys
name,prefix=sys.argv[1:3];parts=int(sys.argv[3]);s=Path('verify-batched-shards.py').read_text().split('args=sys.argv[1:]')[0];g={'__file__':str(Path('verify-batched-shards.py').resolve())};exec(compile(s,'verify-batched-shards.py','exec'),g)
p,_,a,b,nf,nc,pending,_=g['prefix_pending'](name,prefix);active,omitted=g['select_backed'](name,pending,True);pending=active|omitted;start=p['resume_stage'];assert start==6
raw=Path(name+'.raw').read_bytes();log=Path(name+'.log').read_bytes();rt=raw.decode('ascii');ls=log.decode('ascii').splitlines();assert f'resume from {start} flags {len(active)}'in ls
assert g['lines'](ls,'shard ')==[(a,b,nf,nc)]
initial=g['lines'](ls,'initial fail ');assert set(initial)==active and len(initial)==len(active)
m=re.match(r'^(.*?),"passes":\[',rt);assert m;h=json.loads(m.group(1)+'}');assert h['flags']==2512758 and h['histories']==5772 and h['cells']==len({r[:2]for r in active})
pos=m.end();m=re.match(r'\{"resolution":(\d+),"depth":(\d+),"cutoff":(\d+),"local":([01]),"verified":\[',rt[pos:]);assert m;params=list(map(int,m.groups()));assert params==[64,16,4,1];pos+=m.end();offset=pos;dec=json.JSONDecoder();positive=[];before=len(pending)
while pos<len(rt):
 try: cell,end=dec.raw_decode(rt,pos)
 except json.JSONDecodeError:break
 i,z,*fs=cell;got={(i,z,*f)for f in fs};assert got and got=={f for f in pending if f[:2]==(i,z)} and got<=active and len(got)==len(fs);pending-=got;active-=got;positive.append(cell);pos=end
 if pos<len(rt) and rt[pos]==',':pos+=1
 else:break
rf=name+'-postchain.raw';lf=name+'-postchain.log';Path(rf).write_bytes(raw);Path(lf).write_bytes(log)
p['post_chain']=dict(params=params,start=start,raw_file=rf,raw_sha256=sha256(raw).hexdigest(),log_file=lf,log_sha256=sha256(log).hexdigest(),entries_offset=offset,verified=positive,removed=before-len(pending),remaining_flags=len(pending));p['remaining_count']=len(pending)
cells={k:[]for k in sorted({r[:2]for r in active})}
for r in sorted(active):cells[r[:2]].append(r)
groups=[[]for _ in range(parts)]
for i,v in enumerate(cells.values()):groups[i%parts].extend(v)
p['batch_names']=[name+'b'+str(i)for i in range(parts)];Path(name+'-postchain-prefix.json').write_text(json.dumps(p,indent=2)+'\n')
for n,v in zip(p['batch_names'],groups):Path(n+'-select.txt').write_text(''.join(' '.join(map(str,r))+'\n'for r in sorted(v)))
print('partial positive',len(positive),'removed',before-len(pending),'omit',len(omitted),'batches',[(n,len(v),len({r[:2]for r in v}))for n,v in zip(p['batch_names'],groups)])
