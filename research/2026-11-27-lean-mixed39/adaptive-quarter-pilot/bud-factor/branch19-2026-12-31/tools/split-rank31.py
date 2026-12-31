from pathlib import Path
import sys,subprocess,hashlib,json
rank,start,stop,step=map(int,sys.argv[1:]);n=f'{rank:02d}'
assert 1<=rank<=19 and start%20000==0 and start<stop
F=list(map(int,Path(f'rank{n}.ids').read_text().splitlines()))
assert stop<=len(F)
def sha(p):
 with open(p,'rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
manifest=[]
for lo in range(start,stop,20000):
 hi=min(lo+20000,stop);parent=f'rank{n}-{lo}-{hi}'
 p=Path(parent+'.trace.zst')
 assert Path(parent+'.emit31.exit').read_text().strip()=='0 0'
 log=Path(parent+'.emitter.log');stat=json.loads(log.read_text().strip().splitlines()[-1]);assert stat['cells']==hi-lo and stat['failures']==0
 hp=sha(p);proc=subprocess.Popen(['zstd','-dc',str(p)],stdout=subprocess.PIPE)
 idx=lo;out=None;base=None
 def flush():
  global out
  if out is None:return
  out.close()
  subprocess.run(['zstd','-3','-T1','-q','-f',base+'.trace','-o',base+'.trace.zst'],check=True)
  spec=dict(rank=rank,start=left,end=right,parent=parent,parent_trace_sha256=hp,parent_emitter_log_sha256=sha(log),
        parent_emit_exit_sha256=sha(parent+'.emit31.exit'),ids_sha256=sha(base+'.ids'),uncompressed_sha256=sha(base+'.trace'),compressed_sha256=sha(base+'.trace.zst'))
  Path(base+'.split31.json').write_text(json.dumps(spec,indent=2)+'\n')
  manifest.append((base+'.ids',base+'.trace'));out=None
 for line in proc.stdout:
  if line.startswith(b'R '):
   rid=int(line.split()[1]);assert idx<hi and rid==F[idx]
   if (idx-lo)%step==0:
    flush()
    left=idx;right=min(hi,idx+step);base=f'rank{n}-{left}-{right}'
    ids=Path(base+'.ids');v=''.join(f'{x}\n'for x in F[left:right])
    if ids.exists():assert ids.read_text()==v
    else:ids.write_text(v)
    out=open(base+'.trace','wb')
   idx+=1
  else:assert out is not None
  out.write(line)
 assert idx==hi and proc.wait()==0
 flush();print(parent,hi-lo,'split',flush=True)
Path(f'rank{n}-regular31-{start}-{stop}.manifest').write_text(''.join(f'{a} {b}\n'for a,b in manifest))
print(len(manifest),'batches')
