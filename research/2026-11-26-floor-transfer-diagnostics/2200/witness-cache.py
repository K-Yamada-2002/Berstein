from pathlib import Path
s=Path('offset-search.cpp').read_text()
s='#include <atomic>\n'+s
p=s.index(' auto prev=span;')
s=s[:p]+''' struct Need {uint32_t child;uint16_t lo,hi;uint64_t bits;};
 vector<vector<Need>> proofs(N);
'''+s[p:]
s=s.replace('  next=alive;int removed=0;vector<int> changed;',
            '  next=alive;int removed=0;std::atomic<int> cached{0};vector<int> changed;')
p=s.index('   if(round>0&&!verification_only){');q=s.index('   int g=cell/B',p)
s=s[:p]+'''   auto& cache=proofs[cell];
   if(!cache.empty()&&!verification_only){
     auto contains=[&](Need n){
        int lev=lg[n.hi-n.lo+1];
        auto bits=span[lev][n.child*B+n.lo]&span[lev][n.child*B+n.hi-(1<<lev)+1];
        return (bits&n.bits)==n.bits;
     };
     if(all_of(cache.begin(),cache.end(),contains)){++cached;return;}
   }
   cache.clear();
'''+s[q:]
s=s.replace('if(cell==root)root_edges.push_back({i,f});','root_edges.push_back({i,f});')
a=s.index('   bool did=false;');b=s.index('\n  };',a)
s=s[:a]+'''   bool did=false;
   vector<int> group(components.size(),0);
   vector<pair<int,int>> desired(components.size(),{int(knots.size()),-1});
   for(int t=0;t<T;t++)if(alive[cell*T+t]){
    int j=0;
    for(;j<(int)components.size();++j){
      const auto&c=components[j];
      if(c.left<=band_indices[t].first&&band_indices[t].second<=c.right)break;
    }
    if(j==(int)components.size()){next[cell*T+t]=0;removed++;did=true;}
    else {
      auto& m=desired[j];
      m.first=min(m.first,band_indices[t].first);
      m.second=max(m.second,band_indices[t].second);++group[j];
    }
   }
   if(did)changed.push_back(cell);
   if(!verification_only&&any_of(group.begin(),group.end(),[](int n){return n!=0;})){
     vector<vector<int>> adj(vertices.size());
     for(auto [i,j]:root_edges){adj[i].push_back(j);adj[j].push_back(i);}
     vector<int> cluster(vertices.size(),-1);
     for(int j=0;j<(int)components.size();++j){
       vector<int> todo{components[j].front[0]};cluster[todo[0]]=j;
       for(size_t k=0;k<todo.size();++k)for(int z:adj[todo[k]])
         if(cluster[z]<0){cluster[z]=j;todo.push_back(z);}
       if(!group[j])continue;
       vector<int> pred(vertices.size(),-2);queue<int> q;
       for(int z:todo)if(vertices[z].left<=desired[j].first){pred[z]=-1;q.push(z);}
       int f=-1;
       while(!q.empty()){
          int i=q.front();q.pop();
          if(vertices[i].right>=desired[j].second){f=i;break;}
          for(int z:adj[i])if(pred[z]==-2){pred[z]=i;q.push(z);}
       }
       assert(f>=0);
       for(int i=f;i>=0;i=pred[i]){
          const auto& v=vertices[i]; uint64_t bits=0;
          for(int h=0;h<J;++h)if(v.l<=knots[h]&&knots[h+1]<=v.h)bits|=uint64_t(1)<<h;
          assert(bits&&0<=v.binlo&&v.binlo<=v.binhi&&v.binhi<B&&B<65535);
          cache.push_back({uint32_t(v.child),uint16_t(v.binlo),uint16_t(v.binhi),bits});
       }
     }
   }
'''+s[b:]
s=s.replace('<<",\\"removed\\":"<<removed','<<",\\"removed\\":"<<removed<<",\\"cached\\":"<<cached')
Path('cache-search.cpp').write_text(s)
