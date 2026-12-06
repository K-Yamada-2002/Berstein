from pathlib import Path
s=Path('literal.cpp').read_text()
needle='    explicit Verifier(const std::string& input,const std::string& bits):data(read_input(input)) {'
assert s.count(needle)==1
f=Path('focused-cell.cpp').read_text()
insertion=f[f.index('    int focus=-1,focus_bin=0;'):f.index('        for(auto& side:data.sides)prepare_differences(side);')]
s=s.replace(needle,insertion)
needle='Range ratio{data.grid[k].lower,data.grid[k+1].upper};'
assert s.count(needle)==1
s=s.replace(needle,needle+'''\n        if(focus>=0){
          require(geometry==focus&&k+data.first==focus_bin,"only inspect focused cell");
          ratio=focus_rho;
        }''')
s=s.split('int main(int argc,char**argv) {')[0]+'''
int main(int argc,char** argv){
 try{
  audit::require(argc==5,"candidate child-availability root-type output-required-atoms");
  audit::Verifier v(argv[1],argv[2]);
  const int g=v.focus,k=v.focus_bin-v.data.first,t=std::stoi(argv[3]);
  audit::require(g>=0&&t>=0&&t<v.data.types,"invalid probe atom");
  audit::Verifier::CellResult result;
  audit::require(v.check_using(g,k,{t},std::cerr,result,0),"focused root row did not replay");
  const auto& d=result.per_atom[t];
  audit::require(!d.empty(),"no focused dependencies");
  auto need=std::vector<unsigned char>(v.alive.size());
  for(auto b:d)need[b]=1;
  std::ofstream out(argv[4],std::ios::binary);
  out.write(reinterpret_cast<const char*>(need.data()),need.size());
  audit::require(bool(out),"cannot output focused demand");
  std::cout<<std::count(need.begin(),need.end(),1)<<" required child atoms"<<std::endl;
 }catch(const std::exception& e){std::cerr<<e.what()<<std::endl;return 1;}
}
'''
Path('focused-driver.cpp').write_text(s)
