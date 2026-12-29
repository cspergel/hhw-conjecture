"""Supporting comparisons for PARTNER_NEXT.md. Assertions required."""
from unittest import TestCase
from fractions import Fraction as F
from test_two_partners import power,W,mu


def tables(d):
    z=power(d)
    A=power(F('2.828')+F('.35')*d)
    B=power(F('1.444')+F('.42')*d)
    T=power(W.b+max((mu.a-1)*d,(mu.b-1)*d))
    M=1+z
    V=M*M
    L=2+z
    U=V+L
    D=B+z*A
    G=V+z*U
    C=max(A,T)
    assert A>B

    def simple(a,b,k=M):
        # First miss, two alternative paths after first hit.
        return [(A,0,2*a[0],2*b[0]),
                (D,2*k,2*(z*a[0]+a[1]),2*(z*b[0]+b[1]))]

    hit=(U,z*M)
    project=(2*V,2*z*M)
    yield 'flat',simple(hit,project)
    yield 'bare',[simple(hit,project)[1]]
    yield 'negative',simple(hit,project,2)
    yield 'y',simple((2*U,0),(2*U,0))
    yield 'two',simple((2*(U-1),2*z*M),(2*(U-1),2*z*M))
    yield 'pivot',simple((4*M,0),project)
    yield 'third',simple((2*L,2*z),(2*L,2*z))

    def require(profiles,c):
        for i,j,k in profiles:
            a=4*(U*j-L*k)
            b=4*z*(M*j-c*k)
            yield (A*i,0,a,a)
            yield (D*i,2*M*i,z*a+b,z*a+b)

    shapes=[(C,U,L),(B,V,M)]
    yield 'pivotPad',list(require([(M,M,1)],0))
    yield 'pivotGroup',list(require(shapes,0))
    yield 'twoPads',list(require([(V,V,1)],1))
    yield 'groupPad',list(require([(M*i,M*j,k) for i,j,k in shapes],1))
    yield 'groupOwn',(list(require([(D,G,M),(A,U,0)],1))+
                       [(A*B,0,4*(U*V-L*M),4*(U*V-L*M))])
    yield 'groupTwice',list(require([(C,U,1),(B,V,1)],1))
    yield 'groups',list(require([(i*a,j*b,k*c) for i,j,k in shapes
                                 for a,b,c in shapes],1))
    yield 'oneFresh',list(require([(T,U,L)],1))

    # c with a single assigned t. Conditional t miss probability
    # ranges independently in [0,1/M] at y=1 and y=0.
    rows=[]
    for k in (0,1):
        rows.append((A*M,0,8*M*k,4*(U*M-L*k)))
        for l in (0,1):
            rows.append((D*M,2*M*M,8*z*(M*k+l),4*((G-M)*M-z*(L*k+l))))
    yield 'thirdPad',rows

    # c with a member from a waiting group. Project the triangle
    # once on an original member, twice on a companion.
    for tag,k0,a,b in [('original',0,2*M,2*z),('companion',M,4*z,4*z)]:
        rows=[]
        for i,j,k in [(A,U,L),(B,V,k0)]:
            rows.append((A*i,0,4*a*k,4*(U*j-L*k)))
            # For original x' at F the miss is impossible.
            rows.append((D*i,2*M*i,4*(z*a+b)*k,4*((G-M)*j-z*(L+1)*k)))
        yield tag,rows


def witness(rows,goal):
    # Clip the probability triangle approximately, then certify a
    # rational interior point against the ORIGINAL rational rows.
    poly=[(0.,0.),(1.,0.),(0.,1.)]
    for i,a,b,c in rows:
        u,v,w=float((a-c)/i),float((b-c)/i),float(c/i-goal)-.00001
        def f(p):
            return u*p[0]+v*p[1]+w
        new=[]
        for p,q in zip(poly,poly[1:]+poly[:1]):
            x,y=f(p),f(q)
            if x>=0:
                new.append(p)
            if x*y<0:
                new.append(tuple((x*r-y*s)/(x-y) for s,r in zip(p,q)))
        if not new:
            return False
        poly=new
    r,s=[F(round(10**9*sum(p[j] for p in poly)/len(poly)),10**9)
         for j in (0,1)]
    t=1-r-s
    return min(r,s,t)>=0 and all(a*r+b*s+c*t>=i*goal for i,a,b,c in rows)


class Touch(TestCase):
    def test_endpoints(self):
        assert __debug__
        old=dict(tables(F(-24)))
        for i in range(-24*64+1,4*64+1):
            new=dict(tables(F(i,64)))
            for tag in new:
                goal=F('.991') if tag=='flat' else F('1.0013')
                assert witness(old[tag]+new[tag],goal),(i,tag)
            old=new
        self.assertGreater(F('.991')*power(F('.014')),F('1.00054'))

    def test_words(self):
        # x,b,c,y after the two positive pair queries.
        for z in (F(1,8),F(1,4),F(2)):
            M=1+z
            L=M+1
            V=M*M
            U=V+L
            for y in (0,1):
                words=[w for w in range(1,8) if y or w&3==3]
                def mass(mask):
                    return sum(z**(w.bit_count()-1) for w in words
                               if not w&mask)
                self.assertEqual(mass(0),U if y else z*M)
                self.assertEqual(mass(1),L if y else 0)
                self.assertEqual(mass(4),L if y else z)
                self.assertEqual(mass(3),1 if y else 0)
                # After c=0, x projected, b remains with y.
                after=sum(2*z**b for b in (0,1) if b or y)
                self.assertEqual(after,2*M if y else 2*z)
                self.assertEqual(2*sum(2*z**b for b in (1,) if b or y),4*z)
