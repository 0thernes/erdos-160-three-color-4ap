from itertools import product
from random import Random
from collections import defaultdict
from pathlib import Path
import json
rng=Random(729160)
records=[]
def poly(n,terms,p,m,t):
    out=defaultdict(int)
    for c,coords in terms:
        buf={(0,)*n:c}
        for i in coords:
            nb=defaultdict(int)
            j=i//2;sgn=1 if i%2==0 else -1
            for powers,r in buf.items():
                nb[powers]=(nb[powers]+r*m)%p
                z=list(powers);z[j]+=1;z=tuple(z)
                nb[z]=(nb[z]+r*t*sgn)%p
            buf=nb
        for z,r in buf.items():out[z]=(out[z]+r)%p
    return {z:c for z,c in out.items() if c}
def combine(f,g,p,a=1,b=-1):
    return {z:(a*f.get(z,0)+b*g.get(z,0))%p for z in f.keys()|g.keys() if (a*f.get(z,0)+b*g.get(z,0))%p}
def evaluate(f,u,p):
    x=0
    for e,c in f.items():
        y=c
        for a,b in zip(u,e):y=y*pow(a,b,p)%p
        x=(x+y)%p
    return x
for p,n,d,s,trials in [(3,3,2,2,3),(5,3,2,2,3),(7,2,1,1,2),(5,5,3,1,2),(7,5,4,1,1),(3,9,5,1,1)]:
    k=d if d%2 else d-1;cost=1 if k==1 else 2*k-2
    assert n>s*cost
    for trial in range(trials):
        equations=[]
        for _ in range(s):
            terms=[(rng.randrange(p),[rng.randrange(2*n) for _ in range(rng.randrange(d+1))]) for _ in range(15)]
            m=rng.randrange(p)
            H2=combine(poly(n,terms,p,m,2),poly(n,terms,p,m,-2),p)
            H6=combine(poly(n,terms,p,m,6),poly(n,terms,p,m,-6),p)
            assert all(sum(z)%2==1 and sum(z)<=k for z in H2.keys()|H6.keys())
            eliminated=combine(H6,H2,p,1,-pow(3,k,p))
            assert all(sum(z)<=k-2 for z in eliminated)
            equations.append(H2)
            if k>=3: equations.append(eliminated)
            else:assert not eliminated
        zero=0;nonzero=None
        for u in product(range(p),repeat=n):
            if all(evaluate(f,u,p)==0 for f in equations):
                zero+=1
                if any(u):nonzero=u
        assert zero%p==0 and nonzero is not None
        records.append(dict(p=p,n=n,d=d,s=s,total=p**n,zeros=zero))
expected=json.loads((Path(__file__).resolve().parent/"independent-review-result.json").read_text())
assert records==expected["independent_symbolic"]
assert sum(r["total"] for r in records)==expected["independent_evaluations"]
print(json.dumps({"independent_evaluations":sum(r["total"] for r in records),"status":"PASS"}))
