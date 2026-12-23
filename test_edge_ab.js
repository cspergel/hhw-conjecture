// Unreviewed research checks. Run with Node beside test_pair_seventh.js.
'use strict'
const {fail,screen,child,check,count,cache}=require('./test_pair_seventh.js')
const one=[26,[7,28,224,1792,14336,114688]],queries={A1:131073,C1:131104,AB0:9,AB1:131081,A2:393217,A3:917505,C2:393248,F3:917504,F4:1966080,F5:4063232};
function iso([n,p],[m,r]){
 if(n!==m||p.length!==r.length)return false
 function cols(a){
  return Array.from({length:n},(_,i)=>a.reduce((v,x)=>v*2+((x>>i)&1),0)).sort((x,y)=>x-y).join(',')
 }
 const key=cols(p)
 const weight=x=>x.toString(2).replace(/0/g,'').length
 function match(a,left){
  if(!left.length)return cols(a)===key
  return left.some(x=>weight(x)===weight(p[a.length])&&p.filter(y=>y&p[a.length]).length===r.filter(y=>y&x).length&&a.every((y,i)=>weight(y&x)===weight(p[i]&p[a.length]))&&match([...a,x],left.filter(y=>x!==y)))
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


const u=child(one,queries.AB0,'M')
check(count(8,...u),44793)
const rows=[[32773,'H'],[9,'H',65,513,4097,12,68,516,4100],
 [98305,'H',98308],[32776,'M',32832,33280,36864],[229376,'M']]
menu(8,u,16,6,rows.flatMap(([a,t,...b])=>equiv(u,a,t,b)))
for(let [a,t] of rows)reject(8,child(u,a,t),15,8)
