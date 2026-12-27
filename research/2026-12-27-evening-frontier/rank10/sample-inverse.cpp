// Exact selected first-pass flags, not a complete certificate.
#define STEER_AS_LIBRARY
#include "steer.cpp"
int main(int argc,char**argv)try{
 check(argc==6,"chart rows bres lowres selected-ids");int count=prepare(5,argv,false);vector<const Flag*> jobs;
 for(auto&v:flags)for(auto&f:v){check(f.rest.empty()||R[f.id][f.z]>int(f.rest.size()),"premise");jobs.push_back(&f);}
 check(jobs.size()==size_t(count),"count");ifstream f(argv[5]);check(bool(f),"input");int i,prev=-1;long n=0,okn=0;
 while(f>>i){check(prev<i&&i<count,"sample index");prev=i;bool ok=replace_flag(*jobs[i]);cout<<i<<" "<<ok<<"\n";n++;okn+=ok;if(n%64==0)cerr<<"checked "<<n<<" accepted "<<okn<<"\n";}
 check(f.eof(),"input EOF");cerr<<"FINAL full flags "<<count<<" checked "<<n<<" accepted "<<okn<<" pairs "<<pairc<<" boxes "<<boxes<<"\n";return 0;
}catch(exception&e){cerr<<e.what()<<"\n";return 1;}
