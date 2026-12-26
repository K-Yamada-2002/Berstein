from pathlib import Path
import json,base64,lzma,hashlib
for r in json.load(open('witness-fragments.json')):
 text=''.join(Path(p).read_text().strip()for p in r['fragments'])
 data=lzma.decompress(base64.b64decode(text,validate=True))
 assert len(data)==r['bytes'] and hashlib.sha256(data).hexdigest()==r['sha256']
 Path(r['target']).write_bytes(data)
