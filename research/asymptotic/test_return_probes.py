"""Elementary inequalities for RETURN_PROBES.md."""
from unittest import TestCase
from test_hidden_triples import p,q,alpha,mu,w,binary,h,F,t

tol=F('1e-9')


def point(r,a):
    return 1+a*t.lg(r)+(1-a)*t.lg(1-r)


def opening(r,beta):
    s=(mu-1-2*p*beta)/(1-beta)
    assert F('.1')<s<F('.3')
    assert 1+2*p*beta+(1-beta)*s==mu
    return point(r,beta)+binary(beta)+beta*2*h+(1-beta)*(1+binary(s))-w


def second(r,beta,active):
    n=2 if active else 1
    old=w if active else 2*h
    if active:
        s=(mu-1)/(2*beta)
        assert 1+beta*2*s==mu
    else:
        s=2*p/beta-1
        assert 1+beta*(1+s)==1+2*p
    assert F('.1')<s<F('.3')
    return point(r,beta)+binary(beta)+beta*n*binary(s)-old+1-beta


class Returns(TestCase):
    def test_interrupted(self):
        assert __debug__
        r,s,beta=map(F,('.61','.60','.52'))
        for active in (0,1):
            first=point(r,1) if active else opening(r,beta)
            branch=1 if active else beta
            options=[point(s,1),second(s,F('.56') if active else F('.30'),active),
                     point(s,alpha if active else 1),F('.463') if active else F(1)]
            print(active,[round(float(first+branch*v),6) for v in options])
            self.assertGreater(first+branch*min(options),F('.05')+tol)
            self.assertLess(min(options),F('.264')-tol)

    def test_unpadded(self):
        r,s,beta=map(F,('.57','.27','.46'))
        a=point(r,1)+point(s,alpha)-(1-alpha)*p
        b=opening(r,beta)+beta*point(s,p)
        print('Unpadded',float(a),float(b))
        self.assertGreater(min(a,b),F('.068')+tol)

    def test_same_position(self):
        r,beta=map(F,('.78','.52'))
        spare=(mu-1)/2
        a=point(r,1)+1+2*binary(spare)-w
        b=opening(r,beta)+beta
        print('Same',float(a),float(b))
        self.assertGreater(min(a,b),F('.217')+tol)
