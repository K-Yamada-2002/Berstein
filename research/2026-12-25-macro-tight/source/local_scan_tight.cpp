#define main original_main
#include "macro_tight.cpp"
#undef main
int main(int argc,char**argv){
 assert(argc==6);init(argv[1]);ifstream f(argv[2],ios::binary);int AA;f>>AA>>Q>>Z>>q0;assert(AA==A);f.get();
 dq=(1-2*q0)/Q;B=(Z+63)/64;SS=4;TT=8;MAXNODES=stoi(argv[3]);int want=stoi(argv[4]);string out=argv[5];
 long n=2L*A*A*Q;mask.assign(n,Bits(B));
 for(auto&b:mask)for(int z=0;z<Z;z++){char c;assert(f.get(c));if(c)setb(b,z);}
 cache.assign(2*A*A,{});makeEval();
 ofstream h(out);h<<n<<" "<<SS<<" "<<TT<<endl;
 long done=0,gains=0,checked=0;mt19937 rng(1729);
 vector<long> ids;for(long k=0;k<n;k++)if(k<mirror(k)&&anybits(mask[k]))ids.push_back(k);shuffle(ids.begin(),ids.end(),rng);
 for(long k:ids){
  long g=k/Q;int q=k%Q,s=g%2,i=g/2/A,j=g/2%A;
  auto M=moves(S0[i],S0[j]); auto [base,baseProof]=testbox(g,q,M,mask[k],{0,SS,0,SS,0,TT});
  auto d=rec(g,q,M,mask[k],{0,SS,0,SS,0,TT},MAXNODES,true);
  Bits extra=d.keep;for(int v=0;v<B;v++)extra[v]&=~base[v];
  long c=countb(extra);checked++;
  if(c){
   cout<<"row "<<k<<" old "<<countb(mask[k])<<" base "<<countb(base)<<" adapt "<<countb(d.keep)<<" gain "<<c<<endl;
   int z=0;while(z<Z&&!get(extra,z))z++;assert(z<Z);
   h<<k<<" "<<z<<endl;emit(h,*d.node);h.flush();done++;gains+=c;
  }
  if(done>=want||checked>=2000)break;
 }
 cout<<"checked "<<checked<<" examples "<<done<<" gains "<<gains<<endl;
}
