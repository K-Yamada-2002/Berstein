#define main unused_scope
#include "../research/2026-12-02-conditioned-guard/restartable-deps.cpp"
#undef main
// Diagnostic only: exact necessary envelope at one dyadic ratio, giving each
// move the UNION of admitted atoms in every possible destination bin.
int main(int argc,char**argv){
 try{
 using namespace audit;
 require(argc==6,"graph bitmap geometry signed-bin atom");
 Verifier v(argv[1],argv[2]);auto& d=v.data;
 int g=std::stoi(argv[3]),k=std::stoi(argv[4])-d.first,t=std::stoi(argv[5]);
 require(g>=0&&g<d.states*d.states&&k>=0&&k<d.bins()&&t>=0&&t<d.types,"bad requested row");
 Integer a=d.grid[k].upper,b=d.grid[k+1].lower;require(a<=b,"empty exact ratio sample");
 auto& L=d.sides[g/d.states];auto& R=d.sides[g%d.states];
 using I=Integer; using W=Wide;
 using Vec=std::vector<std::pair<I,I>>;
 for(I rr:{a,a+(b-a)/4,a+(b-a)/2,a+3*(b-a)/4,b}){
  auto mix=[&](auto f,auto z){return sum(f,product({rr,rr},z));};
  auto x=[&](const Side&s,int e,I l){return endpoint_difference(s,{e,l},{0,0});};
  Range width=mix(x(L,0,unit),x(R,0,unit));
  require(width.lower>0,"nonpositive parent");
  Vec cover;int retained=0;
  for(auto p:d.pairs){
   auto u=L.transitions[p.left],w=R.transitions[p.right];
   if(u.state<0||w.state<0||(p.spine&&(!u.spine||!w.spine)))continue;
   uint64_t mask=0;int c=u.state*d.states+w.state;
   if(u.constant&&u.constant==w.constant){mask=v.elementary[c*d.bins()+k];}
   else{
    // Products compared before quotient: no large dyadic factor can overflow.
    const W lo=W(rr)*w.derivative.lower, hi=W(rr)*w.derivative.upper;
    auto first=std::lower_bound(d.grid.begin()+1,d.grid.end(),lo,[&](Range cut,W val){
      return W(cut.upper)*u.derivative.upper < val;})-d.grid.begin()-1;
    auto last=std::upper_bound(d.grid.begin(),d.grid.end()-1,hi,[&](W val,Range cut){
      return val < W(cut.lower)*u.derivative.lower;})-d.grid.begin()-1;
    for(int j=std::max<int>(0,first);j<=std::min<int>(d.bins()-1,last);j++)
      mask|=v.elementary[c*d.bins()+j];
   }
   if(!mask)continue;
   for(int s=0;s<d.types;){
    if(!(mask>>s&1)){s++;continue;}
    int e=s+1;while(e<d.types&&(mask>>e&1))e++;
    Range l=quotient(mix(x(L,p.left,v.knots[s]),x(R,p.right,v.knots[s])),width);
    Range h=quotient(mix(x(L,p.left,v.knots[e]),x(R,p.right,v.knots[e])),width);
    cover.emplace_back(l.lower,h.upper);s=e;retained++;
   }
  }
  std::sort(cover.begin(),cover.end());I cur=d.bands[t].lower,end=d.bands[t].upper;
  Vec holes;
  for(auto [l,h]:cover){
    if(l>end)break;
    if(h<cur)continue;
    if(l>cur)holes.emplace_back(cur,l);
    cur=std::max(cur,h);
  }
  if(cur<end)holes.emplace_back(cur,end);
  std::sort(holes.begin(),holes.end(),[](auto a,auto b){return a.second-a.first>b.second-b.first;});
  std::cout<<g<<' '<<k+d.first<<' '<<t<<' '<<rr<<' '<<retained<<' '<<holes.size();
  for(size_t j=0;j<std::min<size_t>(holes.size(),4);j++)std::cout<<' '<<holes[j].first<<' '<<holes[j].second;
  std::cout<<" / "<<unit<<'\n';
 }
 }catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 2;}
}
