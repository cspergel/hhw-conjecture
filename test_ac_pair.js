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
 if(d===0){
  check(k,8)
  check([13,14].includes(h),true)
  check(u,h===14?child(tri,80,'H'):child(child(tri,80,'H'),640,'H'))
  return
 }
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

const u=child(ac,80,'H')
check(count(8,...u),27945)
const tri=child(ac,163848,'H')
check(child(u,163848,'H'),child(tri,80,'H'))
check(child(child(u,640,'H'),163848,'H'),child(child(tri,80,'H'),640,'H'))
// Use AC_TRIANGLE for both transpositions.
cover(u,6,[
 [131112,'M',7],[163872,'H',7],[917632,'H',7],[384,'M',7],[163848,'H',0]
],[
 [131208,'M',7,[]],[520,'M',7,[],4104],[917512,'M',7,[[196624,'M',8]]],
 [16,'M',7,[]],[131232,'M',7,[[136,'M',8,1032]]],[544,'M',7,[],4128],
 [917536,'M',7,[[196616,'M',8]]],[32896,'M',7,[]],[425984,'M',7,[]],
 [640,'H',6,[[163848,'H',0],[132352,'M',8]],4224],
 [393728,'H',6,[557088,525440,655488,3670144,3671040,1576960,3801088,16252928].map(a=>[a,'M',8]),397312]
])
