from pathlib import Path
import subprocess,hashlib,json
W=Path('.');source=W/'rank06.ids';F=list(map(int,source.read_text().splitlines()))
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb')as f:
  while x:=f.read(1<<20):h.update(x)
 return h.hexdigest()
ranges=[(a,a+20000,5000,'')for a in range(200000,440000,20000)]+[(610000,616495,2000,'.direct')]
manifests=[[],[]]
for lo,hi,step,tag in ranges:
 parent=f'rank06-{lo}-{hi}';p=W/(parent+tag+'.trace.zst')
 e=W/(parent+('.direct.emitter.exit' if tag else '.emit31.exit'))
 assert e.read_text().strip()=='0 0'
 log=W/(parent+tag+'.emitter.log');stat=json.loads(log.read_text().strip().splitlines()[-1]);assert stat['cells']==hi-lo and stat['failures']==0
 h=sha(p);proc=subprocess.Popen(['zstd','-dc',str(p)],stdout=subprocess.PIPE)
 idx=lo;out=None;base=None;seen=0
 def flush():
  global out
  if out is None:return
  out.close()
  assert subprocess.run(['zstd','-3','-T1','-q','-f',base+'.trace','-o',base+'.trace.zst']).returncode==0
  spec=dict(rank=6,start=left,end=right,parent=parent+tag,parent_trace_sha256=h,parent_emitter_log_sha256=sha(log),parent_emit_exit_sha256=sha(e),
            ids_sha256=sha(base+'.ids'),uncompressed_sha256=sha(base+'.trace'),compressed_sha256=sha(base+'.trace.zst'))
  Path(base+'.split31.json').write_text(json.dumps(spec,indent=2)+'\n')
  manifests[0 if lo<320000 else 1].append((base+'.ids',base+'.trace'))
  out=None
 for line in proc.stdout:
  if line.startswith(b'R '):
   rid=int(line.split()[1]);assert idx<hi and rid==F[idx],(p,idx,rid)
   if (idx-lo)%step==0:
    flush();left=idx;right=min(hi,idx+step);base=f'rank06-{left}-{right}'
    ids=W/(base+'.ids');content=''.join(f'{x}\n'for x in F[left:right])
    if ids.exists():assert ids.read_text()==content
    else:ids.write_text(content)
    out=open(base+'.trace','wb')
   idx+=1
  else:assert out is not None
  out.write(line)
 assert idx==hi and proc.wait()==0
 flush();print(parent,hi-lo,'split',flush=True)
for i,m in enumerate(manifests):
 Path(f'rank06-regular31-{i}.manifest').write_text(''.join(f'{a} {b}\n'for a,b in m))
print('prepared',len(manifests[0]),len(manifests[1]))
