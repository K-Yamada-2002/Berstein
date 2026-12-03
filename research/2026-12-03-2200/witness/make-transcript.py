"""Export selected one-step witnesses. This producer is not trusted."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
hook='''            for(size_t j=0;j<path.size();j++){
                const auto& v=vertices[path[j]];
                for(int k=v.first;'''
assert s.count(hook)==1
s=s.replace(hook,'''            if(std::getenv("EXPORT_TRANSCRIPT")){
              errors<<"CERT ["<<geometry<<","<<k+data.first<<","<<t<<",[";
              for(size_t j=0;j<path.size();j++){
                const auto& v=vertices[path[j]];
                if(j)errors<<",";
                errors<<"["<<v.left_extension<<","<<v.right_extension<<","<<kept[j].first<<","<<kept[j].second
                     <<","<<v.first+data.first<<","<<v.last+data.first<<"]";
              }
              errors<<"]]\\n";
            }
'''+hook)
Path(sys.argv[2]).write_text(s)
