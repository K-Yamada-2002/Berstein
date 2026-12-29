#include <array>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <map>
#include <set>
using namespace std;
using I=__int128_t;
struct Mat {I a,b,c,d;};
Mat mul(Mat A,Mat B){return {A.a*B.a+A.b*B.c,A.a*B.b+A.b*B.d,A.c*B.a+A.d*B.c,A.c*B.b+A.d*B.d};}
Mat digit(char c){return {0,1,1,c-'0'};}
Mat rev(Mat A){return {A.a,A.c,A.b,A.d};}
Mat ident={1,0,0,1};
struct Word{string s;Mat m;};
struct Context {int id;string q; char rule; Mat H;bool odd;string L,R;int sign;string X[2],Y[2];};
bool legal(const string& s,char t){
    if(s.find("131")!=string::npos)return false;
    if(t=='F')for(auto word:{"2132","2312","2313","3132"})if(s.find(word)!=string::npos)return false;
    return true;
}
vector<Word> middle;
void gen(string s,Mat m,int depth){middle.push_back({s,m});if(!depth)return;for(char c='1';c<='3';c++)gen(s+c,mul(m,digit(c)),depth-1);}
int main(int argc,char**argv){
    int n=argc>1?stoi(argv[1]):16;int mid=argc>2?stoi(argv[2]):3;
    assert(n<=24&&mid<=6);
    gen("",ident,mid);
    sort(middle.begin(),middle.end(),[](const auto&a,const auto&b){return a.s.size()!=b.s.size()?a.s.size()<b.s.size():a.s<b.s;});
    map<string,array<bool,2>> hits;
    ifstream old("farey-witnesses12.txt");string q,U;int sign,id,flip;
    while(old>>q>>sign>>id>>U>>flip)hits[q][sign>0]=true;
    if(argc>3) for(int a=3;a<argc;a++){ifstream f(argv[a]);while(f>>q>>sign>>id>>U>>flip)hits[q][sign>0]=true;}
    vector<Context> all;int odd;long long a,b,c,d;Context v;
    while(cin>>v.id>>v.q>>v.rule>>a>>b>>c>>d>>odd>>v.L>>v.R>>v.sign>>v.X[0]>>v.X[1]>>v.Y[0]>>v.Y[1]){
        v.H={a,b,c,d};v.odd=odd;all.push_back(v);
    }
    int done=0,both=0,one=0,none=0,newcnt=0;
    size_t i=0;
    while(i<all.size()){
        size_t j=i+1;while(j<all.size()&&all[j].q==all[i].q)++j;
        auto &hit=hits[all[i].q];
        for(size_t h=i;h<j&&!(hit[0]&&hit[1]);h++){
            auto &v=all[h];
            for(int sym=0;sym<4&&!(hit[0]&&hit[1]);sym++){
                string XX=v.X[sym/2]+v.X[sym%2], YY=v.Y[sym/2]+v.Y[sym%2];
                vector<Word> A{{"",ident}},B{{"",ident}};
                for(int k=0;k<n&&k<(int)XX.size();k++)A.push_back({A.back().s+XX[k],mul(A.back().m,digit(XX[k]))});
                for(int k=0;k<n&&k<(int)YY.size();k++)B.push_back({B.back().s+YY[k],mul(B.back().m,digit(YY[k]))});
                for(auto &C:A){
                    auto HC=mul(v.H,C.m);
                    for(auto &w:middle){
                        auto HCM=mul(HC,w.m);
                        for(auto &D:B){
                            // skew(H C M reverse(D))
                            auto N=mul(HCM,rev(D.m));auto k=N.b-N.c;
                            if(k!=1&&k!=-1)continue;
                            int sig=(int)k*v.sign;bool sgn=sig>0;
                            if(hit[sgn]&&(!v.odd||hit[!sgn]))continue;
                            string u=C.s+w.s+D.s;reverse(u.begin()+C.s.size()+w.s.size(),u.end());
                            if(!legal(v.L+u+v.R,v.rule))continue;
                            if(!hit[sgn]){hit[sgn]=true;newcnt++;cout<<v.q<<' '<<sig<<' '<<v.id<<' '<<(u.empty()?"-":u)<<" 0\n";}
                            if(v.odd&&!hit[!sgn]){hit[!sgn]=true;newcnt++;cout<<v.q<<' '<<-sig<<' '<<v.id<<' '<<(u.empty()?"-":u)<<" 1\n";}
                            if(hit[0]&&hit[1])break;
                        }
                        if(hit[0]&&hit[1])break;
                    }
                    if(hit[0]&&hit[1])break;
                }
            }
        }
        if(hit[0]&&hit[1])both++;else if(hit[0]||hit[1])one++;else none++;
        done++;if(done%500==0)cerr<<done<<" q "<<both<<" both "<<one<<" one "<<none<<" none; new "<<newcnt<<"\n";
        i=j;
    }
    cerr<<"FINAL "<<done<<' '<<both<<' '<<one<<' '<<none<<" new "<<newcnt<<'\n';
}
