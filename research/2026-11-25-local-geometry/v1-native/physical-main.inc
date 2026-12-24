int main(int argc,char**argv) {
    if(argc!=13 && argc!=17)return 2;
    audit::Verifier v(argv[1],argv[2]);
    int g=std::stoi(argv[3]), k=std::stoi(argv[4])-v.data.first,t=std::stoi(argv[5]);
    auto I=[&](int j){return audit::Range{std::stoll(argv[j]),std::stoll(argv[j+1])};};
    auto G=I(6),T=I(8);
    int mode=std::stoi(argv[10]),pad=std::stoi(argv[11]); (void)pad;
    bool old=v.alive[v.index(g,k,t)];
    audit::require(G.lower>=v.data.grid[k].lower && G.upper<=v.data.grid[k+1].upper,"physical rho outside selected bin");
    const auto a0=v.data.bands[t];
    audit::require(T.lower<T.upper && 0<=T.lower && T.upper<=audit::unit,"invalid parent band");
    v.alive[v.index(g,k,t)]=1; // Parent wanted only. Child prefix unchanged.
    if(mode==1) {
        int l=g/v.data.states,r=g%v.data.states;
        audit::require(l!=r && argc==17,"shape override needs distinct states");
        for(auto x:{std::pair<int,int>{l,13},{r,15}}){
            auto z=I(x.second);
            auto &side=v.data.sides[x.first];
            audit::require(side.shape.lower<=z.lower && z.upper<=side.shape.upper,"shape points not in original box");
            side.shape=z; audit::prepare_differences(side);
        }
    }
    v.knots.push_back(T.lower);v.knots.push_back(T.upper);
    std::sort(v.knots.begin(),v.knots.end());v.knots.erase(std::unique(v.knots.begin(),v.knots.end()),v.knots.end());
    for(int j=0;j<v.data.types;j++){
        auto B=j==t?T:v.data.bands[j];
        v.band_knots[j]={int(std::lower_bound(v.knots.begin(),v.knots.end(),B.lower)-v.knots.begin()),
                         int(std::lower_bound(v.knots.begin(),v.knots.end(),B.upper)-v.knots.begin())};
    }
    bool pass=v.verify_cell(g,k,std::cerr,G,t);
    std::cout<<g<<' '<<k+v.data.first<<' '<<t<<' '<<old<<' '<<mode<<' '<<pass<<' '<<v.counts.vertices<<' '<<v.counts.pair_tests<<'\n';
}
