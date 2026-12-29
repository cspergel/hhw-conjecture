"""Exact local comparisons for SPARSE_NEIGHBORS.md."""
from unittest import TestCase
from fractions import Fraction as F
from test_two_partners import power,W,mu


def interval(rows,force=False):
    low,high=F(int(force)),F(1)
    for i,j,k in rows:
        slope=2*(j-k)
        gap=F('1.001')*i-2*k
        if slope>0:
            low=max(low,gap/slope)
        elif slope<0:
            high=min(high,gap/slope)
        elif gap>0:
            low=2
    return low,high


def table(d,bare=False,leaves=False):
    z=power(d)
    M=1+z
    L=M+1
    V=M*M
    U=V+L
    T=power(W.b+max((mu.a-1)*d,(mu.b-1)*d))
    A=power(F('2.78')+F('.335')*d)
    B=power(F('1.452')+F('.42')*d)
    out={}

    def odds(k):
        if leaves:
            return (M*M,z) if k>=4 else (M,1)
        return (z,1) if bare else (z*L**k,M**k)

    r,s=odds(1)
    out['opening']=[interval([(T,U,0),(T*(r+s),r*U+s*V,2*M*s)])]
    r,s=odds(4)
    out['x']=[interval([(A,V,2*M),(r*A+s*B,(r+s)*V,2*M*r)])]
    for name,k,extra in [('xt',2,0),('bt',2,0),('btu',1,1)]:
        r,s=odds(k)
        h=(r+s)*M**extra
        rows=[(A,U,0),(B,V,0),(A*h,U*h-L*s,(2*M if name=='xt' else L)*s)]
        if name!='xt':
            rows.append((B*h,V*h-M*s,M*s))
        out[name]=[interval(rows)]

    def add(*rows):
        return tuple(map(sum,zip(*rows)))

    r,s=odds(3)
    out['xb']=[]
    for q in [2,3]:
        rows=[(B*B,V*V,0),(B*A,V*U,0),
              (A*A,U*U-L*L,4*V if q==3 else 2*M*L),
              (A*(r*A+s*B),U*(r*U+s*V)-L*(r*L+s*M),
               2*M*(r*2*M+s*2*z if q==3 else r*L+s*M))]
        out['xb'].append(interval(rows))

    r,s=odds(5)
    act=r*A,r*U,r*L,2*r*M
    forced=s*B,s*V,s*M,2*s*z
    out['bb']=[]
    for i,j in [(2,2),(2,3),(3,3)]:
        def pair(p,q):
            return p[0]*q[0],p[1]*q[1]-p[2]*q[2],p[i]*q[j]
        aa=pair(act,act)
        af=pair(act,forced)
        fa=pair(forced,act)
        ff=pair(forced,forced)
        out['bb'].append(interval([aa,add(aa,af),add(aa,fa),
                                   add(aa,af,fa),add(aa,af,fa,ff)]))
    return out


class Sparse(TestCase):
    def test_grid(self):
        assert __debug__
        old=table(F(-24),True)
        for i in range(-24*128+1,4*128+1):
            if i==-4*128+1:
                old=table(F(-4))
            new=table(F(i,128),i<=-4*128)
            for tag in new:
                assert any(max(x,u)<=min(y,v) for (x,y),(u,v)
                           in zip(old[tag],new[tag])),(i,tag)
            old=new


    def test_leaves(self):
        assert __debug__
        old=table(F(-24),leaves=True)
        for i in range(-24*128+1,4*128+1):
            new=table(F(i,128),leaves=True)
            for tag in new:
                assert any(max(x,u)<=min(y,v) for (x,y),(u,v)
                           in zip(old[tag],new[tag])),(i,tag)
            old=new

    def test_shared(self):
        # Each neighbor has at most one extra pair, either with
        # another neighbor or one of two shared auxiliary vertices.
        # Permit an extra clause between the auxiliaries.
        def patterns(left):
            if not left:
                yield ()
                return
            v,*rest=left
            yield from patterns(rest)
            for w in [k,k+1]+rest:
                for tail in patterns([i for i in rest if i!=w]):
                    yield ((1<<v)|(1<<w),)+tail

        for k in range(1,6):
            for pairs in patterns(list(range(k))):
                for extra in [(),(3<<k,)]:
                    counts=[0]*(k+3)
                    forced=[0]*(k+3)
                    for bits in range(1<<(k+2)):
                        if all(bits & edge for edge in pairs+extra):
                            counts[bits.bit_count()]+=1
                            if bits & ((1<<k)-1)==(1<<k)-1:
                                forced[bits.bit_count()]+=1
                    for a,b in [(1,9),(1,3),(1,1),(4,1)]:
                        def mass(row):
                            return sum(c*a**j*b**(k+2-j) for j,c in enumerate(row))
                        self.assertLessEqual(mass(forced)*(a+2*b)**k,
                                             mass(counts)*(a+b)**k)
