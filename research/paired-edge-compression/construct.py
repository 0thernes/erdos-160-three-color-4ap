from collections import defaultdict,Counter
from itertools import product,combinations
import math,json

def stamp(q,a):return (16*a//q,a%2,((a+1).bit_length()-1)%3,((q-a).bit_length()-1)%3)
def isprime(p):return p>=2 and all(p%d for d in range(2,math.isqrt(p)+1))
def mul(x,y,p,c):
    z=[0]*5
    for i,j in product(range(3),repeat=2):z[i+j]+=x[i]*y[j]
    for i in (4,3):
        for j in range(3):z[i-3+j]-=z[i]*c[j]
    return tuple(t%p for t in z[:3])
def pwr(x,e,p,c):
    y=(1,0,0)
    while e:
        if e&1:y=mul(y,x,p,c)
        x=mul(x,x,p,c);e//=2
    return y
def cubic_colors(N):
    p=next(p for p in range(5,100) if p**4>=N and isprime(p))
    c=next(c for c in product(range(p),repeat=3) if all((x**3+c[2]*x*x+c[1]*x+c[0])%p for x in range(p)))
    norm={v:pwr(v,p*p+p+1,p,c)[0] for v in product(range(p),repeat=3)}
    def fine(a):
        ds=tuple(a//p**i%p for i in range(4))
        return tuple(3*x//p for x in ds[:3])+((ds[3]+norm[ds[:3]])%p,)
    return p,c,fine

def instance(q,d):
    S=[stamp(q,a) for a in range(q)]
    base=lambda v:(tuple(S[x] for x in v),sum(x*x for x in v))
    N=q**d
    groups=defaultdict(list)
    for v in product(range(q),repeat=d):groups[base(v)].append(v)
    p,c,fine=cubic_colors(N)
    num=lambda v:sum(x*q**i for i,x in enumerate(v))
    # Compress within each base class. Only variables participating in bad events are needed.
    var={};events=set();ap_count=0;degree=Counter();all_event_classes=[]
    def ident(v,B):
        key=(B,fine(num(v)))
        if key not in var:var[key]=len(var)
        return var[key]
    for B,vs in groups.items():
        for y,z in combinations(vs,2):
            x=tuple(2*a-b for a,b in zip(y,z));w=tuple(2*b-a for a,b in zip(y,z))
            if not all(0<=a<q for a in x+w):continue
            A=base(x)
            if base(w)!=A:continue
            assert A!=B
            all_event_classes.extend([A,B])
            ap_count+=1
            ends=[tuple(sorted((ident(x,A),ident(w,A)))),tuple(sorted((ident(y,B),ident(z,B))))]
            unequal=tuple(sorted(e for e in ends if e[0]!=e[1]))
            assert unequal # cubic ABBA-free
            events.add(unequal)
    D1=Counter();D2=Counter()
    for e in events:
        for pair in e:
            for v in pair:(D1 if len(e)==1 else D2)[v]+=1
    return dict(q=q,d=d,N=N,prime=p,cubic=c,base_classes=len(groups),max_base_class=max(map(len,groups.values())),ap_count=ap_count,event_count=len(events),one_pair=sum(len(e)==1 for e in events),two_pair=sum(len(e)==2 for e in events),max_d1=max(D1.values(),default=0),max_d2=max(D2.values(),default=0),variables=len(var),all_classes_disjoint=(len(set(all_event_classes))==2*ap_count),events_data=sorted(events),var_data=[(i,k) for k,i in var.items()])

if __name__=='__main__':
    for q,d in [(65,2),(129,2),(257,2),(65,3)]:
        a=instance(q,d)
        print(json.dumps({k:v for k,v in a.items() if k not in ('events_data','var_data')}),flush=True)
        if a['event_count']>0:
            with open(f'instance-{q}-{d}.json','w',encoding='utf8') as f:json.dump(a,f)
