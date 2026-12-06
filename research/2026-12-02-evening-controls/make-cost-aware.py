from pathlib import Path
import sys
src=Path(sys.argv[1]).read_text()
src=src.replace('#include <deque>','#include <deque>\n#include <queue>\n#include <tuple>')
src=src.replace('    bool tighten=true;', '''    bool tighten=true;
    const std::vector<unsigned char>* done_hint=nullptr;
    const std::vector<unsigned char>* pending_hint=nullptr;
    int path_policy=0;''')
p=src.index('          for(int t:adopted){\n            if(partial')
s=src.index('            require(finish>=0',p)
src=src[:p]+'''          // Ordering only: the same exact endpoint/overlap path validation
          // remains in force, and final selection is always audited independently.
          std::vector<int> vertex_cost(vertices.size(), 1);
          if(path_policy)for(int i=0;i<(int)vertices.size();i++){
            const auto& v=vertices[i];
            const int l=std::lower_bound(knots.begin(),knots.end(),v.lower)-knots.begin();
            const int h=std::lower_bound(knots.begin(),knots.end(),v.upper)-knots.begin();
            int fresh=0,pending_count=0;
            for(int k=v.first;k<=v.last;k++)for(int a=l;a<h;a++){
              auto z=index(v.child,k,a);
              if(!(*done_hint)[z]) { if((*pending_hint)[z]) pending_count++; else fresh++; }
            }
            int n=(h-l)*(v.last-v.first+1);
            if(path_policy==1) vertex_cost[i]+=4*fresh+pending_count;
            if(path_policy==2) vertex_cost[i]+=n;
            if(path_policy==3) vertex_cost[i]+=4*fresh+pending_count+n/4;
          }
          for(int t:adopted){
            if(partial&&!solved[t])continue;
            std::vector<int> prev(vertices.size(),-2),q;
            int finish=-1;
            if(path_policy){
              using Entry=std::pair<int,int>;
              std::priority_queue<Entry,std::vector<Entry>,std::greater<Entry>> todo;
              std::vector<int> dist(vertices.size(),std::numeric_limits<int>::max());
              for(int i=0;i<(int)vertices.size();i++) if(vertices[i].left_knot<=band_knots[t].first){
                prev[i]=-1;dist[i]=vertex_cost[i];todo.emplace(dist[i],i);
              }
              while(!todo.empty()){
                auto [c,i]=todo.top();todo.pop();
                if(c!=dist[i])continue;
                if(vertices[i].right_knot>=band_knots[t].second){finish=i;break;}
                for(int n:adj[i])if(c+vertex_cost[n]<dist[n]){
                  dist[n]=c+vertex_cost[n];prev[n]=i;todo.emplace(dist[n],n);
                }
              }
            } else {
              for(int i=0;i<(int)vertices.size();i++)
               if(vertices[i].left_knot<=band_knots[t].first){prev[i]=-1;q.push_back(i);}
              for(size_t j=0;j<q.size();j++){int i=q[j];
                if(vertices[i].right_knot>=band_knots[t].second){finish=i;break;}
                for(int n:adj[i])if(prev[n]==-2){prev[n]=i;q.push_back(n);}
              }
            }
'''+src[s:]
src=src.replace('  char x;f.read(','''  if(const char* p=std::getenv("SCOPE_PATH_POLICY"))v.path_policy=std::stoi(p);
  audit::require(0<=v.path_policy&&v.path_policy<=3,"unknown path policy");
  v.done_hint=&done;v.pending_hint=&pending;
  char x;f.read(''')
# Load legacy state as by definition a fixed set of initial proven one-step witnesses.
Path(sys.argv[2]).write_text(src)
