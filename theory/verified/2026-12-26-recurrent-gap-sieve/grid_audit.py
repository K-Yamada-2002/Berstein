#!/usr/bin/env python3
from fractions import Fraction as F
import json,sys
n=0
for line in open(sys.argv[1]):
 r=json.loads(line);lo,hi=F(1,4),F(4,5)
 for d in r['word'][::-1]:lo,hi=1/(int(d)+hi),1/(int(d)+lo)
 a,b,c,d=(F(q,2**60) for q in r['grid'])
 assert a<=lo<=b and c<=hi<=d;n+=1
assert n==1200
print('1200 independent exact grid enclosures accepted')
