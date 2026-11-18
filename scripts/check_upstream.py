#!/usr/bin/env python3
"""Check the source pin and prevent silent execution against a modified snapshot."""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PIN = '3d149dc34f94e67fee0bd2a9a51642a9ba8fd537'

def main():
    upstream = ROOT / 'upstream'
    if not (upstream / '.git').exists():
        raise SystemExit('Initialize source first: git submodule update --init upstream')
    def git(*args):
        return subprocess.check_output(['git', '-C', str(upstream), *args], text=True).strip()
    if git('rev-parse', 'HEAD') != PIN:
        raise SystemExit('Unexpected upstream commit; review and record source changes before use')
    if git('status', '--porcelain', '--untracked-files=normal'):
        raise SystemExit('Upstream has local changes; record a patch and use an explicit experimental worktree')
    for name in ('Markov_interior/old/verify.py', 'Freiman/verify.py', 'doc/lemma2_schecker.tex'):
        if not (upstream/name).is_file():
            raise SystemExit('Required file missing: '+name)
    print('Pinned upstream is complete and clean: '+PIN)

if __name__ == '__main__':
    main()
