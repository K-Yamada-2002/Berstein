"""Add the two eight-digit conditional cores and one more activation."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-28-fork"))
import fork
from bridge import sources as previous, sub, pin, audit


def sources():
    a,b = previous()
    pin(a,"617554e20c16a22c6b0b8fd56a8fa4d0f1e3a250beeb3ae533a1380dac556d90")
    pin(b,"35dcd2cb5f1584b2c41d18f562b8071704372b5cce642c50ba88c4a9bfffe6ca")
    for old,new in (
        ('9<=r.core.size()', '(r.activated?8:9)<=r.core.size()'),
        ('rules.size()==8', 'rules.size()==11'),
        ('// A sixth-rule obligation is imposed in all enhanced cases.',
         '// Rules 6 and 9 use the same 7 histories. Rule 9 retains its post.'),
        ('if(enhanced && f.rule==guarded_rule)past',
         'if(enhanced && (f.rule==guarded_rule||f.rule==8))past'),
        ('if(f.rule==5 && !enhanced)continue;',
         'if((f.rule==5||f.rule==8) && !enhanced)continue;'),
        ('if(f.rule!=guarded_rule && !replace_flag(f))',
         'if(f.rule!=guarded_rule && f.rule!=8 && !replace_flag(f))'),
        ('for(int j=0;f.rule==guarded_rule && j<7;j++)',
         'for(int j=0;(f.rule==guarded_rule||f.rule==8) && j<7;j++)'),
        ('    label();\n    int refused=0,walked=0;',
         '''    check(rules[8].activated && rules[8].source==r.source &&
          rules[8].start==r.start && rules[8].core==r.core.substr(0,8) &&
          rules[8].post=="2","shared histories");
    label();
    int refused=0,walked=0;''')):
        a = sub(a,old,new)
    b = sub(b,'for(int j:{4,5,7})','for(int j:{4,5,7,8,9,10})')
    b = sub(b,"hand[r]!=(j==7?'1':'2')","hand[r]!=((j==7||j==9)?'1':'2')")
    return a,b


def write(root,cross=False):
    a,b = sources()
    main,forward = root/"main.cpp",root/"forward.cpp"
    main.write_text(audit(a) if cross else a)
    forward.write_text(b)
    for j,data in enumerate(fork.n.headers()):
        (root/f"p{j}").write_bytes(data)
    return main,forward


if __name__=="__main__":
    write(Path(sys.argv[1]),"--cross" in sys.argv[2:])
