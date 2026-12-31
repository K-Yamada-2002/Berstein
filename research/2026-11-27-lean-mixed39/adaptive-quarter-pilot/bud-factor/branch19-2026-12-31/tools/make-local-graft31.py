from pathlib import Path
p=Path('targeted-long-allpairs31.cpp')
s=p.read_text()
a=s.index('int main(int argc,char** argv) try {')
b=s.index('} catch (const exception& e)',a)
main=r'''int main(int argc,char** argv) try {
 check(argc==8,"usage chart rows shape_parts max_digits local_requests first19 rank");
 S=stoi(argv[3]);depth=stoi(argv[4]);
 check(16<=S&&S<=128&&1<=depth&&depth<=8,"mesh");
 load(argv[1],argv[2]);load_direct_flags(getenv("DIRECT_FLAGS"));rank_level=stoi(argv[7]);loadFirst(argv[6]);
 tree.resize(N);
 struct Req{int key,id;Box box;Pieces need;};
 vector<Req> requests;set<int> needed;
 ifstream f(argv[5]);int key,id,xa,xb,ya,yb,ka,kb,n;
 while(f>>key>>id>>xa>>xb>>ya>>yb>>ka>>kb>>n){
  Req c{key,id,{{xa,xb},{ya,yb},{ka,kb}},{}};
  check(0<=xa&&xa<xb&&xb<=S&&0<=ya&&ya<yb&&yb<=S&&ka<kb&&n>0,"local box");
  for(int i=0;i<n;i++){Int a,b;check(bool(f>>a>>b)&&a<b,"local need");c.need.push_back({a,b});}
  requests.push_back(c);int g=id/W;needed.insert(g/2/N);needed.insert(g/2%N);
 }
 check(f.eof()&&!requests.empty(),"request parse");
 for(int i:needed)make_tree(i);inittrack();depth=2*depth;
 int pass=0;
 for(auto &c:requests){int g=c.id/W;isrc=g/2/N;jsrc=g/2%N;
  Query q{isrc,jsrc,g%2,c.box,0,0,c.need};
  ostringstream capture;auto old=cout.rdbuf(capture.rdbuf());
  bool ok=q.proof(0);cout.rdbuf(old);
  if(ok){cout<<"G "<<c.key<<"\n"<<capture.str();pass++;}
  else cerr<<"unproved local "<<c.key<<" row "<<c.id<<" box "<<c.box.x.a<<" "<<c.box.x.b<<" "<<c.box.y.a<<" "<<c.box.y.b<<" "<<c.box.k.a<<" "<<c.box.k.b<<"\n";
 }
 cerr<<"local accepted "<<pass<<"/"<<requests.size()<<" boxes "<<calls<<" nodes "<<tested<<" donors "<<offered<<"\n";
 return pass==(int)requests.size()?0:2;
'''
Path('local-graft31.cpp').write_text(s[:a]+main+s[b:])
