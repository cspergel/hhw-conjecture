"""Mixed contacts for all held variants. Python 3.10+, assertions required."""
from collections import Counter
from itertools import combinations_with_replacement
from time import perf_counter
from test_pending import arm,data,F,P,lg,binomial
from test_narrow import inventory,conv
from test_two_contacts import rows
from verify_join import setup,rem
from verify_boundary import read,revised,fund,sub
from verify_long_product import prove


def catalogue():
    direct=[]
    implicit=[]
    for s,f,a,b in rows():
        if f in 'AJEBG':
            floor='-.42' if f=='E' else '-.25'
        else:
            floor='.19'
        m,h=data[s]
        if f=='E':
            assert fund(sub(conv(a,a),conv(b,b)),2*m,2*h-F(floor))
            implicit.append((s,f))
        elif not prove(a,b,m,h,2,0,F(floor)):
            assert f not in 'AJEBG'
            direct.append((s,f,a,b,'C'))
        else:
            implicit.append((s,f))
        if f=='E':
            direct.append((s,f,a,b,'Z'))
    return direct,implicit


def variants():
    states=read()
    for (i,j),ls in sorted(states.items()):
        held=[(m,i+j+3+d) for m,d,z in ls if not z]
        if held:
            yield i,j,held
    for i,j in combinations_with_replacement(range(16,101),2):
        _,m,h=setup(((arm(i),2),(arm(j),2)))
        yield i,j,[(m,h)]


def masks(i,j):
    c,d=4,4<<(i+3)
    e,f=1<<(i+2),1<<(i+j+5)
    return {'C':(c,d),'Z':(e,f),'T':(c|d,)}


def tests(i,j,direct,held,counts):
    pair=((arm(i),2),(arm(j),2))
    a=rem(pair,0)
    for k,positions in masks(i,j).items():
        b=tuple(map(max,zip(*(rem(pair,l) for l in positions))))
        floor=F({'C':'-.19','Z':'.25','T':'.42'}[k])
        for m,h in held:
            assert prove(a,b,m,h,2,0,floor),(i,j,k,m)
            counts[k]+=1
        for s,f,c,d,tag in direct:
            if tag!=k:continue
            pos=sub(conv(a,c),conv(b,d))
            u,v=data[s]
            for m,h in held:
                assert fund(pos,m+u,h+v),(i,j,k,m,s,f)
                counts['direct '+k]+=1


def run():
    assert __debug__
    before=perf_counter()
    counts=Counter()
    with inventory():
        revised()
        direct,implicit=catalogue()
        print('Direct cases',[(len(s),s[0],f,k) for s,f,a,b,k in direct],
              'implicit',len(implicit),flush=True)
        for index,(i,j,held) in enumerate(variants()):
            tests(i,j,direct,held,counts)
            if index%250==0:
                print(index,i,j,counts['C'],round(perf_counter()-before,2),flush=True)
                lg.cache_clear()
    print('Mixed links',dict(counts),round(perf_counter()-before,2),flush=True)


if __name__=='__main__':run()
