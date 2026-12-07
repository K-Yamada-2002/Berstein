std::string dec128(audit::Wide w){
    if(!w) return "0";
    bool neg=w<0;if(neg)w=-w;
    std::string x;while(w){x.push_back(char('0'+w%10));w/=10;}
    if(neg)x.push_back('-'); std::reverse(x.begin(),x.end());return x;
}
int main(int argc,char** argv){
 try{
  using namespace audit;
  require(argc==4,"midpoint-probe graph current-mask demand-mask");
  Verifier v(argv[1],argv[2]);
  std::ifstream in(argv[3],std::ios::binary);
  const auto P=v.data.bins(),T=v.data.types;
  for(size_t at=0;at<v.alive.size();++at){
   char flag;require(bool(in.get(flag))&&(flag==0||flag==1),"invalid root demand");
   if(!flag)continue;
   int g=(at/T)/P,k=(at/T)%P,t=at%T,si=v.left_index(g),sj=v.right_index(g);
   const Integer rho=(v.data.grid[k].upper+v.data.grid[k+1].lower)/2;
   const auto& A=v.data.sides[si];const auto& B=v.data.sides[sj];
   const auto base=[&](int s,int q,int knot){return v.midpoint_bound[(size_t(s)*v.data.extensions+q)*v.knots.size()+knot];};
   using I=std::pair<Wide,Wide>;
   const auto endpoint=[&](int i,int j,int a)->I{
    const auto l=base(si,i,a),r=base(sj,j,a);
    return {Wide(l.lower)*unit+Wide(r.lower)*rho,Wide(l.upper)*unit+Wide(r.upper)*rho};
   };
   const auto [l,h]=v.band_knots[t];
   I target={endpoint(0,0,l).second,endpoint(0,0,h).first};
   require(target.first<target.second,"empty inner interval at midpoint");
   std::array<std::vector<I>,3> bands;
   for(auto tag:v.legal_menu[g]){
    auto move=v.data.pairs[tag];
    const auto& X=A.transitions[move.left];const auto& Y=B.transitions[move.right];
    bands[0].push_back({endpoint(move.left,move.right,0).first,
                       endpoint(move.left,move.right,v.knots.size()-1).second});
    int child=v.child_index(X.state,Y.state),first,last;
    if(!v.mapped_bins(k,X,Y,first,last)){
      // Skipped by the uniform layout. For the union upper control
      // include *every* child's bin, since this midpoint could be valid.
      first=0;last=P-1;
    }
    const auto* a=&v.elementary[std::size_t(child)*P];
    std::array<uint64_t,2> mask={0,~uint64_t(0)};
    for(int j=first;j<=last;++j){mask[0]|=a[j];mask[1]&=a[j];}
    int f0,h0;
    if(!v.mapped_bins(k,X,Y,f0,h0))mask[1]=0;
    for(int x=0;x<2;x++)while(mask[x]){
     int m=std::countr_zero(mask[x]),n=m+std::countr_one(mask[x]>>m);
     if(n==64)mask[x]=0;else mask[x]&=(~uint64_t(0))<<n;
     bands[1+x].push_back({endpoint(move.left,move.right,m).first,
                          endpoint(move.left,move.right,n).second});
    }
   }
   std::cout<<"{\"index\":"<<at<<",\"selected\":"<<int(v.alive[at])<<",\"geometry\":"<<g
      <<",\"bin\":"<<k+v.data.first<<",\"atom\":"<<t<<",\"scale\":96,\"target\":[\""<<dec128(target.first)
      <<"\",\""<<dec128(target.second)<<"\"],\"first_open_holes\":[";
   int count=0;
   for(auto& x:bands){
    if(count++)std::cout<<",";
    std::sort(x.begin(),x.end());Wide cursor=target.first;
    for(auto [a,b]:x){if(a>cursor)break;if(b>cursor)cursor=b;}
    if(cursor>=target.second){std::cout<<"null";continue;}
    Wide next=target.second;
    for(auto [a,b]:x)if(a>cursor){next=std::min(next,a);break;}
    require(cursor<next,"empty reported hole");
    std::cout<<"[\""<<dec128(cursor)<<"\",\""<<dec128(next)<<"\"]";
   }std::cout<<"]}"<<std::endl;
  }
  require(in.peek()==EOF,"trailing demand");
  return 0;
 }catch(const std::exception& e){std::cerr<<e.what()<<"\n";return 1;}
}
