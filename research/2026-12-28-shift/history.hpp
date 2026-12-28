// A history guard is true at a node of the ordinary graph with the
// specified state, after the specified word from the fixed origin.
struct Past {
    string prefix,whole;
    vector<int> path;
    vector<Range> reach;
    // In each row store z, side, n. A negative n forbids the whole atom.
    vector<vector<array<int,3>>> bans;
    vector<bool> has;
    void init(int from,string s,const string& C) {
        prefix=s;whole=prefix+"2"+C;
        check(0<=from && from<34 && prefix.size()<=12,"history source");
        check(all_of(prefix.begin(),prefix.end(),[](char c){return '1'<=c&&c<='3';}),"prefix");
        int i=from;
        path.push_back(i);
        reach.push_back(sides[i].shape);
        for(char c:whole){
            i=sides[i].next[c-'1'];
            check(0<=i && i<34,"past");
            path.push_back(i);
            auto [l,h]=reach.back();
            reach.push_back({floor_q(Wide(Q)*Q,Q*(c-'0')+h),ceil_q(Wide(Q)*Q,Q*(c-'0')+l)});
        }
        check(path[prefix.size()]==8,"activation");
        bans.resize(table.size());has.assign(table.size(),false);
    }
    void add(int id,int z,int side,int n){
        check(0<=z&&z<D&&R.at(id).at(z)>0&&id!=62405,"missing");
        check(0<=side&&side<2&&-1<=n&&n<=int(prefix.size()),"tag");
        if(n>=0) {
            int g=id/W/2,t=side?g%N:g/N;
            check(t==path[n]||t==sides[path[n]].partial,"ban mismatch");
        }
        has[id]=true;
        bans[id].push_back({z,side,n});
    }
    bool stop(int id,int z,int side,int n)const{
        if(!has[id])return false;
        for(auto [a,b,c]:bans[id])if(z==a&&(c<0||(b==side&&n==c)))return true;
        return false;
    }
    // -2 means incompatible. -1 means no restriction on the source.
    // Otherwise the node before the hand must match this shorter history.
    // Only a hand's very first state can be a restricted menu.
    int before(const Path& p,int n)const{
        if(n<0)return -1;
        const string &w=word[p.src][p.u];
        int a=int(w.size()),o=max(0,a-n),m=max(0,n-a);
        if(w.compare(o,a-o,whole,m,n-m)!=0)return -2;
        int i=p.src;
        for(int k=0;k<o;k++)i=sides[i].next[w[k]-'1'];
        if(i!=path[m] && !(o==0&&i==sides[path[m]].partial))return -2;
        return o?-1:m;
    }
} hist;
