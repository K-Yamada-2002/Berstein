"""Choose a shortest certified witness above/below the actual adopted atom union."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
a='''     auto &c=components[j];int a=c.leftV,b=c.rightV;
     vector<int> pred(vertices.size(),-2),q{a};pred[a]=-1;
     for(size_t k=0;k<q.size()&&pred[b]==-2;++k)
      for(int i:adj[q[k]])if(pred[i]==-2){pred[i]=q[k];q.push_back(i);}
     if(pred[b]==-2)throw runtime_error("missing certified path");'''
b='''     const int l=band_indices[__builtin_ctz(family[j])].first;
     const int h=band_indices[31-__builtin_clz(family[j])].second;
     vector<int> pred(vertices.size(),-2),q;
     int b=-1;
     for(size_t i=0;i<vertices.size();i++)if(vertices[i].left<=l){
         q.push_back(int(i));pred[i]=-1;
     }
     for(size_t k=0;k<q.size()&&b<0;k++){
       if(vertices[q[k]].right>=h){b=q[k];break;}
       for(int i:adj[q[k]])if(pred[i]==-2){pred[i]=q[k];q.push_back(i);}
     }
     if(b<0)throw runtime_error("missing certified path");'''
assert s.count(a)==1
Path(sys.argv[2]).write_text(s.replace(a,b))
