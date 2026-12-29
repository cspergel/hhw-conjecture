"""No prediction search. Check the actual miss frequency of a funded split."""
from time import perf_counter
from test_pending import F,P,binomial,arm,lg
from test_narrow import inventory,conv
from verify_cross_links import variants,masks
from verify_join import candidate,rem
from verify_boundary import revised,sub,exact_row,fund


def bounded(pos,neg,m,h,cap=F('.48')):
    assert len(pos)==len(neg)<=210
    assert min(pos)>=0 and min(neg)>=0 and sum(pos)*sum(neg)>0
    k=candidate(pos,neg,float(m))
    zero=(0,)*len(pos)
    for scale in (750,3500,12000,50000):
        d=max(1,k//scale)
        pts=[(*exact_row(c,zero,1,0,F(k+i*d,10**7)),r)
             for r,c in enumerate([pos,neg]) for i in [-1,1]]
        for a,x,r in pts:
            if a>=m-F(1,10**8) or abs(x+h)>20:continue
            for b,y,s in pts:
                if b<=m+F(1,10**8) or abs(y+h)>20:continue
                if (b-m)*r+(m-a)*s>cap*(b-a)-F(1,10**10):continue
                if (b-m)*(h+x)+(m-a)*(h+y)>(b-a)*F(1,10**9)+F(1,10**10):
                    return True
    return False


def test_split(i,j,held):
    pair=((arm(i),2),(arm(j),2))
    a=rem(pair,0)
    total=conv(a,binomial(2))
    for k in masks(i,j)['C']:
        neg=rem(pair,k)+(0,0)
        pos=sub(total,neg)
        for m,h in held:
            assert bounded(pos,neg,m+2*P,h),(i,j,k,m)


def run():
    assert __debug__ and 1+lg(F('.52'))>F('.0281')
    before=perf_counter()
    count=0
    with inventory():
        revised()
        for index,(i,j,held) in enumerate(variants()):
            test_split(i,j,held)
            count+=2*len(held)
            if index%300==0:
                print(index,i,j,count,round(perf_counter()-before,2),flush=True)
                lg.cache_clear()
    print('Link padding',count,round(perf_counter()-before,2),flush=True)


if __name__=='__main__':run()
