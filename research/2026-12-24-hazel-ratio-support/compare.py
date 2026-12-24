"""Exact streaming union/intersection of sorted (row,atom) witnesses."""
from pathlib import Path
import json,sys
def read(p):
    prev=(-1,-1)
    for l in open(p):
        v=tuple(map(int,l.split()[:2]));assert prev<v
        prev=v;yield v
def main(a,b):
    A=iter(read(a));B=iter(read(b));x=next(A,None);y=next(B,None);na=nb=both=0
    while x is not None or y is not None:
        if y is None or (x is not None and x<y):na+=1;x=next(A,None)
        elif x is None or y<x:nb+=1;y=next(B,None)
        else:na+=1;nb+=1;both+=1;x=next(A,None);y=next(B,None)
    print(json.dumps(dict(discrete=na,continuous=nb,intersection=both,new=nb-both,discrete_only=na-both,union=na+nb-both),indent=2))
if __name__=='__main__':main(*sys.argv[1:])
