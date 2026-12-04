import numpy as np,json
from pathlib import Path
s=json.load(open('donor/candidate.json'))['copied_base_states']
old=np.fromfile('donor/adopted.bin',dtype=np.uint8).reshape((len(s),len(s),281,32))
P=np.zeros((60,60,281,32),dtype=np.uint8)
for a,(i,_) in enumerate(s):
 for b,(j,_) in enumerate(s):
  P[i,j]|=old[a,b]
P.tofile('donor/base-pref.bin')
print('projected preference',int(P.sum()))
