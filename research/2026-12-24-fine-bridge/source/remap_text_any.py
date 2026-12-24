"""Map old row IDs in deletion pairs, deletion range triples or root runs.
Use --reopen 35 to omit deletion records involving changed source state.
No old rows involving new states exist, so their donors remain available.
"""
import argparse,sys
p=argparse.ArgumentParser();p.add_argument('--reopen',nargs='*',type=int,default=[]);p.add_argument('--root',action='store_true');p.add_argument('--old-n',type=int,default=53);p.add_argument('--new-n',type=int,default=57);a=p.parse_args()
N=a.old_n;NN=a.new_n;W=419;ct=skip=0;assert N in (53,57) and NN in (57,58) and N<NN
for line in sys.stdin:
 z=list(map(int,line.split()))
 if not z:continue
 r,*x=z;g,k=divmod(r,W);i,j=divmod(g//2,N);assert i<N
 if not a.root and (i in a.reopen or j in a.reopen):skip+=1;continue
 rr=(2*(i*NN+j)+(g%2))*W+k
 print(rr,*x);ct+=1
print(f'remapped={ct} omitted={skip}',file=sys.stderr)
