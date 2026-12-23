// Research checks for the other ninth miss. See EDGE_RETURN.md.
'use strict'
const {child,count,screen,fail,check,cache}=require('./test_pair_seventh')
const edge=[26,[7,28,224,1792,14336,114688,131081,786464]]
const sorted=a=>a.slice().sort((x,y)=>x-y)
function pair([n,p],q){
  check(p.filter(x=>x&q),[q])
  check(q.toString(2).replace(/0/g,'').length,2)
  return child([n-1,p.filter(x=>x!==q)],0,'M')
}
function menu(k,u,h,d,rows){
  check(sorted(screen(k,u,h,d)),sorted(rows))
  cache.clear()
}
const w=pair(child(edge,320,'M'),384)
check(w,[23,[96,7,28,896,7168,8201,49184]])
check(count(7,...w),6903)
// Move the private item of triangle pool 7 to either other vertex,
// and optionally exchange the isolated triples.
function images(q,tri,isolates){
  let out=[]
  for(const t of tri?[[],[[2,16],[1,8]],[[2,8192],[4,8]]]:[[]]){
    for(const i of isolates?[[],[[128,1024],[256,2048],[512,4096]]]:[[]]){
      const move=x=>[...t,...i].reduce((r,[a,b])=>
        (r&~(a|b))|(r&a?b:0)|(r&b?a:0),x)
      check(sorted(w[1].map(move)),sorted(w[1]))
      out.push(move(q))
    }
  }
  return out
}
const rows=[...images(130,true,true),...images(81922,true,false),
  ...images(458754,true,false),...images(196736,false,true),2031616]
check(new Set(rows).size,15)
menu(7,w,13,7,rows)
const M=q=>child(w,q,'M')
const link=pair(child(child(edge,258,'H'),2112,'M'),3072)
check(child(w,130,'H'),link)
check(M(81922),[20,[3,48,8208,14,448,3584,4101]])
menu(7,M(81922),12,7,[])
for(const q of [458754,2031616])menu(7,M(q),12,8,[])
const v=pair(M(196736),384)
check(v,[19,[96,7,28,896,1033,6176]])
check(count(6,...v),1743)
menu(6,v,11,8,[2176])

// Construct actual item queries for the reduced problem, keeping the
// physical labels through compression. Replay on all feasible subsets.
function bits(x){
  const a=[]
  for(;x;x&=x-1)a.push(x&-x)
  return a
}
function physical(q,labels){
  return labels.reduce((r,b,i)=>q&(1<<i)?r|b:r,0)
}
function build(k,[n,p],h,labels){
  check(n,labels.length)
  const z=count(k,n,p)
  check(z<=2**h,true)
  if(z<=1)return null
  function next(d,rows,left,budget){
    const used=rows.filter(x=>!rows.some(y=>x!==y&&(x&y)===y)).reduce((r,x)=>r|x,0)
    const reordered=[...bits(used),...bits(left&~used)]
    return build(d,child([reordered.length,rows],0,'M'),budget,
      reordered.map(x=>physical(x,labels)))
  }
  const full=2**n-1
  for(const x of p){
    const [a,b,...more]=bits(x)
    if(more.length || p.some(y=>y!==x&&(x&y)))continue
    const rows=p.filter(y=>y!==x)
    if(!b)return next(k-1,rows,full^a,h)
    // If a misses, b is one and a is the spare.
    return {q:physical(a,labels),H:next(k-1,rows,full^a,h-1),
            M:next(k-1,rows,full^b,h-1)}
  }
  const [q]=screen(k,[n,p],h,h-1,true)
  check(!!q,true)
  return {q:physical(q,labels),
    H:next(k,[...p,q],full,h-1),
    M:next(k,p.map(x=>x&~q),full^q,h-1)}
}
function replay(k,state,h,size){
  const [n,p]=state
  const root=build(k,state,h,bits(2**n-1))
  if(n===19)check(root.q,2176)
  const leaves=new Set()
  let longest=0,feasible=0
  for(let x=1;x<2**n;x++){
    if(!p.every(q=>x&q)||bits(x).length!==k)continue
    feasible++
    let node=root,path=''
    while(node){
      check(node.q>0&&node.q<2**n,true)
      const side=x&node.q?'H':'M'
      path+=side
      node=node[side]
    }
    longest=Math.max(longest,path.length)
    leaves.add(path)
  }
  check([feasible,leaves.size,longest],[size,size,h])
}
replay(6,v,11,1743)
replay(7,M(196736),12,3237)
