const {hit,nodes,found}=(()=>{
const S=10n**15n, Q=S*S, I=[S/4n,4n*S/5n], C=[414213562373095n,414213562373096n];
const lo=4099995000000000, hi=4100005000000000, mesh=10000000, N=1000, dep=24;
const bans=process.argv[2].split(','), root=(process.argv[3]||'/').split('/');
const legal=w=>!bans.some(b=>w.includes(b));
const M0=[1n,0n,0n,1n], todo=[["","",M0,M0,I,I]], hit=Array(N);
const ceil=(a,b)=>(a+b-1n)/b;
function step([l,h],d) { const k=BigInt(d)*S; return [Q/(k+h),ceil(Q,k+l)]; }
function tails(w,T) {
  const R=Array(w.length+1); R[w.length]=T;
  for(let j=w.length-1;j>=0;j--) R[j]=step(R[j+1],w[j]); return R;
}
function add([a,b,c,d],z) { z=BigInt(z); return [b,a+z*b,d,c+z*d]; }
function bounds([a,b,c,d]) {
  const f=t=>[(a*t+b*S)*S,c*t+d*S];
  let [n,x]=f(I[0]), [m,y]=f(I[1]);
  if(n*y>m*x) { [n,m]=[m,n]; [x,y]=[y,x]; }
  return [n/x,ceil(m,y)];
}
let found=0, nodes=0;
while(todo.length && found<N && nodes<750000) {
  nodes++; const [x,y,A,B,X,Y]=todo.pop();
  if(!legal(x)||!legal(y)||![x,y].every((w,j)=>w.startsWith(root[j])||root[j].startsWith(w)))continue;
  if(root[0]===root[1]&&x.slice(0,y.length)>y.slice(0,x.length)) continue;
  const l=Math.max(lo,Number(3n*S+X[0]+Y[0])), h=Math.min(hi,Number(3n*S+X[1]+Y[1]));
  if(l>h) continue;
  let needed=false;
  for(let j=Math.floor((l-lo)/mesh);j<=Math.min(N-1,Math.floor((h-lo)/mesh));j++)
    if(!hit[j]) { needed=true; break; }
  if(!needed) continue;
  const w=[...x].reverse().join("")+"3"+y;
  let R=tails(w,I), L=I, reject=false;
  for(let j=0;j<w.length;j++) {
    if(j!==x.length && w[j]==="3" && 3n*S+L[0]+R[j+1][0]>BigInt(h)) { reject=true; break; }
    L=step(L,w[j]);
  }
  if(reject) continue;
  const end=x.length===dep && y.length===dep;
  if((h-l<=mesh*3 || end) && [x,y].every((w,j)=>w.startsWith(root[j])&&legal(w+"222222222"))) {
    R=tails(w,C); L=C; let p=18n*S/5n, q=p;
    for(let j=0;j<w.length;j++) {
      if(w[j]==="3") { const a=3n*S+L[0]+R[j+1][0], b=3n*S+L[1]+R[j+1][1]; if(a>p)p=a; if(b>q)q=b; }
      L=step(L,w[j]);
    }
    const u=Number(p), v=Number(q), k=Math.floor((u-lo)/mesh);
    if(k>=0 && k<N && !hit[k] && u>lo+k*mesh && v<lo+(k+1)*mesh) { hit[k]=w; found++; }
  }
  if(h-l<=mesh || end) continue;
  const left=y.length===dep || (x.length<dep && X[1]-X[0]>=Y[1]-Y[0]);
  for(const d of "123") if(left) { const T=add(A,d); todo.push([x+d,y,T,B,bounds(T),Y]); }
    else { const T=add(B,d); todo.push([x,y+d,A,T,X,bounds(T)]); }
}
return {nodes,hit,found};
})();
console.log(JSON.stringify({nodes,found}));
for(let j=0;j<hit.length;j++)if(hit[j])console.log(j+" "+hit[j]);
