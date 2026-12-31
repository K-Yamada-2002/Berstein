"""Conservative supplemental-search ordering pilot. Allow the other arm
when their widths nearly balance, with exact candidate deduplication.
Every donation, history and rank check is unchanged; failure remains
an unverified obligation. This is not a new proof rule."""
from pathlib import Path
from hashlib import sha256
p=Path('pair-global-fast.cpp');s=p.read_text()
a='''        }else{
            if(y.n>=22)return;
            for(int d=1;d<=3;d++){
                int v=G[y.v].next[d-1];if(v<0)continue;
                child(x,Arm(b,v,y.n+1,append(y.V,d),-1,y.mass+weight(y.v,d)));
                if(left.empty()||nodes>cap||nodes>reach)return;
            }
        }
    }
    deque<pair<Arm,Arm>> queue;
    void add(const Arm&x,const Arm&y){
        if(x.valid&&y.valid&&queue.size()<3500)queue.emplace_back(x,y);
    }
    void explore(const Old& a,const Old& b,const Arm& x,const Arm& y,Pieces& left){
        if(a.pivot<0&&!splitfirst)return one_pair(a,b,x,y,left);
        queue.clear();add(x,y);'''
# Use same primary side first; alternate can add candidates previously
# not reached by a forced balancing choice. Only queued search uses it.
old='''        if(first){
            if(x.n>=22)return;
            for(int d=1;d<=3;d++){
                int v=G[x.v].next[d-1];if(v<0)continue;
                child(Arm(a,v,x.n+1,append(x.V,d),-1,x.mass+weight(x.v,d)),y);
                if(left.empty()||nodes>cap||nodes>reach)return;
            }
'''
assert s.count(old)==1 and s.count(a)==1
b='''        }
        if((!first || flexible)&&y.n<22){
            for(int d=1;d<=3;d++){
                int v=G[y.v].next[d-1];if(v<0)continue;
                child(x,Arm(b,v,y.n+1,append(y.V,d),-1,y.mass+weight(y.v,d)));
                if(left.empty()||nodes>cap||nodes>reach)return;
            }
        }
        if(!first && flexible && x.n<22){
            for(int d=1;d<=3;d++){
                int v=G[x.v].next[d-1];if(v<0)continue;
                child(Arm(a,v,x.n+1,append(x.V,d),-1,x.mass+weight(x.v,d)),y);
                if(left.empty()||nodes>cap||nodes>reach)return;
            }
        }
    }
    deque<pair<Arm,Arm>> queue;
    set<array<Int,14>> pair_seen;
    void add(const Arm&x,const Arm&y){
        if(!x.valid||!y.valid||queue.size()>=3500)return;
        // Skip only a candidate, never a target; each actual offer still
        // passes the same exact geometric and language checks.
        array<Int,14> key{x.v,x.n,x.V.a,x.V.b,x.V.c,x.V.d,x.mass,
                          y.v,y.n,y.V.a,y.V.b,y.V.c,y.V.d,y.mass};
        if(pair_seen.insert(key).second)queue.emplace_back(x,y);
    }
    void explore(const Old& a,const Old& b,const Arm& x,const Arm& y,Pieces& left){
        if(a.pivot<0&&!splitfirst)return one_pair(a,b,x,y,left);
        queue.clear();pair_seen.clear();add(x,y);'''
s=s.replace(old,'''        Wide X=Wide(Q)*x.w.hi,Y=Wide(ratio.hi)*y.w.hi;
        // Both sides if near-balanced, or the preferred side cannot grow.
        bool flexible=(a.pivot>=0||splitfirst)&&
            ((2*min(X,Y)>=max(X,Y))||(first?x.n>=22:y.n>=22));
        if(first&&x.n<22){
            for(int d=1;d<=3;d++){
                int v=G[x.v].next[d-1];if(v<0)continue;
                child(Arm(a,v,x.n+1,append(x.V,d),-1,x.mass+weight(x.v,d)),y);
                if(left.empty()||nodes>cap||nodes>reach)return;
            }
''')
s=s.replace(a,b)
out=Path('pair-global-flex.cpp');out.write_text(s)
print(sha256(p.read_bytes()).hexdigest(),p)
print(sha256(out.read_bytes()).hexdigest(),out)
