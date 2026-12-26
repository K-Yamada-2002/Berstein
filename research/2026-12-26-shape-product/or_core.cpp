// OR-of-AND closure for independently checked local capture blocks.
// Each block's entire target is justified if every donor atom is retained.
// Overlapping target proofs are alternatives, not mutually exclusive.
#include <bits/stdc++.h>
using namespace std;
using U=uint32_t; struct Dep{int r,l,h;}; struct Block{int r;vector<pair<int,int>> target;vector<Dep> dep;bool live=true;int queued=-1;};
void ck(bool a,const char*s){if(!a)throw runtime_error(s);}
int main(int argc,char**argv)try{
 ck(argc>=4,"out-prefix grid-state-geometries-compatible seed [alternatives ...]"); string pref=argv[1]; int N=0,W=0,D=0,R=0;vector<Block>b;vector<int>index;vector<int>row;vector<vector<int>>rev;vector<vector<U>>sup;vector<vector<int>>death;
 auto ids=[&](int r){ck(0<=r&&r<R,"row index"); if(index[r]<0){index[r]=row.size();row.push_back(r);rev.emplace_back();sup.emplace_back(D,0);death.emplace_back(D,-1);}return index[r];};
 for(int file=3;file<argc;file++){ifstream f(argv[file],ios::binary);auto get=[&](){U v;f.read((char*)&v,4);ck(bool(f),"short");ck(v<=INT_MAX,"integer overflow");return int(v);};ck(get()==0x48475a31,"magic");int n=get(),w=get(),d=get(),s=get(),depth=get(),nb=get();ck(0<n&&n<=256&&0<w&&w<100000&&0<d&&d<=1024&&0<s&&0<depth&&nb>=0,"dimensions"); if(!N){N=n;W=w;D=d;R=2*N*N*W;index.assign(R,-1);}ck(n==N&&w==W&&d==D,"incompatible dimensions");
 for(int k=0;k<nb;k++){int r=ids(get()),nt=get(),nd=get();ck(nt>0&&nt<=D&&nd>=0,"block");Block z{r};for(int i=0;i<nt;i++){int l=get(),h=get();ck(0<=l&&l<h&&h<=D,"target");z.target.emplace_back(l,h);for(int a=l;a<h;a++){ck(sup[r][a]<UINT_MAX,"support overflow");sup[r][a]++;}}
  int prev=-1;for(int i=0;i<nd;i++){int j=ids(get()),l=get(),h=get();ck(0<=l&&l<h&&h<=D,"donor");z.dep.push_back({j,l,h});if(j!=prev)rev[j].push_back(b.size());prev=j;} b.push_back(move(z));}
 ck(f.peek()==EOF,"trailing");cerr<<"loaded "<<argv[file]<<" blocks="<<nb<<" rows="<<row.size()<<" shape="<<s<<" depth="<<depth<<"\n";}
 auto usable=[&](Dep z){for(int a=z.l;a<z.h;a++)if(!sup[z.r][a])return false;return true;};
 long long total=0;for(auto&v:sup)for(U c:v)total+=c!=0;
 deque<int>q;auto enqueue=[&](int k,int t){if(b[k].live&&b[k].queued<0){b[k].queued=t;q.push_back(k);}};
 for(int k=0;k<(int)b.size();k++)for(auto z:b[k].dep)if(!usable(z)){enqueue(k,1);break;}
 long long live=total,removed=0,layerRemoved=0,layerAtoms=0;int prevlayer=0;vector<long long>remain{total};
 while(!q.empty()){int k=q.front();q.pop_front();auto&x=b[k];if(!x.live)continue; int layer=x.queued;ck(layer>=prevlayer,"nonmonotone layer");if(layer!=prevlayer){if(prevlayer){cout<<"layer "<<prevlayer<<" blocks "<<layerRemoved<<" atoms "<<layerAtoms<<" remain "<<live<<"\n";remain.push_back(live);}prevlayer=layer;layerRemoved=layerAtoms=0;}
 x.live=false;removed++;layerRemoved++;bool loss=false; for(auto [l,h]:x.target)for(int a=l;a<h;a++){ck(sup[x.r][a]>0,"support underflow");if(--sup[x.r][a]==0){death[x.r][a]=layer;live--;layerAtoms++;loss=true;}}
 if(loss)for(int j:rev[x.r])if(b[j].live&&b[j].queued<0)for(auto z:b[j].dep)if(z.r==x.r&&!usable(z)){enqueue(j,layer+1);break;}}
 if(prevlayer){cout<<"layer "<<prevlayer<<" blocks "<<layerRemoved<<" atoms "<<layerAtoms<<" remain "<<live<<"\n";remain.push_back(live);}cout<<"FINAL blocks "<<b.size()<<" removed "<<removed<<" atoms "<<total<<" core "<<live<<" layers "<<prevlayer<<"\n";
 // Materialize rational-grid masks of late surviving atoms. A layer mask is
 // not a closure proof; it merely provides a smaller candidate to recheck.
 for(int t=0;t<=prevlayer;t++)if(t==prevlayer||t==0||t==1||t==2||t==3||t==4||t==5||t%5==0||t>=prevlayer-2){ofstream o(pref+".layer"+to_string(t)+".rows");ck(bool(o),"out");long long count=0;for(int r=0;r<R;r++){int i=index[r];if(i>=0){int a=0;auto ok=[&](int j){return sup[i][j]||death[i][j]>t;};while(a<D){while(a<D&&!ok(a))a++;int l=a;while(a<D&&ok(a))a++;if(l<a){o<<l<<' '<<a<<' ';count+=a-l;}}}o<<'\n';}cout<<"mask "<<t<<" atoms "<<count<<"\n";}
 // Record exact death layer for active target atoms, useful for an independent
 // recomputation. Donor-only absent atoms carry -1, surviving atoms carry 0.
 ofstream out(pref+".rank");for(size_t i=0;i<row.size();i++){for(int a=0;a<D;a++)if(death[i][a]>0||sup[i][a])out<<row[i]<<' '<<a<<' '<<(sup[i][a]?0:death[i][a])<<'\n';}
 return 0;
}catch(exception&e){cerr<<e.what()<<'\n';return 1;}
