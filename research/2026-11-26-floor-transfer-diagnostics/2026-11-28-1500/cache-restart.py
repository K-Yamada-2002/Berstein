"""Save discovery witness caches across scheduled slots; never a verifier."""
from pathlib import Path
s=Path("cached-sweep.cpp").read_text()
a=s.index(' vector<vector<Need>> proofs(N);')+len(' vector<vector<Need>> proofs(N);')
s=s[:a]+'''
 // Same executable/data/certificate generation only. Hash identity is
 // fail-closed against accidental mismatches; the final verifier is separate.
 const char* restore=verification_only?nullptr:getenv("V1_RESTORE_CACHE");
 const bool save=!verification_only&&getenv("V1_SAVE_CACHE");
 const auto fold=[](const auto& seq){
    uint64_t r=14695981039346656037ull;
    for(unsigned char z:seq){r^=z;r*=1099511628211ull;}
    return r;
 };
 auto hashfile=[&](string p){
    ifstream f(p,ios::binary);if(!f)throw runtime_error("cache identity file");
    return fold(string(istreambuf_iterator<char>(f),{}));
 };
 uint64_t graph=0,gridHash=0;
 const uint64_t magicProof=0x4d49584341434831ull;
 if(restore||save){
   graph=hashfile(argv[1]); gridHash=hashfile(string(argv[1])+".ratio-grid");
 }
 if(restore){
   if(argc!=7)throw runtime_error("cache restore requires explicit resume mask");
   ifstream f(restore,ios::binary);
   auto get=[&](auto& x){if(!f.read(reinterpret_cast<char*>(&x),sizeof x))throw runtime_error("short witness cache");};
   uint64_t a,b,c,d,m;get(a);get(b);get(c);get(d);get(m);
   if(a!=magicProof||b!=graph||c!=gridHash||d!=fold(alive)||m!=uint64_t(N))
     throw runtime_error("mismatched witness cache / graph / mask");
   uint64_t restored=0;
   for(int cell=0;cell<N;++cell){
     uint16_t n;get(n);auto& v=proofs[cell];
     if(n>4096)throw runtime_error("unreasonable dependency count");
     v.resize(n);restored+=!v.empty();
     for(auto& w:v){
      get(w.child);get(w.lo);get(w.hi);get(w.bits);
      if(w.child>=S*S||w.lo>w.hi||w.hi>=B||!w.bits)
       throw runtime_error("bad restored discovery witness");
     }
   }
   char z;if(f.get(z))throw runtime_error("trailing byte in witness cache");
   cerr<<"restored witnesses in "<<restored<<" cells"<<endl;
 }
''' +s[a:]
a=s.index(' ofstream bits(string(argv[2])+".alive.bin"')
s=s[:a]+'''
 if(save){
   const auto name=string(argv[2])+".proofcache.bin", temp=name+".tmp";
   ofstream f(temp,ios::binary|ios::trunc);
   auto put=[&](auto x){f.write(reinterpret_cast<char*>(&x),sizeof x);};
   put(magicProof);put(graph);put(gridHash);put(fold(alive));put(uint64_t(N));
   for(const auto& v:proofs){
     if(v.size()>4096)throw runtime_error("too many witness dependencies");
     put(uint16_t(v.size()));
     for(const auto& w:v){
       put(w.child);put(w.lo);put(w.hi);put(w.bits);
     }
   }
   f.close();
   if(!f||std::rename(temp.c_str(),name.c_str())!=0)throw runtime_error("write witness cache");
 }
''' +s[a:]
Path("cached-resumable.cpp").write_text(s)
