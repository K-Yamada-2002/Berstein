from shape_domains import *
mode,K,S,path=sys.argv[1:];c=chart_for(mode)
out,receipt,domains=adaptive(c,int(K),int(S));path=Path(path)
if Path(mode).is_file():
 roots=json.loads(Path(mode).read_text()).get('roots',[])
 receipt['roots_inside']={w:root_inside(c,domains,w)for pair in roots for w in pair}
 assert all(receipt['roots_inside'].values())
path.write_text(out);path.with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('active',receipt['total_active'],'of',receipt['total_cells'],'mean active width',float(sum(map(F,receipt['active_width']))/c.n))
