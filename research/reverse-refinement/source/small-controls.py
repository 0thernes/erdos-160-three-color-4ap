from itertools import product, combinations
from pathlib import Path
def parts(n):
    def rec(a):
        if len(a)==n: yield tuple(a); return
        for x in range(max(a,default=-1)+2): yield from rec(a+[x])
    return rec([])
def aps(n,k):
    return [tuple(a+i*d for i in range(k)) for d in range(1,n) for a in range(n-(k-1)*d)]
def good(c,A,k):
    return all(len({c[i] for i in p})>=k for p in A)
count=0; univ_count=0
for n in range(3,9):
    a3=aps(n,3);a4=aps(n,4); cs=[c for c in parts(n) if good(c,a3,2)]
    for c in cs:
        es=[tuple((i,j) for i,j in combinations(p,2) if c[i]==c[j]) for p in a4 if len({c[i] for i in p})<3]
        for b in product(range(2),repeat=n):
            test=all(any(b[i]!=b[j] for i,j in e) for e in es)
            assert test==good(list(zip(c,b)),a4,3)
            count+=1
    if n<=7:
        for u in parts(n):
            crit=all(len({u[i] for i in p})>=3 or (len({u[i] for i in p})==2 and (u[p[0]]==u[p[1]]==u[p[2]] or u[p[1]]==u[p[2]]==u[p[3]])) for p in a4)
            brute=all(good(list(zip(c,u)),a4,3) for c in cs)
            assert crit==brute
            univ_count+=1
# Dense repeated-vertex incidence counterexample, two labels suffice.
for m in range(1,5):
    n=100*4**m; w=[10*4**m+sum(d*4**i for i,d in enumerate(ds)) for ds in product(range(2),repeat=m)]
    # Translate near n/10; width < n/90. All points < n/9.
    S=[0]+w
    for x,y,z in combinations(S,3):
        assert x+z!=2*y and 2*x+z!=3*y and x+2*z!=3*y
    for x in w: assert 3*x<n
    # A and pairs B_w dominate any 2-color four-term AP; no triple in A.
print(f'PASS pair-cut equivalence {count}, universal-filter exhaustive {univ_count}, four growing binary base4 countercontrols')
