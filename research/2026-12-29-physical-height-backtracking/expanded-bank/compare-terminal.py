from pathlib import Path
import json,sys
a,b=(json.load(open(n)) for n in sys.argv[1:3])
assert len(a)==len(b)==13
for x,y in zip(a,b):
 assert {k:v for k,v in x.items() if k!='outside_rows'}=={k:v for k,v in y.items() if k!='outside_rows'}
 # Different search order may select different representatives for a destination.
 assert {k:v[0] for k,v in x['outside_rows'].items()}=={k:v[0] for k,v in y['outside_rows'].items()}
 assert x['outside']>=5
print('All terminal external destination sets, earliest depths and exact coordinates agree.')
