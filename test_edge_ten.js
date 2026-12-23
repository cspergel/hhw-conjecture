// Unreviewed research checks for EDGE_TEN.md.
'use strict'
const {child,count,screen,fail,check,cache}=require('./test_pair_seventh')
const edge=[26,[7,28,224,1792,14336,114688,131081,786464]]
const sorted=a=>a.slice().sort((x,y)=>x-y)
function orbit([n,p],q,generators){
  const seen=new Set([q])
  for(const swaps of generators){
    const a=Array.from({length:n},(_,i)=>2**i)
    function move(x){
      return a.reduce((r,b)=>{
        const pair=swaps.find(s=>s.includes(b))
        return r | (x&b ? (pair ? pair[0]^pair[1]^b : b) : 0)
      },0)
    }
    check(sorted(a.map(move)),a)
    check(sorted(p.map(move)),sorted(p))
    for(const x of Array.from(seen))seen.add(move(x))
  }
  return [...seen]
}
function triangle(){
  const u=child(edge,258,'H')
  check(count(8,...u),14763)
  const T=[[1,4],[16,131072]]
  const E=[[64,262144],[128,524288]]
  const I=[[2048,16384],[4096,32768],[8192,65536]]
  const generators=[T,E,I]
  const direct=[[1048656,'M'],[1049104,'M'],[1179664,'M'],[1050112,'M'],
                [786496,'H'],[15729152,'H']]
  const left=[17,2064,2112,2560,1048768,3407936]
  const rows=[...left,...direct.map(([q])=>q)]
  const menu=rows.flatMap(q=>orbit(u,q,generators))
  check(menu.length,26)
  check(new Set(menu).size,26)
  check(sorted(screen(8,u,14,6)),sorted(menu))
  cache.clear()
  for(const [q,t] of direct){
    check(fail(8,child(u,q,t),13,7),true)
    cache.clear()
  }
}
function reduced(){
  const v=child(edge,258,'H')
  const miss=q=>child(v,q,'M')
  const menu=(k,u,h,rows)=>{
    check(sorted(screen(k,u,h,7)),sorted(rows))
    cache.clear()
  }
  function project([n,p],mask){
    check(p.filter(x=>x&mask),[mask])
    return child([n-1,p.filter(x=>x!==mask)],0,'M')
  }
  menu(8,miss(17),13,[])
  check(miss(786496),miss(1048768))
  const forced=project(miss(1048768),32)
  check(count(7,...forced),7113)
  menu(7,forced,13,[])
  const link=project(miss(2112),3072)
  check(count(7,...link),3779)
  menu(7,link,12,[65808,73984])
  check(orbit(link,65808,[[[1,4],[16,8192]]]),[65808,73984])
  const small=child(link,65808,'M')
  check(count(7,...small),1824)
  check(small,child(project(miss(2064),3072),65824,'M'))
  check(fail(7,small,11,9),true)
  cache.clear()
  const four=miss(3407936)
  check(count(8,...four),6969)
  menu(8,four,13,[262145,262148])
  check(orbit(four,262145,[[[1,4],[16,65536]]]),[262145,262148])
  const last=child(four,262145,'M')
  check(count(8,...last),3333)
  check(fail(8,last,12,9),true)
  cache.clear()
  return small
}
function twoLinks(){
  const u=child(child(edge,258,'H'),2064,'H')
  check(count(8,...u),7744)
  const flip=[[1,8],[2,16],[256,2048],[512,4096],[1024,8192]]
  // Swap the first two triangle vertices, keeping their shared item.
  const ends=[[64,262144],[128,524288]]
  const triples=orbit(u,262720,[flip])
  const wide=orbit(u,15728704,[ends])
  check(triples,[262720,266304])
  check(wide,[15728704,15990784])
  check(sorted(screen(8,u,13,6)),sorted([...triples,...wide]))
  cache.clear()
  check(fail(8,child(u,15728704,'M'),12,8),true)
  cache.clear()
}
function lastLink(){
  const u=child(child(edge,258,'H'),2064,'H')
  const w=child(u,262720,'M')
  check(count(8,...w),3783)
  check(screen(8,w,12,7),[918528])
  const last=child(w,918528,'M')
  check(count(8,...last),1805)
  check(fail(8,last,11,9),true)
  cache.clear()
}
function extended(small){
  const [n,p]=child(child(edge,258,'H'),2560,'M')
  check([n,p.filter(x=>x&3072)],[24,[3072]])
  const w=child([23,p.filter(x=>x!==3072)],0,'M')
  check(w,[23,[258,768,7,28,224,7168,8201,49184]])
  check(count(7,...w),3763)
  const swaps=[[[1,4],[16,8192]],[[64,16384],[128,32768]]]
  const rows=[65537,73744,1088,65616].flatMap(q=>orbit(w,q,swaps))
  check(rows.length,9)
  check(sorted(screen(7,w,12,7)),sorted(rows))
  check(fail(7,child(w,65537,'H'),11,8),true)
  check(fail(7,child(w,73744,'M'),11,8),true)
  check(child(w,65616,'M'),small)
  const hit=child(w,1088,'H')
  check(count(7,...hit),1980)
  check(screen(7,hit,11,8),[])
  cache.clear()
}

triangle()
const small=reduced()
twoLinks()
lastLink()
extended(small)
