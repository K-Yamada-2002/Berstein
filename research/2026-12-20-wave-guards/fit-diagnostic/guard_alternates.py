"""Use both pinned noncentral guard checkers on the candidate chain."""
from fractions import Fraction as F
from pathlib import Path
import json,subprocess,sys,concurrent.futures
from inspect_wave import LOW,BANS
p=Path('research/2026-12-04-finite-guard')
roles=['/'.join(x['pair']) for x in json.load(open(sys.argv[1]))['common_guard']['chain']]
def both(root):
    a=[str(LOW),'24',root,','.join(BANS)]
    A=json.loads(subprocess.check_output([sys.executable,'-B','-S',p/'finite-guard.py',*a]))
    B=json.loads(subprocess.check_output(['node',p/'check-directed.mjs',*a]))
    assert A['passed'] and B['passed']
    return [root,A['bulk']['cases'],B['bulk']['visits'],A['padding']['pairs']]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    print(json.dumps(list(pool.map(both,roles)),indent=2))
