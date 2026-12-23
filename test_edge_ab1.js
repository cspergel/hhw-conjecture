// Unreviewed research checks for EDGE_AB1.md. Run with Node.
'use strict'
const {child, count, screen, fail, check, cache} = require('./test_pair_seventh')
const start = [26,[7,28,224,1792,14336,114688]]
const triangle = child(start,131081,'H')
const tail = child(triangle,1835010,'H')
const edge = child(triangle,786464,'H')
const bits = x => x.toString(2).replace(/0/g,'').length
const sorted = a => a.slice().sort((x,y)=>x-y)

// Match rows, then compare the multiset of whole membership columns.
// The last row may mark a query, in which case it must stay last.
function same([n,a],[m,b],marked=false){
  check([n,a.length],[m,b.length])
  const cols = p => sorted(Array.from({length:n},(_,i)=>
    p.reduce((v,x)=>2*v+((x>>i)&1),0))).join(',')
  const key = cols(a)
  function match(p,left){
    if(!left.length)return cols(p)===key
    const x = a[p.length]
    return left.some(y=>(!marked || (x===a.at(-1))===(y===b.at(-1))) &&
      bits(x)===bits(y) && p.every((z,i)=>bits(z&y)===bits(a[i]&x)) &&
      match([...p,y],left.filter(z=>z!==y)))
  }
  check(new Set(a).size,a.length)
  check(new Set(b).size,b.length)
  check(match([],b),true)
}
function menu([n,p],h,rows){
  for(const [q,...others] of rows)
    for(const r of others)same([n,[...p,q]],[n,[...p,r]],true)
  check(sorted(screen(8,[n,p],h,6)),sorted(rows.flat()))
  cache.clear()
}
function reject(u,q,t,h,d){
  check(fail(8,child(u,q,t),h,d),true)
  cache.clear()
}
// Count by filling unoccupied positions, independently of inclusion-exclusion.
function audit([n,p],k,expected){
  const occupied=p.reduce((a,x)=>a|x,0)
  const free=n-bits(occupied)
  const ways=[1,...Array(k).fill(0)]
  for(let i=0;i<free;i++)for(let j=k;j>0;j--)ways[j]+=ways[j-1]
  let total=0
  for(let s=occupied;s;s=(s-1)&occupied){
    if(!p.every(x=>x&s))continue
    const left=k-bits(s)
    if(left>=0)total+=ways[left]
  }
  check(total,expected)
  check(count(k,n,p),expected)
}
function counts(){
  audit(triangle,8,50463)
  audit(tail,8,28377)
  audit(edge,8,27486)
  const [n,p]=child(tail,262176,'M')
  check(p.filter(x=>x&96),[96])
  check(n,24)
  audit(child([n-1,p.filter(x=>x!==96)],0,'M'),7,7209)
  audit([22,[7,28,224,1792,14336,16393]],7,12447)
}
function base(){
  check(count(8,...triangle),50463)
  menu(triangle,16,[
    [1,4,8],[18,131074,131088],[262162,393218,393232],
    [34,258,2050,16386,48,272,2064,16400,131104,131328,133120,147456],
    [786434,786448,917504],[1835010,1835024,1966080],
    [786464,786688,788480,802816],[8126464]
  ])
  reject(triangle,18,'M',15,7)
  reject(triangle,262162,'H',15,7)
  reject(triangle,8126464,'H',15,8)
  // Earlier obstructions, with exactly the same remaining budget.
  same(child(triangle,34,'H'),child([26,[3,13,50,448,3584,28672,98308]],163848,'H'))
  same(child(triangle,786434,'M'),child([23,start[1]],9,'H'))
  const shared = child(triangle,1,'H')
  check(shared[1],[1,14,112,896,7168,57344])
  check(fail(7,child([25,shared[1].slice(1)],0,"M"),15,8),true)
}
function four(){
  check(count(8,...tail),28377)
  menu(tail,15,[[17,131076],[48,272,2064,16400,131104,131328,133120,147456],
    [262176,262400,264192,278528],[2883584]])
  reject(tail,17,'H',14,8)
  reject(tail,48,'H',14,8)
  reject(tail,262176,'M',14,7)
  reject(tail,2883584,'M',14,7)
}
function onward(){
  check(count(8,...edge),27486)
  const [n,p]=child(triangle,786464,'M')
  check(p.filter(x=>x&96),[96])
  const small=child([n-1,p.filter(x=>x!==96)],0,'M')
  check(small,[22,[7,28,224,1792,14336,16393]])
  check(count(7,...small),12447)
  menu(edge,15,[
    [1,4,8],[1048594,1179650,1179664],
    [1048642,1048656,1310722,1310736,1179712,1441792],
    [258,2050,16386,272,2064,16400,131328,133120,147456],
    [320,2112,16448,262400,264192,278528],
    [7340034,7340048,7471104],[7340096,7602176],
    [3145984,3147776,3162112],[32505856]
  ])
  reject(edge,1,'H',14,8)
  for(const q of [7340034,7340096,3145984,32505856])reject(edge,q,'M',14,7)
}
for(const test of [counts,base,four,onward]){
  test()
  console.log(test.name,'passed')
}
