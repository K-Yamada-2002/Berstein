"""Adapt the already independently verified E11 finite-past substitution
engine to the publicly declared two-core language. No prior history/cut
obligation is retained, no result is claimed before the exact full input
partition and all restarted responses have been verified."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict,deque
import json
p=Path('../e11/normal.cpp');s=p.read_text()
# Exact source pins generated from public owner E11 and independent prior archive.
print('base',sha256(p.read_bytes()).hexdigest())
chart=Path('../rescache/state/chart').read_text().splitlines();N=int(chart[0].split()[0]);assert N==42
adj=[tuple(map(int,l.split()[:3]))for l in chart[1:35]]
rules=[([8,11,13,22,27,30,31,33],17,'2','11312112'),([7,18,19,20],21,'1','21311231')]
actual=defaultdict(set)
for starts,j,d,w in rules:
 assert starts==[i for i,r in enumerate(adj)if r[int(d)-1]==j]
 for i in starts:actual[i].add(d+w)
# Independent exact prefix automaton: queue all ordinary states and propagate
# residual strings of every partial occurrence. The two physical roots have empty history.
nodes=[(i,())for i in range(34)];idx={v:i for i,v in enumerate(nodes)};edges=[]
for i,live in nodes:
 row=[]
 for digit,j in enumerate(adj[i],1):
  if j<0:row.append(-1);continue
  w=tuple(sorted({u[1:]for u in actual[i]|set(live)if u[0]==str(digit)}))
  if '' in w:row.append(-1);continue
  x=j,w
  if x not in idx:idx[x]=len(nodes);nodes.append(x)
  row.append(idx[x])
 edges.append(row)
reach={1,32};queue=list(reach)
for i in queue:
 for j in edges[i]:
  if j>=0 and j not in reach:reach.add(j);queue.append(j)
# Every reachable vertex in this automaton is live. Compare direct core-start
# semantics on the rooted product, where the core can only be read after its trigger.
other=[(1,()),(32,())];oid={v:i for i,v in enumerate(other)};oe=[]
for i,live in other:
 row=[]
 for d,j in enumerate(adj[i],1):
  if j<0:row.append(-1);continue
  src={w for _,state,_,w in rules if i==state};w=tuple(sorted({u[1:]for u in src|set(live)if u[0]==str(d)}))
  if '' in w:row.append(-1);continue
  v=j,w
  if v not in oid:oid[v]=len(other);other.append(v)
  row.append(oid[v])
 oe.append(row)
prod={(1,0),(32,1)};todo=list(prod);pairs=0
for x,y in todo:
 for a,b in zip(edges[x],oe[y]):
  assert (a<0)==(b<0);pairs+=a>=0
  if a>=0 and (a,b)not in prod:prod.add((a,b));todo.append((a,b))
assert len(other)==47 and sum(j>=0 for r in oe for j in r)==117
# C++ shape reach after 24 outer iterations equals graph reach, checked below.
L=len(nodes);E=sum(j>=0 for r in edges for j in r);V=len(reach)
brace=lambda x:'{'+','.join(map(brace,x))+'}' if isinstance(x,(list,tuple)) else json.dumps(x)
code=['const vector<vector<pair<int,string>>> after='+brace([[(i,'')for i in src]for src,_,_,_ in rules])+';', 'void put_bans(vector<set<string>>& banwords){','check(rules.size()==2,"pair rules");']
for k,(src,j,d,w) in enumerate(rules):
 code.append(f'check(rules[{k}].activated&&rules[{k}].start=={j}&&rules[{k}].source==set<int>({brace(src)})&&rules[{k}].core=="{w}"&&rules[{k}].post.empty()&&rules[{k}].alternatives.empty(),"pair rule pin");')
 for i in src:code.append(f'banwords[{i}].insert("{d+w}");')
code+=['}','void verify_graph(){','const vector<pair<int,vector<string>>> states='+brace(nodes)+';','const vector<array<int,3>> edges='+brace(edges)+';', 'check(G.size()==states.size()&&G.size()==edges.size(),"size");','for(size_t i=0;i<G.size();++i){check(G[i].i==states[i].first&&G[i].live==states[i].second,"state");check(G[i].next==edges[i],"edge");}','}']
a=s.index('const vector<vector<pair<int,string>>> after=');b=s.index('\nvoid vertices(){',a);s=s[:a]+'\n'.join(code)+'\n'+s[b:]
def rep(a,b):
 global s
 assert s.count(a)==1,a;s=s.replace(a,b)
rep('G.size()==87&&edges==217&&live==77',f'G.size()=={L}&&edges=={E}&&live=={V}')
# No inherited histories: all flags are ordinary pair flags; graph tracks actual histories.
rep('check(no==4349&&cells.size()==1747&&result.size()==18971,"pending counts");','check(no>0&&no==int(result.size())&&cells.size()<=result.size(),"pair pending counts");')
a=s.index('    check(argc==14,"usage: restart');b=s.index('} catch(const exception& e)',a)
s=s[:a]+'''    check(argc==6,"usage: pair supplement chart rows bres lowres pending < plan");
    int count=prepare(argv);
    check(depth==8 && S==16 && !local_proof && rules.size()==2,"initialization");
    map<pair<int,int>,vector<Flag>> pending;
    subdivided.resize(table.size());
    hist.bans.resize(table.size());hist.has.assign(table.size(),false);
    label();
    check(count==1167207,"wrong pair trial");
    rescue::supplement(pending,argv[5]);
'''+s[b:]
# Add the same conservative full-internal-pattern test as ordinary pair replay.
a='const Row& escape_row(int id,int bin,const Axis& x,const Axis& y) {'
b='''bool safe_pair_word(int t,const string& w) {
 for(size_t k=0;k<w.size();++k){
  for(const auto& r:rules)if(w[k]==(r.start==17?'2':'1')&&possible(r,t)&&w.compare(k+1,r.core.size(),r.core)==0)return false;
  t=sides[t].next[w[k]-'1'];
 }
 return true;
}
'''+a
# exact definition not forward declaration
rep(a,b)
rep('    static const Row blank;\n    if(x.length+y.length>8 && (ending','    static const Row blank;\n    if(!safe_pair_word(isrc,word[isrc][u])||!safe_pair_word(jsrc,word[jsrc][v]))return blank;\n    if(x.length+y.length>8 && (ending')
rep('    shape_hulls();\n    auto remaining=jobs(path,exclusions);','    shape_hulls();\n    if(getenv("PAIR_GRAPH_ONLY")){cout<<"pair graph checked\\n";return;}\n    auto remaining=jobs(path,exclusions);')
# For independent diagnostic, freeze the entire unproved set from ordinary audit;
# never use records of the current pass as earlier answers.
Path('pair-supplement.cpp').write_text(s)
receipt={'states':L,'edges':E,'root_reachable':V,'direct_states':len(other),'product_states':len(prod),'product_edges':pairs,'source_sha256':sha256(Path('pair-supplement.cpp').read_bytes()).hexdigest()}
Path('supplement-graph.json').write_text(json.dumps(receipt,indent=2)+'\n');print(receipt)
