// Follow only actually used donors. A pass is diagnostic until the exported
// requested subtable passes the unmodified verifier independently.
#define WIDTH_AS_LIBRARY
#include "wave_verify_narrow.hpp"
#include <chrono>
#include <map>
#include <queue>
#include <unordered_map>
using U=uint32_t;
int main(int argc,char** argv) try {
    check(argc==8 || argc==9,"dep graph rows S depth max_pops drop_failed out|- [max_seconds]");
    F=1; S=stoi(argv[3]); depth=stoi(argv[4]);
    check(1<=S&&S<=128&&1<=depth&&depth<=8,"bad refinement");
    load(argv[1],argv[2]);
    check(Int(table.size())*D < 0xffffffffLL,"large index");
    int cap=stoi(argv[5]),drop=stoi(argv[6]);
    int limit=argc==9?stoi(argv[8]):180;
    tree.resize(N);
    for(int i=0;i<N;i++) make_tree(i);
    std::unordered_map<U,U> pred;
    std::queue<U> queue;
    auto enqueue=[&](int id,int l,int b,U prev){
        for(int a=l;a<b;a++){
            U p=id*D+a;
            if(pred.emplace(p,prev).second)queue.push(p);
        }
    };
    int id,a,b;
    while(std::cin>>id>>a>>b) {
        check(0<=id&&id<int(table.size())&&0<=a&&a<b&&b<=D,"bad seed");
        check(any_of(table[id].begin(),table[id].end(),[&](Band r){return r.a<=a&&b<=r.b;}),"seed not in rows");
        enqueue(id,a,b,0xffffffffU);
    }
    int begin=queue.size(),n=0,bad=0;
    auto start=std::chrono::steady_clock::now();
    capture=true;
    while(!queue.empty() && n<cap){
        U p=queue.front();queue.pop();
        int id=p/D,a=p%D,g=id/W,k=id%W-W;
        bool available=any_of(table[id].begin(),table[id].end(),
                              [&](Band r){return r.a<=a&&a<r.b;});
        check(available,"bad dependent row");
        Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T,(k+1)*T}},0,0,{{a*Q,(a+1)*Q}}};
        used_rows.clear();++n;
        if(!q.proof(0)){
            ++bad;
            cout<<"bad "<<id<<" "<<a<<" ancestry";
            U z=p;
            while(z!=0xffffffffU){cout<<" "<<z/D<<":"<<z%D;z=pred.at(z);}
            cout<<"\n"<<flush;
            if(!drop)break;
        }else for(auto z:used_rows)enqueue(z.row,z.lo,z.hi,p);
        if(n%200==0&&std::chrono::duration_cast<std::chrono::seconds>(
                     std::chrono::steady_clock::now()-start).count()>=limit)break;
    }
    cout<<"seed "<<begin<<" processed "<<n<<" discovered "<<pred.size()<<" outstanding "<<queue.size()
        <<" fail "<<bad<<" boxes "<<calls<<" nodes "<<tested<<" donors "<<offered<<endl;
    if(!bad&&queue.empty()&&n>0&&std::string(argv[7])!="-"){
        std::map<int,std::vector<int>> rows;
        for(auto [p,_]:pred)rows[p/D].push_back(p%D);
        std::ofstream f(argv[7]);
        for(int i=0;i<int(table.size());++i){
            auto it=rows.find(i);
            if(it!=rows.end()){
                auto &as=it->second;
                std::sort(as.begin(),as.end());
                int l=as[0],h=l+1;
                for(std::size_t j=1;j<as.size();j++){
                    if(as[j]==h)h++;
                    else{f<<l<<" "<<h<<" ";l=as[j];h=l+1;}
                }
                f<<l<<" "<<h<<" ";
            }
            f<<"\n";
        }
        check(bool(f),"write");
    }
    return 0;
} catch(const std::exception &e){std::cerr<<e.what()<<"\n";return 1;}
