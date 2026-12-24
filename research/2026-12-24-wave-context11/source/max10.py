"""No SFT with forbidden length <=10 containing the new background X
can have all-position height <= current connected lower endpoint.
A literal graph independently checks each length-10 window of the
dangerous old Hazel bi-infinite eventually periodic witness in X."""
import runpy,json,subprocess,os
from pathlib import Path
from fractions import Fraction as F
s=runpy.run_path('exact-result.py')['calculate'](json.loads((Path(os.environ['BERSTEIN_REPO'])/'research/2026-12-20-width/hazel.json').read_text())['bans'])
Path('hazel-cap.json').write_text(json.dumps(s,indent=2))
L,P=s['left'],s['right'];mark=str(s['digit'])
def words(k):
 z=(L[0]+L[1]*k)[::-1]+mark+P[0]+P[1]*k
 return sorted({z[i:i+10]for i in range(len(z)-9)})
w=words(4);assert 4*min(len(L[1]),len(P[1]))>=10+max(len(L[1]),len(P[1]));assert w==words(5)==words(9)
b=json.load(open('maximal255/safe-envelope-9-sym.json'))['bans']
cmd=f'max10 {len(b)} {len(w)} 32 '+' '.join(b+w)+'\n'
out=subprocess.run(['./independent'],input=cmd,text=True,capture_output=True,check=True).stdout
q=out.split()[5:];assert len(q)==len(w);assert all(z=='1'for z in q)
l=F(s['lower']);cut=F('4.3118997824499431300111733');assert l>cut
r=dict(arms=[L,P],center=int(mark),window_length=10,distinct_windows=w,all_occur_in_X=True,hazel_center_lower=str(l),cutoff=str(cut),strict_above_cutoff=True,raw_result=out.strip())
Path('max10.json').write_text(json.dumps(r,indent=2)+'\n')
