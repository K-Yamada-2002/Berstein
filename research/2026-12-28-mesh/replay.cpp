#include "project.hpp"
int main(int argc,char**argv) try {
    bool wide=argc>1 && std::string(argv[1])=="--wide-first";
    if(wide){argv++;argc--;}
    mesh::Proof p;
    p.read(std::cin);
    p.setup();
    p.solve();
    bool ok=true;
    if(argc>1) {
        mesh::check(argc%3==1,"expected lower, upper, budget");
        for(int i=1;i<argc;i+=3) {
            mesh::Projector a(p,0,wide);
            auto l=std::stoll(argv[i]),h=std::stoll(argv[i+1]),budget=std::stoll(argv[i+2]);
            ok=a.run(l,h,budget)&&ok;
            std::cerr<<"reach "<<double(a.front-l)/(h-l)<<" visits "<<a.calls
                     <<" time "<<double(clock())/CLOCKS_PER_SEC<<"s\n";
        }
    }
    return ok?0:2;
} catch(const std::exception& e) {
    std::cerr<<e.what()<<"\n";
    return 1;
}
