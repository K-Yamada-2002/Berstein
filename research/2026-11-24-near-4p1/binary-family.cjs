// Certificates for binary continued-fraction witnesses of the height 41/10.
const unit=[1n,0n,0n,1n];
function mul([a,b,c,d],[e,f,g,h]) {
  return [a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h];
}
const mat=w=>[...w].reduce((m,j)=>mul(m,[0n,1n,1n,BigInt(j)]),unit);
const same=(a,b)=>a.every((v,i)=>v===b[i]);
const neg=a=>a.map(x=>-x);
const check=(x,message)=>{if(!x)throw Error(message);};
const R=[-10n,11n,0n,10n], T=[7n,-9n,-8n,-4n];
const U="12", V="21";
check(same(mul(R,mat(U)),neg(mul(mat(V),T))),"prefix relation");
const pairs=[["12221","22112"],["1221122","2212211"],["122111112","221211111"],["122111212","221212111"]];
for(const [p,q] of pairs) {
  check(/^[12]+$/.test(p)&&/^[12]+$/.test(q),"alphabet");
  check(same(mul(T,mat(p)),mul(mat(q),T)),"commuting branch relation");
}
for (const [u] of pairs)for(const [v] of pairs){
  check(u===v||!u.startsWith(v),"prefix distinction");
}
// On I=[1/3,3/4], a branch with bottom row (c,d) has minimum
// derivative (4/(3c+4d))^2. The four integer bounds are for s=7/50.
const floors=[364n,251n,215n,195n];
for(const [i,[p]] of pairs.entries()){
  const [,,c,d]=mat(p);
  check(floors[i]**25n*(3n*c+4n*d)**7n<=1000n**25n*4n**7n,"dimension floor");
}
check(floors.reduce((a,b)=>a+b)>1000n,"dimension pressure");
// Arithmetic in Q(sqrt(13)) over a common denominator.
function fixedValue(w,[r,s,t]) {
 const [a,b,c,d]=mat(w);
 return (a*r+b*t)*t===r*(c*r+d*t)+13n*c*s*s&&
        a*s*t===s*(c*r+d*t)+r*c*s;
}
function maps(w,[r,s,t],[R,S,T]) {
 const [a,b,c,d]=mat(w);
 return (a*r+b*t)*T===R*(c*r+d*t)+13n*S*c*s&&
        a*s*T===S*(c*r+d*t)+R*c*s;
}
check(fixedValue(pairs[0][0],[-6n,5n,17n]),"left periodic fixed point");
check(fixedValue(pairs[0][1],[-13n,5n,12n]),"right periodic fixed point");
check(maps(U,[-6n,5n,17n],[11n,1n,20n]),"left arm");
check(maps(V,[-13n,5n,12n],[11n,-1n,20n]),"right arm");
console.log("Binary exact witnesses of 41/10: all matrix identities passed.");

// A stopping-cylinder cover also gives upper box dimension of X <= 3/20.
const upperThousandths=[362n,239n,202n,181n];
for(const [i,[p]] of pairs.entries()){
 const [,,c,d]=mat(p);
 check(upperThousandths[i]**10n*(c+3n*d)**3n>1000n**10n*27n,"upper pressure term");
}
check(upperThousandths.reduce((a,b)=>a+b)<1000n,"upper dimension pressure");
