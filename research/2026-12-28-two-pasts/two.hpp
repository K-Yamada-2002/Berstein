// Use the already checked inverse map separately for the two histories.
#define hist shorter
#include "../2026-12-28-shift/history.hpp"
#undef hist
Past longer;
struct Both {
    static constexpr int step=16;
    vector<vector<array<int,3>>> bans;
    vector<bool> has;
    array<Range,2*step> reach{};
    Past& history(int j) {
        check(j==0||j==1,"history index");
        return j==0?shorter:longer;
    }
    void init(int j,int start,const string& w,const string& core) {
        check(start==6 && w==(j?"1213":"13") && core=="1131211231","history path");
        Past& q=history(j);
        q.init(start,w,core);
        check(q.whole.size()<step,"overlapping history labels");
        for(int k=0;k<int(q.reach.size());k++) reach.at(j*step+k)=q.reach[k];
        if(!j) {
            bans.resize(table.size());
            has.assign(table.size(),false);
        }
    }
    int add(int j,int id,int z,int side,int n){
        check(n>=0,"expected conditional ban");
        history(j).add(id,z,side,n);
        has.at(id)=true;
        bans.at(id).push_back({z,side,j*step+n});
        return j*step+n;
    }
    int extended(int j,int count) {
        int n=int(history(j).prefix.size())+1+count;
        check(0<=n && n<=int(history(j).whole.size()),"history length");
        return j*step+n;
    }
    int before(const Path& p,int n) {
        if(n<0) return -1;
        int j=n/step;
        int m=history(j).before(p,n%step);
        return m<0?m:j*step+m;
    }
    bool stop(int id,int z,int side,int n) {
        return n>=0 && history(n/step).stop(id,z,side,n%step);
    }
} hist;
