"""Specialize the seven histories to the two different cores at state 8."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-28-seventh"))
import seventh as s
from source import sources as previous
from build import sub, pin


def sources():
    a, b = previous()
    pin(a, '03a5afb1abad6f699a53a7ad4466a35dd347038e450c26dc77708075a1db5a38')
    pin(b, 'c1b65d3757c6653699ea7355ec2e6143cc37734c1df98627183058958516ee6e')
    for before, after in (
        ('rules.size()==6', 'rules.size()==7'),
        ('10<=r.core.size()', '9<=r.core.size()'),
        ('int src,u,tail;', 'int src,u; long long tail;'),
        ('vector<vector<int>> tails;', 'vector<vector<long long>> tails;'),
        ('int id,z,side,count,bit,rule;', 'int id,z,side,count; long long bit;int rule;'),
        ('map<pair<int,string>,int> prefix;', 'map<pair<int,string>,long long> prefix;'),
        ('int signature(int key,', 'long long signature(int key,'),
        ('pos<31,"too many signatures"', 'pos<62,"too many signatures"'),
        ('1<<pos', '1LL<<pos'),
        ('int bits=1,t=i;', 'long long bits=1;int t=i;'),
        ('int tx=tails', 'long long tx=tails'),
        ('int tx=x.tail', 'long long tx=x.tail'),
        ('vector<vector<int>> ending;', 'vector<vector<long long>> ending;'),
        ('array<int,7> key{id,level,tx,ty', 'array<long long,7> key{id,level,tx,ty'),
        ('map<array<int,7>,Row> offers;', 'map<array<long long,7>,Row> offers;'),
        ('    label();\n    budgets();', '    budgets();'),
        ('argc==12,"usage: check chart rows bres lowres histories... < plan"',
         'argc==13,"usage: check chart rows bres lowres histories... holes < plan"')):
        a = sub(a, before, after)

    # The last rule reuses the very first history, through a prefix
    # of its core. Check this before using hist.extended(0,...).
    a = sub(a, '    int refused=0,walked=0;', '''    auto& last=rules[6];
    check(last.activated && last.source==set<int>{8} && last.post=="2"
          && last.core==r.core.substr(0,9) && hist.paths[0].word=="132"+r.core
          && hist.paths[0].starts==set<int>{6},"shorter core");
    label();
    int refused=0,walked=0;''')
    a = sub(a, '                    auto q=prefix.find({-1-j', '''                    if(j==6 && hist.before(Path{i,int(u),0},hist.extended(0,w.size()-k-1))==-2)continue;
                    auto q=prefix.find({-1-j''')
    a = sub(a, '    int n=hist.before(side?y:x,past);', '''    if(f.rule==6)past=hist.extended(0,f.count);
    int n=hist.before(side?y:x,past);''')
    # At local repair choose the strongest history actually triggered.
    # Its obligations include every weaker simultaneous trigger.
    a = sub(a, '        if(f.rest.empty()) return false; // unconditional deletion',
            '''        if(f.rule==6 && enhanced!=8)continue;
        if(f.rule==5 && !enhanced)continue;
        if(f.rest.empty()) return false; // unconditional deletion''')
    a = sub(a, '''                    enhanced=0;
                    if(!replace_flag(f)) {ok=false;break;}
                    for(int j=0;f.rule==guarded_rule && j<argc-5;j++) {''',
            '''                    enhanced=f.rule==6?8:0;
                    if(f.rule!=guarded_rule && !replace_flag(f)) {ok=false;break;}
                    for(int j=0;f.rule==guarded_rule && j<7;j++) {''')

    # One file encodes every exclusion, including the old whole cells.
    a = sub(a, '    for(int j=0;j<argc-5;j++) {', '    for(int j=0;j<7;j++) {')
    a = sub(a, '''        int id,z,h,n;
        while(!(file>>ws).eof()) {
            check(bool(file>>id>>z>>h>>n),"conditional landing");
            n=hist.add(j,id,z,h,n);
            if(j>=5) {
                int lo,hi;
                check(bool(file>>lo>>hi) && 0<=lo && lo<hi && hi<=1024,"piece");''',
            '''        check((file>>ws).eof(),"history header");
    }
    {
        ifstream file(argv[12]);
        check(bool(file),"exclusion file");
        int id,z,h,j,k,lo,hi;
        while(!(file>>ws).eof()){
            check(bool(file>>id>>z>>h>>j>>k>>lo>>hi),"tag");
            check(0<=lo&&lo<hi&&hi<=1024,"part");
            int n=hist.add(j,id,z,h,k);
            if(lo>0||hi<1024){''')

    b = sub(b, 'argc==12,"expected seven histories"', 'argc==13,"expected seven histories and cuts"')
    b = sub(b, '    using State=pair<int,Bits>;', '''    label();
    using State=pair<int,Bits>;''')
    b = sub(b, '                ++hands;', '''                ++hands;
                // If the 2 was read in this hand, a real activation
                // seen forward must always have the corresponding bit.
                for(int k=0;k<int(word[src][u].size());k++){
                    for(int j=0;j<7;j++){
                        if(!(end.second&(Bits{1}<<hist.extended(j,k))))continue;
                        for(int r:{5,6}){
                            if(r==6 && j!=0)continue;
                            auto it=::prefix.find({-1-r,rules[r].core.substr(0,k)});
                            if(it!=::prefix.end())check(tails[src][u]&it->second,"activation bit");
                        }
                    }
                }''')
    return a, b


def audit(a):
    import crosscheck
    a = crosscheck.adapt(a)
    a = sub(a, 'audit::load(argv[10]);', 'audit::load(argv[12]);')
    a = sub(a, '''    string s; getline(f,s);
    check(s=="1 213" && hist.paths.back().base==76,"audit route");
    int id,z,h,k,l,r;
    while(f>>id>>z>>h>>k>>l>>r){
        int tag=k==-1?-1:76+k;''', '''    const array<int,7> base={0,14,30,46,61,76,91};
    for(int j=0;j<7;j++)check(hist.paths.at(j).base==base[j],"audit base");
    int id,z,h,j,k,l,r;
    set<Key> keys;
    while(f>>id>>z>>h>>j>>k>>l>>r){
        int tag=k==-1?-1:base.at(j)+k;
        check(keys.insert({id,z,h,tag}).second,"duplicate");
        if(r-l==1024){
            check(!pieces.count({id,z,h,tag}),"whole cell");
            continue;
        }''')
    return a


def write(root, cross=False):
    a, b = sources()
    main, forward = root/'main.cpp', root/'forward.cpp'
    main.write_text(audit(a) if cross else a)
    forward.write_text(b)
    return main, forward


if __name__ == "__main__":
    write(Path(sys.argv[1]), '--cross' in sys.argv[2:])
