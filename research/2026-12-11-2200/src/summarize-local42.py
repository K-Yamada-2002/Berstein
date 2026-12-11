from pathlib import Path
from json import loads,dumps
def read(p):
 try:return loads(p.read_text())
 except Exception:return None
for g in sorted(Path('local42').glob('*')):
 if not g.is_dir():continue
 for t in sorted(g.glob('4.*')):
  if not t.is_dir():continue
  ws=[]
  for line in (t/'scope.jsonl').read_text().splitlines() if (t/'scope.jsonl').exists() else ():
   try:ws.append(loads(line))
   except ValueError:pass
  e=(t/'exit').read_text().strip() if (t/'exit').exists() else None
  fold=read(t/'find.json') or {}
  p=read(t/'guard.py.json') or {};j=read(t/'guard.js.json') or {}
  print(dumps(dict(chart=g.name,target=t.name,code=e,physical=bool(read(t/'entry.audit.json')),
     visited_entry_cylinders=fold.get('visited'),guard_Python=p.get('passed'),
     guard_JavaScript=j.get('passed'),scope_last=ws[-2:] or None,
     guarded_window=(read(t/'entry.audit.json')or{}).get('interval'))))
