from pathlib import Path
import json,sys,subprocess
kind,k=sys.argv[1:]
base=Path(f'lower{kind}_true')
receipt=Path('analysis/receipts/sparse12-root-audit.json' if kind=='B' else 'lowerA_true/audit.sparse9/exact-guard.json')
rootjson=json.load(open(receipt))['roots']
wanted=[tuple(map(int,line.split())) for line in (base/'roots.targets').read_text().splitlines()]
roots=[]
for r,a,b in wanted:
  for x in rootjson:
   if x['row']==r and x['band_atoms'][0]<=a<b<=x['band_atoms'][1]:
    roots.append([None,None,*x['pair'],r,[a,b]])
assert len(roots)==len(wanted)
snapshot=base/f'sparse{k}'
assert (snapshot/'COMPLETE').exists()
audit=snapshot/'selected-roots.json'
audit.write_text(json.dumps(roots))
out=subprocess.check_output(['python3','true-context-root.py',str(base/'chart'),str(snapshot/'next.rows'),str(audit)])
(snapshot/'selected-root-guard.json').write_bytes(out)
print([(x['row'],x['inward_18dp'])for x in json.loads(out)['roots']])
