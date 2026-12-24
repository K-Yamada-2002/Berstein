#include <bits/stdc++.h>
using namespace std;
int main(int argc,char**argv){
 ifstream f(argv[1],ios::binary); auto rd=[&](){uint32_t u; f.read((char*)&u,4);if(!f)throw runtime_error("short");return (int)u;};
 if(rd()!=0x48475a31)throw runtime_error("magic");int N=rd(),W=rd(),D=rd(),S=rd(),dep=rd(),n=rd();int R=2*N*N*W;
 vector<vector<pair<int,int>>> a(R);
 for(int k=0;k<n;k++){int row=rd(),nt=rd(),nd=rd();if(row<0||row>=R||nt<1||nd<0)throw runtime_error("block");
 for(int j=0;j<nt;j++){int l=rd(),h=rd();if(l<0||l>=h||h>D)throw runtime_error("run");a[row].push_back({l,h});}
 f.seekg(12LL*nd,ios::cur);}
 if(f.peek()!=EOF)throw runtime_error("trailing");
 ofstream o(argv[2]);long long atoms=0;
 for(auto &r:a){sort(r.begin(),r.end());vector<pair<int,int>> out; for(auto p:r){if(out.empty()||out.back().second<p.first)out.push_back(p);else{if(out.back().second>p.first)throw runtime_error("ownership");out.back().second=p.second;}}
 for(auto[l,h]:out){atoms+=h-l;o<<l<<" "<<h<<" ";}o<<"\n";}cerr<<atoms<<" atoms\n";
}
