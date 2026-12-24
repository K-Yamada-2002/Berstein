from pathlib import Path
import argparse,json
def main():
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('proofs',nargs='+');a=p.parse_args()
 G=[]
 with open(a.graph)as f:
    A,U=map(int,next(f).split())
    for i in range(A):
       name,l,h,r,s,n=next(f).split();V=[]
       for _ in range(int(n)):
          j,w,*M=next(f).split();V.append((int(j),w))
       V.append((i,'-'));G.append(V)
 result={}
 for fn in a.proofs:
    total=0;cells=set();rows=0
    with open(fn)as f:
       n,seg,*_=map(str,next(f).split());n=int(n)
       for _ in range(n):
          g,q,nd=map(int,next(f).split());t,s=divmod(g,2);i,j=divmod(t,A)
          for _ in range(nd):
             u,v,x0,x1,y0,y1,t,*_=next(f).split();u,v,x0,x1,y0,y1=map(int,(u,v,x0,x1,y0,y1));k,w=G[i][u];l,z=G[j][v];ss=s^(0 if w in ('-','~')else len(w)%2)^(0 if z in ('-','~')else len(z)%2)
             total+=(x1-x0)*(y1-y0);rows+=1;cells.update((k,l,ss,x,y)for x in range(x0,x1)for y in range(y0,y1))
    result[Path(fn).name]={'intervals':rows,'sum_child_rectangle_areas':total,'distinct_child_cells':len(cells)}
 print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
