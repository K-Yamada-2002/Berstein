from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
s=s.replace('    int split_depth=0;', '''    int split_depth=0;
    bool shape_partition=false;
    std::uint64_t shape_partition_attempts=0,shape_partition_rescues=0;
    std::vector<std::array<Side,2>> split_sides;
''')
z=s.index('    std::size_t index(int geometry')
s=s[:z]+'''    void build_shape_partition(const char* words_file){
      std::ifstream in(words_file);require(bool(in),"missing extension words");
      std::vector<std::array<Integer,4>> mats;
      std::string w;
      while(in>>w) {
        std::array<Integer,4> m{1,0,0,1};
        if(w!="_")for(char ch:w){
          require(ch>='1'&&ch<='3',"invalid extension word");
          Integer d=ch-'0';
          m={m[1],narrow(Wide(m[0])+Wide(d)*m[1]),m[3],narrow(Wide(m[2])+Wide(d)*m[3])};
        }
        mats.push_back(m);
      }
      require(mats.size()==size_t(data.extensions)&&mats[0]==std::array<Integer,4>{1,0,0,1},"word table shape");
      split_sides.resize(data.sides.size());
      auto ir=[](Integer x){return Range{narrow(Wide(unit)*x),narrow(Wide(unit)*x)};};
      for(std::size_t i=0;i<data.sides.size();i++){
        const auto& src=data.sides[i];Integer m=src.shape.lower+(src.shape.upper-src.shape.lower)/2;
        for(int half=0;half<2;half++){
          auto& dst=split_sides[i][half];dst=src;
          dst.shape=half?Range{m,src.shape.upper}:Range{src.shape.lower,m};
          prepare_differences(dst);
          for(int j=1;j<data.extensions;j++){
            auto& e=dst.transitions[j];if(e.state<0)continue;
            auto [a,b,c,d]=mats[j];auto A=src.tails[src.anchor];
            const auto& ch=data.sides[e.state];
            auto Y=ch.tails[ch.anchor];
            // The derivative factor is a linear-fractional function of r
            // for fixed A and Y. It suffices to check both shape endpoints.
            Range D{std::numeric_limits<Integer>::max(),0};
            for(auto r:{dst.shape.lower,dst.shape.upper}){
              auto U=sum(ir(1),product({r,r},A));
              auto V=sum(sum(ir(d),product({r,r},ir(b))),product(sum(ir(c),product({r,r},ir(a))),Y));
              auto Q=quotient(U,V);auto Q2=product(Q,Q);
              D.lower=std::min(D.lower,Q2.lower);D.upper=std::max(D.upper,Q2.upper);
            }
            require(D.lower>0&&D.lower<=D.upper,"invalid derivative shape partition");
            e.derivative={std::max(D.lower,e.derivative.lower),std::min(D.upper,e.derivative.upper)};
            require(e.derivative.lower<=e.derivative.upper,"shape restriction contradicts old derivative");
          }
        }
      }
      shape_partition=true;
    }
'''+s[z:]
s=s.replace('Range ratio,std::ostream& errors) {','Range ratio,std::ostream& errors,int ls=-1,int rs=-1) {')
s=s.replace('const auto& left=data.sides[geometry/data.states];','const auto& left=ls<0?data.sides[geometry/data.states]:split_sides[geometry/data.states][ls];')
s=s.replace('const auto& right=data.sides[geometry%data.states];','const auto& right=rs<0?data.sides[geometry%data.states]:split_sides[geometry%data.states][rs];')
s=s.replace('        if(!split_depth)return verify_cell_raw','        if(!split_depth&&!shape_partition)return verify_cell_raw')
s=s.replace('int depth,std::vector<std::size_t>& d)->bool{','int depth,std::vector<std::size_t>& d,int ls=-1,int rs=-1)->bool{')
s=s.replace('verify_cell_raw(geometry,k,q,sink)','verify_cell_raw(geometry,k,q,sink,ls,rs)')
s=s.replace('depth-1,d)&&self(self,t,{mid,q.upper},depth-1,d)','depth-1,d,ls,rs)&&self(self,t,{mid,q.upper},depth-1,d,ls,rs)')
s=s.replace('''          if(prove(prove,t,{ratio.lower,mid},split_depth-1,d)&&
             prove(prove,t,{mid,ratio.upper},split_depth-1,d)){++partition_rescues;}
          else {final.push_back(t);d.clear();}''','''          bool ok=split_depth&&prove(prove,t,{ratio.lower,mid},split_depth-1,d)&&
             prove(prove,t,{mid,ratio.upper},split_depth-1,d);
          if(ok)++partition_rescues;
          if(!ok&&shape_partition){
            ++shape_partition_attempts;d.clear();ok=true;
            for(int l=0;l<2&&ok;l++)for(int r=0;r<2&&ok;r++)
              ok=prove(prove,t,ratio,split_depth,d,l,r);
            if(ok)++shape_partition_rescues;
          }
          if(!ok){final.push_back(t);d.clear();}''')
s=s.replace('  const int stride=v.data.bins();','  if(const char* words=std::getenv("SCOPE_WORDS"))v.build_shape_partition(words);\n  const int stride=v.data.bins();')
s=s.replace('<<",\\\"witnesses\\\":"<<children.size()', '<<",\\\"shape_partition_tests\\\":"<<v.shape_partition_attempts<<",\\\"shape_partition_rescues\\\":"<<v.shape_partition_rescues<<",\\\"witnesses\\\":"<<children.size()')
assert 'shape_partition_tests' in s
Path(sys.argv[2]).write_text(s)
