from itertools import product,combinations
from math import comb, log2, ceil
from collections import defaultdict
def digits(t): return tuple(x for k in t for x in (k,3-k))
def norm(v): return sum(x*x for x in v)
def word(b,s):
    return digits(tuple(3*y if x else 1+y for x,y in zip(b,s)))
def chosen(b):
    ans=[]
    for i in range(0,len(b)-1,2): ans.append(i if b[i]==b[i+1] else i+1)
    if len(b)%2: ans.append(len(b)-1)
    return set(ans)
pairs=0; directions=0; edgechecks=0
for d in range(1,6):
    bs=list(product(range(2),repeat=d))
    assert all(len(chosen(b))==ceil(d/2) for b in bs)
    for b,bp in product(bs,repeat=2):
        if b==bp or not all(x<=y for x,y in zip(b,bp)): continue
        W={i for i in range(d) if b[i]!=bp[i]}
        assert W&(chosen(b)|chosen(bp)); pairs+=1
        if len(W)==1:edgechecks+=1
        for s in bs:
            sp=tuple(y^(i in W) for i,y in enumerate(s))
            A,B,C,F=word(bp,s),word(b,s),word(b,sp),word(bp,sp)
            assert A!=B and all(y-x==z-y==w-z for x,y,z,w in zip(A,B,C,F))
            assert norm(A)==norm(F)==5*d+4*sum(bp)
            assert norm(B)==norm(C)==5*d+4*sum(b)
            nums=[sum(x*8**i for i,x in enumerate(v)) for v in (A,B,C,F)]
            assert len(set(nums))==4 and nums[1]-nums[0]==nums[2]-nums[1]==nums[3]-nums[2]
            directions+=1
assert edgechecks==sum(d*2**(d-1) for d in range(1,6))
def v3(x):
    x=abs(x);n=0
    while x%3==0:x//=3;n+=1
    return n
scalechecks=0
for eps in (0,1):
    for m in range(1,4):
        L=3**(2*m+eps)
        U=[L+sum(a*3**(2*j+eps) for j,a in enumerate(t)) for t in product(range(3),repeat=m)]
        assert len(set(U))==3**m and min(U)>=L and max(U)<2*L
        for x,y in combinations(U,2):
            assert v3(y-x)%2==eps and 0<=2*x-y<=3*L and 0<=2*y-x<=3*L
            assert v3(3*(y-x))==v3(y-x)+1
            scalechecks+=1
chainchecks=0
for R in range(1,7):
    groups=defaultdict(list)
    for x in product(range(R+1),repeat=2):groups[norm(x)].append(x)
    for a in groups.values():
        for x,y in combinations(a,2):
            u=tuple(2*h-k for h,k in zip(x,y));v=tuple(2*k-h for h,k in zip(x,y))
            if all(0<=h<=R for h in u+v):
                assert norm(u)==norm(v)>norm(x)==norm(y)
                assert tuple((2*h+k)//3 for h,k in zip(u,v))==x
                assert tuple((h+2*k)//3 for h,k in zip(u,v))==y
                chainchecks+=1
# Polynomial evaluations: distinct intersections not congruent to p-1 exactly.
polychecks=0
for p in (2,3,5,7,11,13,17):
    def val(z):
        ans=1
        for r in range(p-1):ans=ans*(z-r)%p
        return ans
    assert val(2*p-1)!=0
    for j in range(2*p-1):
        assert (val(j)!=0)==(j==p-1);polychecks+=1
    d=4*p
    assert comb(d,2*p-1)*2*(d+1)>=2**d
    assert sum(comb(d,j) for j in range(p))*3**(3*d//4) <= 4**d
# direct linear syndrome group partitions for p=2, dimension8, random-free formula;
# detect every forbidden same-syndrome family for an insufficient sketch
d=8;p=2;S=list(combinations(range(d),2*p-1))
for k in range(1,4):
    mask=(1<<k)-1
    groups=defaultdict(list)
    for s in S: groups[sum(1<<i for i in s)&mask].append(set(s))
    assert any(len(a&b)==p-1 for g in groups.values() for a,b in combinations(g,2))
# weighted equation digit-domain exact local controls
for x,y,z in product(range(3),repeat=3):
    for a,b in ((1,2),(2,1)):
        if a*x+b*z==3*y: assert x==y==z
print(dict(comparable_pairs=pairs,paired_progressions=directions,cube_edges=edgechecks,scale_parity_pairs=scalechecks,scale_chain_edges=chainchecks,polynomial_evaluations=polychecks))
print('PASS: finite exact controls; no global or formal theorem claim')
