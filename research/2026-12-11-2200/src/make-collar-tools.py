"""Convert the physical entry tools to a fixed one-rival collar, nothing else."""
from pathlib import Path
import sys
o=Path(sys.argv[1]); P=Path(sys.argv[2]); J=Path(sys.argv[3])
s=P.read_text()
def sub(s,a,b):assert s.count(a)==1,a;return s.replace(a,b)
s=sub(s,'def legal(w,arm):return not any(b in w for b in B)',"""assert B==['3']
# A fixed occurrence is allowed in the prefix, never in a new digit.
def legal(w,arm):return w[-1] in '12'""")
s=sub(s,"a,b=spec.split('/');assert legal(a,'L')and legal(b,'R')","""a,b=spec.split('/')
 assert set(a+b)<=set('123') and (a+b).count('3')==1
 assert min(len(a),len(b))>=3 and '3' not in a[-2:]+b[-2:]""")
(o/'entry-collar.py').write_text(s)
s=J.read_text()
s=sub(s,'assert(legal(w)&&extra.every(x=>!w.includes(x)));',"assert(S.forbidden.join(',')==='3' && extra.length===0 && /^[123]*[12]{2}$/.test(w));")
s=sub(s,'const pairs=rootSpec.split(",").map(x=>x.split("/"));',"""const pairs=rootSpec.split(",").map(x=>x.split("/"));
for(const [a,b] of pairs){
  assert([a,b].every(w=>/^[123]+[12]{2}$/.test(w)));
  assert((a+b).split('3').length===2);
}""")
s=sub(s,"a.startsWith(u)&&b.startsWith(v)","a.startsWith(u)&&b.startsWith(v)&&/^[12]*$/.test(a.slice(u.length))&&/^[12]*$/.test(b.slice(v.length))")
(o/'audit-entry-collar.mjs').write_text(s)
