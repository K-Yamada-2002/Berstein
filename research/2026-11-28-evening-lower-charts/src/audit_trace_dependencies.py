"""Write dependency paths for a tiny exact parent probe, for diagnosis only."""
from pathlib import Path
s=Path('src/audit-delta.cpp').read_text()
s=s.replace('    int left_knot,right_knot;', '    int left_knot,right_knot,child,first,last;')
s=s.replace('band.upper,lower,upper});','band.upper,lower,upper,x.state*data.states+y.state,first,last});')
a=s.index('        auto contribute=')
s=s[:a]+'''        std::vector<std::pair<int,int>> trace;
        auto success=[&](){
          std::vector<std::vector<int>> adj(vertices.size());
          for(auto e:trace){adj[e.first].push_back(e.second);adj[e.second].push_back(e.first);}
          for(int t:adopted){
            std::vector<int> prev(vertices.size(),-2),q;
            for(int i=0;i<(int)vertices.size();i++)
             if(vertices[i].left_knot<=band_knots[t].first){prev[i]=-1;q.push_back(i);}
            int finish=-1;
            for(size_t j=0;j<q.size();j++){int i=q[j];
              if(vertices[i].right_knot>=band_knots[t].second){finish=i;break;}
              for(int n:adj[i])if(prev[n]==-2){prev[n]=i;q.push_back(n);}
            }
            require(finish>=0,"missing audit trace");
            errors<<"{\\"g\\":"<<geometry<<",\\"bin\\":"<<k+data.first<<",\\"type\\":"<<t<<",\\"path\\":[";
            bool first=true;
            for(int i=finish;i>=0;i=prev[i]){
             const auto &v=vertices[i];
             errors<<(first?"":",")<<"["<<v.left_extension<<","<<v.right_extension<<","<<v.child<<","<<v.first+data.first<<","<<v.last+data.first<<","<<v.lower<<","<<v.upper<<"]";
             first=false;
            }
            errors<<"]}\\n";
          }
          return true;
        };
'''+s[a:]
s=s.replace('else if(forest.join(i,owner[knot])){++counts.unions;contribute(i);}','else if(forest.join(i,owner[knot])){++counts.unions;trace.push_back({i,owner[knot]});contribute(i);}')
s=s.replace('if(forest.join(i,j)){++counts.unions;contribute(i);}','if(forest.join(i,j)){++counts.unions;trace.push_back({i,j});contribute(i);}')
s=s.replace('if(!need)return true;','if(!need)return success();')
Path('src/audit-trace-deps.cpp').write_text(s)
