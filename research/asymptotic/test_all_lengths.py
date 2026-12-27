"""Checks of the transfer identity and path accounting for ALL_LENGTHS."""
from itertools import product
from collections import Counter
from unittest import TestCase
from test_network import Q,p,q,unit,low

# Work in Z[r], r=2p, r^2=3r-1. A tuple represents a+b*r.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):
    a,b=x;c,d=y
    return (a*c-b*d,a*d+b*c+3*b*d)
def power(x,k):
    t=(1,0)
    for _ in range(k):t=mul(x,t)
    return t

r=(0,1);s=(1,-1);g=(2,-1);one=(1,0)

def direct(m,i,j):
    # Enumerate all interiors. K_m=2 times the sum of products of 2π.
    populations=Counter()
    for mid in product((0,1),repeat=m-1):
        bits=(i,)+mid+(j,)
        if all(a or b for a,b in zip(bits,bits[1:])):
            populations[sum(mid)]+=1
    out=(0,0)
    for h,n in populations.items():
        out=add(out,mul((2*n,0),mul(power(r,h),power(g,m-1-h))))
    return out

class Transfer(TestCase):
    def test_exact(self):
        self.assertEqual(mul(r,g),s)
        self.assertEqual(add(r,s),one)
        for i,j in product((0,1),repeat=2):
            a,b=direct(1,i,j),direct(2,i,j)
            self.assertEqual(a,(2*int(bool(i or j)),0))
            self.assertEqual(b,(4,0) if i and j else (0,2))
            for m in range(3,16):
                a,b=b,add(mul(r,b),mul(s,a))
                self.assertEqual(b,direct(m,i,j))
        print('path lengths 1..15, all endpoint assignments, exact quadratic arithmetic')

    def test_cycles(self):
        for n in range(3,16):
            trace=add(mul(g,direct(n,0,0)),mul(r,direct(n,1,1)))
            self.assertEqual(trace,mul((2,0),add(one,power((-1,1),n))))
        self.assertGreater(low(1-(1-2*p)**5),Q('-.137'))
        self.assertGreater(2+low(p+p*p*q),Q('-.389'))
        self.assertGreater(3+low(p*p*(1+2*q)),Q('-.389'))

    def test_self_links(self):
        from test_network import f,g
        tau=p+p*p*q
        scores=[]
        for m in (3,4):
            mass=bad=0
            for bits in product((0,1),repeat=m+1):
                if all(a or b for a,b in zip(bits,bits[1:])):
                    weight=p**sum(bits)*q**(m+1-sum(bits))
                    mass+=weight
                    if not(bits[0] or bits[-1]):bad+=weight
            # Bound changes of the bad event by a product coupling.
            ratio=(bad+Q(m+1,unit))/mass
            self.assertLess(ratio,Q('.457'))
            self.assertLess(ratio,(q-Q(1,unit))**2)
            base=1+m+low(mass)
            for kind in ('none','leaf','one','two','one-d','two-d'):
                y=ratio*q
                extra=0
                if kind=='leaf':
                    y*=f/g
                    extra=low(2*g)
                if kind.startswith('one'):
                    y/=1+q
                    extra=low(2*f)/2
                if kind.startswith('two'):
                    y*=p/tau
                    extra=low(4*tau)/2
                if kind.endswith('-d'):extra=2*extra+Q('.226')
                term=low(1-y)
                if kind=='one':
                    term=min(low(1-y/Q('.77')),(term+low(1-y/Q('.707')))/2)
                scores.append(((base+extra+term)/(1+(kind=='leaf')),m,kind))
        self.assertGreater(min(scores)[0],Q('.003'))
        print('self-link local cases',len(scores),'minimum',float(min(scores)[0]),min(scores)[1:])

    def test_self_graphs(self):
        # Two self-linked triples joined by an independent third path.
        count=0
        for a,b,c in product((3,4),(3,4),(1,2,3,4)):
            start=0
            masks=[]
            ends=[]
            for m in (a,b,c):
                ends.append((start,start+m))
                masks.extend(3<<i for i in range(start,start+m))
                start+=m+1
            for i in (0,1):
                masks.append(sum(1<<x for x in (*ends[i],ends[2][i])))
            hist=Counter(x.bit_count() for x in range(1<<start) if all(x&mask for mask in masks))
            prob=sum(v*p**w*q**(start-w) for w,v in hist.items())
            self.assertGreater(len(masks)+low(prob),Q('.006'))
            count+=1
        print('exhaustive paired self-link graphs',count)

    def test_rates(self):
        lam=Q('.083');eps=Q('.0001')
        for d in range(5):
            self.assertGreaterEqual(Q(2,3)*(1-lam)-Q('.0225')*(4-d),
                                    Q('.518')+Q('.022')*d+eps)
        for d in range(4):
            self.assertGreaterEqual((1-lam)/3-Q('.0225')*(3-d),
                                    Q('.238')+Q('.022')*d+eps)
        for d in (0,1):
            self.assertGreater((1-4*lam)/3-Q('.0225')*(1-d),
                               Q('.160')+Q('.022')*d+eps)
            self.assertGreaterEqual(Q('.161')-Q('.137')-Q('.0225')*(1-d),
                                    Q('.022')*d+eps)
        self.assertEqual(390-520+34,-96)
        self.assertLessEqual(238*2+34*2,650)
        self.assertLessEqual(238+34,325)
        self.assertEqual([max(0,238*i-518) for i in range(5)],[0,0,0,196,434])
        self.assertEqual([max(0,238*i-238) for i in range(3)],[0,0,238])
        self.assertEqual(161+238+1-226,174)
        self.assertLess(-160+238+1-226,0)
        self.assertGreater(1-3*(p+Q(1,unit)),0)

    def test_length_budget(self):
        excess=lambda n:max(0,n-2)
        for i,j in product(range(81),repeat=2):
            # Zero denotes a private endpoint. A return closes an extra edge.
            self.assertLessEqual(excess(i+j+1)-excess(i)-excess(j),5)
            self.assertLessEqual(i+j+2-excess(i)-excess(j),6)
            self.assertLessEqual(excess(i)+excess(j),excess(i+j+2))
        for m in range(3,161):
            self.assertLessEqual(m+1-excess(m),6)
            self.assertLessEqual(excess(m-2),m)

    def test_interior_cuts(self):
        cases=0
        for length in range(2,81):
            for cut in range(1,length):
                for left,right in product((0,1),repeat=2):
                    # 1 means the original end was outside.
                    if left and right and length<3:continue
                    before=left+right
                    after=z=cleanup=detached=iso=0
                    for outside,t in ((left,cut-1),(right,length-cut-1)):
                        if t==0:
                            z+=outside
                            iso+=1-outside
                        else:
                            detached+=1
                            if outside and t<=2:cleanup+=1
                            else:after+=1+outside
                    self.assertEqual(after+z+2*cleanup,before+detached)
                    self.assertLessEqual(detached+iso,2)
                    cases+=1
        print('interior cut configurations',cases)

