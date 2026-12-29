"""Rational checks for THREE_CONTACT_LIMIT.md. No optimizer required."""
from unittest import TestCase
from itertools import combinations
from collections import Counter
from test_marked_return import I,F,p,q,mu,W


def minimal(cs):
    return tuple(sorted(e for e in set(cs) if not any(
        f!=e and e&f==f for f in cs)))


def project(cs,b):
    if b in cs:
        return None
    edges=[a^b for a in cs if a&b]
    return minimal([a for a in cs if not a&b]+[
        c|d for c,d in combinations(edges,2)])


def states(s):
    # Primary labels at bits 0..2, pads 3..5, roots 6..8,
    # unprojectable boundary flags 9..11.
    cs=[7]
    free={1,2,4}
    for i,x in enumerate(s):
        if x=='1':
            cs.extend([9<<i,72<<i,576<<i])
            free.update([8<<i,64<<i])
        else:
            free.remove(1<<i)
            cs=[a&~(1<<i) for a in cs]
    seen=set()

    def walk(es,left):
        key=es,left
        if key in seen:
            return
        seen.add(key)
        yield len(free)-len(left),es,sum(left)
        for bit in left:
            after=project(es,bit)
            if after is not None:
                yield from walk(after,left-{bit})
    yield from walk(minimal(cs),frozenset(free))


def slope(z):
    m=1+z
    return z/m+z*(2*m+1)/(m*m+m+1)-3*z/(4+3*z)


def odds(z):
    m=1+z
    y=(1-z*z)/(m*m+m+1)
    t=y*(m+1)/m
    h=m+y*(m+1)
    k=z*(1+y)*(1+t)+y*(1+t)+t*(1+y)
    return y,t,2*(1+y)/h-1,2*k/h-1


def numerator(es,bits,z,flags):
    # All terms are nonnegative. Use rational upper endpoints.
    sums=Counter()
    w=bits
    while True:
        residual=tuple(e>>9 for e in es if not e&w)
        if 0 not in residual:
            for f in flags:
                if all(f&e for e in residual):
                    sums[w.bit_count(),f]+=1
        if not w:
            break
        w=(w-1)&bits
    return sum(n*z**k*flags[f] for (k,f),n in sums.items())


class ContactLimit(TestCase):
    def test_slope(self):
        assert __debug__
        r=I('.24191883570','.24191883571')
        self.assertLess(slope(r.a),mu.a-1)
        self.assertGreater(slope(r.b),mu.b-1)
        for z,left,right in [
                (p/q,'-.017178152','-.017178151'),
                (r,'-.017277376','-.017277375')]:
            m=1+z
            val=(4*m/(1+odds(z)[0])).log()-2
            if z is r:
                val=val+2-W-(mu-1)*z.log()
            self.assertTrue(F(left)<val.a<=val.b<F(right))
            print(float(z.a),float(val.a),float(val.b))

    def test_projections(self):
        for z in [I('.23606797749','.23606797751'),
                  I('.24191883570','.24191883571')]:
            if z.a<F('.24'):
                self.assertTrue(z.a<(p/q).a<=(p/q).b<z.b)
            y,t,u,v=odds(z)
            for pad in [y,t,u,v]:
                self.assertTrue(0<(pad-z).a<(pad-z).b<1)
                # Unused component. Delete pad, root, or both.
                P=pad-z
                den=z*(1+pad)
                for term in [2*z*(z+P),4*z*z]:
                    self.assertLess(term.b,den.a)
            for s in ['0','1','10','11','100','101','110','111']:
                os=[y,t,u if s[:2]=='10' else v]
                den=z
                flags={0:F(1)}
                for i,x in enumerate(s):
                    den=den*(1+os[i])
                    if x=='1':
                        den=den*z
                        P=os[i]-z
                        flags={w+(b<<i):a*(P.b if b else 1-P.a)
                               for w,a in flags.items() for b in (0,1)}
                count=0
                for k,es,bits in states(s):
                    count+=1
                    if s=='0' and k==1 or s!='0' and k==0:
                        # Exact equality by the balancing identities.
                        continue
                    m=numerator(es,bits,z.b,flags)
                    ratio=2**len(s)*(2*z.b)**k*m/den.a
                    self.assertLess(ratio,F('3.85'),(s,k,es))
                self.assertEqual(count,4 if s in ('0','100') else 2**(3*s.count('1')+3-len(s)))
                self.assertGreater((4*(1+z)/(1+y)).a,F('3.94'))
