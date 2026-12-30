"""Recreate memory-capped conservative pilot from pinned owner sources."""
from pathlib import Path
from shutil import copyfile
src=Path('../reserved/research');dst=Path('pilot-tree/research')
for name in ('2026-12-25-revisable/reroute/routes.hpp','2026-12-25-revisable/reroute/replace.hpp','2026-12-20-width/verify.cpp'):
    p=dst/name;p.parent.mkdir(parents=True,exist_ok=True);copyfile(src/name,p)
p=dst/'2026-12-25-revisable/reroute/routes.hpp';s=p.read_text();assert s.count('S=16; depth=8;')==1;p.write_text(s.replace('S=16; depth=8;','S=8; depth=8;'))
p=dst/'2026-12-20-width/verify.cpp';s=p.read_text();assert s.count('struct Band { int a, b; };')==1;s=s.replace('struct Band { int a, b; };','struct Band { unsigned char a,b; Band(int x,int y):a(x),b(y){check(0<=x&&x<y&&y<=208,"compact band");} };');assert s.count('max(l,a), end=min(h,b)')==1;s=s.replace('max(l,a), end=min(h,b)','max<int>(l,a), end=min<int>(h,b)');p.write_text(s)
p=Path('pair-pilot.cpp');s=p.read_text();s=s.replace('depth==8 && S==16','depth==8 && S==8').replace('{16,8,6,0},{16,12,6,0},{16,12,5,0},{16,12,5,1},\n          {16,12,4,0},{32,14,4,1},{64,16,4,1}','{8,8,4,0},{8,12,3,1}');p=dst/'2026-12-28-escape/pair-compact.cpp';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
