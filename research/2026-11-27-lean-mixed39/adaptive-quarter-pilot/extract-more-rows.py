"""Extract exact-accepted representative hops from the fixed verifier."""
import sys
from pathlib import Path

source=Path(sys.argv[1]).read_text()
source=source[:source.index("int main(int argc,char **argv)")]
key="        return span_mask(a,b);"
assert source.count(key)==1
print(source.replace(key,r'''        if ((g==517 && k==-120 && a<=45 && 45<b) ||
            (g==175 && k==-43 && a<=2 && 2<b) ||
            (g==9 && k==-155 && a<=21 && 21<b)) {
          cout << "row " << g << ' ' << k << ' ' << start << ' ' << stop << ' ' << a << ' ' << b << '\n';
          for(auto h:path) {
            auto p=c.data.pairs[h.pair_id];
            auto x=left.transitions[p.left],y=right.transitions[p.right];
            cout << "hop " << h.pair_id << ' ' << p.left << ' ' << p.right << ' ' << p.spine << ' '
                 << x.state << ' ' << y.state << ' ' << x.constant << ' ' << y.constant << ' '
                 << h.first_bin << ' ' << h.last_bin << ' ' << h.begin << ' ' << h.end << '\n';
          }
        }
'''+key))
print(r'''int main(int argc,char **argv) {
  Chart c(argv[1], argv[2], argv[3]); require(c.parts==4,"bad grid");
  for(auto [g,k,j]:vector<tuple<int,int,int>>{{9,-155,21},{175,-43,2},{517,-120,45}}){
    Box b(c,g,k,0,4);
    auto offers=menu(c,g); 
    require(cover(b,offers,c.row(g,k)) & (Mask(1)<<j),"not whole bin");
  }
}
''')
