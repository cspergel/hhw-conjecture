"""Search only. The standalone certificate verifier does not import this module."""
from functools import lru_cache
from time import perf_counter
import os,sys
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.spatial import ConvexHull
from verify_long_envelope import envelope,sub
from verify_long_join import tasks,setup,rem,table
from test_narrow import inventory,conv
from test_pending import P,F,arm,binomial,p,q,data

states=[(i,j) for i in range(2,17) for j in range(i,101)]
idmap={s:i for i,s in enumerate(states)}
N=len(states)
G=np.arange(-32,33)*.025+2.54
K=len(G)
S=np.unique(np.round(np.r_[np.arange(-2.,2.01,.04),np.arange(-.8,.8,.008),
                     np.arange(-.24,.24,.002),np.arange(-.04,.04,.001)],8))


@lru_cache(None)
def mat(n):
    w=np.arange(n+1)
    a=w*np.log2(p)+(n-w)*np.log2(q)
    return np.exp2(a[None,:]+S[:,None]*w[None,:])


def cost(c,M,h):
    vec=np.array(c,dtype=float)
    A=mat(len(c)-1)
    z=A@vec
    mean=A@(vec*np.arange(len(c)))/z
    return mean-M,mean*S-np.log2(z)-h


def hull(x,y):
    points=np.column_stack((x,y))
    vs=ConvexHull(points).vertices
    vs=np.roll(vs,-np.argmin(x[vs]))
    vs=vs[:np.argmax(x[vs])+1]
    return np.interp(G,x[vs],y[vs],left=10.,right=10.)


def prices(pair):
    i,j=pair
    link=((arm(i),2),(arm(j),2))
    graph,_,h=setup(link)
    h=float(h)
    m=.618*(i+j)
    a=rem(link,0)
    x,y=cost(a,m,h)
    release=np.interp(G,x,y,left=10.,right=10.)
    if i<4 or i>=16:return release,np.full(K,10.)
    need=np.full(K,-10.)
    def add(c,j):
        x,y=cost(c,m+j*p,h+1)
        np.maximum(need,np.interp(G,x,y,left=10.,right=10.),out=need)
    add(envelope(i,j),0)
    add(envelope(j,i),0)
    for k in [1,2,1<<(i+3),2<<(i+3)]:
        add(sub(a,rem(link,k)),0)
    for mode,k,l in tasks(i,j):
        if mode=='internal':continue
        neg=rem(link,k)+(0,)*l
        pos=sub(conv(a,binomial(l)),neg)
        if mode=='exact':
            x,y=cost(pos,m+l*p,h+1)
            u,v=cost(neg,m+l*p,h+1)
            need=np.maximum(need,hull(np.r_[x,u],np.r_[y,v]))
        else:add(pos,l)
    return release,need


def prepare():
    with inventory():
        table()
        rows=[]
        before=perf_counter()
        for index,s in enumerate(states):
            rows.append(prices(s))
            if index%200==0:print('menus',index,round(perf_counter()-before,1),flush=True)
    np.save('cost.tmp.npy',np.array(rows))


if __name__=='__main__':prepare()
