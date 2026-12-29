"""Exhaustive numerical replay for the joined-component rule. Python 3.10+."""
import json
from collections import Counter
from itertools import product,combinations_with_replacement
from time import perf_counter
from functools import lru_cache
from test_pending import (F,P,Q,lg,p,q,arm,path,dim,bits,chain_counts,
                          binomial,data,BOW)
from test_collisions import proposal,point
from test_narrow import inventory,conv


def joints():
    items=[(arm(k),2) for k in range(1,57)]+[(path(2),1),(path(4),1),(BOW,2)]
    return list(combinations_with_replacement(items[:57],2))+list(
        product(items[57:],(items[0],items[56])))


@lru_cache(12000)
def part(key,z):
    s,i=key
    if s==BOW:
        def neg(k):
            return tuple(sum(w.bit_count()==j and not (w&k) and all(w&x for x in s)
                             for w in range(16)) for j in range(5))
    else:
        t=s[0]==7
        def neg(k):
            return chain_counts(t,len(s)-int(t),k,0)[0]
    return neg(z),neg(z|i)


def rem(pair,k):
    left,right=pair
    d=dim(left[0])
    a,b=part(left,k&((1<<d)-1))
    c,e=part(right,k>>d)
    return tuple(x-y for x,y in zip(conv(a,c),conv(b,e)))


def setup(pair):
    (s,a),(t,b)=pair
    graph=s+tuple(i<<dim(s) for i in t)+(a|(b<<dim(s)),)
    return graph,data[s][0]+data[t][0],1+data[s][1]+data[t][1]


def projection(graph,k):
    g=set(a&~k for a in graph)
    g={a for a in g if not any(a!=b and a&b==b for b in g)}
    assert 0 not in g
    return sum(a.bit_count()==2 and all(a==b or not a&b for b in g) for a in g)


def project(a,count):
    # For one pair, multiply the polynomial by (2+2x)/(2+x).
    for _ in range(count):
        out=[]
        prev=0
        for i,x in enumerate(a):
            h=2*x+2*(a[i-1] if i else 0)-prev
            assert h%2==0 and h>=0
            prev=h//2
            out.append(prev)
        assert prev==2*a[-1]
        a=tuple(out)
    return a


def polynomial(c):
    return [x*p**i*q**(len(c)-1-i) for i,x in enumerate(c)]


def value(a,t):
    z=w=0.
    for x in reversed(a):
        w=(w+z)*t
        z=z*t+x
    return z,w/z


def candidate(a,b,m):
    # Approximate minimum of the upper envelope. Never used to accept.
    a,b=polynomial(a),polynomial(b)
    l,u=.02,20.
    for _ in range(29):
        mid=(l+u)/2
        if max(value(a,mid),value(b,mid))[1]<m:l=mid
        else:u=mid
    return round(1e7*mid)


def witness(m,h,rows):
    for a,x in rows:
        if a+F(1,10**8)>=m or abs(x+h)>20:continue
        for b,y in rows:
            if b-F(1,10**8)<=m or abs(y+h)>20:continue
            if (b-m)*(x+h)+(m-a)*(y+h)>F(1,10**7):
                return True
    return False


def pay(a,m,h,b=None):
    assert len(a)<=210 and min(a)>=0 and sum(a)>0
    zero=(0,)*len(a)
    if b is None:
        k=proposal(zero,a,1,float(m))
        polys=[a]
    else:
        assert len(b)==len(a) and min(b)>=0 and sum(b)>0
        k=candidate(a,b,float(m))
        polys=[a,b]
    delta=max(20,k//750)
    def pairs(d):
        return [point(zero,c,1,F(k+j*d,10**7)) for c in polys for j in (-1,1)]
    if witness(m,h,pairs(delta)):
        return True
    return witness(m,h,pairs(delta//5))


def scan(pair,index,summary,record):
    graph,m,h=setup(pair)
    a=rem(pair,0)
    n=len(a)-1
    assert n<=118 and pay(a,m,h-1+F('.41')),(index,'release')
    # Each layer maps masks to the first certified private free count.
    # Six free slots suffice by the free rule, even with no selected member.
    old={0:6}
    size=0
    while old:
        size+=1
        new={}
        for parent in old:
            for k in range(parent.bit_length(),n):
                mask=parent|(1<<k)
                if any(mask&g==g for g in graph):
                    continue
                cap=min(old.get(mask^i,0) for i in bits(mask))
                if not cap:continue
                b=rem(pair,mask)
                pairs=projection(graph,mask)
                for j in range(cap):
                    total=conv(a,binomial(j)) if j else a
                    neg=b+(0,)*j
                    pos=tuple(x-y for x,y in zip(total,neg))
                    t=m+j*P
                    if pay(pos,t,h):
                        summary['private']+=1
                        cap=j
                        break
                    summary['tested']+=1
                    if not pay(pos,t,h,project(neg,pairs)):
                        record.append((index,mask,j))
                        summary['left']+=1
                        summary['max_labels']=max(size,summary['max_labels'])
                        summary['max_free']=max(j,summary['max_free'])
                if cap:
                    new[mask]=cap
        old=new


def run(start=0,stop=None,out=None):
    assert __debug__
    before=perf_counter()
    summary=Counter()
    record=[]
    with inventory():
        for index,pair in list(enumerate(joints()))[start:stop]:
            scan(pair,index,summary,record)
            summary['groups']+=1
            if index%50==0:
                print(index,round(perf_counter()-before,2),dict(summary),flush=True)
                if out:
                    with open(out,'w') as f:json.dump(record,f)
            if index%100==99:
                lg.cache_clear()
                chain_counts.cache_clear()
    if out:
        with open(out,'w') as f:json.dump(record,f)
    print('Done',dict(summary),round(perf_counter()-before,2),flush=True)
    return summary,record


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--start',type=int,default=0)
    parser.add_argument('--stop',type=int)
    parser.add_argument('--output')
    args=parser.parse_args()
    run(args.start,args.stop,args.output)
