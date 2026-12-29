"""Independent product check for linked arms. Pure Python, no input data."""
from itertools import combinations_with_replacement
from time import perf_counter
from test_pending import P,Q,F,p,q,arm,lg
from test_narrow import inventory
from verify_join import setup,rem,witness,polynomial
from verify_long_join import table


def integer_moments(coeff,x,y):
    n=len(coeff)-1
    z=w=0
    power=1
    for k in range(n,-1,-1):
        add=coeff[k]*power
        z=z*x+add
        w=w*x+k*add
        power*=y
    return z,w


def real_moments(coeff,x):
    z=w=0.
    for c in reversed(coeff):
        w=(w+z)*x
        z=z*x+c
    return z,w


def product_moments(pos,neg,x,y,r,j):
    z,w=pos
    u,v=neg
    net=z**r*(x+y)**j-u**r*y**j
    wt=r*(z**(r-1)*w*(x+y)**j-u**(r-1)*v*y**j)
    if j:
        wt+=j*x*z**r*(x+y)**(j-1)
    return net,wt


def exact_row(a,b,r,j,t):
    assert F('.1')<t<10 and P.denominator==Q.denominator
    x=P.numerator*t.numerator
    y=Q.numerator*t.denominator
    net,wt=product_moments(integer_moments(a,x,y),integer_moments(b,x,y),x,y,r,j)
    n=(len(a)-1)*r+j
    assert 0<net and 0<=wt<=n*net and n<=618
    M=F((wt<<64)//net,1<<64)
    G=1+lg(F(net,(P.denominator*t.denominator)**n))-M*lg(t)
    return M,G


def prove(a,b,m,h,r,j,floor):
    assert len(a)==len(b) and all(u>=v>=0 for u,v in zip(a,b))
    l,u=.25,3.
    target=r*m+j*P
    c,d=polynomial(a),polynomial(b)
    for _ in range(24):
        t=(l+u)/2
        z,w=product_moments(real_moments(c,t),real_moments(d,t),p*t,q,r,j)
        if w/z<float(target):l=t
        else:u=t
    k=round(1e7*t)
    shift=k//750
    rows=[exact_row(a,b,r,j,F(v,10**7)) for v in [k-shift,k+shift]]
    return witness(target,r*h-floor,rows)


def run(start=0,stop=None):
    assert __debug__
    cases=0
    issues=[]
    before=perf_counter()
    with inventory():
        table()
        for index,(i,j) in list(enumerate(combinations_with_replacement(range(14,101),2)))[start:stop]:
            pair=((arm(i),2),(arm(j),2))
            _,m,h=setup(pair)
            a=rem(pair,0)
            weak=(4,1<<(i+2),4<<(i+3),1<<(i+j+5))
            b=tuple(map(max,zip(*(rem(pair,k) for k in weak))))
            for r,l,floor in [(2,0,'-.18'),(2,1,'.10'),(3,0,'.14'),(1,3,'.001')]:
                if not prove(a,b,m,h,r,l,F(floor)):
                    issues.append((i,j,r,l))
                cases+=1
            if index%250==0:
                print(index,round(perf_counter()-before,2),len(issues),issues[-2:],flush=True)
                lg.cache_clear()
    print('Product summary',cases,len(issues),issues[:10],round(perf_counter()-before,2),flush=True)
    return issues


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--start',type=int,default=0)
    parser.add_argument('--stop',type=int)
    args=parser.parse_args()
    result=run(args.start,args.stop)
    assert not result
