from pathlib import Path
import json, re
D=Path('deliver');p=D/'receipts/run-status.json';j=json.loads(p.read_text())
L=['| Trial | Sampled cells | Losses | Unset reachable | Exit |','|---|---:|---:|---:|---|']
for x in j['scopes']:
 t=next((r for r in reversed(x['tail']) if 'cells'in r),{});rs=x['reach'] or {}
 f=lambda x:f'{x:,}' if x is not None else '—'
 L.append('| '+x['chart']+' / '+x['stage']+' | '+f(t.get('cells'))+' | '+f(t.get('failed'))+' | '+f(rs.get('unset'))+' | '+str(x['exit'] or 'active at receipt')+' |')
P=set()
for b in (Path('charts'),Path('local42'),Path('local-receipts')):
 for x in b.rglob('*'):
  if x.is_file() and re.search(r'\.time($|\.)',x.name):P.add(x)
s=[]
for f in sorted(P):
 m=re.findall(r'\breal ([0-9.]+) user ([0-9.]+) sys ([0-9.]+)',f.read_text(errors='replace'))
 if m:s.append((f,*map(float,m[-1])))
M='\n'.join(L)
footer=f'\nTiming receipt: {len(s)} completed process commands report {sum(r[2] for r in s):.1f} seconds of user-mode CPU and {sum(r[3] for r in s):.1f} seconds of system CPU, across overlapping intervals. This is not elapsed time or an effort guarantee. In-flight commands and uninstrumented preparation are excluded.\n'
(D/'receipts/process-times.tsv').write_text('path\twall_s\tuser_cpu_s\tsystem_cpu_s\n'+''.join('\t'.join(map(str,q))+'\n'for q in s))
print(M+'\n'+footer)
