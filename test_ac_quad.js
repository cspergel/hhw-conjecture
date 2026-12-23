// Unreviewed research checks. Run with Node beside test_pair_seventh.js.
'use strict'
const {fail,screen,child,check,count,cache}=require('./test_pair_seventh.js')
const ac=[26,[3,13,50,448,3584,28672,98308]]
function iso([n,p],[m,r]){
 if(n!==m||p.length!==r.length)return false
 function cols(a){
  return Array.from({length:n},(_,i)=>a.reduce((v,x)=>v*2+((x>>i)&1),0)).sort((x,y)=>x-y).join(',')
 }
 const key=cols(p)
 const weight=x=>x.toString(2).replace(/0/g,'').length
 function match(a,left){
  if(!left.length)return cols(a)===key
  return left.some(x=>weight(x)===weight(p[a.length])&&match([...a,x],left.filter(y=>x!==y)))
 }
 return match([],r)
}


function menu(k,u,h,d,list){
 const sort=a=>a.slice().sort((x,y)=>x-y)
 check(sort(screen(k,u,h,d)),sort(list))
 cache.clear()
}
function equiv(u,a,t,others){
 for(const b of others)check(iso(child(u,a,t),child(u,b,t)),true)
 return [a,...others]
}
function bits(x){let s=0;for(;x;x&=x-1)s++;return s}
function proj([n,r],h,k=8){
 for(let x of r)if(bits(x)<=2&&r.every(y=>y===x||!(x&y)))return proj([n-1,child([n-1,r.filter(y=>y!==x)],0,'M')[1]],h+1-bits(x),k-1)
 return [k,[n,r],h]
}
function reject(k,u,h,d){
 check(fail(k,u,h,d),true)
 cache.clear()
}
function cover(u,d,direct,rows){
 menu(8,u,15,d,[
  ...direct.flatMap(([q,t,l,...b])=>equiv(u,q,t,b)),
  ...rows.flatMap(([q,t,l,opts,...b])=>equiv(u,q,t,b))
 ])
 for(const [q,t,l] of direct)reject(8,child(u,q,t),14,l)
 for(const [q,t,l,opts] of rows){
  const [k,w,h]=proj(child(u,q,t),14)
  menu(k,w,h,l,opts.flatMap(([a,s,r,...b])=>equiv(w,a,s,b)))
  for(const [a,s,r] of opts)reject(k,child(w,a,s),h-1,r)
 }
}

const u=child(ac,917512,'H')
check(count(8,...u),28242)
cover(u,4,[
 [3145736,'H',5],[32832,'H',5,33280,36864],[3178496,'M',5],
 [32505856,'M',5],[1048584,'M',6],[7340048,'M',7],[1048624,'H',7],
 [3145792,'M',7,3146240,3149824],[163840,'M',7,393216],
 [7372800,'H',7],[7471104,'M',7]
],[
 [17,'M',7,[],1048577],[1179664,'M',7,[]],
 [80,'M',7,[[196640,'M',10,196864]],528,4112],
 [1081360,'M',7,[[32800,'H',8,33024,34816],[786464,'H',8,786688,788480]]],
 [131136,'M',7,[[80,'M',10,528],[196672,'M',10,197120]],131584,135168]
])
