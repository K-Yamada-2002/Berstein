// The state before a digit is an ordinary state. A restricted menu
// can represent several such states. All origins in one file must
// reach the same state after their first digit.
struct Forest {
    struct Route {
        string word;
        int prefix, base;
        set<int> starts;
        vector<int> states;
        bool fits(int k,int src,bool partial) const {
            auto accepts=[&](int i) { return i==src||(partial && sides[i].partial==src); };
            if(k)return accepts(states[k]);
            return any_of(starts.begin(),starts.end(),accepts);
        }
    };
    vector<Route> paths;
    vector<int> which;
    vector<Range> reach;
    vector<int> bit;
    vector<vector<array<int,3>>> bans;
    vector<bool> has;
    int next=1;
    int mask(int n) const { return n<0?1:bit[n]; }
    void init(int j,string origins,const string& w,const string& core) {
        check(j==int(paths.size())&&core=="1131211231","path order");
        if(!j) {
            bans.resize(table.size());
            has.assign(table.size(),false);
        }
        Route p{w+"2"+core,int(w.size()),int(which.size()),{},{}};
        check(!w.empty()&&w.size()<=12,"prefix length");
        for(char& c:origins)if(c==',')c=' ';
        istringstream ids(origins);
        int x;
        while(ids>>x)check(0<=x&&x<34&&p.starts.insert(x).second,"origin");
        check(ids.eof()&&!p.starts.empty(),"origin list");
        Range rng{Q,0};
        for(int i:p.starts) {
            rng.lo=min(rng.lo,sides[i].shape.lo);
            rng.hi=max(rng.hi,sides[i].shape.hi);
        }
        int i=*p.starts.begin();
        for(int k=0;k<=int(p.word.size());k++) {
            which.push_back(j);
            p.states.push_back(i);
            reach.push_back(rng);
            if(k<=p.prefix) {
                check(next<31,"too many tags");
                bit.push_back(1<<next++);
            }else bit.push_back(0);
            if(k==int(p.word.size()))break;
            int d=p.word[k]-'0';
            check(1<=d&&d<=3,"digit");
            i=sides[i].next[d-1];
            check(0<=i&&i<34,"edge");
            if(!k)for(int a:p.starts)check(sides[a].next[d-1]==i,"distinct paths");
            rng={floor_q(Wide(Q)*Q,Q*d+rng.hi),ceil_q(Wide(Q)*Q,Q*d+rng.lo)};
        }
        check(p.states[p.prefix]==8,"activation");
        paths.push_back(p);
    }
    int add(int j,int id,int z,int side,int k) {
        const Route& p=paths.at(j);
        check(0<=z&&z<D&&R.at(id).at(z)>0&&id!=62405,"empty or root");
        check(0<=side&&side<2&&-1<=k&&k<=p.prefix,"tag range");
        int n=k<0?-1:p.base+k;
        if(k>=0) {
            int g=id/W/2,t=side?g%N:g/N;
            check(p.fits(k,t,true)&&mask(n),"history at wrong state");
        }
        bans[id].push_back({z,side,n});
        has[id]=true;
        return n;
    }
    int extended(int j,int count)const {
        const auto& p=paths.at(j);
        check(0<=count&&count<=10,"core length");
        return p.base+p.prefix+1+count;
    }
    int before(const Path& a,int n) const {
        if(n<0)return -1;
        auto& p=paths[which[n]];
        const auto& w=word[a.src][a.u];
        int k=n-p.base,len=int(w.size()),off=max(0,len-k),m=max(0,k-len);
        if(w.compare(off,len-off,p.word,m,k-m))return -2;
        int i=a.src;
        for(int u=0;u<off;u++)i=sides[i].next[w[u]-'1'];
        if(!p.fits(m,i,off==0))return -2;
        return off?-1:p.base+m;
    }
    bool stop(int id,int z,int h,int n)const {
        if(!has[id])return false;
        for(auto [a,b,c]:bans[id])if(a==z&&(c<0||(b==h&&n==c)))return true;
        return false;
    }
} hist;
