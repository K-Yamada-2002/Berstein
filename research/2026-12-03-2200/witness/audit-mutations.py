from pathlib import Path
import importlib.util,sys,json,copy
s=importlib.util.spec_from_file_location('checker',Path('check-paths.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
q=m.Check('../orig/candidate.dat','varied-seed.bin')
rows=[json.loads(a)for a in Path('varied-rows.ndjson').read_text().splitlines()]
accepted=sum(1 for row in rows if q.row(row,None))
overlap=None;bin_attack=None
for o in rows:
 if len(o[3])>=3 and overlap is None:
  y=copy.deepcopy(o);y[3].pop(1)
  try:q.row(y,None)
  except AssertionError:overlap={'geometry':o[0],'bin':o[1],'type':o[2],'original_vertices':len(o[3])}
 if bin_attack is None and o[3][0][-2]<o[3][0][-1]:
  y=copy.deepcopy(o);y[3][0][-2]+=1
  try:q.row(y,None)
  except AssertionError:bin_attack={'geometry':o[0],'bin':o[1],'type':o[2]}
 if overlap and bin_attack:break
assert overlap and bin_attack and accepted==len(rows)
print(json.dumps({'replayed_rows':accepted,'multi_vertex_paths':sum(len(x[3])>1 for x in rows),
 'max_vertices':max(map(lambda x:len(x[3]),rows)),'deleted_internal_overlap_rejected':overlap,'missing_destination_bin_rejected':bin_attack,
 'no_recursive_closure_asserted':True}))
