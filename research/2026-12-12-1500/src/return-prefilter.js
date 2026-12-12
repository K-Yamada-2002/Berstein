const screen=(r,num,den)=>{
const m=3**r,N=m*m;
const band=Array.from({length:m},(_,k)=>{
 let p=5,q=19,h=4,j=5;
 for(let i=0;i<r;i++){let d=k%3+1;k=Math.floor(k/3);[p,q]=[q,d*q+p];[h,j]=[j,d*j+h];}
 return p*j<h*q?[p,q,h,j]:[h,j,p,q];
});const rev=new Uint32Array(m);for(let k=0;k<m;k++){let x=k,v=0;for(let i=0;i<r;i++,x=Math.floor(x/3))v=3*v+x%3;rev[k]=v}
const flags=new Uint8Array(3*N);const peaks=[];
for(let l=0;l<m;l++){const [a,b,c,d]=band[rev[l]];for(let z=0;z<3;z++){let t=num-(z+1)*den;for(let h=0;h<m;h++){let [A,B,C,D]=band[h];if((a*B+A*b)*den<=t*b*B){let e=(3*l+z)*m+h;flags[e]=1;if((c*D+C*d)*den>=t*d*D)peaks.push(e)}}}}
const seen=new Uint8Array(N),ord=new Uint32Array(N),st=new Uint32Array(N),next=new Uint8Array(N);let o=0;
for(let s=0;s<N;s++){if(seen[s])continue; seen[s]=1;let j=0;st[0]=s;next[0]=0;while(j>=0){let v=st[j],i=next[j]++;if(i===3){ord[o++]=v;j--;continue}let e=v*3+i,w=e%N;if(flags[e]&&!seen[w]){seen[w]=1;st[++j]=w;next[j]=0;}}}
let id=0;const comp=new Uint32Array(N),sizes=[0];
for(let i=N-1;i>=0;i--){let s=ord[i];if(comp[s])continue;comp[s]=++id;let j=0;st[0]=s;let n=0;while(j>=0){let v=st[j--];n++;for(let k=0;k<3;k++){const e=k*N+v;const w=Math.floor(e/3);if(flags[e]&&!comp[w]){comp[w]=id;st[++j]=w;}}}sizes.push(n)}
const viable = forward=>{
 const live=new Uint8Array(N);let a=0,b=0;
 for(let v=0;v<N;v++){if(sizes[comp[v]]>1||([0,1,2].some(k=>flags[v*3+k]&&(v*3+k)%N===v))){live[v]=1;st[b++]=v;}}
 while(a<b){const v=st[a++];for(let k=0;k<3;k++){let e=forward?v*3+k:k*N+v, w=forward?e%N:Math.floor(e/3);if(flags[e]&&!live[w]){live[w]=1;st[b++]=w;}}}
 return live;
};
const from=viable(true),to=viable(false);
const through=peaks.filter(e=>from[Math.floor(e/3)]&&to[e%N]);
const valid=peaks.filter(e=>comp[Math.floor(e/3)]===comp[e%N]);
const word=e=>e.toString(3).padStart(2*r+1,'0').replace(/./g,d=>String(+d+1));
const best={};
const prev=new Int32Array(N);
for(const e of valid){
 const collar=word(e).slice(r-2,r+3), source=Math.floor(e/3), start=e%N;
 prev.fill(-1);prev[start]=e;let from=0,end=1;st[0]=start;
 while(from<end&&prev[source]===-1){const u=st[from++];for(let k=0;k<3;k++){
  const ed=u*3+k,v=ed%N;if(!flags[ed]||comp[v]!==comp[source]||prev[v]!==-1)continue;
  prev[v]=ed;st[end++]=v;
 }}
 if(source!==start&&prev[source]===-1)throw Error('SCC BFS mismatch');
 let path=[],u=source;
 while(u!==start){const ed=prev[u];path.push(ed%3+1);u=Math.floor(ed/3)}
 path.reverse();const period=[e%3+1,...path].join('');
 if(!best[collar]||period.length<best[collar].period.length||period.length===best[collar].period.length&&period<best[collar].period)
   best[collar]={edge:word(e),period};
}
const outside=peaks.filter(e=>comp[Math.floor(e/3)]!==comp[e%N]);
return {r,local:peaks.length,cyclic:valid.length,through:through.length,best,transient:through.filter(e=>comp[Math.floor(e/3)]!==comp[e%N]).slice(0,4).map(word),samples:valid.slice(0,4).map(word),reject:outside.slice(0,4).map(word),scc:[...new Set(valid.map(e=>comp[e%N]))].map(i=>sizes[i]).sort((a,b)=>b-a),collar:[...new Set(valid.map(e=>word(e).slice(r-2,r+3)))].sort()};
};
for(const [n,d] of [[1679,400],[1681,400],[2109,500],[211,50]])console.log(JSON.stringify({target:[n,d],...screen(6,n,d)}));
