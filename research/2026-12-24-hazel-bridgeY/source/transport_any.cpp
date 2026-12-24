// Geometry-preserving HGZ1 block remapping from 53 states to 57 states.
// Header, targets, donors and all old row domains checked. The bridge chart
// audit is a separate prerequisite; old captures are exploratory until
// final independent fixed-table replay.
#include <cstdint>
#include <iostream>
#include <fstream>
#include <stdexcept>
using namespace std;using U=uint32_t;
U N=53,NN=57,W=419,R=2*53*53*419;
U maprow(U r){if(r>=R)throw runtime_error("row id");U g=r/W,k=r%W,i=g/2/N,j=g/2%N;return(2*(i*NN+j)+g%2)*W+k;}
U get(istream&f){U n;f.read(reinterpret_cast<char*>(&n),4);if(!f)throw runtime_error("input");return n;}
void put(ostream&g,U n){g.write(reinterpret_cast<const char*>(&n),4);if(!g)throw runtime_error("output");}
int main(int argc,char**argv)try{
 if(argc!=3&&argc!=4)throw runtime_error("old checkpoint new checkpoint [new_states]");
 ifstream f(argv[1],ios::binary);ofstream g(argv[2],ios::binary);if(!f||!g)throw runtime_error("open");
 U magic=get(f),n=get(f),w=get(f),D=get(f),s=get(f),depth=get(f),count=get(f);
 N=n;W=w;NN=argc==4?stoul(argv[3]):57;R=2*N*N*W;
 if(magic!=0x48475a31||!(N==53||N==57)||W!=419||!(NN==57||NN==58)||N>=NN||D==0||D>8192||s==0||s>128||depth==0||depth>64)throw runtime_error("header");
 for(U x:{magic,NN,w,D,s,depth,count})put(g,x);
 uint64_t atoms=0,donor_atoms=0,donors=0;
 for(U k=0;k<count;k++){
  U r=get(f),nt=get(f),nd=get(f);if(nt==0||nt>D||nd>1000000)throw runtime_error("block");
  put(g,maprow(r));put(g,nt);put(g,nd);
  U prev=0;
  for(U j=0;j<nt;j++){U a=get(f),b=get(f);if(a>=b||b>D||(j&&a<=prev))throw runtime_error("target");put(g,a);put(g,b);prev=b;atoms+=b-a;}
  for(U j=0;j<nd;j++){U t=get(f),a=get(f),b=get(f);if(a>=b||b>D)throw runtime_error("donor");put(g,maprow(t));put(g,a);put(g,b);donor_atoms+=b-a;donors++;}
 }
 if(f.peek()!=EOF)throw runtime_error("trailing");
 cout<<"{\"blocks\":"<<count<<",\"atoms\":"<<atoms<<",\"donors\":"<<donors<<",\"donor_atoms_sum\":"<<donor_atoms<<",\"D\":"<<D<<",\"S\":"<<s<<",\"depth\":"<<depth<<",\"old_rows\":"<<R<<",\"new_rows\":"<<2*NN*NN*W<<"}\n";
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
