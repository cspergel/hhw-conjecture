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



const u=child(one,queries.A3,'H')
check(count(8,...u),54027)
const direct=[[1048586,'M'],[1179650,'M'],[7340034,'M'],[40,'H',264,2056,16392],
 [131080,'M'],[393216,'H']]
menu(8,u,16,5,[
 ...direct.flatMap(([q,t,...b])=>equiv(u,q,t,b)),
 ...equiv(u,34,'H',[258,2050,16386]),
 ...equiv(u,131104,'M',[131328,133120,147456]),
 ...equiv(u,3145760,'M',[3145984,3147776,3162112]),7471104
])
for(const [q,t] of direct)reject(8,child(u,q,t),15,7)

// Reuse the obstructions of test_ac_quad and test_edge_c1.
const ac=[26,[3,13,50,448,3584,28672,98308]]
check(iso(child(u,34,'H'),child(ac,917512,'H')),true)
check(proj(child(u,131104,'M'),15),[7,[23,[7,28,224,1792,14336,49153]],14])

const w=child(u,7471104,'M')
check(count(8,...w),24678)
menu(8,w,15,6,equiv(w,34,'M',[258,2050,16386]))
reject(8,child(w,34,'M'),14,8)

const [k,v,h]=proj(child(u,3145760,'M'),15)
check([k,v,h,count(k,...v)],[7,[22,[7,28,224,1792,14336,114689]],14,13419])
const rows=[[34,'H',258,2050],[16392,'M'],[393224,'M'],[16416,'H',16640,18432],[1966080,'H']]
menu(k,v,h,6,rows.flatMap(([q,t,...b])=>equiv(v,q,t,b)))
for(const [q,t] of rows)reject(k,child(v,q,t),13,8)
