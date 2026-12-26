"""Independent raw-language proof of compact equivalent and union envelopes."""
from pathlib import Path
import json,sys
from fractions import Fraction as F
from audit_literal import graph,distances,integer_cap,compare
raw=Path('../repo/research/2026-12-20-width/search/languages.txt').read_text().splitlines()
old={}
for n,line in enumerate(raw):
 if line.startswith(tuple('cp'+str(x)+' 'for x in (12,20))):
  b=raw[n-1].split()[3:];old[line.split()[0]]=sorted(set(b)|{w[::-1]for w in b})
def load(x):return old.get(x)or json.load(open(x))['bans']
def words(B,n):
 # Independent literal de Bruijn graph, not discovery set-of-states automaton.
 # Every live path of n digits is an actual word; dedup by explicit label.
 W,E,G=graph(B);paths={(i,'')for i in range(len(W))}
 # Use shorter state context if n exceeds graph length only; direct suffix-state
 # enumeration can extract subwords from live words and append labels.
 # For n <= len(W[0]), every actual n-word is suffix of some live context.
 L=len(W[0])
 if n<=L:return {w[-n:]for w in W}
 cur={(i,w)for i,w in enumerate(W)}
 for _ in range(n-L):cur={(j,w+str(d))for i,w in cur for d,j in E[i]}
 return {w for i,w in cur}
def envelope(Bs,C,L):
 # Every actual L-word in any source is allowed by the emitted envelope.
 # Conversely every syntactically legal L-word in C must be a source word.
 A=set.union(*(words(B,L)for B in Bs))
 W=['']
 for k in range(L):W=[w+d for w in W for d in '123' if not any((w+d).endswith(b)for b in C)]
 assert set(W)==A
 return len(W)
def cap(B):
 W,E,G=graph(B);hub=W.index('2'*len(W[0]));a,_=distances(E,hub);b,_=distances(G,hub)
 assert len(a)==len(b)==len(W)
 r=integer_cap(W,E,G);r.update(states=len(W),max_back=max(b.values()),max_out=max(a.values()))
 return r
def check_compact(f,large,short):
 rows=json.load(open('envelope-'+Path(f).stem+'.json'));C=next(x['bans']for x in rows if x['memory']==large);A=next(x['bans']for x in rows if x['memory']==short);B=load(f)
 eq=[compare(B,C,f,'compact'),compare(C,B,'compact',f)];assert all(x['included']for x in eq)
 incl=compare(B,A,f,'shorter-envelope');witness=compare(A,B,'shorter-envelope',f);assert incl['included'] and not witness['included']
 for v in C:
  A0=words(B,len(v)-1);assert v[:-1]in A0 and v[1:]in A0
 r={'source':f,'minimal_bans_verified':len(C),'old_bans':len(B),'compact_bans':C,'max_length':large,'minimum_max_length_proof':{'shorter':short,'shorter_words':envelope([B],A,short),'strict':witness},'compact_words':envelope([B],C,large),'equivalence':eq,'cap':cap(C)}
 Path('compact-'+Path(f).stem+'.json').write_text(json.dumps(r,indent=2)+'\n')
 print(json.dumps(r),flush=True)
def check_union(f,L,expected):
 j=json.load(open(f));names=j['sources'];B=[load(x)for x in names];C=j['bans']
 rec={'source':f,'languages':names,'bans':C,'max_length':L,'words':envelope(B,C,L),'comparisons':[],'cap':cap(C)}
 for name,b in zip(names,B):
  a=compare(b,C,name,'union');c=compare(C,b,'union',name);assert a['included'];rec['comparisons']+=[a,c]
 assert F(rec['cap']['upper'])<F(expected)
 print(json.dumps(rec),flush=True)
if __name__=='__main__':
 check_compact('safe-4.3-r4.json',9,8)
 check_compact('safe-4.3075-r4.json',8,7)
 check_union('union4300-r9.json',9,'4.3005')
 check_union('union43075-r9.json',9,'4.31145')
