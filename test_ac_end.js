// Research tests for AC_END.md.
'use strict'
const {check,fail,child,screen,count,cache}=require('./test_pair_seventh.js')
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

function project(u,q,mask){
 const [n,p]=child(u,q,'M')
 check(p.filter(x=>x&mask),[mask])
 return child([n-1,p.filter(x=>x!==mask)],0,'M')
}

const ac=[26,[3,13,50,448,3584,28672,98308]]
const u=child(ac,425984,'M')
function verify(k,v,h,a){
 check(screen(k,v,h,7),a)
 cache.clear()
}
verify(8,u,15,[72,520,4104,32776,196616,80,528,4112,196624,98304])
for(const [a,b,c,s] of [[72,520,4104,'M'],[80,528,4112,'H']]){
 for(const q of [b,c])check(iso(child(u,a,s),child(u,q,s)),true)
}
verify(8,child(u,80,'H'),14,[])
check(iso(child(u,196616,'M'),[20,child(ac,24,'M')[1]]),true)
const p=project(ac,72,96)
check(iso(project(u,72,96),child(p,24584,'M')),true)
const linked=[20,[3,26,224,1792,14336]]
for(const q of [32776,98304])check(iso(project(u,q,4),linked),true)
verify(7,linked,14,[36,260,2052,49156])
for(const q of [36,260,2052]){
 const m=child(linked,q,'M')
 const a=m[1].find(x=>x!==3 && x.toString(2).replace(/0/g,'').length===2)
 check(iso(project(linked,q,a),[17,[3,28,224,770]]),true)
}
verify(7,child(linked,49156,'M'),13,[])

const last=child(u,196624,'M')
verify(8,last,14,[32784,32800,33024,34816])
check(iso(project(last,32784,2),child(linked,49156,'M')),true)
for(const q of [33024,34816])check(iso(child(last,q,'M'),child(last,32800,'M')),true)
const finalState=project(last,32800,96)
check(finalState,[17,[3,18,2052,13,224,1792]])
check(count(7,...finalState),2721)
check(fail(7,finalState,12,12),true)
