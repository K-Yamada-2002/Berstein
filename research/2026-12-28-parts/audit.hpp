// In the cross replay, independently encode the last file by grid
// indices in 0..208*1024 and check complements by a sorted sweep.
namespace audit {
using Key=array<int,4>;
using Cut=pair<int,int>;
map<Key,Cut> holes;
Int source_tests=0, landing_tests=0, reflected=0, knots=0;
constexpr Int tick=Q/1024;
void load(const char *file){
    ifstream f(file);
    string s; getline(f,s);
    check(s=="1 213" && hist.paths.back().base==76,"audit route");
    int id,z,h,k,l,r;
    while(f>>id>>z>>h>>k>>l>>r){
        int tag=k==-1?-1:76+k;
        Key key{id,z,h,tag};
        check(0<=l && l<r && r<=1024,"audit range");
        Cut cut{1024*z+l,1024*z+r};
        check(holes.emplace(key,cut).second,"unique key");
        check(subdivided.at(id),"unmarked row");
        auto p=pieces.at(key);
        check(p.lo==cut.first*tick && p.hi==cut.second*tick,"encoded range");
    }
    check(f.eof() && holes.size()==pieces.size(),"audit count");
}

Cut lookup(int id,int z,int side,int n){
    auto it=holes.find({id,z,side,n});
    if(it==holes.end())return {1024*z,1024*(z+1)};
    return it->second;
}

template<class IsBanned>
void sweep(int id, const Pieces& runs, const Pieces& actual, IsBanned banned){
    // The primary program subtracts each matching cut in input order.
    // Instead scan the sorted cut list once for each original run.
    vector<Cut> bad;
    for(auto [z,h,n]:hist.bans[id])if(banned(h,n))bad.push_back(lookup(id,z,h,n));
    sort(bad.begin(),bad.end());
    size_t i=0;
    auto compare=[&](Int a,Int b){
        if(a<b){
            check(i<actual.size() && actual[i].lo==a*tick && actual[i].hi==b*tick,
                  "different sweep");
            ++i;
        }
    };
    for(auto [a,b]:runs){
        check(a%Q==0 && b%Q==0 && a<b,"expected whole cells");
        Int p=a/tick,q=b/tick;
        for(auto [l,h]:bad){
            if(l>=q)break;
            compare(p,l);
            p=max<Int>(p,h);
            if(p>=q)break;
        }
        compare(p,q);
    }
    check(i==actual.size(),"sweep length");
}

void finish(){
    cerr<<"cross "<<source_tests<<" "<<landing_tests<<" "<<reflected<<" "<<knots<<endl;
    check(source_tests && landing_tests && reflected && knots,"no audits");
}
} // namespace audit
