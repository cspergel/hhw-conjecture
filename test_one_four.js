// Unreviewed research checks for ONE_FOUR.md.
'use strict'
const {check,child,screen,count,fail,cache}=require('./test_pair_seventh.js')
const one=[26,[3,13,50,448,3584,28672]]
const u=child(one,491520,'H')
check(count(8,...u),52380)
function sort(a){return a.slice().sort((x,y)=>x-y)}
function verifyOrbit(state,query,expected,swaps){
 let orbit=new Set([query])
 for(const pairs of swaps){
  function image(x){
   for(const [a,b] of pairs)if(!!(x&a)!==!!(x&b))x^=a|b
   return x
  }
  check(sort(state[1].map(image)),sort(state[1]))
  for(const v of [...orbit])orbit.add(image(v))
 }
 check(sort([...orbit]),sort(expected))
 return expected
}
const ends=[[1,2],[4,16],[8,32]]
const triples=[[[64,512],[128,1024],[256,2048]],[[64,4096],[128,8192],[256,16384]]]
const expected=[20,1605632,
 ...verifyOrbit(u,68,[68,516,4100,80,528,4112],[ends,...triples]),
 ...verifyOrbit(u,32772,[32772,32784],[ends]),
 ...verifyOrbit(u,32832,[32832,33280,36864],triples),
 ...verifyOrbit(u,1572928,[1572928,1573376,1576960],triples)]
check(sort(screen(8,u,16,6)),sort(expected))
for(const [a,t] of [[20,'M'],[68,'H'],[32772,'M'],[32832,'H'],[1605632,'M']]){
 check(fail(8,child(u,a,t),15,7),true)
 cache.clear()
}
const v=child(u,1572928,'M')
check(v,[23,[3,192,13,50,1792,14336,245760]])
check(v[1].filter(x=>x&192),[192])
const reduced=child([22,v[1].filter(x=>x!==192)],0,'M')
check(reduced,[22,[3,13,50,448,3584,61440]])
check(count(7,...reduced),12792)
check(screen(7,reduced,14,7),[196612,196624,200704])
verifyOrbit(reduced,196612,[196612,196624],[ends])
for(const [a,total] of [[196612,6036],[200704,5994]]){
 const m=child(reduced,a,'M')
 check(count(7,...m),total)
 check(screen(7,m,13,7),[])
 cache.clear()
}
