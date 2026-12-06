from pathlib import Path
import sys
assert len(sys.argv)==3
source=Path(sys.argv[1]).read_text()
here=Path(__file__).parent
hook='        std::vector<std::pair<long double,long double>> sample;'
assert source.count(hook)==1
s=source.replace(hook,(here/'midpoint-insertion.txt').read_text()+hook)
hook='        for(int i=0;i<(int)vertices.size();++i)for(int j=0;j<i;++j){\n            if(sample[i].first>sample[j].second+1e-12L||'
end='        // At one legal choice of real shape parameters'
assert s.count(hook)==s.count(end)==1
Path(sys.argv[2]).write_text(s.replace(hook,(here/'sweep-insertion.txt').read_text()+hook).replace(end,'        }\n'+end))
