"""Make a search-only V1 fork that does not instantiate absent initial cells."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
p=s.index(' vector<unsigned char> alive(N*T,1),next;')
q=s.index(' vector<size_t> watch;',p)
a=s[p:q]
s=s[:p]+s[q:]
i=s.index(' auto started=chrono::steady_clock::now();')
s=s[:i]+a+''' vector<unsigned char> active(N,0);
 for(int cell=0;cell<N;cell++)for(int t=0;t<T;t++)active[cell]|=alive[cell*T+t];
 vector<int> missing(S*S*(B+1),0);
 for(int g=0;g<S*S;g++)for(int k=0;k<B;k++)
  missing[g*(B+1)+k+1]=missing[g*(B+1)+k]+!active[g*B+k];
'''+s[i:]
s=s.replace('int cell=(a*S+b)*B+k;I scale=', 'int cell=(a*S+b)*B+k;if(!active[cell])continue;I scale=')
s=s.replace('int g=x.child*S+y.child;rects[cell].push_back({u,w,g,lo,hi});',
 '''int g=x.child*S+y.child;
   if(missing[g*(B+1)+hi+1]!=missing[g*(B+1)+lo])continue;
   rects[cell].push_back({u,w,g,lo,hi});''')
Path(sys.argv[2]).write_text(s)
