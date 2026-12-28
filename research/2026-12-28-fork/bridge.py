"""A second activating digit, and an optional post after an ordinary start."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-28-ninth"))
import ninth as n
from sources import sources as previous, sub, pin, audit


def sources():
    a,b = previous()
    pin(a, "901f280f27ca3927c2d05221f1a8cd7269dfa50cbd31f48ba825299178cee3fa")
    pin(b, "e53e098aa4bcbb502f89839be2a6a2fec854a3b9176e19b560d95a9ec1b5dba9")
    for old,new in (
        ('rules.size()==6','rules.size()==8'),
        ('start=="-" || start=="2"','start=="-" || start=="2" || start=="1"'),
        ('r.activated=start=="2";','r.activated=start!="-";'),
        ('r.start=17;', 'r.start=start=="2"?17:21;'),
        ('check(sides[t].next[1]==17,"activation state");',
         '''check(sides[t].next[start[0]-'1']==r.start,"activation state");'''),
        ('check(ns==1 && r.post.empty(),"ordinary source");','check(ns==1,"ordinary source");'),
        ('// An activating 2 has to be part of this hand.', '// An activating 1 or 2 must be read in this hand.'),
        ("if(w[k]=='2' && sides[t].next[1]==17)", "if(w[k]=='2'||w[k]=='1')"),
        ('if(!rules[j].activated || !possible(rules[j],t))',
         '''if(!rules[j].activated || !possible(rules[j],t) ||
                       w[k]!=(rules[j].start==17?'2':'1'))'''),
        ('The activating 2 begins this hand.', 'The activating digit begins this hand.'),
        ('// When active the last alarm must avoid the core itself. If the\n'
         '// originating past does not match, the original three endings suffice.',
         '// A sixth-rule obligation is imposed in all enhanced cases.')):
        a = sub(a,old,new)
    b = sub(b, '                for(int n=0;n<total;n++) {',
            '''                // Test every activation from an actual ordinary context
                // against the mask for the (possibly partial) table hand.
                int state=i;
                const string &hand=word[src][u];
                for(int r=0;r<int(hand.size());r++) {
                    for(int j:{4,5,7}) {
                        if(hand[r]!=(j==7?'1':'2') || !rules[j].source.count(state))continue;
                        check(sides[state].next[hand[r]-'1']==rules[j].start,"destination");
                        string tail=hand.substr(r+1);
                        auto it=::prefix.find({-1-j,tail});
                        if(it!=::prefix.end())check(tails[src][u]&it->second,"activation");
                    }
                    state=sides[state].next[hand[r]-'1'];
                }
                for(int n=0;n<total;n++) {''')
    return a,b


def write(root, cross=False):
    a,b = sources()
    main,forward = root/"main.cpp",root/"forward.cpp"
    main.write_text(audit(a) if cross else a)
    forward.write_text(b)
    return main,forward


if __name__=="__main__":
    write(Path(sys.argv[1]),"--cross" in sys.argv[2:])
