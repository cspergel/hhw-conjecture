"""Rational interval checks for DOUBLE_TRIGGER.md. Run with assertions on."""
from fractions import Fraction as F
from unittest import TestCase
from test_two_partners import power,W,mu

families=[[w for w in range(8) if f>>w&1] for f in range(1,256)
          if all(not f>>w&1 or all(f>>(w|v)&1 for v in range(8))
                 for w in range(8))]
guard=F('1.00065')


def interval(rows,force=False):
    lo=F(int(force))
    hi=F(1)
    for i,j,k in rows:
        u=guard*i-2*k
        v=2*(j-k)
        if v>0:
            lo=max(lo,u/v)
        elif v<0:
            hi=min(hi,u/v)
        elif u>0:
            lo=2
    return lo,hi


def tables(d,prices=None):
    z=power(d)
    M=1+z
    L=1+M
    V=M*M
    U=V+L
    if prices is None:
        A=power(F('2.828')+F('.35')*d)
        B=power(F('1.444')+F('.42')*d)
    else:
        A,B=prices
    T=power(W.b+max((mu.a-1)*d,(mu.b-1)*d))
    C=max(A,T)
    D=B+z*A
    G=V+z*U
    a=power(F('2.37976')+F('.28')*d)
    h=power(F('1.16081')+F('.12')*d)
    R=a+h
    S=U+M
    assert A>B

    for tag,x,y in [('defer',a,z*R),('direct',U,G-M),('project',2*V,2*z*L*M)]:
        yield tag,interval([(A,x,0),(D,y,M)])

    def pay(name,rows):
        return name,interval([(i,j,0) for i,j in rows],True)

    yield pay('partner',[(a,U),(R,U)])
    yield pay('two',[(a,U-1),(R,U-1+M)])
    yield 'pivot',interval([(a,V,2*M),(R,V+M,2*M)])
    yield pay('soloC',[(a,L),(R,L+1)])

    def req(shapes,c):
        for i,j,k in shapes:
            yield a*i,U*j-L*k
            yield R*i,S*j-(L+c)*k

    groups=[(C,U,L),(B,V,M)]
    two=[(i*u,j*v,k*w) for i,j,k in groups for u,v,w in groups]
    yield pay('pivotPad',req([(M,M,1)],0))
    yield pay('pivotGroup',req(groups,0))
    yield pay('fresh',req([(T,U,L)],1))
    yield pay('twoGroups',req(two,1))
    yield pay('otherPartner',list(req([(D,G,M),(A,U,0)],1))+[(a*B,U*V-L*M)])
    yield pay('padGroup',req([(M*i,M*j,k) for i,j,k in groups],1))
    yield pay('twice',req([(C,U,1),(B,V,1)],1))

    # At least one assigned pad and no group extras.
    rows=[]
    for k in (0,1):
        rows.append((a*M,U*M-L*k,2*M*k))
        for l in (0,1):
            rows.append((R*M,S*M-L*k-l,2*M*k+2*l))
    yield 'pads',interval(rows)

    # Full query, external partners held. l,m are projected masses.
    def exact(shapes,l,m):
        for i,j,k in shapes:
            yield a*i,U*j-L*k,l*k
            yield R*i,S*j-(L+1)*k,(l+m)*k

    yield 'low',interval(exact(groups+[(C,U,0),(B,V,0),(C,U,1),(B,V,1)],2*M,2))
    yield 'oldX',interval(exact([(A,U,L),(B,V,0)],2*M,2))
    yield 'oldB1',interval(exact([(A,U,L),(B,V,M)],2*M,2))
    yield 'oldX2',interval(exact([(A,U,L),(B,V,0)],4*z,4))
    yield 'oldB',interval(exact([(A,U,L),(B,V,M)],4*z,4))

    # Two new groups. Each profile lists price, full, c miss,
    # c miss with one projection, pivot miss.
    active=(a,U,L,2*M,L)
    forced=(h,M,1,2,0)
    def product(g,j):
        return tuple(x*y for x,y in zip(g,j))
    aa=product(active,active)
    af=product(active,forced)
    ff=product(forced,forced)
    def union(*terms):
        return tuple(map(sum,zip(*terms)))
    pairs=[aa,union(aa,af),union(aa,af,af),union(aa,af,af,ff)]
    def pivot_pair(g,j):
        return (g[0]*j[0],g[1]*j[1]-g[4]*j[2])
    p=pivot_pair(active,active)
    q=pivot_pair(active,forced)
    r=pivot_pair(forced,active)
    s=pivot_pair(forced,forced)
    yield pay('onePivot',[p,union(p,q),union(p,r),union(p,q,r),union(p,q,r,s)])

    yield pay('pairTwo',[(i*u,j*v-k*w) for i,j,k,l,m in pairs for u,v,w in two])
    for name,shapes in [('mPads',[(1,1,1),(1,1,0)]),
                        ('mOne',groups+[(C,U,0),(B,V,0)]),
                        ('mTwo',[(C,U,1),(B,V,1),(C,U,0),(B,V,0)])]:
        yield name,interval([(i*u,j*v-k*w,l*w) for i,j,k,l,m in pairs
                             for u,v,w in shapes])

    triple=[]
    for family in families:
        nums=[w.bit_count() for w in family]
        triple.append((sum(a**k*h**(3-k) for k in nums),
                       sum(U**k*M**(3-k)-L**k for k in nums)))
    yield pay('three',triple)


class Double(TestCase):
    def test_grid(self):
        assert __debug__
        old=dict(tables(F(-24)))
        for i in range(-24*128+1,4*128+1):
            new=dict(tables(F(i,128)))
            def ok(k):
                return max(old[k][0],new[k][0])<=min(old[k][1],new[k][1])
            assert any(ok(k) for k in ('defer','direct','project')),i
            assert ok('oldB') or ok('oldB1'),('b',i)
            assert ok('oldX') or ok('oldX2'),('x',i)
            for tag in new:
                if tag.startswith('old'):
                    continue
                if tag in ('defer','direct','project'):
                    continue
                if tag in ('padGroup','twice') and i<=-336:
                    continue
                if tag=='low' and i>-336:
                    continue
                assert ok(tag),(i,tag,old[tag],new[tag])
            old=new

    def test_profiles(self):
        for z in (F(1,9),F(1,5),F(1,2),F(3)):
            M=1+z
            L=M+1
            U=M*M+L
            # At y=0 cancel another z, since the group has two forces.
            for y in [0,1]:
                candidates=[w for w in range(1,8) if y or w&3==3]
                def mass(mask):
                    return sum(z**(w.bit_count()-2+y) for w in candidates
                               if not w&mask)
                self.assertEqual(mass(0),U if y else M)
                self.assertEqual(mass(4),L if y else 1)
                self.assertEqual(mass(1),L if y else 0)
                self.assertEqual(mass(2),mass(1))
                for mask in (3,5,6):
                    self.assertLessEqual(mass(mask),y)
                after=sum(2*z**(b-1+y) for b in (0,1) if b or y)
                self.assertEqual(after,2*M if y else 2)
                self.assertEqual(4*z**y,4*z if y else 4)

    def test_upsets(self):
        self.assertEqual(len(families),19)
        # Directly sum the hit and miss of three c positions.
        for z in (F(1,5),F(1,2)):
            for f in families:
                direct=miss=0
                for y in f:
                    for w in range(512):
                        chunks=[(w>>(3*i))&7 for i in range(3)]
                        if any(not word or (not y&(1<<i) and word&3!=3)
                               for i,word in enumerate(chunks)):
                            continue
                        term=z**(y.bit_count()+w.bit_count()-6)
                        if w&292:
                            direct+=term
                        else:
                            miss+=term
                M=1+z
                self.assertEqual(miss,sum((1+M)**y.bit_count() for y in f))
                self.assertEqual(direct+miss,sum((M*M+M+1)**y.bit_count()*
                                 M**(3-y.bit_count()) for y in f))
