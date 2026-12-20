// First-step verification of explicit root runs of the partitioned candidate.
#define WIDTH_AS_LIBRARY
#include "research/2026-12-20-width/verify.cpp"
int main(int argc,char**argv) try {
  check(argc==6,"slot_root_probe chart rows S depth F");
  S=stoi(argv[3]);depth=stoi(argv[4]);F=stoi(argv[5]);
  load(argv[1],argv[2]);
  tree.resize(N);
  for(int i=0;i<N;i++)make_tree(i);
  int row,start,end,a,b;
  std::cout<<"base,start,end,left,right,accepted,boxes,nodes\n";
  while(std::cin>>row>>start>>end>>a>>b) {
    check(row>=0 && row<2*N*N*W && 0<=start && start<end && end<=F
          && 0<=a && a<b && b<=D,"bad input");
    int mask=owner[row*F+start];
    check(std::all_of(owner.begin()+row*F+start,owner.begin()+row*F+end,[&](int o){return o==mask;}),
          "different masks");
    check(std::any_of(table[mask].begin(),table[mask].end(),[&](Band z){return z.a<=a&&b<=z.b;}),
          "run not present");
    int g=row/W,k=row%W-W;
    for(int z=a;z<b;z++) {
      calls=tested=0;
      Query q{g/2/N,g/2%N,g%2,{{0,S},{0,S},{k*T+start*(T/F),k*T+end*(T/F)}},0,0,
              {{z*Q,(z+1)*Q}}};
      bool ok=q.proof(0);
      std::cout<<row<<","<<start<<","<<end<<","<<z<<","<<z+1<<","<<ok<<","<<calls<<","<<tested<<"\n";
    }
  }
  return 0;
} catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}
