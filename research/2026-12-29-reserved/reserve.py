"""Check all ordinary responses with entire possible future cut cells removed."""
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-29-trim"))
import scan
from build_trim import sub

RESERVED = HERE/"cells.txt"


def entries(path=RESERVED):
    values = [tuple(map(int,row.split())) for row in path.read_bytes().splitlines()]
    assert len(values)>0 and sorted(set(values))==values
    assert all(0<=i<2*42*42*419 and i!=62405 and 0<=z<208 for i,z in values)
    return values


def source(cells):
    # The original cuts remain in force on both sides. Remove a
    # superset of future cuts only on outgoing offers. In particular,
    # do not grant a single extra exception in parents().
    main,forward = scan.old.sources()
    main = scan.old.audit(main)
    assert sha256(main.encode()).hexdigest()=="670d29790b786ef228dcaa19ebe0818fbbc487133f1656275b9f81e761301042"
    data = ",\n".join("    {"+str(i)+","+str(z)+"}" for i,z in cells)
    main = sub(main,"struct Query {",'''// Extra deletions are independent of history. The ordinary
// strategy may not use any of these cells as donations.
#include <map>
namespace reserve {
const vector<pair<int,int>> cells{
'''+data+'''
};
vector<unsigned char> affected;
map<int,vector<int>> byrow;
vector<long long> ordered;
Int examined=0,removed=0;
void setup(){
    check(N==42&&W==419&&D==208,"reserved chart");
    affected.resize(2*N*N*W);
    for(auto [i,z]:cells){
        check(i>=0&&i<int(affected.size())&&i!=62405&&0<=z&&z<D,"reserved cell");
        affected[i]=1;
        byrow[i].push_back(z);
        ordered.push_back(Int(i)*D+z);
    }
    check(is_sorted(ordered.begin(),ordered.end()),"cell order");
}
bool drop(int id,int z){
    if(!affected[id])return false;
    const auto& r=byrow.at(id);
    if(find(r.begin(),r.end(),z)==r.end())return false;
    ++removed;
    return true;
}
void audit(int id,const Row& row){
    // Check the actual emitted runs by a separate ordered lookup.
    if(!affected[id])return;
    ++examined;
    for(auto [l,h]:row){
        auto it=lower_bound(ordered.begin(),ordered.end(),Int(id)*D+l);
        check(it==ordered.end()||*it>=Int(id)*D+h,"used reserved cell");
    }
}
}
struct Query {''')
    main = sub(main,"    if(!alarm) {","    if(!alarm&&!reserve::affected[id]) {")
    main = sub(main,"        if(R[id][z]>level)continue;",
               "        if(R[id][z]>level||reserve::drop(id,z))continue;")
    main = sub(main,"const auto& available=escape_row(id,k,x,y);",
               "const auto& available=escape_row(id,k,x,y);\n            reserve::audit(id,available);")
    main = sub(main,"    audit::load(argv[12]);","    audit::load(argv[12]);\n    reserve::setup();")
    main = sub(main,"    audit::finish();",r'''    audit::finish();
    cerr<<"reserved "<<reserve::cells.size()<<" "<<reserve::examined<<" "<<reserve::removed<<endl;
    check(reserve::examined>0&&reserve::removed>0,"reservations not exercised");''')
    return main,forward


def write(root,cells):
    files = root/"reserved.cpp",root/"forward.cpp"
    for f,s in zip(files,source(cells)):
        f.write_text(s)
    return files


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    cells = entries()
    pair = write(Path(sys.argv[1]),cells)
    print(len(cells),*(sha256(p.read_bytes()).hexdigest() for p in pair))
