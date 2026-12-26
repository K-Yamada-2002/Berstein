#pragma once
// Deterministic partial digit graphs. Only labels 1,2,3.
using DGraph=vector<array<int,3>>;
static const array<int,3> NONE{-1,-1,-1};
struct TrieNode{array<int,3> to=NONE;int fail=0;bool end=false,bad=false;};
DGraph make_trie(const set<string>&B){
 vector<TrieNode>v(1);
 for(auto&w:B){int s=0;for(char c:w){int d=c-'1';if(v[s].to[d]<0){v[s].to[d]=v.size();v.emplace_back();}s=v[s].to[d];}v[s].end=true;}
 queue<int>q;for(int d=0;d<3;d++){int r=v[0].to[d];if(r<0)v[0].to[d]=0;else q.push(r);}
 while(!q.empty()){int s=q.front();q.pop();v[s].bad=v[s].end||v[v[s].fail].bad;for(int d=0;d<3;d++){int r=v[s].to[d];if(r<0)v[s].to[d]=v[v[s].fail].to[d];else{v[r].fail=v[v[s].fail].to[d];q.push(r);}}}
 DGraph g(v.size(),NONE);for(size_t s=0;s<v.size();s++)if(!v[s].bad)for(int d=0;d<3;d++)if(!v[v[s].to[d]].bad)g[s][d]=v[s].to[d];
 return g;
}
// Delete all vertices without an infinite past or an infinite future.
DGraph prune(const DGraph&g){
 int n=g.size();vector<int>in(n),out(n),heads(n,-1),next(3*n,-1);vector<uint8_t>deleted(n);
 queue<int>q;
 for(int s=0;s<n;s++)for(int d=0;d<3;d++){int r=g[s][d];if(r<0)continue;out[s]++;in[r]++;int i=3*s+d;next[i]=heads[r];heads[r]=i;}
 for(int s=0;s<n;s++)if(!in[s]||!out[s])q.push(s);
 while(!q.empty()){int s=q.front();q.pop();if(deleted[s])continue;deleted[s]=1;
  for(int d=0;d<3;d++){int r=g[s][d];if(r>=0&&!deleted[r]&&--in[r]==0)q.push(r);}
  for(int i=heads[s];i>=0;i=next[i]){int r=i/3;if(!deleted[r]&&--out[r]==0)q.push(r);}
 }
 vector<int>map(n,-1);int count=0;for(int s=0;s<n;s++)if(!deleted[s])map[s]=count++;
 DGraph H(count,NONE);for(int s=0;s<n;s++)if(map[s]>=0)for(int d=0;d<3;d++)if(g[s][d]>=0)H[map[s]][d]=map[g[s][d]];
 return H;
}
// Hopcroft-style equivalence of finite right languages of partial deterministic
// graphs: all actual vertices accept the empty language word, sink does not.
// Retain stable class ids; use for independent language-union comparison too.
vector<int> equivalence(const DGraph&g){
 int n=g.size(),sink=n;vector<int>head(3*(n+1),-1),next(3*(n+1),-1);
 for(int s=0;s<=n;s++)for(int d=0;d<3;d++){
   int r=(s==sink||g[s][d]<0)?sink:g[s][d];int i=3*s+d;
   next[i]=head[3*r+d];head[3*r+d]=i;
 }
 vector<vector<int>> blocks(2);blocks[0].resize(n);iota(blocks[0].begin(),blocks[0].end(),0);blocks[1]={sink};
 vector<int>cls(n+1,0),pos(n+1);cls[sink]=1;iota(pos.begin(),pos.begin()+n,0);pos[sink]=0;
 vector<array<bool,3>> pending(2);
 queue<pair<int,int>> q;auto enqueue=[&](int c,int d){if(!pending[c][d]){pending[c][d]=true;q.push({c,d});}};
 if(n>0) for(int d=0;d<3;d++)enqueue(1,d);
 vector<int> markCount(2),markedHead(2,-1),markedNext(n+1,-1),affected;
 while(!q.empty()){
   auto [c,d]=q.front();q.pop();pending[c][d]=false;affected.clear();
   // All inverse states for symbol d exactly once, since deterministic.
   for(int r:blocks[c])for(int i=head[3*r+d];i>=0;i=next[i]){
      int s=i/3,b=cls[s];if(!markCount[b])affected.push_back(b);
      markCount[b]++;markedNext[s]=markedHead[b];markedHead[b]=s;
   }
   for(int b:affected){
     int cnt=markCount[b],p=markedHead[b];markCount[b]=0;markedHead[b]=-1;
     if(cnt==int(blocks[b].size()))continue;
     int nb=blocks.size();blocks.push_back({});blocks[nb].reserve(cnt);pending.push_back({});markCount.push_back(0);markedHead.push_back(-1);
     for(;p>=0;p=markedNext[p]){int i=pos[p],last=blocks[b].back();blocks[b][i]=last;pos[last]=i;blocks[b].pop_back();pos[p]=blocks[nb].size();cls[p]=nb;blocks[nb].push_back(p);}
     for(int e=0;e<3;e++){
        if(pending[b][e])enqueue(nb,e);
        else enqueue(blocks[nb].size()<blocks[b].size()?nb:b,e);
     }
   }
 }
 return cls;
}
DGraph minimize(const DGraph&g){
 if(g.empty())return {};
 auto cls=equivalence(g);int n=g.size();int sinkClass=cls[n];int classes=*max_element(cls.begin(),cls.end())+1;
 vector<int>map(classes,-1);int nn=0;for(int s=0;s<n;s++){if(cls[s]==sinkClass)throw runtime_error("sink-class");if(map[cls[s]]<0)map[cls[s]]=nn++;}
 DGraph H(nn,NONE);vector<bool>assigned(nn);
 for(int s=0;s<n;s++){
    int k=map[cls[s]];array<int,3>r=NONE;
    for(int d=0;d<3;d++)if(g[s][d]>=0)r[d]=map[cls[g[s][d]]];
    if(assigned[k]&&r!=H[k])throw runtime_error("partition unstable");assigned[k]=true;H[k]=r;
 }
 return H;
}
bool same_right_languages(const DGraph&g,const DGraph&h){
 DGraph all=g;for(auto row:h){for(int&r:row)if(r>=0)r+=g.size();all.push_back(row);}
 auto cls=equivalence(all);set<int>a,b;for(size_t i=0;i<g.size();i++)a.insert(cls[i]);for(size_t i=g.size();i<all.size();i++)b.insert(cls[i]);return a==b;
}
DGraph forbid_product(const DGraph&g,const set<string>&fresh,size_t cap=5000000){
 DGraph T=make_trie(fresh),H;vector<uint64_t>states;unordered_map<uint64_t,int>id;
 auto add=[&](int s,int t){
   uint64_t key=(uint64_t(uint32_t(s))<<32)|uint32_t(t);auto it=id.find(key);
   if(it!=id.end())return it->second;
   if(states.size()>=cap)throw runtime_error("product resource cap");
   int j=states.size();states.push_back(key);id[key]=j;H.push_back(NONE);return j;
 };
 // Arbitrary legal state of old graph, empty new context.
 for(int s=0;s<int(g.size());s++)add(s,0);
 for(size_t i=0;i<states.size();i++){
   int s=states[i]>>32,t=states[i]&0xffffffffu;array<int,3>row=NONE;
   for(int d=0;d<3;d++)if(g[s][d]>=0&&T[t][d]>=0)row[d]=add(g[s][d],T[t][d]);
   H[i]=row;
 }
 return H;
}
G convert(const DGraph&h){
 G g;g.fw.resize(h.size());g.rv.resize(h.size());g.raw=h.size();
 for(size_t s=0;s<h.size();s++)for(int d=0;d<3;d++)if(h[s][d]>=0){int r=h[s][d];g.fw[s].push_back({d+1,r});g.rv[r].push_back({d+1,s});}
 return g;
}
// Recurrent edges: all directed edges lying in a strongly connected
// component. A future path eventually stays in one SCC, whereas a
// bilateral Markov witness may cross components. Kosaraju without recursion.
DGraph recurrent(const DGraph&g){
 int n=g.size();
 vector<uint8_t>seen(n);
 vector<int>order;order.reserve(n);
 vector<pair<int,int>> stack;stack.reserve(1024);
 for(int s=0;s<n;s++)if(!seen[s]){
   seen[s]=1;stack.push_back({s,0});
   while(!stack.empty()){
     auto &item=stack.back();int v=item.first,d=item.second;
     if(d==3){order.push_back(v);stack.pop_back();continue;}
     item.second++;int r=g[v][d];if(r>=0&&!seen[r]){seen[r]=1;stack.push_back({r,0});}
   }
 }
 vector<int>heads(n,-1),next(3*n,-1);
 for(int s=0;s<n;s++)for(int d=0;d<3;d++)if(g[s][d]>=0){int r=g[s][d];int i=3*s+d;next[i]=heads[r];heads[r]=i;}
 vector<int>cc(n,-1),todo;int k=0;
 for(auto it=order.rbegin();it!=order.rend();it++)if(cc[*it]<0){
   todo.push_back(*it);cc[*it]=k;
   for(size_t i=0;i<todo.size();i++)for(int j=heads[todo[i]];j>=0;j=next[j]){
      int r=j/3;if(cc[r]<0){cc[r]=k;todo.push_back(r);}
   }
   todo.clear();k++;
 }
 DGraph h(n,NONE);
 for(int s=0;s<n;s++)for(int d=0;d<3;d++)if(g[s][d]>=0&&cc[s]==cc[g[s][d]])h[s][d]=g[s][d];
 return prune(h);
}
