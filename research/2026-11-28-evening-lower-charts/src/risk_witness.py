"""Diagnostic: prefer certified single vertices in historically stable child bins."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
a=s.index(' vector<vector<Need>> proofs(N);')
s=s[:a]+''' vector<int> recent(size_t(S)*S*(B+1),0);
 if(const char *name=getenv("V1_PREVIOUS_MASK")){
    ifstream f(name,ios::binary);
    vector<unsigned char> previous(istreambuf_iterator<char>(f),{});
    if(previous.size()!=alive.size())throw runtime_error("incorrect prior bitmap size");
    for(int g=0;g<S*S;g++)for(int k=0;k<B;k++){
     int count=0;for(int t=0;t<T;t++)count+=previous[(g*B+k)*T+t]&&!alive[(g*B+k)*T+t];
     recent[g*(B+1)+k+1]=recent[g*(B+1)+k]+count;
    }
 }
'''+s[a:]
a=s.index('     if(vertices[a].left<=L')
b=s.index('     if(one>=0)',a)
s=s[:a]+'''     int score=numeric_limits<int>::max();
     for(int i=0;i<(int)vertices.size();i++){
       const auto &v=vertices[i];if(v.left>L||v.right<H)continue;
       int lo=max(0,v.binlo-2),hi=min(B-1,v.binhi+2);
       auto loss=recent[v.child*(B+1)+hi+1]-recent[v.child*(B+1)+lo];
       int q=1000*loss+(v.binhi-v.binlo+1)*__builtin_popcount(v.bits);
       if(q<score){score=q;one=i;}
     }
'''+s[b:]
Path(sys.argv[2]).write_text(s)
