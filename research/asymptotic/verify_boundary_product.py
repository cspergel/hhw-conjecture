"""Mixed-contact and fallback checks on the boundary certificate."""
from time import perf_counter
from test_pending import F,arm,lg
from test_narrow import inventory
from verify_boundary import read,revised,fund
from verify_join import rem
from verify_long_product import prove


def run():
    assert __debug__
    before=perf_counter()
    issues=[]
    count=0
    with inventory():
        revised()
        for s,((i,j),values) in enumerate(sorted(read().items())):
            if all(z for m,d,z in values):continue
            pair=((arm(i),2),(arm(j),2))
            a=rem(pair,0)
            masks=(4,1<<(i+2),4<<(i+3),1<<(i+j+5))
            b=tuple(map(max,zip(*(rem(pair,k) for k in masks))))
            for m,d,z in values:
                if z:continue
                h=i+j+3+d
                count+=1
                if not fund(a,m,h-1+F('.028')):
                    issues.append((i,j,float(m),'release'))
                for r,l,floor in [(2,0,'-.19'),(2,1,'.001'),(3,0,'.001')]:
                    if not prove(a,b,m,h,r,l,F(floor)):
                        issues.append((i,j,float(m),r,l))
            if s%100==0:
                print(s,count,round(perf_counter()-before,2),len(issues),issues[-1:],flush=True)
                lg.cache_clear()
    print('Checked',count,'held variants',len(issues),issues[:10],flush=True)
    return issues


if __name__=='__main__':
    issues=run()
    assert not issues
