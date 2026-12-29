"""Enclosures for MARKED_RETURN.md. Run with assertions enabled."""
from unittest import TestCase
from test_exact_scores import F,I,p,q,calc


def h(x):
    return -x*x.log()-(1-x)*(1-x).log()


mu=I('.5')+4*p
W=-mu*p.log()-(3-mu)*q.log()-1
z=2*q/(1+p)
_,C,_,rho=calc(1,0,0,z)


def start(r,b):
    s=(mu-1-2*p*b)/(1-b)
    assert s.a>F('.06') and s.b<F('.25')
    val=1+b*r.log()+(1-b)*(1-r).log()+h(b)+b*2*h(p)+(1-b)*(1+h(s))-W
    slope=((1-b)*r/(b*(1-r))).log()+2*h(p)-1-h(s)+(s-2*p)*((1-s)/s).log()
    return val,slope


class Marked(TestCase):
    def test_constants(self):
        assert __debug__
        self.assertTrue((3-4*p.a)**2>5>(3-4*p.b)**2)
        self.assertTrue(F('-.13803677')<C.a<C.b<F('-.13803676'))
        self.assertTrue(0<rho.a<rho.b<1)
        self.assertLess((2*I('.5502033243')).log().b+C.b,0)
        self.assertGreater((2*I('.5502033244')).log().a+C.a,0)

    def test_entry(self):
        # ell, first prediction, split, U lower, V lower, gain
        for row in [
            ('.06','.5502034','.438086','.081619','-.13803677','.00000015'),
            ('.10','.557','.454','.1375','-.138037','.0177'),
            ('.138','.565','.467','.1865','-.138037','.0382'),
            ('.20','.601','.508','.26303','-.210211','.0552'),
            ('.378','.733392','.6284','.4625758','-.4658435','.0868128')]:
            l,r,b,u,v,g=map(I,row)
            self.assertGreater((1+l).log().a,u.a)
            cap=q*(1-l).log()+p*(1+l).log()
            self.assertGreater(min(C.a,cap.a),v.a)
            a=(2*r).log()+v
            f=start(r,b)[0]+b*u
            self.assertGreater(min(a.a,f.a),g.a)
            print(row[0],float(a.a),float(f.a))

    def test_tangent(self):
        r=I('.5502033243','.5502033244')
        u=I('.081618')
        for sign,x in [(1,'.438085'),(-1,'.438086')]:
            b=I(x)
            val,slope=start(r,b)
            self.assertGreater((sign*(slope+u)).a,0)
            self.assertLess((val+u*b).b,F('-1e-7'))
            self.assertLess(abs((slope+u).a)+abs((slope+u).b),F('2e-5'))

    def test_profiles(self):
        # Exact normalized mass identity for representative rational tilts.
        for w in map(F,('.2','1','1.5','3','4','9')):
            for l in map(F,('.01','.12','.38','.8')):
                a,b=p.a*w,q.b
                f=a+b
                L=max(l,a/(2*b-a) if a<b else F(1))
                P=(1-L)*b+(1+L)*a
                A=b+(1+L)*a/2
                self.assertEqual(A-P,L*b-(1+L)*a/2)
                self.assertEqual((1+L)*(f**3-b**3)-2*L*b*(f**2-b**2),
                                 a*(f*P+2*b*A))
                if L>l and L<1:
                    self.assertEqual(P,A)
                if L==l:
                    self.assertGreaterEqual(A,P)
                if L==1:
                    self.assertGreaterEqual(P,A)
