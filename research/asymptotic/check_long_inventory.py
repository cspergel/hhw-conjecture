"""Verify the revised arm and path tables, with imports from the short menu."""
from test_pending import (P,F,dim,check,arm,path,data,large,bits,sum_or,
                          chain_counts)
from test_narrow import inventory,hit
from verify_long_join import table
from test_collisions import certify,counts
from test_two_contacts import rows,prove,conv
from itertools import combinations_with_replacement


def check_extended():
    assert __debug__
    with inventory():
        table()
        for k in range(101):
            s=arm(k)
            t=data[s][0]+P
            lo=1+P if k==0 else 1+2*P if k==1 else 1+data[arm(k-2)][0]
            if k==100:
                assert t==lo
            else:
                assert lo+F('.01')<t<data[arm(k+1)][0]-F('.01')
            assert data[s][1]==k+1
        assert check(arm(13),1,large(True,13,2,1,False))
        n=0
        modified=set()
        for triple,upper in [(False,42),(True,100)]:
            for k in range(14,upper+1):
                s=arm(k) if triple else path(k)
                modified.add(s)
                m,h=data[s]
                assert 1+k//2+F('.01')<m<dim(s)-F('.01')
                c=chain_counts(triple,k,0,0)[0]
                assert check(s,0,[(0,0,0,c,())],F('.176')-1)
                if triple:
                    e=1<<(k+2)
                    private=[(i,0) for i in [1,6,2+e]+[1<<l for l in range(3,k+2)]]
                    private.extend([(2,3),(e,3)])
                    real=[(2,0),(2,1),(2,2),(e,0),(e,2)]
                    weak=[2,e]
                else:
                    private=[(1<<l,0) for l in range(1,k)]+[(1+(1<<k),0),(1,2)]
                    real=[(1,0),(1,1)]
                    weak=[1]
                for flag,menu in [(True,private),(False,real)]:
                    for i,j in menu:
                        opts=large(triple,k,i,j,flag)
                        if triple and i==2 and j==1 and 27<=k<42:
                            opts.append((0,2,0,(1,),path(k+1)))
                        assert check(s,j,opts),(triple,k,i,j)
                        n+=1
                for i in weak:
                    assert certify(*counts(s,i),3,m,h,F('.001'))
                    assert hit(s,i,2,1,F('.001'))
                    assert hit(s,i,1,4,F('.001'))
                if k%10==0:print(triple,k,n,flush=True)
        print('Extended local menu',n,flush=True)
        size=0
        seen=list(rows())
        for (s,f,a,b),(t,g,c,d) in combinations_with_replacement(seen,2):
            if s not in modified and t not in modified:continue
            if f in 'AJE' and g in 'AJE':continue
            m,h=map(sum,zip(data[s],data[t]))
            pos=tuple(x-y for x,y in zip(conv(a,c),conv(b,d)))
            assert prove(pos,m,h),(s,t,f,g)
            size+=1
        print('Extended two-group checks',size,flush=True)


if __name__=='__main__':
    check_extended()
