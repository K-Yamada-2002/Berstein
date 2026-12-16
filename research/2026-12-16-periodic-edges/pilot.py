"""Generate the optional bounded search variant. No proof depends on it."""
from pathlib import Path
import sys

source = Path(sys.argv[1]).read_text()


def replace(old, new):
    global source
    assert source.count(old) == 1
    source = source.replace(old, new)


replace('for (int a=0; a<n; a++) for (int b=0; b<n; b++) {','''vector<vector<Pair>> local(n);
    for(int a=0;a<n;a++)for(auto p:chart.pairs){
        auto& t=chart.sides[a].transitions[p.left];
        if(t.state>=0&&(!p.spine||t.spine))local[a].push_back(p);
    }
    for (int a=0; a<n; a++) for (int b=0; b<n; b++) {''')
replace('for (auto p:chart.pairs) {','for (auto p:local[a]) {')
replace('void build(int g,int first,int stop) {','void build(int g,int first,int stop,int begin,int end) {')
replace('for (int i=0; i<int(graph[g].size()); i++) {','for (int i=begin; i<min(end,int(graph[g].size())); i++) {')
replace('} indexer;', '''} indexer, extra;
int initial,final_bin;
bool built;
''')
replace('for (int i:indexer.buckets[clamp(b,0,47)]) {','''for(int pass=0;pass<2&&chosen.move<0;pass++){
              if(pass&&!built){extra.build(g,initial,final_bin,64,1000000);built=true;}
              for(int i:(pass?extra:indexer).buckets[clamp(b,0,47)]) {''')
replace('if (chosen.move>=0 && i>=32) break;', 'if (chosen.move>=0 && i>=32) break;\n              }')
replace('indexer.build(g,first,stop);','indexer.build(g,first,stop,0,64);initial=first;final_bin=stop;built=false;')
replace('if (it%8==0)', 'if(it%4==0)')
print(source)
