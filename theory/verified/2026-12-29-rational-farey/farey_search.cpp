#include <array>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <string>
#include <vector>
using namespace std;
using i64 = int64_t;
struct Word {string s; i64 a,b,c,d;};
struct Ctx {int id; string q; char rule; i64 a,b,c,d; bool odd; string left,right; int zsign;};
vector<Word> words[14];
bool legal(const string& s,char t) {
    if(s.find("131")!=string::npos) return false;
    if(t=='F') for(auto x:{"2132","2312","2313","3132"}) if(s.find(x)!=string::npos) return false;
    return true;
}
void gen(Word w,int dep) {
    words[w.s.size()].push_back(w);
    if(dep==0) return;
    for(int k=1;k<=3;k++){
      auto s=w.s+char('0'+k);
      if(legal(s,'S')) gen({s,w.b,w.a+k*w.b,w.d,w.c+k*w.d},dep-1);
    }
}
int main(int argc,char**argv){
    int depth=argc>1?stoi(argv[1]):10;
    assert(depth<=12);gen({"",1,0,0,1},depth);
    vector<Ctx> all;
    Ctx c; int odd;
    while(cin>>c.id>>c.q>>c.rule>>c.a>>c.b>>c.c>>c.d>>odd>>c.left>>c.right>>c.zsign){
        c.odd=odd; all.push_back(c);
    }
    size_t i=0;int done=0,both=0,single=0,none=0;
    while(i<all.size()){
        size_t j=i+1;while(j<all.size()&&all[j].q==all[i].q)++j;
        bool hit[2]={false,false};
        for(int l=0;l<=depth&&!(hit[0]&&hit[1]);++l){
            for(size_t h=i;h<j&&!(hit[0]&&hit[1]);h++){
                auto &v=all[h];
                for(auto &w:words[l]){
                    // All H and U entries bounded; compute in 128-bit
                    // for an exact test even if future inputs increase.
                    __int128 s=(__int128)v.a*w.b+(__int128)v.b*w.d-(__int128)v.c*w.a-(__int128)v.d*w.c;
                    if(s!=1&&s!=-1) continue;
                    int k=(int)s*v.zsign;
                    int sign=(k>0);
                    if(hit[sign]&&(!v.odd||hit[1-sign]))continue;
                    if(!legal(v.left+w.s+v.right,v.rule)) continue;
                    if(!hit[sign]){hit[sign]=true;cout<<v.q<<' '<<k<<' '<<v.id<<' '<<(w.s.empty()?"-":w.s)<<" 0\n";}
                    if(v.odd&&!hit[1-sign]){hit[1-sign]=true;cout<<v.q<<' '<<-k<<' '<<v.id<<' '<<(w.s.empty()?"-":w.s)<<" 1\n";}
                    if(hit[0]&&hit[1])break;
                }
            }
        }
        if(hit[0]&&hit[1])both++;else if(hit[0]||hit[1])single++;else none++;
        done++;
        if(done%500==0)cerr<<done<<" q; both "<<both<<" one "<<single<<" none "<<none<<"\n";
        i=j;
    }
    cerr<<"FINAL "<<done<<" "<<both<<" "<<single<<" "<<none<<"\n";
}
