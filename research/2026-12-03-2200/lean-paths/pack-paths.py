"""Canonical reference encoding for ordered path proofs, not itself a proof checker.
Rows are sorted by absolute bitmap index; parent absence and adopted child
atoms must be checked against the authoritative bitmap during replay.
"""
from pathlib import Path
from struct import pack,unpack_from
from json import loads,dumps
from collections import Counter
import sys,zlib
MAGIC=b"CFPATH01"
N=80;W=281;T=32;L=-140;A=N*N*W*T
def uv(n):
 assert isinstance(n,int) and 0<=n<=0xffffffff
 r=bytearray()
 while n>=128:r.append((n&127)|128);n>>=7
 r.append(n)
 return r
def readuv(data,i):
 n=0;start=i
 for shift in range(0,35,7):
  assert i<len(data)
  b=data[i];i+=1;n|=(b&127)<<shift
  if b<128:
   assert uv(n)==data[start:i]
   return n,i
 raise AssertionError("overlong integer")
def index(g,k,t):
 assert 0<=g<N*N and L<=k<L+W and 0<=t<T
 return (g*W+k-L)*T+t
def invert(n):
 g,c=divmod(n//T,W)
 return g,c+L,n%T
def encode(rows):
 rows=sorted(rows,key=lambda q:index(*q[:3]))
 last=-1
 b=bytearray(MAGIC+pack("<I",len(rows)))
 for g,k,t,ps in rows:
  i=index(g,k,t);d=i-last
  assert d>0 and 0<len(ps)<=65535
  b+=uv(d);b+=uv(len(ps));last=i
  for l,r,a,z,p,q in ps:
   assert 0<=l<=1023 and 0<=r<=1023 and 0<=a<z<=32 and L<=p<=q<L+W
   w=l|(r<<10)|(a<<20)|((z-1)<<25)|((p-L)<<30)|((q-p)<<39)
   b+=w.to_bytes(6,"little")
 return b
def decode(data):
 assert data[:8]==MAGIC and len(data)>=12
 count=unpack_from("<I",data,8)[0]
 assert count<=A
 i=12;last=-1
 for _ in range(count):
  d,i=readuv(data,i)
  n,i=readuv(data,i)
  assert d>0 and 0<n<=65535 and i+6*n<=len(data)
  last+=d;assert last<A
  row=list(invert(last));ps=[]
  for j in range(n):
   w=int.from_bytes(data[i:i+6],"little");i+=6
   l=w&1023;r=(w>>10)&1023;a=(w>>20)&31;z=((w>>25)&31)+1
   p=((w>>30)&511)+L;q=p+(w>>39)
   assert 0<=a<z<=32 and L<=p<=q<L+W
   ps.append([l,r,a,z,p,q])
  yield row+[ps]
 assert i==len(data)
def main():
 raw=Path(sys.argv[1]);target=Path(sys.argv[2])
 rows=list(map(loads,raw.read_text().splitlines()));rows.sort(key=lambda q:index(*q[:3]))
 payload=encode(rows);assert list(decode(payload))==rows
 target.write_bytes(payload)
 for bad in (payload[:-1], payload+b"\0", bytearray(payload[:12])+bytearray(b"\x80\x00")+payload[12:]):
  try: list(decode(bad))
  except AssertionError:pass
  else:raise AssertionError("accepted structural corruption")
 print(dumps(dict(rows=len(rows),raw_ndjson=raw.stat().st_size,packed=len(payload),
  packed_deflated=len(zlib.compress(payload,6)),ndjson_deflated=len(zlib.compress(raw.read_bytes(),6)),controls=3)))
if __name__=='__main__':main()
