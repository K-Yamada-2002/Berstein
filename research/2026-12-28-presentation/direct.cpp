// Independent sweep by growing intervals across gaps in increasing order.
// Store all row events. As soon as a column event conflicts with a row
// event, remove the pair. No recursive node construction or parent walk.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using N = std::int64_t;
using Intervals = std::vector<std::pair<N,N>>;
constexpr N unit = 10000000000LL;

template<class Accept, class Record>
void sweep(const Intervals& h, N end, Accept accept, Record record) {
    std::vector<int> idx;
    for(int i=0;i<int(h.size());++i) if(accept(i)) idx.push_back(i);
    const int n = idx.size();
    if(!n) return;
    std::vector<std::pair<N,int>> gaps;
    std::vector<int> former(n), latter(n);
    for(int i=0;i<n;i++) {
        former[i]=latter[i]=i;
        if(i) gaps.emplace_back(h[idx[i]].first-h[idx[i-1]].second,i);
    }
    std::sort(gaps.begin(),gaps.end());
    auto visit=[&](int l,int r,N sep) {
        const N w=h[idx[r]].second-h[idx[l]].first;
        for(int i=l;i<=r;i++) record(idx[i],w,sep);
    };
    for(auto [g,i]:gaps) {
        const int l=former[i-1], r=latter[i];
        assert(l<=i-1 && i<=r);
        visit(l,i-1,std::min(g,end));
        visit(i,r,std::min(g,end));
        former[r]=l;
        latter[l]=r;
    }
    visit(0,n-1,end);
}

struct Event { N cost, clearance; int previous; };

void replay(const Intervals& a,const Intervals& b,int scale,int last,int factor) {
    const int m=a.size(), n=b.size();
    const N left=unit/5, right=unit*scale/(last?2000:5000);
    std::vector<int> head(m*n,-1);
    std::vector<Event> marks;
    int count=m*n, step=0;
    while (count && step<60) {
        int before=count;
        ++step;
        marks.clear();
        for(int y=0;y<n;y++) {
            auto at=[&](int i){return i*n+y;};
            for(int x=0;x<m;x++) if(head[at(x)]!=-2) head[at(x)]=-1;
            sweep(a,left,[&](int i){return head[at(i)]!=-2;},
                  [&](int i,N w,N r){
                int& k=head[at(i)];
                if(factor*w>=1000*right) return;
                if(k>=0 && marks[k].clearance==1000*r) return;
                marks.push_back({factor*w,1000*r,k});
                k=int(marks.size())-1;
            });
        }
        for(int x=0;x<m;x++) {
            int *p=&head[x*n];
            sweep(b,right,[&](int j){return p[j]!=-2;},
                  [&](int j,N w,N r){
                if(factor*w>=1000*left) return;
                for(int k=p[j];k>=0;k=marks[k].previous) {
                    if(factor*w>=marks[k].clearance) break;
                    if(1000*r>marks[k].cost) {
                        p[j]=-2;
                        count--;
                        break;
                    }
                }
            });
        }
        if(count==before) break;
    }
    std::cout<<m<<" "<<n<<" "<<count<<" "<<step<<"\n";
}

int main() {
    int g,c,k;
    std::cin>>g>>c>>k;
    assert(std::cin && g>0 && g<=1000 && c>0 && c<=5000 && (k==1100 || k==1045));
    std::vector<Intervals> lists(g);
    for(auto& intervals:lists) {
        int len;
        std::cin>>len;
        assert(std::cin && len>0 && len<=4000);
        N h=0;
        for(int j=0;j<len;j++) {
            N l,r;
            std::cin>>l>>r;
            assert(std::cin && h<l && l<r && r<10*unit);
            intervals.emplace_back(l,r);
            h=r;
        }
    }
    while(c--) {
        int a,b,t,flag;
        std::cin>>a>>b>>t>>flag;
        assert(std::cin && 0<=a && a<g && 0<=b && b<g);
        assert(200<=t && t<=4000 && (flag==0 || flag==1));
        replay(lists[a],lists[b],t,flag,k);
    }
}
