"""Rational support tests for TWO_ORIGINALS.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_two_partners import power,scenarios,checked,W,mu,h,I
from test_double_trigger import tables as doubles

costs={'x':'.077','xt':'.106','bt':'.151','btu':'.054',
       'bb':'.140','xb':'.040'}


def endpoints(d):
    z=power(d)
    M=1+z
    L=M+1
    V=M*M
    U=V+L
    A=power(F('2.78')+F('.335')*d)
    B=power(F('1.452')+F('.42')*d)
    D=B+z*A
    G=V+z*U
    H=M+z*L
    T=power(W.b+max((mu.a-1)*d,(mu.b-1)*d))
    result={k:[v] for k,v in scenarios(d,(A,B))}
    result['open']+=result.pop('direct')
    dt=dict(doubles(d,(A,B)))
    result['new']=[dt.pop(k) for k in ('defer','direct','project')]
    for k in ['oldB','oldX']:
        result[k]=[dt.pop(k),dt.pop(k+'1' if k=='oldB' else k+'2')]
    for k,v in dt.items():
        if k in ('padGroup','twice') and d<F(-336,128):
            continue
        if k=='low' and d>F(-336,128):
            continue
        result['double_'+k]=[v]

    def test(tag,rows):
        threshold=F('.0003') if tag not in costs else -F(costs[tag])
        g=power(threshold)*F('1.0003')
        low,high=F(0),F(1)
        for i,j,k in rows:
            v=2*(j-k)
            u=g*i-2*k
            if v>0:
                low=max(low,u/v)
            elif v<0:
                high=min(high,u/v)
            elif u>0:
                low=2
        result.setdefault(tag,[]).append((low,high))

    test('xx',[(A*A,U*U-L*L,4*V),(A*B,U*V,0),(B*B,V*V,0)])
    test('side',[(A,2*M,L),(D,2*z*L,H)])
    for pos,k in [('freshX',z*L),('freshB',H)]:
        test(pos,[(A*T,U*U-L*L,2*M*L),(D*T,G*U-k*L,2*M*k)])
    test('x',[(A,V,2*M),(D,V*M,2*z*M)])
    hit=[(A,U,0),(B,V,0)]
    test('xt',hit+[(A*M,U*M-L,2*M)])
    for name,w in [('bt',M),('btu',V)]:
        for r,s in [(L,H),(2*M,2*z*L)]:
            test(name,hit+[(A*w,U*w-L,r),(D*w,G*w-H,s)])

    def combine(*xs):
        return tuple(map(sum,zip(*xs)))

    active=A,U,L,2*M
    forced=B,V,M,2*z
    for tag,f0 in [('xb',(B,V,0,0)),('bb',forced)]:
        for m,n in [(2,2),(2,3),(3,2),(3,3)]:
            def row(g,j):
                return g[0]*j[0],g[1]*j[1]-g[2]*j[2],g[m]*j[n]
            aa=row(active,active)
            ab=row(active,forced)
            ba=row(f0,active)
            bb=row(f0,forced)
            both=tuple(z*x for x in aa)
            three=combine(both,ab,ba)
            test(tag,[aa,combine(both,ab),combine(both,ba),three,
                      combine(tuple(z*x for x in three),bb)])
    return result


class Originals(TestCase):
    def test_grid(self):
        assert __debug__
        old=endpoints(F(-24))
        for i in range(-24*128+1,4*128+1):
            new=endpoints(F(i,128))
            for tag in old.keys()&new.keys():
                assert len(old[tag])==len(new[tag])
                assert any(max(a,c)<=min(b,d) for (a,b),(c,d)
                           in zip(old[tag],new[tag])),(i,tag)
            old=new

    def test_retirement(self):
        a,b,c=I('.705'),I('.255'),I('.04')
        self.assertEqual((a+2*b+3*c).a,F('1.335'))
        val=-a*(a/3).log()-b*(b/3).log()-c*c.log()
        self.assertGreater(val.a,F('2.78')-F('.215'))
        self.assertGreater((2*h(I('.21'))).a,F('1.452')+F('.030'))
