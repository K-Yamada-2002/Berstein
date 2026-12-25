// Try substitutions separately, then protect exactly the remaining marks.
// ../reroute/routes.hpp builds trees of depth eight on EACH arm.
// The search may visit pairs with a larger total. It cannot go beyond
// either tree and uses the extra terminal test in escape_row.
#define STEER_AS_LIBRARY
#include "../steer/steer.cpp"

int main(int argc,char**argv) try {
    int count=prepare(argc,argv,true);
    check(depth==8,"initial depth");
    map<pair<int,int>,List> pending;
    int refused=0;
    for(const auto &v:flags) for(const auto &f:v) {
        check(!f.rest.empty() && R[f.id][f.z]>int(f.rest.size()),"premise");
        if(replace_flag(f)) continue;
        pending[{f.id,f.z}].emplace_back(f.side,f.rest);
        ++refused;
    }
    cout<<"{\"flags\":"<<count<<",\"prefixes\":"<<prefix.size()
        <<",\"pairs\":"<<pairc<<",\"ratios\":"<<invs<<",\"bins\":"<<total
        <<",\"requests\":"<<requests<<",\"boxes\":"<<boxes<<",\"visits\":"<<work
        <<",\"refused\":"<<refused<<",\"cells\":"<<pending.size()<<",\"passes\":[";
    bool comma=false;
    for(auto [limit,stop]:vector<pair<int,int>>{{8,6},{12,6},{12,4}}) {
        if(comma) cout<<",";
        comma=true;
        // Each pass is independent. New hands avoid ALL marks.
        depth=limit;
        cutoff=stop;
        checked.clear();
        offers.clear();
        good=0;
        cout<<"{\"depth\":"<<depth<<",\"cutoff\":"<<cutoff<<",\"protected\":[";
        bool used=false;
        for(auto it=pending.begin();it!=pending.end();) {
            auto [i,z]=it->first;
            if(!protect(i,z,it->second)) {
                ++it;
                continue;
            }
            if(used) cout<<",";
            used=true;
            cout<<"["<<i<<","<<z;
            for(auto &[side,word]:it->second)
                cout<<",["<<side<<",\""<<word<<"\"]";
            cout<<"]";
            it=pending.erase(it);
        }
        cout<<"],\"tested\":"<<checked.size()<<",\"verified\":"<<good
            <<",\"remaining\":"<<pending.size()<<"}";
    }
    check(pending.empty(),"incomplete protection");
    cout<<"]}\n";
} catch(const exception& e) {
    cerr<<e.what()<<"\n";
    return 1;
}
