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
const p=child(ac,131096,'M')
check(iso(p,child(ac,163848,'M')),true)
check(count(8,...p),22059)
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
menu(8,p,15,7,[8200,32776,106496,229376,491520,
 ...orbit(p,144,'H',[1040,1152]),...orbit(p,8208,'H',[8320,9216]),
 ...orbit(p,32784,'M',[32896,33792]),...orbit(p,98320,'H',[98432,99328])])
// Prior projections in AC_END and AC_MISSES.
check(iso(project(p,32776,2),[20,[3,26,224,1792,14336]]),true)
check(iso(project(p,32784,48),[20,[3,5,10,112,896,3076]]),true)
check(iso(child(p,229376,'M'),[20,child(ac,24,'M')[1]]),true)
function rows(a,answers){
 const u=child(p,a,'H')
 menu(8,u,14,6,answers.flatMap(([q,t,...rest])=>orbit(u,q,t,rest)))
 for(const [q,t] of answers){
  check(fail(8,child(u,q,t),13,7),true)
  cache.clear()
 }
}
const m=child(p,144,'H')
menu(8,m,14,6,orbit(m,8224,'M',[8448]))
menu(8,child(m,8224,'M'),13,7,[])
rows(8200,[[98320,'H',98432,99328],[491520,'M']])
rows(98320,[[8200,'H'],[8224,'M'],[32800,'M'],[393248,'M'],[40960,'M'],[401408,'M'],[425984,'M'],[1966080,'M']])
rows(491520,[[8200,'M'],[32776,'H'],[1572872,'M'],[8208,'H',8320,9216],
 [32784,'H',32896,33792],[1572880,'M',1572992,1573888]])

// If 8208 hits, only 98336 remains after symmetry.
const e=child(p,8208,'H')
menu(8,e,14,6,[16392,32776,98336,114688,491520,
 ...orbit(e,160,'H',[1056]),...orbit(e,16512,'M',[17408]),
 ...orbit(e,32896,'M',[33792])])
for(const [q,t] of [[32776,'M'],[160,'H'],[32896,'M'],[114688,'M'],[491520,'H']]){
 check(fail(8,child(e,q,t),13,7),true)
 cache.clear()
}
check(iso(project(e,16392,2),[20,[3,5,10,112,896,3076]]),true)
const f=project(e,16512,384)
check(count(7,...f),3212)
menu(7,f,12,7,[])
const g=child(e,98336,'H')
menu(8,g,13,7,[393224,163904,917568,180224,
 ...orbit(g,192,'H',[1088]),...orbit(g,393344,'H',[394240])])

// If 106496 misses, retain two classes modulo path reversal
// and permutations of the three isolated triples.
const r=child(p,106496,'M')
menu(8,r,14,6,[114688,
 ...orbit(r,8,'M',[8192]),...orbit(r,24,'H',[136,1032,8208,8320,9216]),
 ...orbit(r,16392,'H',[24576]),...orbit(r,144,'H',[1040,1152]),
 ...orbit(r,16400,'H',[16512,17408]),...orbit(r,49168,'H',[49280,50176])])
for(const [q,t] of [[8,'M'],[24,'H'],[144,'H'],[49168,'H'],[114688,'H']])
 menu(8,child(r,q,t),13,7,[])
menu(8,child(r,16392,'H'),13,7,[32784,32896,33792,40960,49152])
menu(8,child(r,16400,'H'),13,7,[1,40,32776,160,1056,8224,16416,98336,32896,33792,40960,49152,229376])

check(iso(child(g,192,'M'),child(g,1088,'M')),true)
for(const q of [192,163904,917568]){
 check(fail(8,child(g,q,'M'),12,12),true)
 cache.clear()
}
check(count(8,...g),6822)
check(r,[20,[3,5,10,8196,112,896,7168]])
