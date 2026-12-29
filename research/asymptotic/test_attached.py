"""Local certificate for ATTACHED.md. Python 3.10+, no packages."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as bags,product
from math import prod
from unittest import TestCase
from test_shadow import L,H,U,V,S,mu
from test_padding_odds import log,ln
from test_compensation import r as prediction
from test_bare_follow import loss,coin

lo,hi=F('.190'),F('.197')
audit=F('.00001')
A0,A1=F('-.01869'),F('.085')
P0,P1=F('-.0308'),F('.087')
T=F('.0509')
pair,fee=F('.042'),F('.0585')
# Width is the physical size of one selected mask on one mark.
data={k:(F(u),F(w),n) for k,u,w,n in [
    ('a','.733','.03614',1),('e','.645','.03614',1),
    ('b','.524','.03614',2),('d','.424','.03614',3),
    ('p','.712','.03115',1),('q','.577','.03115',2),
    ('t','.595','.0509',1),('u','.270','.0509',2)]}


def gap(names,i,j,new):
    u=prod(data[k][0] for k in names)*(1-L)**i*F('.899')**j
    w=sum(data[k][1]+audit for k in names)
    a=names.count('a')
    v=j*fee+a*(P0+P1)
    charge=a*P1*F('.355')*F('.595')*u/F('.733')
    if new:
        t=max(0,min(u,F('.79944')-F('.58')*v/F('1.96')))
        g=min(F('.392'),F('.98')*(F('.79944')-t)**2+F('.58')*t*v)
        return w+loss+F('.595')*charge-g
    y=max(0,min(u,F('.5')-v/F('5.76')))
    return w+charge-min(F('.4608'),F('2.88')*(F('.5')-y)**2+y*v)


def prob(s,k,z,e):
    m=3 if s==(7,) else 4
    d=[]
    for w in range(1<<m):
        if not all(w&c for c in s):continue
        b=(w&7).bit_count()
        u=z**b*(1-z)**(3-b)
        if m==4:u*=e if w&8 else 1-e
        d.append((w,u))
    return sum(u for w,u in d if not w&k)/sum(u for w,u in d)


class Attached(TestCase):
    def test_birth(self):
        self.assertLess((1-L)*U(lo)+L*V(lo),mu.interval()[0])
        self.assertGreater(F('.665856')*U(hi)+F('.334144')*V(hi),mu.interval()[1])
        self.assertTrue(F('.591')<S(hi)<S(lo)<F('.595'))
        c=A1-(A0+A1)*F('.595')
        self.assertGreater(A0+c*F('.79944')-c*c/F('3.92'),loss)
        self.assertGreater(L/(2-L)-coin-fee,pair)
        self.assertGreater(lo/(2-lo)-coin-fee,F('.046'))
        self.assertGreater(L/(2-L),F('.101'))
        self.assertGreater(fee*F('.38'),loss)

    def test_masks(self):
        # At fixed z, only endpoints theta=.184 and forced e=1 are needed.
        # The formulas checked here increase in Q=1-z.
        for z,e in product([lo,hi],[L,H,F(1)]):
            Q=1-z
            D=1+e*Q*(1+Q)
            R=1+e*Q
            for s,masks in [
                ((7,9),{2:Q*R/D,6:Q**2/D,8:(1-e)/D,10:Q*(1-e)/D,
                        14:Q**2*(1-e)/D,1:e*Q*(1+Q)/D,3:e*Q**2/D}),
                ((3,9),{1:e*Q/R,2:Q/R,8:(1-e)/R,10:Q*(1-e)/R}),
                ((7,),{1:S(z),3:Q**2/(1+Q+Q**2)})]:
                for k,x in masks.items():
                    self.assertEqual(prob(s,k,z,e),x)
            for s,masks in [((7,9),{1:'e',2:'a',3:'b',4:'a',5:'b',6:'b',
                                      8:'e',10:'b',12:'b',14:'d'}),
                            ((3,9),{1:'p',2:'p',8:'p',10:'q'}),
                            ((7,),{1:'t',2:'t',4:'t',3:'u',5:'u',6:'u'})]:
                for k in range(1,16 if s!=(7,) else 8):
                    if s==(3,9) and k&4:continue
                    x=prob(s,k,z,e)
                    if k not in masks:self.assertFalse(x)
                    else:self.assertLess(x,data[masks[k]][0])
        self.assertLess(A0+A1*F('.645'),F('.03614'))
        self.assertLess(P0+P1*F('.712'),F('.03115'))
        self.assertGreater(A1,P1*F('.595'))

    def test_single(self):
        c=F('2.88')
        # e alone, followed on hit by T or pair.
        for b,g,w in [(A0,A1,T),(P0,P1,pair)]:
            self.assertGreater((w-g)/2-(w+g)**2/(4*c),b+audit)
        # A side, P center and T singleton.
        self.assertGreater(c*F('.091')**2+F('.591')*F('.046'),T+audit)
        self.assertGreater(c*F('.091')**2,A0+A1*F('.4')+audit)
        self.assertGreater(c*(F('.591')+F('.212')*F('.4')-F('.5'))**2,
                           F('.03614')+audit)
        self.assertGreater(c*F('.052')**2,P0+P1*F('.38')+audit)
        self.assertGreater(c*(F('.5')-F('.448')*F('.62'))**2,F('.03115')+audit)
        # A center x, miss <= .595(1-alpha).
        g=A1/F('.595')
        self.assertGreater(-A0-g*F('.095')-g*g/(4*c),audit)
        # P outer private label. Lower miss .445+.358 alpha.
        self.assertGreater((1-hi)/(2-hi),F('.445'))
        self.assertLess((1-lo)/(2-lo),F('.448'))
        g=P1/F('.358')
        self.assertGreater(-P0-g*F('.055')-g*g/(4*c),audit)

    def test_width(self):
        count=0
        active={}
        close=set()
        for n in range(1,7):
            for names in bags(data,n):
                size=sum(data[k][2] for k in names)
                for new in [0,1]:
                    count+=1
                    if gap(names,0,0,new)<=0:continue
                    for i in range(4):
                        for j in range(4-i):
                            x=gap(names,i,j,new)
                            if x<=0:continue
                            self.assertLess(i+j,3)
                            width=size+i+j+new
                            if width==1:continue
                            self.assertLessEqual(width,3,(names,i,j,new,x))
                            if new and width==3:
                                close.add((''.join(names),i,j))
                                continue
                            key=new,width
                            active[key]=max(active.get(key,0),x)
        print('Mask checks',count,'maxima per 100000',
              sorted((k,(x*100000).__ceil__()) for k,x in active.items()))
        self.assertEqual(close,set(brackets))
        self.assertLess(active[1,2],F('.04085'))
        self.assertLess(active[0,2],F('.06528'))
        self.assertLess(active[0,3],F('.04086'))
        u=F('.733')**7
        self.assertGreater(1-u+u*log(u)+(1-u)*log(1-u),7*(T+audit))


    def test_close(self):
        r=F('.47493')
        self.assertLess(r,prediction.interval()[0])
        for (names,i,j),(l,h) in brackets.items():
            u=prod(data[k][0] for k in names)*(1-L)**i*F('.899')**j
            w=sum(data[k][1]+audit for k in names)
            a=names.count('a')
            v=j*fee+a*(P0+P1)
            charge=a*P1*F('.355')*F('.595')*u/F('.733')
            l,h=F(l),F(h)
            y=u-F('.01')
            self.assertLess(u*U(l)+(1-u)*V(l),mu.interval()[0])
            self.assertGreater(y*U(h)+(1-y)*V(h),mu.interval()[1])
            self.assertLess(y,F('.79944')-F('.58')*v/F('1.96'))
            self.assertGreater(min(F('.392'),F('.98')*(F('.79944')-y)**2+F('.58')*y*v)
                               -loss-F('.595')*charge,w)
            self.assertGreater(y*F('.58'),F('.05'))
            x=u*S(l)
            self.assertLess(x,r)
            self.assertGreater(log(r*(1-x)/(x*(1-r))),v)
            g=x*log(x/r)+(1-x)*log((1-x)/(1-r))-11*(h-F('.190983'))**2/ln(F(2))[0]
            self.assertGreater(g-loss+x*v-S(l)*charge,w)


brackets={('a',1,0):('.19820','.19857'),('p',0,1):('.19666','.19704'),
          ('p',1,0):('.19883','.19921'),('aa',0,0):('.20045','.20083')}
