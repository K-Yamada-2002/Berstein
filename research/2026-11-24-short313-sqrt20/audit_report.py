"""Check joins, actual use of the exact-floor row, and complete audit ranges."""
from pathlib import Path
import json, sys
def read(n): return json.loads(Path(sys.argv[n]).read_text())
main,low,sqrt=map(read,(1,2,3))
assert main['conditional_inward_intervals']==[['4.49967801','4.50929088']]
assert (low['seam'],low['edge'])==(449967801000000,449260620278097)
assert (sqrt['seam'],sqrt['edge'])==(low['edge'],447213595499959)
assert len(low['chain'])==23 and len(sqrt['chain'])==102
a=sqrt['chain'][-1]
assert (a['a'],a['b'],a['g'],a['k'],a['type'],a['normal'],a['reflected'])==('1221','1332',192,-105,30,1727614,2040030)
assert Path(sys.argv[4]).read_bytes()[a['use']]==1
if len(sys.argv)>5:
 r=sorted((json.loads(Path(x).read_text().strip().splitlines()[-1]) for x in sys.argv[5:]),key=lambda a:a['geometry_range'])
 assert [x['geometry_range'] for x in r]==[[0,81],[81,162],[162,243],[243,324]]
 assert all(x['passed'] and x['failed_cells']==0 for x in r)
 assert sum(x['adopted_rows'] for x in r)==2131652
 print(json.dumps(dict(verified=True,interval=['sqrt(20)','4.50929088'],geometries=324,rows=2131652)))
