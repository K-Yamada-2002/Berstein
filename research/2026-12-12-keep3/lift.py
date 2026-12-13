"""Prepare a starting mask only. Fixed closure is verified separately."""
from pathlib import Path
from hashlib import sha256
import base64, json, lzma, sys

def geometry(name):
    data = json.loads(Path(name+'.json').read_text())
    raw = iter(Path(name+'.dat').read_text().splitlines())
    _, n, e, lo, hi, t, p, _ = next(raw).split()
    for i in range(int(t)+int(p)+int(hi)-int(lo)+2):
        next(raw)
    ends = []
    for _ in range(int(n)):
        next(raw)
        par, r, s, a, length = map(int, next(raw).split())
        tails = [next(raw) for _ in range(length)]
        rows = [next(raw) for _ in range(int(e))]
        l, h = map(int, rows[0].split()[-2:])
        ends.append((tails[l], tails[h]))
    return data, ends

def lift(base, original, new, out):
    data = b''.join(f.read_bytes() for f in sorted(Path(base).glob('rows.xz.b64.part-*')))
    rows = lzma.decompress(base64.b64decode(data))
    assert sha256(rows).hexdigest()=='38071eb3076031899cfc627e0dd4ed7251c415cb8504c50bcfdf58d45efb7a64'
    old, ends = geometry(original)
    meta, new_ends = geometry(new)
    stride = 8*old['width']
    assert old['width']==meta['width'] and old['pitch']==meta['pitch']
    n = len(ends)
    assert len(rows)==stride*n*n
    cells = []
    for i, word in enumerate(meta['prototypes']):
        prefix = max((p for p in old['live_contexts'] if word.endswith(p)), key=len)
        j = old['geometry'].index([prefix,len(word)%2,word[-2:]])
        if ends[j]!=new_ends[i]:
            print(i, meta['geometry'][i], 'reset')
            cells.append(None)
        else:
            cells.append(j)
    full = bytes([255])*stride
    with open(out, 'wb') as f:
        for a in cells:
            for b in cells:
                if a is None or b is None:
                    f.write(full)
                else:
                    start = (a*n+b)*stride
                    f.write(rows[start:start+stride])

if __name__ == '__main__':
    lift(*sys.argv[1:])
