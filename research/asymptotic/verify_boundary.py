"""Direct verification of end_prices.txt. No search routine needed."""
from collections import defaultdict,Counter
from pathlib import Path
from time import perf_counter
from test_pending import P,F,lg,arm,path,data,binomial,dim,large,check
from test_narrow import inventory,conv
from verify_join import rem,setup,candidate
from verify_long_envelope import sub,envelope
from verify_long_join import table,tasks
from verify_long_product import exact_row
from test_collisions import proposal


def revised():
    table()
    for k in range(7,14):
        data[path(k)]=F(618*k+655+20*(k-7),1000),F(k*1000+311,1000)
        if k>=8:
            data[arm(k)]=F(618*k+(1300 if k==9 else 1270),1000),F(k+1)


def read():
    states=defaultdict(list)
    for line in Path(__file__).with_name('end_prices.txt').read_text().splitlines():
        i,j,k,d,z=map(int,line.split())
        assert 2<=i<=16 and i<=j<=100 and 0<=k<=64 and z in (0,1)
        assert z or 4<=i<=15
        m=F(618*(i+j)+2540+25*(k-32),1000)
        price=F(d,10**8)
        assert abs(price)<F('.05')
        states[i,j].append((m,price,z))
    return states


def feasible(rows,target,budget,entry=False):
    # Mean proxies have error below 10^-17, prices are rational and exact.
    eps=F(1,10**10)
    for a,x in rows:
        if entry and a==target and x<=budget:
            # a is rational. A target involving P has
            # denominator greater than 1000 and cannot equal a.
            assert target.denominator<=1000
            return True
        if a>=target-eps:continue
        for b,y in rows:
            if b<=target+eps:continue
            if (b-target)*(budget-x)+(target-a)*(budget-y)>F(1,10**12):
                return True
    return False


def edges(states):
    def mean(i,j):
        return data[arm(i)][0]+data[arm(j)][0]
    entries=moves=0
    for i in range(8,16):
        for j in range(i,101):
            opts=[(m,d) for m,d,z in states.get((i,j),[])]
            assert feasible(opts,mean(i,j),0,True),('entry',i,j)
            entries+=1
    for (i,j),values in states.items():
        for m,d,z in values:
            if z:continue
            for a,b in [(i,j),(j,i)]:
                opts=[]
                for c,defect in [(a-2,1),(a+1,0)]:
                    if c>100:continue
                    s,t=sorted((c,b))
                    opts.extend((w+defect,cost) for w,cost,_ in states.get((s,t),[]))
                    if s==16:
                        opts.append((mean(s,t)+defect,F(0)))
                assert feasible(opts,m+P,d),('extension',i,j,m,d,a)
                moves+=1
    print('Certified entries and extensions',entries,moves,flush=True)


def fund(pos,m,h,neg=None):
    assert min(pos)>=0 and sum(pos)>0
    zero=(0,)*len(pos)
    if neg is None:
        polys=[pos]
        k=proposal(zero,pos,1,float(m))
    else:
        assert min(neg)>=0 and sum(neg)>0 and len(pos)==len(neg)
        polys=[pos,neg]
        k=candidate(pos,neg,float(m))
    for scale in (750,3500,12000,50000):
        d=max(1,k//scale)
        rows=[exact_row(c,zero,1,0,F(k+i*d,10**7)) for c in polys for i in [-1,1]]
        for a,x in rows:
            if a>=m-F(1,10**8) or abs(x+h)>20:continue
            for b,y in rows:
                if b<=m+F(1,10**8) or abs(y+h)>20:continue
                if ((b-m)*(h+x)+(m-a)*(h+y) >
                        (b-a)*F(1,10**9)+F(1,10**10)):
                    return True
    return False


def menu(i,j):
    pair=((arm(i),2),(arm(j),2))
    g,_,_=setup(pair)
    a=rem(pair,0)
    yield 'release',0,0,a,None
    for u,v in [(i,j),(j,i)]:
        yield 'inner',u,0,envelope(u,v),None
    for kind,k,l in tasks(i,j):
        if kind=='internal' and k not in (1,2,1<<(i+3),2<<(i+3)):continue
        if any(k&x==x for x in g):continue
        neg=rem(pair,k)+(0,)*l
        total=conv(a,binomial(l)) if l else a
        yield kind,k,l,sub(total,neg),neg if kind=='exact' else None


def run(start=0,stop=None):
    assert __debug__
    before=perf_counter()
    with inventory():
        revised()
        states=read()
        edges(states)
        issues=[]
        stats=Counter()
        for s,((i,j),values) in list(enumerate(sorted(states.items())))[start:stop]:
            for kind,k,l,pos,neg in menu(i,j):
                for m,d,z in values:
                    h=i+j+3+d
                    if kind=='release':
                        price=h-1+(0 if z else F('.10'))
                    elif z:
                        continue
                    else:
                        price=h
                    stats[kind]+=1
                    if not fund(pos,m+l*P,price,neg):
                        issues.append((i,j,float(m),kind,k,l))
                if kind=='release' and all(z for m,d,z in values):
                    break
            if s%100==0:
                print(s,i,j,len(issues),issues[-2:],round(perf_counter()-before,2),flush=True)
                lg.cache_clear()
        print('Boundary summary',dict(stats),len(issues),issues[:8],
              round(perf_counter()-before,2),flush=True)
        return issues


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--start',type=int,default=0)
    parser.add_argument('--stop',type=int)
    args=parser.parse_args()
    issues=run(args.start,args.stop)
    assert not issues
