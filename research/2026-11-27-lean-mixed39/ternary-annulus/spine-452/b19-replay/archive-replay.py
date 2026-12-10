"""Retain each scope's raw Lean ready/result and witness-generator summary."""
from pathlib import Path
import json,re,sys
mode,src,dest=sys.argv[1:]
a,b=Path(src),Path(dest)
if mode=='pack':
    with b.open('w') as out:
        for p in sorted(a.glob('range-*.pass')):
            assert re.fullmatch(r'range-\d+-\d+',p.stem)
            text=p.with_suffix('.lean').read_text()
            assert text.endswith(p.read_text())
            e=json.loads(p.with_suffix('.export').read_text().splitlines()[-1])
            out.write(json.dumps([p.stem,text,e],separators=(',',':'))+'\n')
elif mode=='unpack':
    b.mkdir()
    for row in a.read_text().splitlines():
        name,received,summary=json.loads(row)
        assert re.fullmatch(r'range-\d+-\d+',name)
        p=b/name
        with p.with_suffix('.lean').open('x') as f: f.write(received)
        with p.with_suffix('.pass').open('x') as f: f.write(received.splitlines(keepends=True)[-1])
        with p.with_suffix('.export').open('x') as f: f.write(json.dumps(summary)+'\n')
else:
    raise SystemExit('expected pack or unpack')
