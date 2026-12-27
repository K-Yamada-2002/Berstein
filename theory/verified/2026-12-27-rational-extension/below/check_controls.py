from verify import check_row
import json
records=[]
for row in open('graph-small-controls.txt'):
 if row.split()[1]=='F':
  q,kind,margin,centers,det=check_row(row)
  records.append(dict(q=str(q),kind=kind,margin=str(margin),centers=centers,det=det))
assert len(records)==2
print(json.dumps(records,indent=2))
