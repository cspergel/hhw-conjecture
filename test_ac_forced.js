// Unreviewed research checks. Run with Node beside test_pair_seventh.js.
'use strict'
const {fail,screen,child,check,count,cache}=require('./test_pair_seventh.js')
const ac=[26,[3,13,50,448,3584,28672,98308]]
const p=child(ac,131096,'M')
const e=child(p,8208,'H')
const miss=child(e,98336,'M')
check(miss,[20,[3,5,10,48,4112,448,3584,12292]])
check(count(8,...miss),6123)
check(miss[1].filter(x=>x&48),[48,4112])
check(fail(8,miss,13,13),true)
cache.clear()

// Independent split counts by filtering explicit supports. All active
// positions keep their original bit numbers, including after misses.
function bits(x){let n=0;while(x){x&=x-1;n++}return n}
function enumerate(n,k,p){
 const a=[]
 for(let x=(1<<k)-1;x<(1<<n);){
  let pass=true
  for(let y of p)if(!(x&y)){pass=false;break}
  if(pass)a.push(x)
  const b=x&-x,r=x+b
  x=r|(((r^x)>>>2)/b)
 }
 return a
}
const mem=new Map()
function lower(k,z,h,d=h,show=false){
 const [n,p]=z
 return solve(k,(1<<n)-1,p,enumerate(n,k,p),h,d,show)
}
function solve(k,live,p,a,h,d,show){
 if(a.length>2**h)return true
 if(a.length<=1)return false
 let mask=0,shared=0
 for(let x of p){shared|=mask&x;mask|=x}
 for(let x of p)if(!(x&shared)&&bits(x)<=2){
  const bit=x&-x
  return solve(k-1,live^bit,p.filter(y=>x!==y),a.filter(y=>y&bit),h+1-bits(x),d,show)
 }
 if(!d)return false
 const hash=[k,live,h,...p].join(',')
 let was=mem.get(hash)
 if(!show&&was!==undefined&&(was>0?was<=d:-was>=d))return was>0
 const cap=2**(h-1),min=Math.max(1,a.length-cap)
 let cls=[live]
 for(let x of p)for(let i=cls.length-1;i>=0;i--){
   let y=cls[i]&x
   if(y&&y!==cls[i]){cls[i]^=y;cls.push(y)}
 }
 cls.sort((x,y)=>(x&-x)-(y&-y))
 function clean(r){
  return r.filter((x,i)=>!r.some((y,j)=>i!==j&&(x&y)===y&&(x!==y||j<i)))
 }
 const all=[]
 function rec(start,q,list){
  for(let i=start;i<cls.length;i++){
   let r=q,b=list
   for(let t=cls[i];t;t&=t-1){
    let x=t&-t
    r|=x
    const m=[]
    for(let y of b)if(!(y&x))m.push(y)
    if(m.length<min)break
    // If this item cannot occur on the partial miss, neither can
    // any remaining item from the same membership class.
    if(m.length===b.length)break
    b=m
    if(m.length<=cap){
     const hit=a.filter(y=>y&r)
     const ms=clean(p.map(z=>z&~r)),hs=clean(p.concat(r))
     let bad=false
     for(let l=Math.min(d-1,1);;l=Math.min(d-1,l*2+1)){
      if(m.length>hit.length?
       solve(k,live^r,ms,m,h-1,l)||solve(k,live,hs,hit,h-1,l):
       solve(k,live,hs,hit,h-1,l)||solve(k,live^r,ms,m,h-1,l)){bad=true;break}
      if(l===d-1)break
     }
     if(!bad){if(!show)return true;all.push(r)}
    }
    if(rec(i+1,r,b))return true
   }
  }
  return false
 }
 const result=!rec(0,0,a)
 if(show)return all
 if(mem.size>500000)mem.clear()
 mem.set(hash,result?d:-d)
 return result
}

check(enumerate(20,8,miss[1]).length,6123)
check(lower(8,miss,13,13),true)
// The previously constructed four-pair family fits at height 14.
mem.clear()
const four=child(p,106496,'M')
check(lower(8,four,13,0),true)
for(const t of 'MH')check(lower(8,child(four,16392,t),13,13),false)
