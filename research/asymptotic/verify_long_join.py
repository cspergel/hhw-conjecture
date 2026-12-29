"""Full finite replay of the long two-arm menu."""
from collections import Counter
from itertools import combinations_with_replacement,combinations
from time import perf_counter
from test_pending import P,F,lg,arm,path,data,dim,binomial
from test_narrow import inventory,conv
from verify_join import setup,rem,pay


def table():
    for k in range(14,43):
        data[path(k)]=F(618*k+700,1000),F(1000*k+311,1000)
    for k in range(14,101):
        t=F(618*k+(1550 if k==98 else 1270),1000)
        if k==100:
            t=data[arm(98)][0]+1-P
        data[arm(k)]=t,F(k+1)


def tasks(i,j):
    n=i+j+6
    c,d=4,4<<(i+3)
    e,f=1<<(i+2),1<<(n-1)
    for k in range(n):
        if 1<<k not in (c,d,e,f):
            yield 'internal',1<<k,0
    for l,r in combinations([c,d,e,f],2):
        if l|r!=c|d:
            yield 'two',l|r,0
    yield 'more',c|d,1
    for z in (c,d):
        yield 'more',z,3
    for z in (e,f):
        yield 'more',z,2
    for z in (c,d):
        for k in range(3):
            yield 'exact',z,k
    for z in (e,f):
        yield 'exact',z,0
    yield 'exact',c|d,0


def scan(i,j,stats,issues):
    pair=((arm(i),2),(arm(j),2))
    graph,m,h=setup(pair)
    a=rem(pair,0)
    assert len(a)==i+j+7
    if not pay(a,m,h-1+F('.025')):
        issues.append((i,j,'release',0,0))
    stats['groups']+=1
    for kind,k,l in tasks(i,j):
        assert not any(mask&k==mask for mask in graph)
        neg=rem(pair,k)+(0,)*l
        total=conv(a,binomial(l)) if l else a
        pos=tuple(x-y for x,y in zip(total,neg))
        if not pay(pos,m+l*P,h,neg if kind=='exact' else None):
            issues.append((i,j,kind,k,l))
        stats[kind]+=1


def run(start=0,stop=None):
    assert __debug__
    stats=Counter()
    issues=[]
    before=perf_counter()
    with inventory():
        table()
        for index,(i,j) in list(enumerate(combinations_with_replacement(range(14,101),2)))[start:stop]:
            scan(i,j,stats,issues)
            if index%50==0:
                print(index,i,j,round(perf_counter()-before,1),len(issues),issues[-2:],flush=True)
                lg.cache_clear()
    print('Summary',dict(stats),len(issues),issues[:20],round(perf_counter()-before,1),flush=True)
    return stats,issues


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--start',type=int,default=0)
    parser.add_argument('--stop',type=int)
    args=parser.parse_args()
    stats,issues=run(args.start,args.stop)
    assert not issues
