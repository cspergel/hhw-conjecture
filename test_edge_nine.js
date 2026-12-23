// Unreviewed research checks for EDGE_NINE.md.
'use strict'
const {child,count,check,screen,fail,cache} = require('./test_pair_seventh')
const edge = [26,[7,28,224,1792,14336,114688,131081,786464]]
function menu(k,u,h,expected){
  check(screen(k,u,h,7).sort((a,b)=>a-b),expected.sort((a,b)=>a-b))
  cache.clear()
}
function reject(k,u,h,d){
  check(fail(k,u,h,d),true)
  cache.clear()
}
// Check an explicit permutation on every old pool and on the query.
function exchange([n,p],q,r,pairs){
  let used=0
  for(const [a,b] of pairs){
    check(a>0 && b>0 && a!==b,true)
    check([a&(a-1),b&(b-1),(a|b)&used],[0,0,0])
    used|=a|b
  }
  check(used<2**n,true)
  function move(x){
    return pairs.reduce((v,[a,b])=>v|(x&a?b:0)|(x&b?a:0),x&~used)
  }
  check(p.map(move).sort(),p.slice().sort())
  check(move(q),r)
}
function within(){
  const v=child(edge,1048594,'M')
  check(v,[23,[3,6,56,448,3584,28672,32773,196616]])
  check(count(8,...v),12879)
  const sides=[[16,65536],[32,131072]]
  const isolates=[[],[[64,512],[128,1024],[256,2048]],
    [[64,4096],[128,8192],[256,16384]]]
  const rows=[327696]
  for(const swaps of isolates){
    const bit=swaps.length?swaps[0][1]:64
    for(const q of [80,65600,786496]){
      const r=q-64+bit
      exchange(v,q===65600?80:q,r,q===65600?[...swaps,...sides]:swaps)
      rows.push(r)
    }
  }
  menu(8,v,14,rows)
  reject(8,child(v,327696,'M'),13,8)
  const [n,p]=child(v,786496,'M')
  check([n,p.filter(x=>x&192)],[20,[192]])
  const w=child([19,p.filter(x=>x!==192)],0,'M')
  check(w,[19,[3,6,56,448,3584,4101,24584]])
  check(count(7,...w),3165)
  menu(7,w,12,[98320,106496])
  exchange(w,98320,106496,[[16,8192],[32,16384]])
  reject(7,child(w,98320,'M'),11,9)
  reject(8,child(v,80,'H'),13,8)
}
function across(){
  const v=child(edge,1048642,'M')
  check(v,[23,[3,48,14,448,3584,28672,32773,196624]])
  check(count(8,...v),13149)
  menu(8,v,14,[262148,327712,786464,65600,66048,69632])
  exchange(v,65600,66048,[[64,512],[128,1024],[256,2048]])
  exchange(v,65600,69632,[[64,4096],[128,8192],[256,16384]])
  for(const q of [262148,327712,786464,65600])
    reject(8,child(v,q,'M'),13,8)
}
function common(){
  const target=[20,[3,48,8208,14,448,3584,4101]]
  function contract([n,p],pair){
    check(p.filter(x=>x&pair),[pair])
    check(pair.toString(2).replace(/0/g,'').length,2)
    return child([n-1,p.filter(x=>x!==pair)],0,'M')
  }
  const v=child(edge,1048642,'M')
  check(contract(child(v,65600,'M'),192),target)
  for(const [q,r,s] of [[258,81952,327712],[320,81922,327682]]){
    const miss=child(edge,q,'M')
    const w=contract(miss,384)
    check(child(w,r,'M'),target)
    check(s&384,0)
    const next=child(miss,s,'M')
    check(contract(next,192),target)
  }
  check(count(7,...target),3351)
  menu(7,target,12,[])
}
common()
across()
within()
