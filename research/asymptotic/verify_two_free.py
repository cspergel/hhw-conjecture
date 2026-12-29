"""Recheck the affected direct link contacts for TWO_FREE.md."""
from collections import Counter
from time import perf_counter
from test_two_free import direct_cases
from test_pending import arm,lg
from test_narrow import inventory,conv
from verify_cross_links import variants,masks
from verify_boundary import rem,fund,sub,revised


def run():
    assert __debug__
    before=perf_counter()
    stats=Counter()
    with inventory():
        revised()
        direct=direct_cases()
        for index,(i,j,held) in enumerate(variants()):
            pair=((arm(i),2),(arm(j),2))
            a=rem(pair,0)
            for kind,c,d,u,v in direct:
                b=tuple(map(max,zip(*(rem(pair,l) for l in masks(i,j)[kind]))))
                pos=sub(conv(a,c),conv(b,d))
                for m,h in held:
                    assert fund(pos,m+u,h+v),(i,j,kind,m,u)
                    stats[kind]+=1
            if index%500==0:
                print(index,dict(stats),round(perf_counter()-before,2),flush=True)
                lg.cache_clear()
    print('Two free links',dict(stats),round(perf_counter()-before,2),flush=True)
    assert stats==Counter(C=8067,Z=8067)


if __name__=='__main__':run()
