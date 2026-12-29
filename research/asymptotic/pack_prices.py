from price_search import *
from collections import Counter,deque
import json

D=np.fromfile('endprices.tmp').reshape(N,K)
L=np.load('cost.tmp.npy')[:,0,:]


@lru_cache(None)
def hull(i,j,side):
    pts=[]
    if side==2:
        moves=[(i,j,0.)]
    else:
        if side:i,j=j,i
        moves=[(i-2,j,1.-1.236-p)]
        if i<100:moves.append((i+1,j,.618-p))
    for a,b,s in moves:
        a,b=sorted((a,b))
        ix=idmap[a,b]
        for k in range(K):
            if D[ix,k]<.5:pts.append((float(G[k])+s,float(D[ix,k]),(a,b,k)))
        if a==16:pts.append((float(data[arm(a)][0]+data[arm(b)][0])-.618*(a+b)+s,0.,None))
    q=[]
    for a,b,r in sorted(pts,key=lambda x:x[:2]):
        if q and abs(q[-1][0]-a)<1e-10:continue
        while len(q)>1:
            x,y,_=q[-2];w,z,_=q[-1]
            if (b-z)*(w-x)>(z-y)*(a-w):break
            q.pop()
        q.append((a,b,r))
    return q


def select(i,j,side,m,budget):
    q=hull(i,j,side)
    for x,y,s in q:
        if abs(x-m)<1e-10 and y<=budget+1e-10:return [s]
    for (x,y,s),(u,v,t) in zip(q,q[1:]):
        if x<m<u:
            assert y+(v-y)*(m-x)/(u-x)<budget-0.0000001,(i,j,side,m,budget,s,t,y+(v-y)*(m-x)/(u-x))
            return [s,t]
    raise ValueError((i,j,side,m,budget))


def pack():
    with inventory():
        table()
        for i in range(8,14):
            data[arm(i)]=F(618*i+(1300 if i==9 else 1270),1000),F(i+1)
        todo=deque()
        for i in range(8,16):
            for j in range(i,101):
                m=float(data[arm(i)][0]+data[arm(j)][0])-.618*(i+j)
                todo.extend(select(i,j,2,m,0.))
        memo={}
        while todo:
            a=todo.popleft()
            if a is None or a in memo:continue
            i,j,k=a
            ix=idmap[i,j]
            d=float(D[ix,k])
            terminal=d>=float(L[ix,k])+0.00001999
            memo[a]=(round(d*10**8),int(terminal))
            if not terminal:
                assert 4<=i<16
                for side in range(2):
                    todo.extend(select(i,j,side,G[k],d))
        print(len(memo),Counter((i,t) for (i,j,k),(v,t) in memo.items()))
        print('min max d',min(memo.values()),max(memo.values()))
        with open('end_prices.txt','w') as f:
            for (i,j,k),(v,t) in sorted(memo.items()):
                print(i,j,k,v,t,file=f)
if __name__=='__main__':pack()
