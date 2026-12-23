"""Heuristic discovery of complementary guarded nets. Accepted candidates
require independent raw-language replay, not this script alone."""
import sys,json,subprocess,os,hashlib,math
from pathlib import Path
from fractions import Fraction as F
from concurrent.futures import ThreadPoolExecutor
HERE=Path(__file__).resolve().parent
BASE=HERE.parent/'2026-12-22-cp26-net'
sys.path.insert(0,str(BASE))
import replay as R
Q=1<<60
def run(args,env=None):return subprocess.run(list(map(str,args)),capture_output=True,text=True,env=env)
def ticks(a,up=False):
 f=F(str(a));return -((-f.numerator*Q)//f.denominator) if up else f.numerator*Q//f.denominator
def subtract(M,covered):
 j=0;O=[]
 for a,b in M:
  while j<len(covered) and covered[j][1]<=a:j+=1
  u=a;k=j
  while k<len(covered) and covered[k][0]<b:
   l,h=covered[k]
   if l>u:O.append((u,min(l,b)))
   u=max(u,h)
   if u>=b:break
   k+=1
  if u<b:O.append((u,b))
 return O
def complement(gaps,l,h):
 C=[];u=l
 for a,b in gaps:
  if u<a:C.append((u,a))
  u=b
 if u<h:C.append((u,h))
 return C
def slength(M):return sum(b-a for a,b in M)
def intersect_size(M,l,h):return sum(max(0,min(b,h)-max(a,l)) for a,b in M)
def guard_test(e,a,b,g):
 bans=','.join(e['bans'])
 p=run([sys.executable,'-B','-S',R.guard/'finite-guard.py',g,24,a+'/'+b,bans])
 if p.returncode:return False
 z=json.loads(p.stdout);return z['passed']
def run_one(work,idx,e,a,b,s,t,lo,hi,eps,trace=False):
 g=format(float(lo)-max(2*float(eps),2e-7),'.10f')
 # Reuse tested positive guards at a lower cap, but never count a looser one.
 key=(idx,a,b,g)
 if not guard_test(e,a,b,g):return None
 env=os.environ.copy();tr=work/f'trace-{idx}-{a}-{b}.tsv'
 if trace:env['LEAVES']=str(tr)
 p=run([work/'net',work/f'chart-{idx}',s,a,t,b,lo,hi,eps,80000000,10000],env)
 if p.returncode not in (0,2) or not p.stdout.startswith('complete 1 '):return None
 gaps=[tuple(map(int,l.split())) for l in p.stdout.splitlines()[1:]]
 assert len(gaps)==int(p.stdout.split(' remaining ')[1].split()[0]),p.stdout.splitlines()[0]
 l,h=ticks(lo),ticks(hi,True)
 result=dict(mode=idx,bans=e['bans'],chart_sha256=R.digest(work/f'chart-{idx}'),pair=[a,b],state=[s,t],lo=lo,hi=hi,guard=g,eps=eps,summary=p.stdout.splitlines()[0],gaps=gaps)
 return result,complement(gaps,l,h)
def main():
 eps=sys.argv[1] if len(sys.argv)>1 else '0.000001'
 out=HERE/('guarded-'+eps+'.json')
 work=HERE/'work-guarded';work.mkdir(exist_ok=True)
 p=run(['g++','-O3','-std=c++20',BASE/'net.cpp','-o',work/'net']);assert p.returncode==0,p.stderr
 entries=json.loads((HERE/'candidates.json').read_text());M=[(ticks('4.10005'),ticks('4.1699999',True))]
 roots=[]
 for i,e in enumerate(entries):
  c=R.Chart(tuple(e['bans']),24,64,'2.42',memory=1);c.write(work/f'chart-{i}',64)
  for _,a,b,s,t,l,h in e['pairs']:
   # Guard target plus a little slack, use full available hull range.
   lo=max(4.10005,e['target']+0.00001,l+0.0000001)
   hi=min(4.1699999,e['target']+.02,h-0.0000001)
   if hi<=lo:continue
   lo,hi=format(lo,'.9f'),format(hi,'.9f')
   roots.append((i,a,b,s,t,lo,hi,ticks(lo),ticks(hi,True)))
 chosen=[];tried=set();failed=0
 # Earliest gap's largest overlapping window first; limit to interesting missing mass.
 for k in range(450):
  if not M:break
  # Prioritize big unfilled regions; occasional earliest-gap selection.
  focus=max(M,key=lambda p:p[1]-p[0])
  scores=[]
  for z in roots:
   i,a,b,s,t,lo,hi,l,h=z
   if (i,a,b) in tried:continue
   gain=intersect_size(M,l,h)
   if gain<=0:continue
   major=max(0,min(focus[1],h)-max(focus[0],l))
   weight = (1.0 if min(len(a),len(b))>=2 else .16) * (1.0 if '3' not in a+b else .35)
   scores.append(((gain+2*major)*weight,-len(a)-len(b),z))
  if not scores:break
  _,_,z=max(scores);i,a,b,s,t,lo,hi,l,h=z
  tried.add((i,a,b))
  try:ans=run_one(work,i,entries[i],a,b,s,t,lo,hi,eps)
  except (AssertionError,ValueError) as err:
   print('error',i,a,b,type(err).__name__,str(err)[:300],flush=True);ans=None
  if ans is None and min(len(a),len(b))>=2 and '3' not in a+b:
   mid=format((float(lo)+float(hi))/2,'.9f')
   try:ans=run_one(work,i,entries[i],a,b,s,t,mid,hi,eps)
   except (AssertionError,ValueError):ans=None
   if ans:lo=mid
  if ans is None:
   failed+=1;print(k,'failed',i,a,b,lo,hi,flush=True);continue
  result,C=ans;newM=subtract(M,C)
  gain=slength(M)-slength(newM)
  print(k,'candidate',i,a,b,lo,hi,'gain',gain/Q,'remaining',slength(newM)/Q,'count',len(newM),flush=True)
  if gain>0:
   chosen.append(result);M=newM
   out.write_text(json.dumps(dict(eps=eps,scope=['4.10005','4.1699999'],chosen=chosen,gaps=M,tried=len(tried)),indent=2))
 print('FINAL',len(M),slength(M)/Q,'max',max([b-a for a,b in M],default=0)/Q,len(chosen),failed,flush=True)
if __name__=='__main__':main()
