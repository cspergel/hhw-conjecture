"""Changed ordinary rows for the boundary comparison."""
from itertools import combinations_with_replacement
from test_pending import (arm,path,check,large,small,dim,chain_counts,
                          data,F,P,TRI,BOW)
from test_narrow import inventory,params,hit
from verify_boundary import revised
from test_two_contacts import rows,prove,conv
from test_collisions import certify,counts


def main():
    assert __debug__
    with inventory():
        revised()
        changed={path(k) for k in range(7,14)} | {arm(k) for k in range(8,14)}
        for k in range(6,16):
            s=arm(k)
            assert 1+data[arm(k-2)][0]<data[s][0]+P<data[arm(k+1)][0]
        count=0
        for s in [arm(0),*params]:
            paid=[]
            for i in sorted(range(1,1<<dim(s)),key=int.bit_count):
                if any(i&x==x for x in s):continue
                for j in range(8):
                    if any(i&a==a and j>=b for a,b in paid):break
                    if check(s,j,small(s,i,j,True)):
                        paid.append((i,j))
                        count+=1
                        break
                    if j==1 and ((s==arm(0) and i.bit_count()==1) or
                                 (s[0]==7 and i==1<<(dim(s)-1))):
                        continue
                    assert check(s,j,small(s,i,j,False)),(s,i,j)
                    count+=1
        print('Small rows',count,flush=True)
        count=0
        for t in (True,False):
            for k in (range(6,14) if t else range(7,16)):
                s=arm(k) if t else path(k)
                m,h=data[s]
                assert 1+k//2+F('.01')<m<dim(s)-F('.01')
                c=chain_counts(t,k,0,0)[0]
                assert check(s,0,[(0,0,0,c,())],F('.176')-1)
                if t:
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
                        assert check(s,j,large(t,k,i,j,flag)),(s,i,j)
                        count+=1
                for i in weak:
                    assert certify(*counts(s,i),3,m,h,F('.001'))
                    assert hit(s,i,2,1,F('.001'))
                    assert hit(s,i,1,4,F('.001'))
        print('Other local rows',count,flush=True)
        count=0
        for (s,f,a,b),(t,g,c,d) in combinations_with_replacement(list(rows()),2):
            if s not in changed and t not in changed:continue
            if f in 'AJE' and g in 'AJE':continue
            m,h=map(sum,zip(data[s],data[t]))
            pos=tuple(x-y for x,y in zip(conv(a,c),conv(b,d)))
            assert prove(pos,m,h),(s,t,f,g)
            count+=1
        print('New mixed pairs',count,flush=True)


if __name__=='__main__':main()
