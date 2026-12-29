"""Link the more selective and centered focus test into the restart checker."""
from hashlib import sha256
from pathlib import Path
import sys

import postwindow
import build_restart as base
from build_restart import pin, sub

HERE = postwindow.HERE


def read(name, digest):
    return pin((base.HERE/f"{name}.hpp").read_text(),digest)


def focus():
    old = read("cover","d3ebafb676ba0f7f66959b94c1f8ca6160e4b03bc45e61be16b14c0cb517e1bd")
    left = old.index("    // There is no need to prohibit")
    right = old.index("    bool offset(",left)
    code = old[:left]+(HERE/"center.hpp").read_text()+old[right:]
    code = sub(code,'struct Task{','''Int centercount=0,savedall=0;
int extend_cap=0,extend_start=6,left_limit=5,step_period=3;
struct Task{''')
    return sub(code,'focus(x,y,left,level==0?10:15);',
               'focus(x,y,left,level==0?10:15,level);')


def rounds():
    code = read("restart","34cd93a946bac2dc7b7b67d031ce6d25f631aa63026e7e69e1568b5441832e0a")
    a = code.index("    {32,14,1,375000")
    b = code.index("};\nSettings params;",a)
    code = code[:a]+'''    {32,14,1,480000,16000,5000,16,27,18,2,16,0,93000,34000,1,920,1,4,13100,5540000,5,24000,1,11,0,1},
    {32,14,1,1370000,18000,17700,21,27,17,3,20,0,123000,76000,2,1500,1,4,55000,15600000,4,41000,1,11,0,1},
    {32,14,1,1780000,21000,22200,26,29,21,4,21,0,206000,124000,2,2100,1,4,42500,12200000,6,68000,1,11,2,0},
'''+code[b:]
    code = sub(code,'    distinguish=j>=1;', '''    distinguish=j>=1;
    extend_cap=array<int,7>{0,0,0,5500,13000,16000,16000}.at(j);
    extend_start=j<5?6:5;
    left_limit=j<5?5:7;
    history_cut=j<6?11:13;''')
    return sub(code,'    stats();', r'''    stats();
    cout<<",\"center_tests\":"<<centercount<<",\"center_covers\":"<<savedall;''')


def write(root, cross=False):
    code = base.source(cross)
    geometry = read("geometry","5be70e44da52c0de7e17577948de2f5084b565cec950bd8f1af01342b1b49861")
    geometry = sub(geometry,"G.size()==110&&edges==274&&live==100",
                   "G.size()==143&&edges==349&&live==133")
    layers = read("layers","6e7f744ed5bb325f0f67f65e69a87ea984f72f990fa31fc46c8c2b708e4c1fc4")
    for n,header in (("layers",layers),("geometry",geometry),("cover",focus()),("restart",rounds())):
        code = sub(code,f'#include "{n}.hpp"',header)
    code = sub(code,'#include "specialization.inc"',base.specialization(postwindow))
    if cross:
        code = base.check_reuse(code)
    out = root/"window.cpp"
    out.write_text(code)
    return out


if __name__ == "__main__":
    path = write(Path(sys.argv[1]),"--cross" in sys.argv[2:])
    print(sha256(path.read_bytes()).hexdigest())
