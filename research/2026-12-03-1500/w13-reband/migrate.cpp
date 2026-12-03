// Expand a loss-free exact one-step checkpoint to a finer height partition.
// Every child subatom inherits the original parent band's *entire* support.
// Output is exploratory. A final certificate needs a full independent audit.
#include <fstream>
#include <iostream>
#include <vector>
#include <array>
#include <cstdint>
#include <stdexcept>
#include <algorithm>
using U=uint64_t;
void need(bool b,const char* c){if(!b)throw std::runtime_error(c);}
U get(std::ifstream& f){U a;f.read(reinterpret_cast<char*>(&a),8);need(bool(f),"truncated");return a;}
void put(std::ofstream& f,U a){f.write(reinterpret_cast<char*>(&a),8);}
int main(int argc,char**argv){
 try {
 need(argc==4,"weights map, input checkpoint, output checkpoint");
 std::ifstream x(argv[1]);std::vector<int> map;for(int y;x>>y;)map.push_back(y);
 need(x.eof()&&!map.empty()&&map.size()<=64,"bad map");
 std::ifstream f(argv[2],std::ios::binary);std::ofstream o(argv[3],std::ios::binary);
 U m=get(f),N=get(f),T=get(f),t=map.size();
 need(m==0x53434f5045303031ull&&N%T==0&&T<=64&&std::is_sorted(map.begin(),map.end())&&map.front()==0&&map.back()==int(T-1),"bad shape");
 std::vector<std::vector<U>> sub(T);
 for(U i=0;i<t;++i){need(map[i]>=0&&U(map[i])<T,"bad map word");sub[map[i]].push_back(i);}
 for(auto& a:sub)need(!a.empty(),"empty original atom");
 auto en=[&](U a){std::vector<U> b;need(a<N,"out-of-range original atom");
    for(U i:sub[a%T])b.push_back((a/T)*t+i);return b;};
 put(o,m);put(o,N/T*t);put(o,t);
 std::vector<char> b(N);U done=0;
 for(int i=0;i<3;i++){
   f.read(b.data(),N);need(bool(f),"truncated masks");
   std::vector<char> q(N/T*t);
   for(U cell=0;cell<N/T;cell++)for(U j=0;j<t;++j) {
      char c=b[cell*T+map[j]];need(c==0||c==1,"nonboolean");
      q[cell*t+j]=c;if(i==2&&c)++done;
   }
   o.write(q.data(),q.size());
 }
 U c=get(f);std::vector<U> roots;
 for(U i=0;i<c;i++){U a=get(f);auto P=en(a);roots.insert(roots.end(),P.begin(),P.end());}
 put(o,roots.size());for(auto a:roots)put(o,a);
 U v=get(f),oldatoms=get(f),failed=get(f),reopened=get(f);
 need(!failed&&!reopened,"only loss-free import supported");
 put(o,v);put(o,done);put(o,0);put(o,0);
 U q=get(f);put(o,q);for(U i=0;i<q;i++){put(o,get(f));}
 U w=get(f);need(w==oldatoms,"unexpected original witness count");
 put(o,done);U now=0;
 for(U i=0;i<w;i++){
   U a=get(f),d=get(f);need(d>0&&d<=N,"invalid dependencies");
   std::vector<U> y;
   for(U k=0;k<d;k++){auto A=en(get(f));y.insert(y.end(),A.begin(),A.end());}
   need(std::is_sorted(y.begin(),y.end()),"unsorted original dependencies");
   for(U j:en(a)){put(o,j);put(o,y.size());for(U k:y)put(o,k);++now;}
 }
 need(now==done&&f.peek()==std::char_traits<char>::eof(),"invalid witness count or input overrun");
 o.close();need(bool(o),"failed output");
 std::cout<<"{\"old_cells\":"<<v<<",\"coarse_atoms\":"<<oldatoms<<",\"new_done_atoms\":"<<done
          <<",\"root_atoms\":"<<roots.size()<<",\"queued_cells\":"<<q<<"}\n";
 }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
