// Only candidate pruning: a missing portion of a normalized row atom at
// one exact shape/ratio parameter rules out uniform coverage of that atom.
// Does not prove a spectral gap.
#define WIDTH_AS_LIBRARY
#include "shape_product.cpp"
#include "run-mask.hpp"
#include <map>
#include <chrono>
unordered_map<int,Row> P,Want;
unordered_map<int,int> consumers;
int main(int argc,char**argv)try{
 check(argc==8,"chart rows seed output depth maxrows seconds");
 ifstream f(argv[3],ios::binary);auto get=[&](){uint32_t v;f.read((char*)&v,4);check(bool(f),"seed truncated");return int(v);};
 check(get()==0x48535031,"magic");int n=get(),w=get(),d=get();G=get();S=get();int prevdepth=get(),root=get(),ra=get(),nb=get();
 depth=stoi(argv[5]);check(G==1&&S==16&&depth>=3&&depth<=6&&prevdepth>=depth,"settings");load(argv[1],argv[2]);check(N==n&&W==w&&D==d,"dim");load_shape_mask();
 for(int k=0;k<nb;k++){int r=get(),nt=get(),nd=get();check(nt>0&&nt<=D&&nd>=0,"seed block");for(int t=0;t<nt;t++){int a=get(),b=get();check(!row_overlaps(P[r],a,b),"duplicate");row_add(P[r],a,b);row_add(Want[r],a,b);}int last=-1;for(int t=0;t<nd;t++){int j=get(),a=get(),b=get();row_add(Want[j],a,b);if(j!=last)consumers[j]++;last=j;}}
 check(f.peek()==EOF,"seed end");row_add(Want[root],ra,ra+1);
 vector<pair<long long,int>> tasks;for(auto&[r,v]:Want){int x=0;for(auto [a,b]:row_difference(v,P[r]))x+=b-a;if(x)tasks.push_back({1LL*x*max(1,consumers[r]),r});}sort(tasks.rbegin(),tasks.rend());
 tree.resize(N);for(int i=0;i<N;i++)make_tree(i);
 vector<vector<vector<Range>>> box(N,vector<vector<Range>>(S+1));
 for(int i=0;i<N;i++)for(auto&a:tree[i])if(a.length==depth)for(int k=0;k<=S;k++)box[i][k].push_back({a.segments[k].left.lo,a.segments[k].right.hi});
 // Merge outward intervals per side before enumerating the sum.
 for(auto&v:box)for(auto&u:v){sort(u.begin(),u.end(),[](Range a,Range b){return a.lo<b.lo;});vector<Range> m;for(auto r:u){if(m.empty()||r.lo>m.back().hi)m.push_back(r);else m.back().hi=max(m.back().hi,r.hi);}u.swap(m);}
 auto points=[&](int s){vector<int>v;for(int k=0;k<=S;k++)if(shape_support.empty()||(k>0&&shape_support[s][k]>shape_support[s][k-1])||(k<S&&shape_support[s][k+1]>shape_support[s][k]))v.push_back(k);return v;};
 ofstream out(argv[4]);int limit=stoi(argv[6]);double sec=stod(argv[7]);auto start=chrono::steady_clock::now();auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
 long long tested=0,lost=0,pairs=0,rows=0;for(auto [score,r]:tasks){if(rows>=limit||elapsed()>=sec)break;int g=r/W,k=r%W,i=g/2/N,j=g/2%N,sign=g%2;
   auto x=points(i),y=points(j);if(x.empty()||y.empty())continue;
   vector<array<int,3>>params{{x[x.size()/2],y[y.size()/2],T/2}};for(int a:{x.front(),x.back()})for(int b:{y.front(),y.back()})for(int t:{0,T})params.push_back({a,b,t});
   Row remain=row_difference(Want[r],P[r]);for(auto[a,b]:remain)tested+=b-a;
   for(auto p:params){if(remain.empty())break;Int lam=cuts[k*T+p[2]],den=Q+lam;vector<Range> v;
     for(auto a:box[i][p[0]])for(auto b:box[j][p[1]]){if(sign)b={Q-b.hi,Q-b.lo};Range t={floor_q(Wide(Q)*a.lo+Wide(lam)*b.lo,den),ceil_q(Wide(Q)*a.hi+Wide(lam)*b.hi,den)};pairs++;v.push_back(t);}
     sort(v.begin(),v.end(),[](Range a,Range b){return a.lo<b.lo;});vector<Range> u;for(auto a:v){if(u.empty()||a.lo>u.back().hi)u.push_back(a);else u.back().hi=max(u.back().hi,a.hi);}
     Row next;size_t q0=0;for(auto[l,h]:remain)for(int z=l;z<h;z++){Int lo=Int(z)*Q,hi=Int(z+1)*Q;while(q0<u.size()&&D*u[q0].hi<lo)q0++;bool good=q0<u.size()&&D*u[q0].lo<=lo&&hi<=D*u[q0].hi;if(good)row_add(next,z,z+1);}
     for(auto [l,h]:row_difference(remain,next)){out<<r<<' '<<l<<' '<<h<<' '<<p[0]<<' '<<p[1]<<' '<<p[2]<<' '<<depth<<'\n';lost+=h-l;}remain.swap(next);
   }
   rows++;if(rows%256==0){out.flush();cout<<"rows "<<rows<<" tested "<<tested<<" lost "<<lost<<" pairs "<<pairs<<" seconds "<<elapsed()<<endl;}
 }
 cout<<"FINAL rows "<<rows<<" tested "<<tested<<" lost "<<lost<<" pairs "<<pairs<<" seconds "<<elapsed()<<endl;
}catch(exception&e){cerr<<e.what()<<endl;return 1;}
