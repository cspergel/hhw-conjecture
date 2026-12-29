"""Accelerated local menu. Enclose all internal-singleton polynomials at once."""
from functools import lru_cache
from itertools import combinations_with_replacement
from time import perf_counter
from test_pending import P,F,lg,arm,binomial
from test_narrow import inventory,conv
from verify_join import setup,part,rem,witness,candidate
from verify_long_join import tasks,table
from verify_long_product import prove,exact_row


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


@lru_cache(None)
def lower(k):
    # Split the arm on the bit in the bridge. Here use only
    # internal path vertices. Check x and b separately.
    key=arm(k),2
    a,b=part(key,0)
    left,right=[],[]
    for i in range(k+2):
        if i<3:
            continue
        c,d=part(key,1<<i)
        left.append(sub(b,d))
        right.append(sub(sub(a,b),sub(c,d)))
    return tuple(map(min,zip(*left))),tuple(map(min,zip(*right)))


def envelope(i,j):
    zero,one=lower(i)
    a,b=part((arm(j),2),0)
    return tuple(x+y for x,y in zip(conv(zero,sub(a,b)),conv(one,a)))


def public(pos,neg,m,h):
    k=candidate(pos,neg,float(m))
    delta=k//750
    for d in (delta,delta//5):
        rows=[exact_row(c,(0,)*len(c),1,0,F(k+i*d,10**7))
              for i in (-1,1) for c in [pos,neg]]
        if witness(m,h,rows):
            return True
    return False


def scan(i,j,issues):
    pair=((arm(i),2),(arm(j),2))
    graph,m,h=setup(pair)
    a=rem(pair,0)
    def private(row,target,price):
        return prove(row,(0,)*len(row),target,price,1,0,F(0))
    if not private(a,m,h-1+F('.025')):
        issues.append((i,j,'release'))
    for x,y in [(i,j),(j,i)]:
        env=envelope(x,y)
        if not private(env,m,h):
            issues.append((i,j,'internal',x))
    for kind,k,l in tasks(i,j):
        if kind=='internal' and k not in (1,2,1<<(i+3),2<<(i+3)):continue
        assert not any(mask&k==mask for mask in graph)
        neg=rem(pair,k)+(0,)*l
        total=conv(a,binomial(l)) if l else a
        pos=sub(total,neg)
        target=m+l*P
        if kind=='exact':
            ok=public(pos,neg,target,h)
        else:
            ok=private(pos,target,h)
        if not ok:
            issues.append((i,j,kind,k,l))


def run():
    assert __debug__
    before=perf_counter()
    issues=[]
    with inventory():
        table()
        for index,(i,j) in enumerate(combinations_with_replacement(range(14,101),2)):
            scan(i,j,issues)
            if index%200==0:
                print(index,round(perf_counter()-before,1),len(issues),issues[-2:],flush=True)
                lg.cache_clear()
    print('Done',index+1,len(issues),issues[:8],round(perf_counter()-before,1),flush=True)
    return issues


if __name__=='__main__':
    errors=run()
    assert not errors
