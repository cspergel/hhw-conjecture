"""Follow residual two-edge paths. Run without -O."""
from itertools import product, combinations_with_replacement as bags
from unittest import TestCase
from test_component_credit import F,bounds,pieces,path,same,TRI
from test_bare_follow import (A,D,L,H,U,V,mu,price,tags,corners,
                              gaps,log,high,quad)

from test_shadow import S
from test_padding_odds import ln
from test_bare_follow import loss,on_hit,coin
from test_compensation import r as prediction,t0
from test_component_credit import arm,BOW,FULL
fee=F('.053')
arm_fee=F('.026')
triangle_fee=F('.093')
triangle=F('.32')
entries={k:v for k,v in tags.items() if k.islower()}
entries.update(a=(F('.733'),arm_fee,price),
               p=(F('.712'),0,arm_fee),
               q=(F('.577'),0,arm_fee),
               r=(F('.154'),0,arm_fee))


values={path(1):48,TRI:320,arm(0):23,path(3):23,path(5):10,path(7):3,
        arm(2):3,BOW:23,FULL:14,D:36}

def basic():
    out=set()
    for s,n in values.items():
        if s==path(1) or s==TRI:continue
        for k,u in enumerate(bounds(s)):
            if not k or not u:continue
            v=sum(y for t in pieces(s,k) for g,y in values.items() if same(g,t))
            out.add((u,F(v,1000),F(n,1000),k.bit_count()))
    return out

def frontier(m):
    a={row[:3] for row in m}
    return sorted((u,v,w) for u,v,w in a if not any(
        U>=u and V<=v and W>=w and (U,V,W)!=(u,v,w) for U,V,W in a))


def classify(m):
    count=0
    out=[{},{}]
    for n in range(1,5):
        for j in range(n+1):
            for names in bags(entries,n-j):
                for other in bags(m,j):
                    group=[entries[k] for k in names]+list(other)
                    count+=1
                    for new,g in enumerate(gaps(group)):
                        if g>0:
                            key=''.join(names)+'m'*j
                            out[new][key]=max(g,out[new].get(key,0))
    return count,out


def extra(i,r,h):
    return ((1-L)**i*F('.899')**r*F('.94')**h,fee*r+triangle_fee*h,0)


class Three(TestCase):
    def test_shared(self):
        z=F('.1903')
        self.assertLess((1-L)*U(z)+L*V(z),mu.interval()[0])
        q=1-z
        self.assertLess(q*(1+q*L)/(1+q*(1+q)*L),F('.733'))
        for z,e in product([F('.1903'),F('.192')],[L,H]):
            q=1-z
            words={w:z**((w&7).bit_count())*q**(3-(w&7).bit_count())*
                   (e if w&8 else 1-e) for w in range(16) if w&7 and w&9}
            self.assertEqual(sum(x for w,x in words.items() if not w&2)/sum(words.values()),
                             q*(1+q*e)/(1+q*(1+q)*e))
        self.assertGreater(2+log(F(1,3))-triangle_fee,triangle)

    def test_path(self):
        for k in (2,4):
            self.assertEqual(len(list(pieces(A,k))),1)
            self.assertEqual(set(next(pieces(A,k))),{7^k,9})
        # Take bit 4 as a dummy, canceling from these ratios.
        for r in corners((3,9)):
            for k,name in [(2,'p'),(8,'p'),(10,'q'),(1,'r')]:
                self.assertLess(r[k],entries[name][0])
            self.assertTrue(all(not r[k] for k in (3,9,11)))
        self.assertTrue(same((3,9),path(2)))
        self.assertTrue(same((3,9,10),TRI))

    def test_all(self):
        m=basic()
        f=frontier(m)
        for u,v,w in f+list(entries.values()):
            self.assertTrue((u<=F('.735') and w<=price) or
                            (u<=F('.66') and w<=high))
        count,out=classify(f)
        print('Frontier and cases',len(f),count)
        print('Raw exceptions',*[sorted(z) for z in out])
        detail={}
        for name in set(out[0])|set(out[1]):
            self.assertLessEqual(name.count('m'),1)
            for u,v,w,j in (m if 'm' in name else [(1,0,0,0)]):
                size=j+len(name.rstrip('m'))+name.count('b')+name.count('q')+2*name.count('d')
                group=[entries[k] for k in name if k!='m']+[(u,v,w)]
                for i,r,h in product(range(4),repeat=3):
                    n=i+r+h
                    if n>3:continue
                    for fresh,g in enumerate(gaps(group+[extra(i,r,h)])):
                        if g<=0:continue
                        if not fresh and not n:
                            if name in ('a','p','e','d','q'):continue
                            if name=='b':g=price-on_hit(F('.522'),F('.023'))
                        if fresh and ((name=='aa' and not n) or
                                      (name=='a' and n==1 and not h)):continue
                        self.assertGreaterEqual(size+n+fresh,2)
                        self.assertLess(n,3)
                        self.assertLessEqual(size+n+fresh,3-fresh,(name,j,i,r,h,fresh,g))
                        detail[name,fresh]=max(detail.get((name,fresh),0),g)
        print('Ceilings in .0001',sorted((k,(v*10000).__ceil__()) for k,v in detail.items()))
        self.assertEqual({name for name,new in detail if new},{'a','p','e'})
        self.assertLess(max(detail.values()),F('.0548'))
        self.assertLess(max(g for (name,new),g in detail.items() if new),F('.0357'))

    def test_high(self):
        z=F('.206')
        self.assertGreater(F('.391')*U(z)+F('.609')*V(z),mu.interval()[1])
        for k in range(6):
            self.assertGreater(quad(min(F('.391'),F('.735')**k),0,True),
                               k*F('.036')+3*F('.0125'))
        for cap,bonus in [(z,0),(H,F('.0125'))]:
            y=min(r[8] for r in corners(A,L,cap))
            self.assertGreater(y,F('.5'))
            self.assertGreater(F('2.88')*(y-F('.5'))**2+bonus,price)
        self.assertLess(max(entries[k][2] for k in entries),F('.036'))
        self.assertLessEqual(max(w for u,v,w,j in basic()),F('.036'))

    def test_special(self):
        self.assertGreater(L/(2-L)-fee-coin,F('.048'))
        self.assertGreater(on_hit(F('.423'),F('.036')),price)
        self.assertGreater(on_hit(F('.522'),F('.096')),price)
        self.assertGreater(on_hit(F('.577'),triangle),arm_fee)
        y=min(r[k] for r in corners((3,9)) for k in [2,8])
        self.assertGreater(y,F('.65'))
        self.assertGreater(F('2.88')*F('.15')**2,arm_fee)

    def test_fresh(self):
        r=F('.47493')
        self.assertGreater(prediction.interval()[0],r)
        self.assertLess(t0.interval()[1],F('.79945'))
        for u,v,w,z in [(F('.733')*(1-L),arm_fee,price,F('.198')),
                        (F('.733')*F('.899'),arm_fee+fee,price,F('.1959')),
                        (F('.733')**2,2*arm_fee,2*price,F('.2004'))]:
            self.assertLess(u*U(z)+(1-u)*V(z),mu.interval()[0])
            self.assertGreater(quad(u-F('.01'),v,True),w)
            self.assertGreater((u-F('.01'))*F('.58'),F('.05'))
            x=u*S(z)
            self.assertLess(x,r)
            self.assertGreater(log(r*(1-x)/(x*(1-r))),v)
            charge=11*F('.041')**2*(F('.80945')-u)**2/ln(F(2))[0]
            score=x*log(x/r)+(1-x)*log((1-x)/(1-r))+x*v-loss-charge
            self.assertGreater(score,w)
