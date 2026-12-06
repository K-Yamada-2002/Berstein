from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
import json,sys,subprocess
c=json.loads(Path('below-w13/short.json').read_text())
orig='1313,21312,311131213,312131113,3131,131212131,2121311131212'
def one(x):
 p=subprocess.run([sys.executable,'research/2026-12-01-evening-numerical/source/guard-fast.py',orig+','+','.join(x),'111321/121331'],capture_output=True,text=True,timeout=20)
 try:
  t=json.loads(p.stdout)
  return dict(add=x,radicals=t['radicals'],upper=t['upper'],display=t['display'],good=F(t['upper'])<=F('4.37363'))
 except Exception:
  return dict(add=x,error=p.stderr[-1200:])
with ThreadPoolExecutor(max_workers=4)as e:
 for t in e.map(one,c):print(json.dumps(t),flush=True)
