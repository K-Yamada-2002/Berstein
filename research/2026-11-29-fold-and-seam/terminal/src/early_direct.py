from pathlib import Path
import sys
p,q=map(Path,sys.argv[1:]);s=p.read_text()
s=s.replace('        std::vector<Vertex> vertices;','''        std::vector<Vertex> vertices;
        int direct_left=adopted.size();
        std::vector<unsigned char> direct_seen(data.types,0);''',1)
old='''                vertices.push_back({pair.left,pair.right,band.lower,band.upper,lower,upper,x.state*data.states+y.state,first,last});
            }
        }
        counts.vertices'''
new='''                vertices.push_back({pair.left,pair.right,band.lower,band.upper,lower,upper,x.state*data.states+y.state,first,last});
                for(int t:adopted)if(!direct_seen[t]&&lower<=band_knots[t].first&&upper>=band_knots[t].second){
                   direct_seen[t]=1;--direct_left;
                }
                if(!direct_left)break;
            }
            if(!direct_left)break;
        }
        counts.vertices'''
assert old in s
q.write_text(s.replace(old,new,1))
