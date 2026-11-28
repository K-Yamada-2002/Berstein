"""Try the common-knot certificate before spending exact overlap comparisons."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
a=s.index('   vector<Component> components;');b=s.index('   bool did=false;\n   vector<int> choices;',a)
sl=s[a:b]
u=sl.index('    Component current');v=sl.index('   // The possible same-parent-knot')
beg=sl[:u]+'   }\n'
edge=sl[u:v]
union=sl[v:]
oldfor='   for(int i=0;i<(int)vertices.size();i++){\n    auto&v=vertices[i];End lower{v.u,v.w,v.l},upper{v.u,v.w,v.h};\n'
assert oldfor in beg
s=s[:a]+beg+'   auto knot_components=[&](){\n'+union+'''   };
   knot_components();
   uint32_t todo=sparse[0][cell];
   for(const auto &c:components)for(int t=0;t<T;t++)
    if(c.left<=band_indices[t].first&&band_indices[t].second<=c.right)
     todo&=~(uint32_t(1)<<t);
   if(todo){
    components.clear();edges.clear();
'''+oldfor+edge+'''    knot_components();
   }else shortcuts.fetch_add(1,memory_order_relaxed);
'''+s[b:]
s=s.replace('atomic<int> kept{0};','atomic<int> kept{0},shortcuts{0};')
s=s.replace('<<kept.load()<<",\\"seconds\\":"','<<kept.load()<<",\\"common_knot_cells\\":"<<shortcuts.load()<<",\\"seconds\\":"')
Path(sys.argv[2]).write_text(s)
