from itertools import product
from random import Random
import json
rng=Random(160142)
def stamp(q,a): return (16*a//q,a%2,((a+1).bit_length()-1)%3,((q-a).bit_length()-1)%3)
def center(q):
    a0=(q+3)//4; b0=3*q//4
    runs=[]; l=a0; old=stamp(q,l)[::2]+(stamp(q,l)[3],)
    for a in range(a0+1,b0+1):
        z=stamp(q,a)[::2]+(stamp(q,a)[3],)
        if z!=old: runs.append((a-l,l));l=a;old=z
    runs.append((b0+1-l,l)); L,l=max(runs);return l+(L-1)//2,(L-1)//12,L
q=1025; m,R,L=center(q); assert R>=2
assert all(stamp(q,m+2*t)==stamp(q,m) for t in range(-3*R,3*R+1))
checks=0; cases=[]
for p,n,s,d,reps in [(5,2,1,2,12),(5,3,2,1,8),(5,5,1,3,12),(3,4,1,4,8)]:
    D=2*n
    for trial in range(reps):
        polynomials=[[ (rng.randrange(p), tuple(rng.randrange(D) for _ in range(rng.randrange(d+1)))) for _ in range(10)] for _ in range(s)]
        def score(w):
            return tuple(sum(c*prodval(w,I,p) for c,I in f)%p for f in polynomials)
        def prodval(w,I,p):
            r=1
            for i in I:r=r*w[i]%p
            return r
        zero=0; witness=None
        for u in product(range(-(p-1)//2,(p-1)//2+1),repeat=n):
            v=tuple(z for a in u for z in (a,-a)); ws=[tuple(m+t*z for z in v) for t in (-6,-2,2,6)]
            pp=[score(w) for w in ws]; checks+=1
            if pp[0]==pp[3] and pp[1]==pp[2]:
                zero+=1
                if any(u):
                    ids=[sum(a*q**i for i,a in enumerate(w)) for w in ws]
                    assert ids[1]-ids[0]==ids[2]-ids[1]==ids[3]-ids[2]!=0
                    assert sum(a*a for a in ws[0])==sum(a*a for a in ws[3])
                    assert sum(a*a for a in ws[1])==sum(a*a for a in ws[2])
                    assert all(0<=a<q and stamp(q,a)==stamp(q,m) for w in ws for a in w)
                    witness=u
        assert zero%p==0 and witness is not None
        cases.append(dict(p=p,n=n,s=s,d=d,zeros=zero,witness=witness))
print(json.dumps(dict(q=q,m=m,R=R,L=L,cases=cases,checks=checks),sort_keys=True,indent=2))
