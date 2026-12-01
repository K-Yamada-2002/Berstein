from pathlib import Path
p=Path('src/batch-persistent.cpp').read_text()
i=p.index('int main(int argc,char**argv)')
s=r'''
int main(int argc,char**argv){
 try{
  audit::require(argc==9,"usage exact-subshape graph child-mask geometry bin atom cuts center-mode output");
  audit::Verifier v(argv[1],argv[2]);const auto S=v.data.states;
  const int g=std::stoi(argv[3]),k=std::stoi(argv[4])-v.data.first,t=std::stoi(argv[5]),N=std::stoi(argv[6]);
  const int i=g/S,j=g%S,center=std::stoi(argv[7]);audit::require(i!=j&&N>=1&&N<=8,"off-diagonal required");
  v.parents.assign(v.alive.size(),0);
  auto p=v.index(g,k,t);v.parents[p]=1;
  auto& A=v.data.sides[i];auto& B=v.data.sides[j];
  const auto ao=A.shape,bo=B.shape;
  auto pnt=[](auto a,int k,int n){return a.lower+(a.upper-a.lower)*k/n;};
  const auto st=std::chrono::steady_clock::now();
  const bool coarse=v.verify_cell(g,k,std::cerr);int passed=0;std::vector<std::size_t> dep;
  for(int a=0;a<N;a++)for(int b=0;b<N;b++){
    A.shape={pnt(ao,a,N),pnt(ao,a+1,N)};
    B.shape={pnt(bo,b,N),pnt(bo,b+1,N)};
    if(center>0){
      // Exact marked shapes 30/41 and 30/53 both lie in the tested pair or on its shared boundary.
      if(A.shape.lower*41>30*audit::unit||A.shape.upper*41<30*audit::unit||
         B.shape.lower*53>30*audit::unit||B.shape.upper*53<30*audit::unit)continue;
    }
    audit::prepare_differences(A);audit::prepare_differences(B);
    bool good=v.verify_cell(g,k,std::cerr);
    passed+=good;
    if(good)dep.insert(dep.end(),v.per_atom[t].begin(),v.per_atom[t].end());
    std::cout<<"{\"left_cut\":"<<a<<",\"right_cut\":"<<b<<",\"pass\":"<<(good?"true":"false")<<"}"<<std::endl;
  }
  std::sort(dep.begin(),dep.end());dep.erase(std::unique(dep.begin(),dep.end()),dep.end());
  std::vector<unsigned char> D(v.alive.size());for(auto i:dep)D[i]=1;
  std::ofstream out(argv[8],std::ios::binary);out.write(reinterpret_cast<const char*>(D.data()),D.size());
  std::cout<<"{\"coarse\":"<<(coarse?"true":"false")<<",\"pass_count\":"<<passed<<",\"total_cuts\":"<<(N*N)
           <<",\"deps\":"<<dep.size()<<",\"seconds\":"<<std::chrono::duration<double>(std::chrono::steady_clock::now()-st).count()<<"}"<<std::endl;
 }catch(const std::exception& e){std::cerr<<e.what()<<std::endl;return 2;}
}
'''
Path('src/exact-subshape.cpp').write_text(p[:i]+s)
