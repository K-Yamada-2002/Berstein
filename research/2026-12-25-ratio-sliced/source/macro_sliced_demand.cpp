// Focused local-demand search; floating discovery, selected donor obligations exact replay only if closed.
#define main macro_unused_main
#include "macro_sliced_width.cpp"
#undef main
vector<Bits>wanted,proved;vector<unordered_map<long,Runs>> wantCache,proofCache;
vector<vector<unique_ptr<Node>>> PC;
vector<vector<long>> rev;
vector<uint8_t> inq;deque<long> queue0;
long canonical(long k){return min(k,mirror(k));}
int msign(long k){return (k/Q)%2;}
void enqueue(long k){k=canonical(k);if(!inq[k]){inq[k]=1;queue0.push_back(k);}}
long added=0,removed=0,mutation=0,rewires=0,provenAtoms=0,wantedAtoms=0,preferProved=0,preferWanted=0,fromOuter=0;
void demand(long k,int l,int h,long p){
 long q=canonical(k);
 if(q!=k&&msign(k)){int a=Z-h;h=Z-l;l=a;}
 auto &W=wanted[q];bool newbit=false;
 for(int z=l;z<h;z++){assert(get(mask[q],z));if(!get(W,z)){setb(W,z);newbit=true;added++;wantedAtoms++;}}
 if(p>=0&&p!=q){
  auto&R=rev[q];if(find(R.begin(),R.end(),p)==R.end())R.push_back(p);
 }
 if(newbit){long j=mirror(q);wanted[j]=flip(W,msign(q));wantCache[q/Q].clear();wantCache[j/Q].clear();enqueue(q);}
}
void dependencies(long k,const Node&N){
 long g=k/Q;int i=g/2/A,j=g/2%A,s=g%2;
 for(auto&d:N.P){
  auto&l=S0[i].edges[d.a];auto&r=S0[j].edges[d.b];
  long G=gidx(l.dst,r.dst,s^l.odd^r.odd);
  for(int q=d.cl;q<d.ch;q++){auto w=d.slices[q-d.cl];demand(row(G,q),w.l,w.h,k);}
 }
 if(N.split>=0){dependencies(k,*N.L);dependencies(k,*N.R);}
}
bool bitroot(long k,int z,long root,int rz){
 if(k==root&&z==rz)return true;
 return false;
}
void erase(long k,const Bits&bad){
 assert(k==canonical(k));bool changed=false;
 auto &W=wanted[k],&A=mask[k];int s=msign(k);long j=mirror(k);
 for(int z=0;z<Z;z++)if(get(bad,z)){
  assert(get(W,z)&&get(A,z));
  W[z/64]&=~(1ULL<<(z%64));A[z/64]&=~(1ULL<<(z%64));int v=s?Z-1-z:z;mask[j][v/64]&=~(1ULL<<(v%64));
  wantedAtoms--;removed++;changed=true;wanted[j][v/64]&=~(1ULL<<(v%64));
 }
 if(changed){cache[k/Q].clear();cache[j/Q].clear();wantCache[k/Q].clear();wantCache[j/Q].clear();for(long p:rev[k])enqueue(p);mutation++;}
}

// Selected-proof core diagnostic. Does not mutate the live donor trees unless
// a nonempty core is found and exported for independent replay.
vector<I> coreValid(long g,const Node&node){
 vector<D> V;
 for(auto d:node.P)if(still(g,d))V.push_back(d);
 auto U=merge(V);
 if(node.split>=0)U=unite(move(U),intersect(coreValid(g,*node.L),coreValid(g,*node.R)));
 return U;
}
unique_ptr<Node> cloneCore(long g,const Node&node){
 auto r=make_unique<Node>();r->b=node.b;r->split=node.split;
 for(auto d:node.P)if(still(g,d))r->P.push_back(d);
 if(node.split>=0){r->L=cloneCore(g,*node.L);r->R=cloneCore(g,*node.R);}
 return r;
}
bool selectedCore(string out,long pops){
 long n=mask.size();vector<Bits> core=proved;
 // a deletion may have invalidated a local proof, but its claimed cells are
 // still only candidate; intersect actual current allowed masks.
 long start=0;
 for(long k=0;k<n;k++)if(k<mirror(k)){for(int v=0;v<B;v++)core[k][v]&=mask[k][v];core[mirror(k)]=flip(core[k],msign(k));start+=countb(core[k]);}
 auto t=clock();
 for(int round=0;round<16;round++){
   vector<unordered_map<long,Runs>> cc(2*A*A);
   altMask=&core;altCache=&cc;
   vector<Bits> next(n,Bits(B));long before=0,after=0;
   for(long k=0;k<n;k++)if(k<mirror(k)&&anybits(core[k])){
      before+=countb(core[k]);long g=k/Q;auto&C=PC[k];vector<I> U;
      for(auto&t:C)U=unite(move(U),coreValid(g,*t));
      for(int z=0;z<Z;z++)if(get(core[k],z)&&covered(U,double(z)/Z,double(z+1)/Z))setb(next[k],z);
      next[mirror(k)]=flip(next[k],msign(k));after+=countb(next[k]);
   }
   cout<<"CORE pop "<<pops<<" round "<<round<<" before "<<before<<" after "<<after<<" cpu "<<double(clock()-t)/CLOCKS_PER_SEC<<endl;
   altMask=nullptr;altCache=nullptr;
   if(!after)return false;
   if(before==after){
      altMask=&core;altCache=&cc;save(out+".core",core);
      ofstream h(out+".core.proof");h<<n<<" "<<SS<<" "<<TT<<endl;
      for(long k=0;k<n;k++)if(k<mirror(k)){
         auto&C=PC[k];size_t N=anybits(core[k])?C.size():0;
         h<<k<<" "<<N<<endl;if(N)for(auto&t:C)emit(h,*cloneCore(k/Q,*t));
      }
      altMask=nullptr;altCache=nullptr;cout<<"FLOAT SELECTED CORE "<<after<<" canonical cells"<<endl;return true;
   }
   core=move(next);
 }
 return false;
}
void checkpoint(string out,long root,int rz){
 save(out+".allowed",mask);save(out+".wanted",wanted);save(out+".proved",proved);
 ofstream f(out+".status");f<<"root "<<root<<" "<<rz<<" wanted "<<wantedAtoms<<" proved "<<provenAtoms<<" pending "<<queue0.size()<<" removed "<<removed<<" added "<<added<<" rewires "<<rewires<<endl;
}
int main(int argc,char**argv){
 assert(argc==9||argc==10);init(argv[1]);ifstream f(argv[2],ios::binary);int AA;f>>AA>>Q>>Z>>q0;assert(AA==A);f.get();
 dq=(1-2*q0)/Q;B=(Z+63)/64;SS=stoi(argv[3]);TT=stoi(argv[4]);MAXNODES=stoi(argv[5]);long maxp=stol(argv[6]);string out=argv[7];int cap=stoi(argv[8]);long n=2L*A*A*Q;
 mask.assign(n,Bits(B));for(auto&b:mask)for(int z=0;z<Z;z++){char v;assert(f.get(v));if(v)setb(b,z);}
 wanted.assign(n,Bits(B));proved.assign(n,Bits(B));PC.resize(n);rev.resize(n);inq.assign(n,0);cache.assign(2*A*A,{});wantCache.assign(2*A*A,{});proofCache.assign(2*A*A,{});makeEval();
 for(long k=0;k<n;k++)if(k<mirror(k)){auto b=flip(mask[mirror(k)],(k/Q)%2);for(int v=0;v<B;v++)mask[k][v]&=b[v];mask[mirror(k)]=flip(mask[k],(k/Q)%2);}
 long root;int rz;cin>>root>>rz;assert(cin&&0<=root&&root<n&&0<=rz&&rz<Z);
 if(root!=canonical(root)&&msign(root))rz=Z-1-rz;root=canonical(root);assert(get(mask[root],rz));
 // For a restart, the previous wanted mask supplies candidate target atoms; proof trees are recomputed.
 if(argc==10){ifstream r(argv[9],ios::binary);int a,q,z;double p;r>>a>>q>>z>>p;assert(a==A&&q==Q&&z==Z&&p==q0);r.get();
  for(long k=0;k<n;k++)for(int t=0;t<Z;t++){char v;assert(r.get(v));if(v&&get(mask[k],t)&&canonical(k)==k)demand(k,t,t+1,-1);}}
 demand(root,rz,rz+1,-1);
 vector<vector<M>> M0(A*A);auto start=clock();long pops=0;
 cout<<"graph "<<A<<" Q "<<Q<<" Z "<<Z<<" root "<<root<<":"<<rz<<" initial "<<wantedAtoms<<endl;
 while(!queue0.empty()&&pops<maxp&&double(clock()-start)/CLOCKS_PER_SEC<cap){
  long k=queue0.front();queue0.pop_front();inq[k]=0;long g=k/Q;int s=g%2,i=g/2/A,j=g/2%A;
  pops++;long before=countb(proved[k]);auto&C=PC[k];Bits prior(B);vector<unique_ptr<Node>> validTrees;
  for(auto&t:C){auto b=certified(g,*t,wanted[k]);bool useful=false;for(int x=0;x<B;x++){useful|=bool(b[x]&~prior[x]);prior[x]|=b[x];}if(useful)validTrees.push_back(move(t));}
  C=move(validTrees);
  Bits missing=wanted[k];for(int v=0;v<B;v++)missing[v]&=~prior[v];
  if(anybits(missing)){
   if(M0[i*A+j].empty())M0[i*A+j]=moves(S0[i],S0[j]);
   auto tier=[&](const vector<Bits>*view,vector<unordered_map<long,Runs>>*c,int budget,long&cnt){
      if(!anybits(missing))return;
      altMask=view;altCache=c;
      auto res=rec(g,k%Q,M0[i*A+j],missing,{0,SS,0,SS,0,TT},budget,true);
      altMask=nullptr;altCache=nullptr;
      if(anybits(res.keep)){
       cnt+=countb(res.keep);
       for(int v=0;v<B;v++){prior[v]|=res.keep[v];missing[v]&=~res.keep[v];}
       C.push_back(move(res.node));
      }
    };
    if(provenAtoms>10000)tier(&proved,&proofCache,max(1,(MAXNODES+1)/4-1),preferProved);
    if(wantedAtoms>1000)tier(&wanted,&wantCache,max(1,(MAXNODES+1)/2-1),preferWanted);
    tier(nullptr,nullptr,MAXNODES,fromOuter);
    rewires++;
  }
  Bits bad=wanted[k];for(int v=0;v<B;v++)bad[v]&=~prior[v];
  bool hadbad=anybits(bad);
  if(hadbad){
   bool rootbad=k==root&&get(bad,rz);
   erase(k,bad);
   if(rootbad){cout<<"ROOT REMOVED at "<<pops<<" wanted "<<wantedAtoms<<" proved "<<provenAtoms<<" pending "<<queue0.size()<<" removed "<<removed<<" cpu "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;checkpoint(out,root,rz);return 2;}
  }
  if(hadbad){enqueue(k);for(auto&t:C)valid(g,*t);}
  proved[k]=move(prior);proved[mirror(k)]=flip(proved[k],msign(k));proofCache[k/Q].clear();proofCache[mirror(k)/Q].clear();provenAtoms+=countb(proved[k])-before;
  for(auto&t:C)dependencies(k,*t);
  if(pops%1024==0){
   cout<<"pop "<<pops<<" wanted "<<wantedAtoms<<" proved "<<provenAtoms<<" pending "<<queue0.size()<<" removed "<<removed<<" rewires "<<rewires<<" tier "<<preferProved<<"/"<<preferWanted<<"/"<<fromOuter<<" donorCells "<<tightBefore<<"->"<<tightAfter<<" cpu "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
   if(pops%8192==0)checkpoint(out,root,rz);
   if(pops%16384==0&&provenAtoms>=10000&&selectedCore(out,pops)){checkpoint(out,root,rz);return 0;}
  }
 }
 if(provenAtoms>=10000&&selectedCore(out,pops)){checkpoint(out,root,rz);return 0;}
 checkpoint(out,root,rz);
 cout<<"FINAL pops "<<pops<<" wanted "<<wantedAtoms<<" proved "<<provenAtoms<<" pending "<<queue0.size()<<" removed "<<removed<<" cpu "<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
 if(queue0.empty()&&provenAtoms==wantedAtoms&&get(proved[root],rz)&&wantedAtoms){
  // Proved canonical cells with explicit mirror rows. Every selected proof donor
  // must be wanted by construction. Exact adaptive replay (multi-tree format) is required.
  for(long k=0;k<n;k++)if(k<mirror(k))proved[mirror(k)]=flip(proved[k],msign(k));
  save(out+".closed",proved);
  ofstream f(out+".proof");f<<n<<" "<<SS<<" "<<TT<<endl;
  for(long k=0;k<n;k++)if(k<mirror(k)){auto&C=PC[k];f<<k<<" "<<C.size()<<endl;for(auto&t:C)emit(f,*t);}
  cout<<"FLOAT DEMAND CLOSED "<<wantedAtoms<<" canonical cells"<<endl;return 0;
 }
 return 1;
}
