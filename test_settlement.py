"""Rational local bounds for SETTLEMENT.md."""
from unittest import TestCase
from fractions import Fraction as F
from test_recycling import m,w,counts,conv,price,mu,eta,g,p,z,rho
from test_tree_packets import log2,eps,entropy,deficit

e=counts(p,8)
target=g+price*(4-eta)


def power(a,k):
    out=[1]
    for _ in range(k):
        out=conv(out,a)
    return out


def tilted(a,x):
    out=[n*x**i for i,n in enumerate(a)]
    return [q/sum(out) for q in out]


def kernel(case,groups,extra,free,t):
    k=len(groups)+extra
    n=conv(power(m,k),power([1,1],free))
    d=conv(power(m,extra),power([1,1],free))
    for group in groups:
        d=conv(d,group)
    d+=[0]*(len(n)-len(d))
    P=conv(tilted(power(m,k),z),tilted(power([1,1],free),F(1,4)))
    Z=[t*x+(1-t)*(y-x) for x,y in zip(d,n)]
    R=[x/y for x,y in zip(P,Z)]
    for x,y in zip(R,R[1:]):
        case.assertGreaterEqual(y,rho*x)
    miss=sum(t*x*y for x,y in zip(d,R))
    H=k*entropy(p.values())+free*entropy([F(1,5),F(4,5)])
    pay=1-sum(x*(log2(y)+eps) for x,y in zip(P,R))-H
    # K = H(input) - H(output) for M-only blocks.
    loss=1-pay+miss*log2(t)+(1-miss)*log2(1-t)+eps
    return pay,miss,loss


class Settlement(TestCase):
    def test_immediate(self):
        for other,k,t,margin in [(w,8,999,1915),(e,5,220,1187)]:
            pay,_,_=kernel(self,[w,other],k,0,F(t,1000))
            self.assertGreater(pay-(k+2)*g,F(margin,100000))

    def test_free(self):
        for other,k,t,margin in [(w,25,997,15),(e,10,277,34)]:
            pay,q,_=kernel(self,[w,other],0,k,F(t,1000))
            self.assertGreater(pay+2*price*q-2*target,F(margin,10000))

    def test_three(self):
        for i,t in enumerate([344,360,373,384]):
            pay,_,_=kernel(self,[w]*(3-i)+[e]*i,0,0,F(t,1000))
            self.assertGreater(pay-3*target,F(1,100))

    def test_padded(self):
        cap=F(853,1000)
        for group,j,t in [(w,2,366),(e,1,367)]:
            _,q,loss=kernel(self,[w,group],0,0,F(t,1000))
            self.assertLess(q*cap**j,F(1,2))
            self.assertGreater(deficit(q*cap**j)-loss,2*target+F(13,1000))

    def test_rolling(self):
        c=mu-1
        drift=eta-mu-F(1,3)
        self.assertTrue(0<drift<F(308,1000)*c)
        self.assertEqual(eta-F(4,3),c+drift)
        self.assertEqual(eta+F(2,3)-2*mu,drift-c)
        self.assertLess(c+drift,1)
        self.assertLess(c+F(1,3)+drift,1)

    def test_window(self):
        for group,lo,hi,down,up in [(w,467,532,473,533),(e,468,530,467,541)]:
            theta=sum(x*z**i for i,x in enumerate(group))/sum(x*z**i for i,x in enumerate(m))
            for edge,bias in [(lo,down),(hi,up)]:
                t=F(bias,1000)
                _,q,loss=kernel(self,[group],0,0,t)
                rate=F(edge,1000)*q/theta
                self.assertTrue((rate<F(1,2)) if edge==lo else (rate>F(1,2)))
                self.assertGreater(deficit(rate)-loss,g)
                ratios=[z**i/(t*x+(1-t)*(1-x)) for i,x in
                        enumerate([F(n,m[i]) for i,n in enumerate(group+[0])])]
                for x,y in zip(ratios,ratios[1:]):
                    self.assertGreaterEqual((1-t)*y,rho*t*x)

    def test_fallback(self):
        a=F(1845,949)
        endpoint=F(1,4)+F(135,1000)*F(223,1000)+4*price/9
        extra=F(3,10000)*F(2308,1000)
        self.assertLess(endpoint+extra,F(285,1000))
        self.assertLess(F(1,3)+F(135,1000)*F(2,3)-endpoint+extra,F(141,1000))
        self.assertLess(F(2,3)+F(135,1000)*(F(8,3)-eta)+extra,F(800,1000))
        loss=max(F(2,3),1+mu-eta,mu+F(4,3)-a+F(45,1000))
        self.assertLess(F(1,3)+F(135,1000)*loss+extra,F(430,1000))
        self.assertGreater(F(467,1000)*F(21,100000)/g/5,F(486,100000))
