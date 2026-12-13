"""Replay a fixed certificate with the unchanged adaptive checker."""
import base64
from fractions import Fraction as Q
import hashlib
import json
import lzma
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SRC = HERE.parent / '2026-11-29-evening-palindrome' / 'src'
CHECKER = HERE.parent / '2026-12-12-adaptive-bins'
GUARD = HERE.parent / '2026-12-04-finite-guard'
BANS = '1313,3131,21312,31113121,12131113,21113121,12131112,1111131213,3121311111,1111131212,2121311111'
LOW = '21753533971/5000000000'
HIGH = '435373/100000'
GRAPH = 'c6be1fe4d098b88110e4873c0d5544661ff9628808d6d23ea02ecf845864e84d'
MASK = '38071eb3076031899cfc627e0dd4ed7251c415cb8504c50bcfdf58d45efb7a64'

def run(*args):
    return subprocess.check_output(args, text=True)

def replay():
    if not __debug__:
        raise RuntimeError('assertions must be enabled')
    os.environ.pop('PYTHONOPTIMIZE', None)
    py = (sys.executable, '-B')
    run(*py, ROOT/'scripts/check_upstream.py')
    run(*py, SRC/'generate-selective.py', 'orig', BANS, '--memory', '2', '--depth', '4',
        '--spine', '10', '--grid', '64', '--width', '155', '--pitch', '509/500',
        '--shape-steps', '12')
    run(*py, SRC/'bands-atomic.py', 'orig', 'atom')
    run(*py, SRC/'add-balanced.py', 'atom', 'graph', '3/2')
    assert hashlib.sha256(Path('graph.dat').read_bytes()).hexdigest() == GRAPH
    meta = json.loads(Path('graph.json').read_text())
    n, w = len(meta['geometry']), meta['width']
    assert (n, w, meta['grid'], meta['pitch']) == (96, 155, 64, '509/500')
    assert meta['forbidden'] == sorted(BANS.split(','))
    rows = lzma.decompress(base64.b64decode(b''.join(
        b''.join(f.read_bytes().split()) for f in sorted(HERE.glob('rows.xz.b64.part-*'))),
        validate=True))
    assert len(rows) == n*n*w*8 and hashlib.sha256(rows).hexdigest() == MASK
    Path('rows').write_bytes(rows)
    payload = json.loads((HERE/'chain.json').read_text())
    assert Q(payload['upper']) == Q(HIGH) and Q(payload['guard_floor']) == Q(LOW)
    chain = payload['chain']
    assert len(chain) == 3 and [r[2:7] for r in chain] == [
        ['111211','121121',3472,-35,1], ['111211','12113',3483,-36,1],
        ['12112','11122',1472,-9,3]]
    Path('entry.json').write_text(json.dumps({'chain': [r[:8] for r in chain]}))
    geometry = json.loads(run(*py, SRC/'audit-input-unfolded.py', 'graph.dat', 'graph.json', 'entry.json'))
    assert geometry['concrete_chain_exact_shape'] == 3
    expand = [bytes((x>>j)&1 for j in range(8)) for x in range(256)]
    with open('entry.bin', 'wb') as f:
        for start in range(0, len(rows), w*8):
            f.write(b''.join(expand[x] for x in rows[start:start+w*8]))
            f.write(bytes(64*(w+1)))
    old = (SRC/'audit-root-families.mjs').read_text()
    assert old.count('t===32') == 1
    Path('entry.mjs').write_text(old.replace('t===32','t===64'))
    roots = ['111211/121121', '111211/12113', '12112/11122']
    entry = json.loads(run('node', 'entry.mjs', 'graph.dat', 'graph.json', 'entry.bin',
                           HERE/'chain.json', LOW, HIGH, ','.join(roots)))
    assert entry['exact'] and entry['root_rows'] == 3
    gp, gn = [], []
    for root in roots:
        args = (LOW, '18', root, BANS)
        g = json.loads(run(*py, GUARD/'finite-guard.py', *args))
        h = json.loads(run('node', GUARD/'check-directed.mjs', *args))
        assert g['passed'] and h['passed'] and len(g['near']) == len(h['near']) == 36
        assert g['padding']['pairs'] == 2401 and g['padding']['separator'] == 10
        gp.append(g)
        gn.append(h)
    assert Q(LOW) < Q('4.3537268101') < Q(HIGH)
    Path('cuts').write_text(run(*py, CHECKER/'cuts.py', 'graph.json', '4'))
    run(os.environ.get('CXX', 'c++'), '-std=c++17', '-O3', '-I', SRC, CHECKER/'verify.cpp', '-o', 'check')
    closure = json.loads(run('./check', 'graph.dat', 'cuts', 'rows'))
    assert closure['failures'] == 0 and closure['rows'] == 71670397
    return dict(date='2026-12-12', range=[LOW,HIGH], graph_sha256=GRAPH, mask_sha256=MASK,
                geometry=geometry, entry=entry, closure=closure, guard_python=gp, guard_node=gn)

if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as d:
        os.chdir(d)
        print(json.dumps(replay(), indent=2))
