"""Heuristic selection of previously unused legal projective moves,
followed by exact polytope subtraction. Numerical scores never accept."""
from functools import lru_cache
from bisect import bisect_right
from cover import Offer
class Adaptive:
    @lru_cache(maxsize=16)
    def menu(self,i,j,sg):
        t=self
        def paths(i):
            cur=[('',i)];groups=[cur]
            for n in range(1,t.depth+1):
                cur=[(w+str(d),k)for w,q in cur for d,k in enumerate(t.edges[q],1) if k>=0]
                groups.append(cur)
            return groups
        A,B=paths(i),paths(j);ans=[]
        for a in range(t.depth+1):
            for b in range(t.depth+1-a):
                if not a+b:continue
                for u,_ in A[a]:
                    for v,_ in B[b]:
                        r,s,f,coeff=t.transformation(i,j,sg,u,v)
                        scale=max(abs(z)for q in coeff for z in q)
                        c=tuple(tuple(z/scale for z in q) for q in coeff)
                        ans.append((u,v,r,s,f,c))
        return ans
    def sample(self,todo):
        # Midpoints or vertices of remaining fragments. Heuristic only.
        points=[]
        chunks=todo if len(todo)<=5 else [todo[i] for i in (0,len(todo)//4,len(todo)//2,3*len(todo)//4,len(todo)-1)]
        for poly in chunks:
            vs=[tuple(z/(v[0]+v[1]) for z in v[:4])for v in poly]
            points.append(tuple(sum(v[k]for v in vs)/len(vs)for k in range(4)))
            points.append(vs[0]);points.append(vs[len(vs)//2])
        return points
    def score(self,move,points):
        u,v,i,j,sg,c=move;t=self;ret=0
        cuts=t.cuts
        for p in points:
            P,Q,G,Z=(sum(x*y for x,y in zip(f,p))for f in c)
            den=P+Q
            if den<=0 or P<=0 or Q<=0:continue
            P/=den;Q/=den;G/=den;Z/=den
            if abs(G)>(t.rho[j]*P+t.rho[i]*Q)/t.unit+1e-13:continue
            x,y=i,j
            if Q>0.5:
                x,y=j,i;Q=1-Q
                if sg:G=-G;Z=-Z
            if Q<cuts[0]/t.unit-1e-13:continue
            k=bisect_right(cuts,Q*t.unit)-1;k=max(0,min(t.width-1,k))
            idx=t.address(x,y,sg,k)
            for a,b in t.rows[idx]:
                l=a/t.grid-0.5;h=b/t.grid-0.5
                if l+G*l*l-1e-13<=Z<=h+G*h*h+1e-13:
                    ret+=1;break
        return ret
    def repair_new(self,row,todo,used,extra,tried,limit=18):
        t=self;i,j,sg,k=t.decode(row)
        seen=set(t.hints[row]+t.extra[row])
        moves=self.menu(i,j,sg);tried0=0
        for _ in range(2):
            if not todo:break
            points=self.sample(todo);ranked=[]
            for move in moves:
                u,v,*_=move
                if (u,v) in seen:continue
                score=self.score(move,points)
                if score:ranked.append((score,-len(u)-len(v),u,v))
            if not ranked:break
            ranked.sort(reverse=True)
            for _,_,u,v in ranked[:limit]:
                seen.add((u,v));r,s,f,coeff=t.transformation(i,j,sg,u,v)
                offer=Offer(t,r,s,f,coeff)
                before=t.stats['uses'];todo=offer.subtract(todo);tried0+=1
                if t.stats['uses']>before:
                    used.append((u,v));t.hints[row].append((u,v));t.stats['adaptive']+=1
                if not todo or len(todo)>2500:break
            if not todo or len(todo)>2500:break
        return todo,used,tried+tried0
