from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
s=s.replace(' int B=H-L+1,N=S*S*B;', ''' const bool symmetric=getenv("V1_MIRROR")!=nullptr;
 if(symmetric&&(verification_only||H!=-L-1))throw runtime_error("mirror needs an exactly reciprocal, even-bin search chart");
 int B=H-L+1,N=S*S*B;
 auto mirror=[&](int c){int k=c%B,g=c/B;return ((g%S)*S+g/S)*B+(B-1-k);};''',1)
s=s.replace(' vector<int> work(N),marks(N,-1);iota(work.begin(),work.end(),0);int round=0;', ''' if(symmetric)for(int c=0;c<N;c++)for(int t=0;t<T;t++)
    if(alive[c*T+t]!=alive[mirror(c)*T+t])throw runtime_error("non-symmetric seed");
 vector<int> work(N),marks(N,-1);iota(work.begin(),work.end(),0);int round=0;''',1)
s=s.replace(' bool sampled=false;', ' bool sampled=false;',1)
s=s.replace(' vector<int> history;', ''' if(symmetric)work.erase(remove_if(work.begin(),work.end(),[&](int c){return mirror(c)<c;}),work.end());
 vector<int> history;''',1)
s=s.replace('if(!covered){next[cell*T+t]=0;removed++;did=true;}','''if(!covered){next[cell*T+t]=0;removed++;did=true;
        if(symmetric){next[mirror(cell)*T+t]=0;removed++;}
    }''',1)
s=s.replace('closure_reached=!sampled&&total>0&&!removed;','closure_reached=!symmetric&&!sampled&&total>0&&!removed;')
Path(sys.argv[2]).write_text(s)
