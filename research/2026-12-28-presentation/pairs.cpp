// Eliminate pairs of intervals using gaps in one row and one column.
// Input is generated with rational outward rounding by pairs.py.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using I = std::int64_t;
struct Interval { I l,h; };
using Group = std::vector<Interval>;
using Bit = unsigned char;
constexpr I unit = 10000000000LL;
int factor;

struct Node {
    I width, separation;
    int parent;
};

struct Tree {
    std::vector<Node> nodes;
    std::vector<int> leaf, live;

    // Internal nodes join at the largest remaining gap. Ties arbitrary.
    void descend(const Group& g,int i,int j,I sep,int parent) {
        int index = int(nodes.size());
        nodes.push_back({g[live[j]].h-g[live[i]].l,sep,parent});
        if (i==j) {
            leaf[live[i]] = index;
            return;
        }
        int best = -1;
        I maximum = 0;
        for (int k=i;k<j;k++) {
            I gap = g[live[k+1]].l-g[live[k]].h;
            if (gap>maximum) best=k, maximum=gap;
        }
        assert(best>=i);
        I smaller = std::min(sep, maximum);
        descend(g,i,best,smaller,index);
        descend(g,best+1,j,smaller,index);
    }
    void build(const Group& g,const Bit* row,int step, I outside) {
        nodes.clear();
        live.clear();
        leaf.resize(g.size());
        for (int i=0;i<int(g.size());i++)
            if (row[i*step]) live.push_back(i);
        if (!live.empty()) descend(g,0,int(live.size())-1,outside,-1);
    }
};

bool conflict(const Tree& a,int x,const Tree& b,int y) {
    // Look for a pair of ancestor groups whose upper widths times
    // factor / 1000 are strictly smaller than the opposite lower separations.
    int j = b.leaf[y];
    for (int i=a.leaf[x];i>=0;i=a.nodes[i].parent) {
        I need = factor*a.nodes[i].width;
        while (j>=0 && need>=1000*b.nodes[j].separation)
            j = b.nodes[j].parent;
        if (j<0) break;
        if (factor*b.nodes[j].width < 1000*a.nodes[i].separation) return true;
    }
    return false;
}

void eliminate(const Group& a,const Group& b, int scale, bool last_three) {
    int nx=int(a.size()), ny=int(b.size());
    int count=nx*ny;
    std::vector<Bit> keep(count,1);
    std::vector<Tree> columns(nx);
    Tree row;
    int rounds=0;
    while (count>0 && rounds<60) {
        rounds++;
        int before=count;
        for (int x=0;x<nx;x++) columns[x].build(b,&keep[x],nx,unit/(last_three ? 2000 : 5000)*scale);
        for (int y=0;y<ny;y++) {
            row.build(a,&keep[y*nx],1,unit/5);
            for (int x:row.live) {
                if (conflict(row,x,columns[x],y)) {
                    keep[y*nx+x]=0;
                    count--;
                }
            }
        }
        if (count==before) break;
    }
    std::cout<<nx<<" "<<ny<<" "<<count<<" "<<rounds<<"\n";
}

int main() {
    int n,q;
    std::cin>>n>>q>>factor;
    assert(factor==1100 || factor==1045);
    assert(std::cin && 0<n && n<=1000 && 0<q && q<=5000);
    std::vector<Group> all(n);
    for (Group& g:all) {
        int k;
        std::cin>>k;
        assert(std::cin && 0<k && k<=4000);
        g.resize(k);
        I prev=-1;
        for (auto& h:g) {
            std::cin>>h.l>>h.h;
            assert(std::cin && prev<h.l && h.l<h.h && h.h<10*unit);
            prev=h.h;
        }
    }
    for (int z=0;z<q;z++) {
        int x,y,scale,last;
        std::cin>>x>>y>>scale>>last;
        assert(last==0 || last==1);
        assert(200<=scale && scale<=4000);
        assert(std::cin && 0<=x && x<n && 0<=y && y<n);
        eliminate(all[x],all[y],scale,last);
    }
    std::cin>>std::ws;
    assert(std::cin.eof());
}
