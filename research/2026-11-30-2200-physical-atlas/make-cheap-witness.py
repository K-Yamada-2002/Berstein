"""Reorder exact witness search, never change or omit any overlap tests."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
m='        counts.vertices+=vertices.size();'
assert s.count(m)==1
s=s.replace(m,r'''
        if(std::getenv("PREFER_COMPACT")){
          auto cost=[&](const Vertex& v){
            // The number of initially retained child atoms in this vertex;
            // narrower witnesses and more central ratios are prioritized.
            const std::int64_t cells=v.last-v.first+1;
            const std::int64_t layers=1+(v.upper-v.lower-1)/(unit/32);
            const std::int64_t center=std::abs(v.first+v.last+2*data.first);
            return 1024*cells*layers+center;
          };
          std::stable_sort(vertices.begin(),vertices.end(),
                           [&](const Vertex& a,const Vertex& b){return cost(a)<cost(b);});
        }
'''+m)
Path(sys.argv[2]).write_text(s)
