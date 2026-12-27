// Re-prove an independently accepted expanded HSP1 capture against ONLY
// its own recorded donor bands. New proof dependencies must be a subset.
// Preserve the old already accepted block when discovery fails.
#define WIDTH_AS_LIBRARY
#include "shape_product.cpp"
#include "run-mask.hpp"
#include <map>
struct B {int r;Row target;map<int,Row> donors;};
int main(int argc,char**argv)try{
 check(argc==6,"chart rows seed output order");
 ifstream f(argv[3],ios::binary);
 auto get=[&](){uint32_t u;f.read((char*)&u,4);check(bool(f),"short");return int(u);};
 check(get()==0x48535031,"magic");int nn=get(),ww=get(),dd=get();G=get();S=get();depth=get();int root=get(),ra=get(),n=get();
 load(argv[1],argv[2]);check(N==nn&&W==ww&&D==dd&&G>=1&&G<=16&&depth>=1&&depth<=8,"binding");load_shape_mask();
 if(const char*p=getenv("SHAPE_PARTITION")){subdivision.assign(table.size(),1);ifstream ff(p);int r;while(ff>>r){check(0<=r&&r<int(table.size()),"partition");subdivision[r]=G;}check(ff.eof(),"partition");}
 if(const char*p=getenv("SHAPE_AXIS_MODE"))axis_mode=stoi(p);
 check(0<=axis_mode&&axis_mode<=2,"axis");
 auto good=[&](int r){return 0<=r&&r<int(table.size())*G*G&&r/G%G<partL(r/(G*G))&&r%G<partR(r/(G*G));};
 vector<B>bs;for(int k=0;k<n;k++){B b;b.r=get();int nt=get(),nd=get();check(good(b.r)&&nt>0&&nt<=D&&nd>=0,"block");
 for(int i=0;i<nt;i++){int a=get(),h=get();check(0<=a&&a<h&&h<=D&&!row_overlaps(b.target,a,h),"target");row_add(b.target,a,h);}
 for(int i=0;i<nd;i++){int r=get(),a=get(),h=get();check(good(r)&&0<=a&&a<h&&h<=D,"donor");row_add(b.donors[r],a,h);}bs.push_back(move(b));}
 check(f.peek()==EOF&&good(root)&&0<=ra&&ra<D,"end/root");
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);capture=true;fixed_virtual=true;
 int order=stoi(argv[5]);check(0<=order&&order<=3,"order");int reproof=0,saved=0,unchanged=0;long long oldatoms=0,newatoms=0;
 ofstream out(argv[4],ios::binary);auto put=[&](uint32_t u){out.write((char*)&u,4);};for(uint32_t u:{0x48535031u,uint32_t(N),uint32_t(W),uint32_t(D),uint32_t(G),uint32_t(S),uint32_t(depth),uint32_t(root),uint32_t(ra),uint32_t(n)})put(u);
 auto count=[&](const map<int,Row>&a){long long z=0;for(auto&[r,v]:a)for(auto[l,h]:v)z+=h-l;return z;};
 for(int k=0;k<n;k++){
  auto &b=bs[k];virtual_table.clear();for(auto&[r,v]:b.donors)virtual_table.emplace(r,v);
  int r=b.r,base=r/(G*G),sx=r/G%G,sy=r%G,g=base/W,kk=base%W-W,gx=partL(base),gy=partR(base);
  map<int,Row> dd;bool pass=true;
  for(auto[a,h]:b.target){Query q{g/2/N,g/2%N,g%2,{{sx*S/gx,(sx+1)*S/gx},{sy*S/gy,(sy+1)*S/gy},{kk*T,(kk+1)*T}},0,0,{{a*Q,h*Q}}};
    used_rows.clear();failure_need.clear();move_order=order;
    if(!q.proof(0)){pass=false;break;}
    for(auto x:used_rows){auto it=b.donors.find(x.row);check(it!=b.donors.end()&&row_contains(it->second,x.lo,x.hi),"unexpected donor");row_add(dd[x.row],x.lo,x.hi);}
  }
  oldatoms+=count(b.donors);
  if(pass){reproof++;if(count(dd)<count(b.donors))saved++;else unchanged++;b.donors=move(dd);}
  newatoms+=count(b.donors);int nd=0;for(auto &[j,v]:b.donors)nd+=v.size();
  put(b.r);put(b.target.size());put(nd);for(auto[a,h]:b.target){put(a);put(h);}for(auto &[j,v]:b.donors)for(auto[a,h]:v){put(j);put(a);put(h);}
 }
 check(bool(out),"write");cout<<"blocks "<<n<<" reproof "<<reproof<<" saved "<<saved<<" unchanged "<<unchanged<<" copied "<<n-reproof<<" old_donor_atoms "<<oldatoms<<" new_donor_atoms "<<newatoms<<endl;
 return 0;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
