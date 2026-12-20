// A bounded strategy forcing a departure from an extremal periodic tail.
#define WIDTH_AS_LIBRARY
#define WIDTH_ESCAPE
#include "verify.cpp"
#include <ctime>

int chosen;
// Layer j gives at most 2*j+2 appended digits in total, including the exit.
// For comparison, selecting unit cost only bounds the number of moves.
int pass_number;
bool weighted;
bool lower_end;
vector<int> index_of[2];
vector<int> complete;
vector<vector<Row>> earned(1);
int digit(int i) {
    switch (i) {
        case 17: case 36: return 3;
        case 30: return 1;
        case 32: case 41: return 3;
        case 33: return 2;
        default: return 0;
    }
}
const Row& escape_row(int id,int bin,const Axis& x,const Axis& y) {
    const Axis& axis=chosen?y:x;
    bool follows=lower_end?axis.at_min:axis.at_max;
    if (!follows) return table[id];
    check(digit(axis.state)>0,"missing hazard state");
    int cost=weighted ? max(1,(x.length+y.length+1)/2) : 1;
    int level=pass_number-cost;
    int position=index_of[chosen^(bin>=0)][id];
    static const Row empty;
    if (level<=0 || position<0) return empty;
    if (complete[position]<=level) return table[id];
    return earned.at(level).at(position);
}

struct Escape {
    int budget,visited=0;
    Pieces excluded;
    void cover(Query q) {
        ++visited;
        q.low=cut(q.box.k.a);
        q.high=cut(q.box.k.b);
        q.visit(0,0);
        if(q.need.empty()) return;
        // A failed branch costs entire atoms. This only weakens the test.
        auto left=q.box,right=q.box;
        auto extent=[](int i,Param p) {
            return p.can_split()?shape(sides[i],p.b)-shape(sides[i],p.a):0;
        };
        Wide dx=Wide(Q)*extent(q.i,q.box.x);
        Wide dy=Wide(q.low)*extent(q.j,q.box.y);
        Wide dk=q.box.k.can_split()?Wide(Q)*4*(q.high-q.low):0;
        auto split=[](Param& a,Param& b){a.b=b.a=a.a+(a.b-a.a)/2;};
        if(visited>=budget || !(dx||dy||dk)) {
            for(auto [l,h]:q.need)
                excluded.push_back({l/Q*Q,(h+Q-1)/Q*Q});
            return;
        }
        if(dk>=max(dx,dy)) split(left.k,right.k);
        else if(dx>=dy) split(left.x,right.x);
        else split(left.y,right.y);
        q.box=left;
        cover(q);
        for(auto [l,h]:excluded) erase_part(q.need,l,h);
        if(!q.need.empty()) {
            q.box=right;
            cover(std::move(q));
        }
    }
};

struct Task {
    int side,id;
    Row left;
};

int main(int argc,char** argv) try {
    check(argc==5,"escape chart table weighted first_depth");
    S=16; depth=8;
    load(argv[1],argv[2]);
    check(N==42 && D==208 && W==419 && T==64 && F==1,"need hazel");
    tree.resize(N);
    for(int i=0;i<N;i++) make_tree(i);
    vector<Task> todo;
    for(int s=0;s<2;s++) {
        index_of[s].assign(table.size(),-1);
        for(int id=0;id<int(table.size());id++) {
            int g=id/W/2, a=s?g%N:g/N;
            if(digit(a) && !table[id].empty()) {
                index_of[s][id]=int(todo.size());
                todo.push_back({s,id,table[id]});
            }
        }
    }
    weighted=stoi(argv[3])!=0;
    int first_depth=stoi(argv[4]);
    check(first_depth>=1 && first_depth<=4,"need 1..4 initial digits");
    complete.assign(todo.size(),100);
    int pass=0;
    Int initial=0;
    for(auto& t:todo) for(auto [l,h]:t.left) initial+=h-l;
    const int start_rows=int(todo.size());
    auto start=clock();
    cout<<"{\"active\":{";
    bool comma=false;
    for(int i=0;i<N;i++) if(digit(i)) {
        if(comma) cout<<",";
        cout<<'\"'<<i<<"\":"<<digit(i);
        comma=true;
    }
    cout<<"},\"weighted\":"<<int(weighted)<<",\"rows\":"<<start_rows<<",\"atoms\":"<<initial<<",\"layers\":["<<endl;
    while(!todo.empty() && pass<18) {
        Int outstanding=0,boxes=0;
        ++pass;
        pass_number=pass;
        depth=min(8,first_depth+pass-1);
        int walked=0;
        vector<Task> next;
        // Read only earlier layers, even when rows share a target.
        for(auto& task:todo) {
            if(++walked%100000==0)
                cerr<<"pass "<<pass<<" rows "<<walked<<" CPU "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
            chosen=task.side;
            int id=task.id,g=id/W, i=g/2/N,j=g/2%N,k=id%W-W;
            lower_end=digit(chosen?j:i)==3;
            Query q{i,j,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{}};
            for(auto [a,b]:task.left) q.need.push_back({a*Q,b*Q});
            int cap[]={1,1,3,7,15,63,511,64000};
            Escape test{cap[min(7,pass-1)]};
            test.cover(std::move(q));
            boxes+=test.visited;
            if(test.excluded.empty()) {
                task.left.clear();
            } else {
                array<bool,208> bad{};
                for(auto [l,h]:test.excluded) {
                    check(l>=0 && h<=Q*D && l<h,"clipped outside row");
                    for(int a=int(l/Q);a<h/Q;a++) bad[a]=true;
                }
                Row remaining;
                for(auto [a,b]:task.left) {
                    for(int k=a;k<b;k++) if(bad[k]) {
                        if(remaining.empty()||remaining.back().b<k)
                            remaining.push_back({k,k+1});
                        else remaining.back().b=k+1;
                        ++outstanding;
                    }
                }
                task.left=std::move(remaining);
            }
        }
        earned.emplace_back(start_rows);
        for(auto& task:todo) {
            int position=index_of[task.side][task.id];
            if(task.left.empty()) {
                complete[position]=pass;
                continue;
            }
            Row& dest=earned.back()[position];
            int pos=0;
            for(auto [a,b]:table[task.id]) {
                while(pos<int(task.left.size())&&task.left[pos].a<b) {
                    auto [l,h]=task.left[pos++];
                    check(a<=l&&h<=b,"bad residual");
                    if(a<l) dest.push_back({a,l});
                    a=h;
                }
                if(a<b) dest.push_back({a,b});
            }
            check(pos==int(task.left.size()),"unaccounted residual");
            next.push_back(std::move(task));
        }
        todo.swap(next);
        // Costs are at most four, so the oldest layer is no longer needed.
        if(pass>=5) vector<Row>().swap(earned[pass-4]);
        if(pass>1) cout<<",";
        cout<<"{\"layer\":"<<pass<<",\"digits\":"<<depth<<",\"boxes\":"<<boxes<<",\"missing\":"<<outstanding
            <<",\"incomplete\":"<<todo.size()<<"}"<<endl;
        cerr<<"layer "<<pass<<" CPU seconds "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
    }
    cout<<"]}"<<endl;
    return todo.empty()?0:2;
} catch (const exception& e) {
    cerr << e.what() << "\n";
    return 1;
}
