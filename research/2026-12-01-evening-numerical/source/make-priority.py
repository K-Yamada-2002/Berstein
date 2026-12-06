"""Reorder exact witness candidates by estimated new support, without pruning."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
def replace(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
replace('    bool tighten=true;', '''
    // Advisory bitmap of already selected rows and known unresolved demand.
    // It never restricts which mathematical witness may be used.
    std::vector<uint32_t> touched;
    bool tighten=true;''')
replace('        counts.vertices+=vertices.size();','''
        counts.vertices+=vertices.size();
        if(!touched.empty()) {
            auto cost=[&](const Vertex& v){
                const int a=std::lower_bound(knots.begin(),knots.end(),v.lower)-knots.begin();
                const int b=std::lower_bound(knots.begin(),knots.end(),v.upper)-knots.begin();
                uint32_t band=(uint64_t(1)<<b)-(uint64_t(1)<<a);
                unsigned fresh=0,total=(b-a)*(v.last-v.first+1);
                std::size_t off=std::size_t(v.child)*data.bins();
                for(int k=v.first;k<=v.last;++k)fresh+=__builtin_popcount(band & ~touched[off+k]);
                const unsigned risk=std::max(std::abs(v.first+data.first),std::abs(v.last+data.first));
                return std::min<unsigned>(1600,3*fresh+total+risk/16);
            };
            std::vector<unsigned> rank(vertices.size());
            std::array<std::size_t,1601> bucket{};
            for(std::size_t i=0;i<vertices.size();++i){rank[i]=cost(vertices[i]);++bucket[rank[i]];}
            std::size_t carry=0;
            for(auto& j:bucket){const auto count=j;j=carry;carry+=count;}
            std::vector<Vertex> next(vertices.size());
            for(std::size_t i=0;i<vertices.size();++i)next[bucket[rank[i]]++]=vertices[i];
            vertices.swap(next);
        }''')
replace('  std::vector<unsigned char> root(N),pending(N),done(N),queued(N/T);',
'''  std::vector<unsigned char> root(N),pending(N),done(N),queued(N/T);
  if(std::getenv("PREFER_SUPPORT"))v.touched.assign(N/T,0);''')
replace('    auto c=a/T;pending[a]=1;',
'''    auto c=a/T;pending[a]=1;
    if(!v.touched.empty())v.touched[c]|=uint32_t(1)<<(a%T);''')
replace('      v.alive[a]=0;v.elementary[c]&=~(uint64_t(1)<<t);hit|=root[a];',
'''      v.alive[a]=0;v.elementary[c]&=~(uint64_t(1)<<t);hit|=root[a];
      if(!v.touched.empty())v.touched[c]&=~(uint32_t(1)<<t);''')
replace('  }\n  int checks=0,atomchecks=0,failures=0,reopened=0;',
'''  }
  if(!v.touched.empty())
      for(std::size_t a=0;a<N;++a)
        if(v.alive[a]&&(pending[a]||done[a]))v.touched[a/T]|=uint32_t(1)<<(a%T);
  int checks=0,atomchecks=0,failures=0,reopened=0;''')
Path(sys.argv[2]).write_text(s)
