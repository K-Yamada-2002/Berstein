// Keep the short history (6,13) and use the union of (5,1213)
// and (6,1213) as a single long history.
#include "two.hpp"

struct Grouped : Both {
    Past via5;
    void init(int j,int start,const string& w,const string& core) {
        Both::init(j,start,w,core);
        if(j==0)return;
        via5.init(5,w,core);
        check(via5.path.size()==longer.path.size(),"path size");
        for(int k=0;k<int(via5.path.size());++k) {
            if(k) check(via5.path[k]==longer.path[k],"paths have not joined");
            Range &r=reach.at(step+k);
            r.lo=min(r.lo,via5.reach[k].lo);
            r.hi=max(r.hi,via5.reach[k].hi);
        }
    }
    int add(int j,int id,int z,int side,int k) {
        if(j) check(k>=2,"missing shared path");
        return Both::add(j,id,z,side,k);
    }
    int before(const Path& p,int n) {
        int v=Both::before(p,n);
        if(n<step)return v;
        int alt=via5.before(p,n-step);
        if(alt>=0)alt+=step;
        check(v==-2||alt==-2||v==alt,"disagreeing residuals");
        return v==-2?alt:v;
    }
} grouped;
#define hist grouped
