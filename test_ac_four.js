// Unreviewed research tests for AC_CHAIN.md.
'use strict'
const {check,screen,fail,count,child,cache}=require('./test_pair_seventh.js')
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

const ac=[26,[3,13,50,448,3584,28672,98308]]
function menu(k,u,h,d,expected){
 const sorted=l=>l.slice().sort((a,b)=>a-b)
 check(sorted(screen(k,u,h,d)),sorted(expected))
 cache.clear()
}
function project(u,q,mask){
 const [n,r]=child(u,q,'M')
 check(r.filter(x=>x&mask),[mask])
 return child([n-1,r.filter(x=>x!==mask)],0,'M')
}
function orbit(u,q,t,others){
 for(const a of others)check(iso(child(u,q,t),child(u,a,t)),true)
 return [q,...others]
}

const u=child(ac,917520,'H')
check(count(8,...u),29241)
const cases=[
 [131112,'H',5],[1081352,'M',5],[1048592,'H',5],[7340064,'M',5],
 [131136,'H',6,131584,135168],[163840,'M',5],[7471104,'M',6],
 [393216,'M',5],[32505856,'M',5]]
menu(8,u,15,4,[1081376,...orbit(u,3145792,'M',[3146240,3149824]),
 ...cases.flatMap(([q,t,d,...a])=>orbit(u,q,t,a))])
for(const [q,t,d] of cases){
 check(fail(8,child(u,q,t),14,d),true)
 cache.clear()
}
const v=project(u,3145792,192)
check(count(7,...v),7539)
menu(7,v,13,7,[])
const w=child(u,1081376,'M')
check(count(8,...w),14040)
menu(8,w,14,7,[])
