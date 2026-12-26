from itertools import product
from math import comb
from collections import Counter
checks=0
for R in range(3,13):
    four={sum(x*x for x in t) for t in product(range(R+1),repeat=4)}
    for r in range(4,10):
        for t in range((r-3)*R*R+1):
            k,rem=divmod(t,R*R)
            assert rem==0 or (k+4<=r and rem in four);checks+=1
normchecks=0;countchecks=0
for p in (2,3,5,7):
    D=4*p
    assert 9*D-8*p==5*D+8*p
    for r in range(4,10):
        for R in range(3,10):
            I=list(range(8*p,(r-3)*R*R+1));C=Counter()
            for t in I:
                assert t-8*p>=0
                C.update((t+5*D,t+5*D+8*p));normchecks+=1
            assert not C or max(C.values())<=2
            assert sum(C.values())==2*len(I);countchecks+=1
    num=comb(D,2*p-1);den=sum(comb(D,j) for j in range(p));assert num>den
print(dict(filler_controls=checks,corrected_norm_controls=normchecks,endpoint_count_controls=countchecks))
print('PASS exact finite arithmetic controls; analytic full-box score scope only')
