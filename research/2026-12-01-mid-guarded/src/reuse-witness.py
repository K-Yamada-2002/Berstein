"""Prioritize exact overlaps that use already verified or queued child atoms."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
marker='    std::vector<unsigned char> parents;'
assert s.count(marker)==1
s=s.replace(marker,marker+'''
    const std::vector<unsigned char>* verified_use=nullptr;
    const std::vector<unsigned char>* intended_use=nullptr;
''')
a=s.index('        if(std::getenv("PREFER_COMPACT"))')
b=s.index('        counts.vertices+=',a)
s=s[:a]+r'''
        if(std::getenv("PREFER_REUSE") && verified_use){
            const int B=data.bins(),T=data.types;
            std::vector<std::pair<std::int64_t,int>> ranks;
            ranks.reserve(vertices.size());
            const auto D=unit/32;
            for(int j=0;j<int(vertices.size());j++){
                const auto& v=vertices[j];
                const int low=v.lower/D,high=v.upper/D;
                int complete_count=0, queued_count=0, total_count=0;
                for(int k=v.first;k<=v.last;k++){
                    const std::size_t base=(std::size_t(v.child)*B+k)*T;
                    for(int t=low;t<high;t++){
                        complete_count+=(*verified_use)[base+t];
                        queued_count+=(*intended_use)[base+t];
                        total_count++;
                    }
                }
                const int unknown_count=total_count-complete_count-queued_count;
                const std::int64_t center=std::abs(v.first+v.last+2*data.first);
                const std::int64_t cost=2048*unknown_count+512*queued_count+32*total_count+center;
                ranks.push_back({cost,j});
            }
            std::sort(ranks.begin(),ranks.end());
            const auto src=vertices;
            for(int j=0;j<int(vertices.size());j++)vertices[j]=src[ranks[j].second];
        } else
'''+s[a:b]+s[b:]
marker='  std::vector<unsigned char> root(N),pending(N),done(N),queued(N/T);'
assert s.count(marker)==1
s=s.replace(marker,marker+'\n  v.verified_use=&done;v.intended_use=&pending;')
Path(sys.argv[2]).write_text(s)
