import hashlib,lzma,json,base64,sys
from pathlib import Path
root,name,dest=sys.argv[1:]
meta=json.loads(Path(root,name+'.json').read_text())
parts=sorted(Path(root).glob(name+'.b64.part-*'))
assert len(parts)==meta['parts']
data=lzma.decompress(base64.b64decode(b''.join(p.read_bytes() for p in parts)))
assert len(data)==meta['byte_count'] and data.count(1)==meta['adopted']
assert hashlib.sha256(data).hexdigest()==meta['mask_sha256']
Path(dest).write_bytes(data)
