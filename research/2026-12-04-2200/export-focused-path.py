from pathlib import Path
s=Path('focused-driver.cpp').read_text()
a='''                const auto& v=vertices[path[j]];
                for(int k=v.first;'''
b='''                const auto& v=vertices[path[j]];
                errors << "PATH " << v.left_extension << " " << v.right_extension
                       << " " << kept[j].first << " " << kept[j].second
                       << " " << v.first+data.first << " " << v.last+data.first
                       << " " << v.child << std::endl;
                for(int k=v.first;'''
assert s.count(a)==1
Path('focused-path.cpp').write_text(s.replace(a,b))
