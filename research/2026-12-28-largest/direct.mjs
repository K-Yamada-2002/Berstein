// Independent check. Direct rounded reciprocals, no trace formula, forbidden
// lists, suffix automaton, orientation reduction or greedy itineraries.
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'

const read = file => readFileSync(new URL(file, import.meta.url), 'utf8')
const words = file => read(file).trim().split(/\s+/)
const digits = '1234'
const U = 10n**70n
const rev = w => Array.from(w).reverse().join('')
const min = (a,b) => a < b ? a : b
const max = (a,b) => a > b ? a : b
const fixed = x => {
  const [a,b] = x.split('.')
  return BigInt(a+b.padEnd(70,'0'))
}
function arm(w) {
  let l = 0n, h = U
  for (let k=w.length-1; k>=0; --k) {
    const d = BigInt(w[k])*U
    assert(d>=U && d<=4n*U)
    ;[l,h] = [U*U/(d+h),(U*U-1n)/(d+l)+1n]
  }
  return [l,h]
}
function at(w,i) {
  const [a,b] = arm(rev(w.slice(0,i)))
  const [c,d] = arm(w.slice(i+1))
  const e = BigInt(w[i])*U
  return [e+a+c,e+b+d]
}
function periodic(w) {
  assert(/^[1234]+$/.test(w) && w.length<=19)
  let lo = 0n, hi = 0n
  const seq = w.repeat(2*Math.ceil(170/w.length)+1)
  const base = (seq.length-w.length)/2
  for (let j=0; j<w.length; ++j) {
    const [a,b] = at(seq.slice(base+j-170,base+j+171),170)
    lo = max(lo,a)
    hi = max(hi,b)
  }
  return [lo,hi]
}
function search(lo,hi,depth) {
  let rows = ['3','4']
  for (let n=1; n<=depth; ++n) {
    const out = []
    for (const row of rows) for (const a of digits) for (const b of digits) {
      const w = a+row+b
      const [l,h] = at(w,n)
      if (h<lo || l>hi) continue
      if (Array.from(w).some((_,i)=>at(w,i)[0]>min(hi,h))) continue
      out.push(w)
    }
    rows = out
  }
  return rows
}
function separated([,hi],[lo,]) {
  return hi<lo
}
function chain([first, ...rest],step) {
  let previous = first
  for (const p of rest) {
    assert(separated(previous,p) && p[1]-previous[0] <= step)
    previous = p
  }
}
function point(t) {return [fixed(t),fixed(t)]}
const core = ['4.521041','4.521263'].map(fixed)
assert.equal(search(...core,12).length,0)
const small = words('periods.txt')
assert.equal(small.length,31)
assert(small.every(w=>w.length<=13))
chain([point('4.521263'), ...small.map(periodic),point('4.528')],fixed('0.00021996'))
assert(fixed('4.521041')-fixed('4.521')<fixed('0.00021996'))
console.log('Empty core and 31 periodic witnesses verified')

// Encode the words independently of the Python certificate. Both arms point out.
const data = [
  [[':12121313',':13121213'],['1213444311:313121313111','13123131:213131113131']],
  [['1213443113:131213131113','1312311313:121313111313'],
   ['1213313121:313111313121','1312313121:313111313121']],
  [['12133313:121313111313','13123313:121313111313'],
   ['12132131312133313:121313111313','13123131:213131113131']],
  [['1213443113:131213131113','1312312313:121313111313'],
   ['1213444311:313121313111','1312311131:312131311131']]
]
function unpack(s) {
  const [a,b] = s.split(':')
  assert(b.length>0 && b.length%2===0)
  return {a,b,w:a+b.repeat(40)}
}
function impossible(w,hi,depth) {
  if (Array.from(w).some((_,i)=>at(w,i)[0]>hi)) return true
  return depth>0 && Array.from(digits).every(d=>impossible(w+d,hi,depth-1))
}
function extreme({a,b,w},side,hi) {
  // Every possible first deviation improving the endpoint already has
  // too large a height within a window, allowing two further letters.
  for (let n=12; n<a.length+16+b.length; ++n) {
    for (const d of digits) {
      if (d===w[n] || (d<w[n]) !== (n%2===side)) continue
      const v = w.slice(Math.max(0,n-16),n)+d
      assert(impossible(v,hi,2))
    }
  }
}
function seamAndRivals([x,y],lo) {
  const k = 19, z = '2'.repeat(2*k)
  const body = z+rev(x.w)+'3'+y.w+z
  const center = z.length+x.w.length
  for (let i=k; i<body.length-k; ++i) {
    if (i===center || body[i]<'3') continue
    assert(at(body.slice(i-k,i+1+k),k)[1] < lo)
  }
}
function radical([p,q,r],[a,b]) {
  // Check both inequalities by squaring, keeping track of signs.
  function fraction(s) {
    const [n,d='1'] = s.split('/')
    return [BigInt(n),BigInt(d)]
  }
  const [u,v] = fraction(p), [m,n] = fraction(q)
  assert(v>0n && n>0n && m!==0n)
  const A = v*m*U
  const rr = A*A*BigInt(r)
  const below = t => {
    const B = (v*t-u*U)*n
    return A>0n ? B<=0n || B*B<rr : B<0n && B*B>rr
  }
  assert(below(a) && !below(b))
}
function encloses([a,b],value) {
  assert(fixed(value)<=a && b<fixed(value)+10n**45n)
}
const report = JSON.parse(read('order.json'))
const gaps = []
let lastWidth = U
for (const [i,pair] of data.entries()) {
  const ends = pair.map(p=>p.map(unpack))
  const [l,r] = ends.map(([x,y])=>at(rev(x.w.slice(0,170))+'3'+y.w.slice(0,170),170))
  const width = [r[0]-l[1],r[1]-l[0]]
  assert(width[0]>U/100000n && width[1]<lastWidth)
  lastWidth = width[0]
  const record = report.gaps[i]
  encloses(l,record.left)
  encloses(r,record.right)
  encloses(width,record.width)
  const targets = new Set()
  for (const [j,end] of ends.entries()) {
    radical(record.radicals[j],[l,r][j])
    const [x,y] = end
    const t = rev(x.w.slice(0,12))+'3'+y.w.slice(0,12)
    targets.add(t)
    targets.add(rev(t))
    for (const arm of end) extreme(arm,j,r[1])
    if (i===0 && j===0) {
      const w = '31312121'
      assert.equal(rev(x.w.slice(0,80))+'3'+y.w.slice(0,79),w.repeat(20))
      const h = periodic(w)
      assert(h[0]<=l[1] && l[0]<=h[1])
      radical(record.radicals[0],h)
    } else seamAndRivals(end,l[0])
  }
  const rows = search(l[0],r[1],17)
  assert.deepEqual(new Set(rows.map(w=>w.slice(5,-5))),targets)
  gaps.push([l,r])
  console.log('Rank',i+1,'oriented windows',rows.length)
}

const full = words('chain.txt').map(periodic)
assert.equal(full.length,847)
let start = point('4.52'), index = 0
for (const j of [0,3,1,2,4]) {
  const [end,next] = j===4 ? [point('4.528')] : gaps[j]
  const segment = [start]
  while (index<full.length && separated(full[index],end)) segment.push(full[index++])
  chain([...segment,end],fixed('0.00000999'))
  start = next
}
assert.equal(index,847)
console.log('All eight endpoints, four exclusions and 847 periodic witnesses verified')
