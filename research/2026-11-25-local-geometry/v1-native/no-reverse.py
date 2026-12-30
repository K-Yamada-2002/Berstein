"""Low-memory search fork: rescan surviving source cells instead of reverse edges."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
def sub(a,b):
 global s
 assert s.count(a)==1
 s=s.replace(a,b)
sub('vector<vector<int>> reverse(N);','')
sub('   for(int j=lo;j<=hi;j++)reverse[g*B+j].push_back(cell);\n','')
sub(' for(auto&v:reverse){sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());}\n','')
sub('  work.clear();for(int cell:changed)for(int parent:reverse[cell])if(marks[parent]!=round){marks[parent]=round;work.push_back(parent);}',
    '''  work.erase(remove_if(work.begin(),work.end(),[&](int cell){
      for(int t=0;t<T;t++)if(alive[cell*T+t])return false;
      return true;
  }),work.end());''')
sub('  unsigned concurrency=min(4u,max(1u,thread::hardware_concurrency()));',
    '''  unsigned concurrency=min(4u,max(1u,thread::hardware_concurrency()));
  if(const char* env=getenv("V1_WORKERS"))concurrency=max(1,min(4,stoi(env)));''')
Path(sys.argv[2]).write_text(s)
