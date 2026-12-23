"""Separate syntactically complete row trees from interrupted/failed trees.
Only the Lean checker establishes mathematical acceptance of a tree.
Usage: input.trace positive.trace positive.ids incomplete.ids
"""
from pathlib import Path
import sys
src,good,ids,bad=map(Path,sys.argv[1:])
def complete(lines):
    slots=1;opened=False
    for line in lines[1:]:
        t=line.split()
        if t[0]=='B':
            if opened or slots<=0:return False
            slots-=1;opened=True
        elif t[0]=='D':
            if not opened:return False
        elif t[0] in ('E','S'):
            if not opened:return False
            opened=False
            if t[0]=='S':slots+=2
        else:return False
    return slots==0 and not opened
def flush(lines,g,h,b):
    if not lines:return
    i=lines[0].split()[1]
    if complete(lines):
        g.writelines(lines);h.write(i+'\n')
    else:b.write(i+'\n')
with src.open() as f,good.open('w') as g,ids.open('w') as h,bad.open('w') as b:
    lines=[]
    for line in f:
        if line.startswith('R '):
            flush(lines,g,h,b)
            lines=[]
        lines.append(line)
    flush(lines,g,h,b)
