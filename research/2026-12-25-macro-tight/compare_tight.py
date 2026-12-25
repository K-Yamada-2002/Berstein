#!/usr/bin/env python3
"""Count actual distinct child cells in paired locally verified proof trees."""
from macro_exact import *
def read(path,S,Q,Z):
 with open(path)as f:
  N,SS,TT=map(int,next(f).split());A=len(S);assert N==2*A*A*Q
  rec={}
  while (line:=f.readline()):
   k,z=map(int,line.split());g=k//Q;i,j,s=g//2//A,g//2%A,g%2
   result=set();counts=[]
   def tree():
    *box,split,n=map(int,next(f).split());C=[]
    for _ in range(n):
     a,b,cl,ch,zl,zh=map(int,next(f).split());ii,w,_=S[i][3][a];jj,v,_=S[j][3][b]
     def odd(x):return len(x)%2 if x not in ('~','-')else 0
     cg=2*(ii*A+jj)+(s^odd(w)^odd(v))
     result.update((cg*Q+q,Z0)for q in range(cl,ch)for Z0 in range(zl,zh))
     C.append([a,b,cl,ch,zl,zh]);counts.append((ch-cl)*(zh-zl))
    if split>=0:return box,split,C,tree(),tree()
    return box,split,C
   t=tree();rec[(k,z)]=(result,counts,t)
 return rec
def comparable(a,b):
 assert a[:2]==b[:2] and len(a)==len(b)
 A,B=a[2],b[2];assert len(A)==len(B)
 for x,y in zip(A,B):assert x[:4]==y[:4]and x[4]<=y[4]<y[5]<=x[5],(x,y)
 if len(a)==5:comparable(a[3],b[3]);comparable(a[4],b[4])
def main():
 graph,mask,x,y=sys.argv[1:];S,_=readgraph(graph,['1312','2131','1313','3131','1113111']);A,Q,Z,q0,M=bins(mask)
 a=read(x,S,Q,Z);b=read(y,S,Q,Z);assert set(a)==set(b)
 out=[]
 for k in a:
  A0,aa,t=a[k];B0,bb,u=b[k];comparable(t,u);assert B0<=A0
  out.append(dict(row=k[0],z=k[1],old_distinct=len(A0),new_distinct=len(B0),old_total=sum(aa),new_total=sum(bb),donors=len(aa)))
 print(json.dumps(dict(original=hsh(x),tight=hsh(y),same_boxes_and_moves=True,rows=out,old_distinct=sum(r['old_distinct']for r in out),new_distinct=sum(r['new_distinct']for r in out),old_total=sum(r['old_total']for r in out),new_total=sum(r['new_total']for r in out)),indent=2))
if __name__=='__main__':main()
