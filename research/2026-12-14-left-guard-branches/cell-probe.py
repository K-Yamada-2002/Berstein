from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
s=s[:s.index("int main(int argc,char **argv)")].replace('n <= 126','n <= 180')
print(s)
print(r'''
int main(int argc,char**argv){
    require(argc==11,"graph cuts mask words geom bin quarter atom depth shapes");
    Chart c(argv[1],argv[2],argv[3]);
    auto words=read_words(c,argv[4]);
    int g=stoi(argv[5]),k=stoi(argv[6]),q=stoi(argv[7]),a=stoi(argv[8]);
    int len=stoi(argv[9]), parts=stoi(argv[10]);
    require(c.row(g,k)>>a&1,"root absent");
    if(len){
        require(c.data.extensions>=121,"missing words");
        auto d=[](int i){return i==0?0:i<4?1:i<13?2:i<40?3:4;};
        bool old[121][121]{};
        for(auto p:c.data.pairs) if(!p.spine&&p.left<121&&p.right<121)old[p.left][p.right]=true;
        for(int i=1;i<121;i++)for(int j=1;j<121;j++)
            if(!old[i][j]&&d(i)+d(j)<=len)c.data.pairs.push_back({i,j,false});
    }
    const Mask need=Mask(1)<<a;
    int pass=0;
    long long offers=0;
    for(int x=0;x<parts;x++)for(int y=0;y<parts;y++){
        auto left=tile(c,words,g/c.n,x,parts);
        auto right=tile(c,words,g%c.n,y,parts);
        Box box(c,g,k,q,q+1,&left,&right);
        auto list=menu(c,left,right);
        offers+=list.size();
        bool yes=cover(box,list,need)||retry(box,list,a);
        pass+=yes;
    }
    cout<<g<<' '<<k<<' '<<q<<' '<<a<<' '<<len<<' '<<parts<<' '<<pass<<' '<<offers<<endl;
}
''')
