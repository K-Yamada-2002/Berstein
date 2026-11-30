"""Keep separate exact dependency witnesses while compiling one graph per cell."""
from pathlib import Path
import sys
p,q=sys.argv[1:]
s=Path(p).read_text().split('int main(',1)[0]
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('    std::vector<std::size_t> deps;','    std::vector<std::size_t> deps;\n    std::vector<std::vector<std::size_t>> per_atom;\n    std::vector<int> failed_atoms;')
sub('        auto success=[&](){','        per_atom.assign(data.types,{});failed_atoms.clear();\n        auto success=[&](bool partial=false){')
sub('          for(int t:adopted){','          for(int t:adopted){\n            if(partial&&!solved[t])continue;')
sub('                    deps.push_back(id);','                    per_atom[t].push_back(id);')
sub('            if(!ok){errors<<type', '            if(!ok){failed_atoms.push_back(type);errors<<type')
sub("        errors<<\" vertices=\"<<vertices.size()<<'\\n';\n        return false;","        errors<<\" vertices=\"<<vertices.size()<<'\\n';\n        success(true);\n        return false;")
Path(q).write_text(s)
