"""Initialize the existing verifier with one actual fine ratio slice.

Only this entrance uses the finer known interval. All adopted children
use full checked bins, and a later full-bin reference to the entrance
is also checked (the entrance is not pre-marked in the closed mask).
"""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
s=s.replace('argc==9||argc==10','argc==10',1)
s=s.replace('    if(argc==10){','    if(false){',1)
needle='    adopt(c,g,k,a,a+1);'
assert s.count(needle)==1
s=s.replace(needle,'''    int q=stoi(argv[9]); require(0<=q&&q<c.parts,"bad fine ratio slice");
    auto initial=menu(c,g);
    Box root(c,g,k,q,q+1);
    Mask requested=Mask(1)<<a;
    Mask proved=cover(root,initial,requested);
    if(!(proved&requested))proved|=retry(root,initial,a);
    if(!(proved&requested)){
        cout<<"entrance uncovered "<<g<<' '<<k<<' '<<q<<' '<<a<<endl;
        return 2;
    }
    cout<<"entrance accepted "<<g<<' '<<k<<' '<<q<<' '<<a<<" adopted "<<queued<<endl;''')
print(s,end='')
