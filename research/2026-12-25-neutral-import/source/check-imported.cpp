// Independent local replay: give the unmodified fixed verifier only the
// donor mask recorded by each transferred block, never the full candidate.
#define WIDTH_AS_LIBRARY
#include "verify_product.cpp"
int main(int ac,char**av)try{
 check(ac==7,"chart empty mask S depth checkpoint skip");
 S=stoi(av[3]);depth=stoi(av[4]);load(av[1],av[2]);load_shape_mask();
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 ifstream f(av[5],ios::binary);auto get=[&](){uint32_t u;f.read((char*)&u,4);check(bool(f),"record");return u;};
 check(get()==0x48475a31&&get()==uint32_t(N)&&get()==uint32_t(W)&&get()==uint32_t(D)&&get()==uint32_t(S)&&get()==uint32_t(depth),"binding");
 int n=get(),skip=stoi(av[6]),pass=0;long long atoms=0,accepted=0,donors=0;
 check(0<=skip&&skip<=n,"skip");
 for(int k=0;k<n;k++){
  int r=get(),nt=get(),nd=get();check(0<=r&&r<int(table.size())&&0<nt&&nt<=D&&0<=nd,"block");
  if(k<skip){f.seekg(8LL*nt+12LL*nd,ios::cur);check(bool(f),"seek");continue;}
  Row target;
  for(int i=0;i<nt;i++){int a=get(),b=get();check(0<=a&&a<b&&b<=D,"target");target.push_back({a,b});atoms+=b-a;}
  vector<int> touched;
  for(int i=0;i<nd;i++){int j=get(),a=get(),b=get();check(0<=j&&j<int(table.size())&&0<=a&&a<b&&b<=D,"donor");
    if(table[j].empty())touched.push_back(j);
    check(table[j].empty()||table[j].back().b<a,"canonical donor");table[j].push_back({a,b});donors+=b-a;
  }
  int g=r/W,b=r%W-W;
  Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{b*T,(b+1)*T}},0,0,{}};
  for(auto [a,h]:target)q.need.push_back({a*Q,h*Q});
  bool ok=q.proof(0);pass+=ok;if(ok)for(auto [a,b]:target)accepted+=b-a;
  cout<<k<<" "<<r<<" "<<ok<<" "<<nt<<" "<<nd<<endl;
  for(int j:touched)table[j].clear();
 }
 check(f.peek()==EOF,"trailing checkpoint");
 cerr<<"PASS "<<pass<<" total "<<n-skip<<" accepted_target_atoms "<<accepted<<" target_atoms "<<atoms<<" donor_atoms "<<donors<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
