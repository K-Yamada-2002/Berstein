"""Add the three incoming edges of state 27 to the reviewed inputs."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "2026-12-28-parts"
sys.path.insert(0, str(BASE))
import parts as p
from build import sub, pin


def sources():
    a,b = p.build.sources()
    pin(a, '8a3c5f6e92c107d77832f0e830257ce144e478d7863a65924c2506ce6d83055a')
    pin(b, 'ee476c5877676376819b7f5a6f903e575f6484d90e3f12a4c0cc527a93659058')
    a = sub(a, 'p.states[p.prefix]==8', 'p.states[p.prefix]==(j<6?8:27)')
    a = sub(a, 'argc==11', 'argc==12')
    a = sub(a, 'if(j==5) {', 'if(j>=5) {')
    a = sub(a, 'r.activated && r.source.count(8)',
               'r.activated && r.source==set<int>({8,27})')
    b = sub(b, 'argc==11,"expected six histories"', 'argc==12,"expected seven histories"')
    b = sub(b, 'array<set<int>,6>', 'array<set<int>,7>')
    b = sub(b, 'array<string,6>', 'array<string,7>')
    b = sub(b, '{2,3},{1}};', '{2,3},{1},{18,19,20}};')
    b = sub(b, '"213","213","213"};', '"213","213","213","3"};')
    b = sub(b, 'for(int j=0;j<6;j++)', 'for(int j=0;j<7;j++)')
    return a,b


def audit(a):
    import crosscheck
    a = crosscheck.adapt(a)
    a = sub(a, 'void load(const char *file){',
            'void load(const char *file, int path, int base, string name){')
    a = sub(a, 's=="1 213" && hist.paths.back().base==76',
            's==name && hist.paths.at(path).base==base')
    a = sub(a, 'k==-1?-1:76+k', 'k==-1?-1:base+k')
    a = sub(a, 'f.eof() && holes.size()==pieces.size()', 'f.eof()')
    a = sub(a, 'audit::load(argv[10]);', '''audit::load(argv[10],5,76,"1 213");
    audit::load(argv[11],6,91,"18,19,20 3");
    check(audit::holes.size()==pieces.size(),"audit total");''')
    return a


def write(root, cross=False):
    main, front = sources()
    out, fwd = root/'main.cpp', root/'forward.cpp'
    out.write_text(audit(main) if cross else main)
    fwd.write_text(front)
    return out, fwd


if __name__ == '__main__':
    write(HERE)
