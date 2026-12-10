int main(int argc,char** argv) {
 try {
  audit::require(argc==5,"usage: input seed demand list of loss requests");
  audit::Verifier v(argv[1],argv[2]);
  std::ifstream rr(argv[3],std::ios::binary);
  std::vector<unsigned char> roots((std::istreambuf_iterator<char>(rr)),{});
  audit::require(roots.size()==v.alive.size(),"demand shape");
  std::ifstream ff(argv[4]);
  std::vector<size_t> asks;
  for(size_t i;ff>>i;) {audit::require(i<v.alive.size(),"invalid loss request");asks.push_back(i);}
  v.parents.assign(roots.size(),0);size_t proved=0,rejected=0,already=0,root_count=0;
  for(size_t i=0;i<roots.size();i++) {
    audit::require(roots[i]<=1 && (roots[i]==0 || v.alive[i]),"invalid initial demand");
    root_count+=roots[i];
  }
  const size_t T=v.data.types,B=v.data.bins();
  for(size_t i:asks) {
    if(!v.alive[i]){++already;continue;}
    size_t c=i/T,g=c/B,k=c%B;
    v.parents[i]=1;std::ostringstream msg;const bool pass=v.verify_cell(g,k,msg);v.parents[i]=0;
    if(pass){++rejected;continue;}
    audit::require(msg.str().find("uncovered adopted row(s)")!=std::string::npos,"invalid rejection diagnostic");
    v.alive[i]=0;v.elementary[c]=0;
    for(size_t t=0;t<T;t++)if(v.alive[c*T+t]) for(int j=v.band_knots[t].first;j<v.band_knots[t].second;++j) v.elementary[c]|=(uint64_t(1)<<j);
    ++proved;
    if(roots[i])std::cout<<"{\"removed_root\":"<<i<<",\"certified_predecessors\":"<<(proved-1)<<"}"<<std::endl;
  }
  size_t missing=0;
  for(size_t i=0;i<roots.size();i++)if(roots[i]&&!v.alive[i])missing++;
  std::cout<<"{\"total_requests\":"<<asks.size()<<",\"proved\":"<<proved
    <<",\"still_supported\":"<<rejected<<",\"already_removed\":"<<already
    <<",\"initial_roots\":"<<root_count<<",\"removed_roots\":"<<missing<<"}"<<std::endl;
  return 0;
 }catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 2;}
}

