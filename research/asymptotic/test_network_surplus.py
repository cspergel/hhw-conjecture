"""Spare probability factor for connected components outside the bare forks."""
from unittest import TestCase
from test_universal_graphs import Q,s,R,r,plans,prob,shapes,size,edges,fifth_weight
from test_cycle_slots import shapes as extensions,mass,edges as num_edges

class Surplus(TestCase):
    def test_small(self):
        count=0
        trees=[t for t in shapes() if size(t)>1 and plans(t)!={(0,0,1)}]
        cycles=[t for t in extensions() if 'None' in repr(t)]
        for j in range(1640,1842):
            p=Q(j,10000)
            h=p+Q(1,10000)
            rate=r if j>=1840 else R
            y=(p+(1-p)*p**2)/R**2
            def check(A,m,choices):
                nonlocal count
                ratio=(A/rate**m)**5/max(fifth_weight(y,*plan) for plan in choices)
                self.assertLessEqual(ratio**8,s,(j,m,choices))
                count+=1
            for t in trees:check(prob(t,h),edges(t),plans(t))
            for t in cycles:
                fixed=0 if t is None else (2 if t==((None,),) else 1)
                check(mass(t,h),num_edges(t),[(fixed+1,1,0)])
            for n,L in ((5,3),(6,5)):
                A=h**(n-2)*(h**2+n*h*(1-h)+L*(1-h)**2)
                check(A,n*(n-1)//2-L,[(0,n-1,0)])
        print('component surplus comparisons',count)

    def test_induction(self):
        self.assertLess((R*(1+Q('.185')/(3*Q('.815')))/r**5)**40,s)
        self.assertLess((R*(1+Q('.151')/(1+4*Q('.151')))/r**6)**40,s)
        self.assertLess((R*(1+Q('.029'))*(R/r)**4/r**6)**40,s)
        self.assertLess((7*(R*s)**6/r**21)**40,s)
        self.assertLess((R/r)**2,r)

