from pathlib import Path
from hashlib import sha256
import json
p=Path(__file__).resolve().parent
m=json.load(open(p/'meta.json'))
R=[]
for i in range(m['parts']):R.extend(json.load(open(p/f'records-{i:03}.json')))
assert len(R)==m['record_count']
D={k:(R if k=='records'else m['nonrecord_fields'][k])for k in m['ordered_keys']}
s=(json.dumps(D,indent=2)+'\n').encode()
assert sha256(s).hexdigest()==m['full_sha256']
print(s.decode(),end='')
