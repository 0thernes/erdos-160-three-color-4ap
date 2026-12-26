from itertools import combinations
A=[19,30,30,29,20,21,31,10,12,5,11,22,9,10,23,24,24,9,11,6,7,6,5,18,19,18,17,10,29,28,14,15]
def f(b,s):return (A[b]&s).bit_count()%2
def aux(m,b,s):return sum(f((b>>(5*j))&31,(s>>(5*j))&31)<<j for j in range(m))
def normword(d,b,s):
    t=[3*((s>>i)&1) if (b>>i)&1 else 1+((s>>i)&1) for i in range(d)]
    dig=[x for r in t for x in (r,3-r)]
    return sum(x*x for x in dig),sum(x*8**i for i,x in enumerate(dig))
controls=0
for m in range(1,6):
    lower=sum(1<<(5*j) for j in range(m))
    for U in range(1<<m):
        for V in range(1<<m):
            if U==V:continue
            w=sum(2<<(5*j) for j in range(m) if ((U^V)>>j)&1)
            upper=lower|w
            s=sum(2<<(5*j) for j in range(m) if (U>>j)&1)
            assert aux(m,lower,s)==U and aux(m,lower,s^w)==V
            assert aux(m,upper,s)==aux(m,upper,s^w)
            p=[normword(5*m,b,a) for b,a in ((upper,s),(lower,s),(lower,s^w),(upper,s^w))]
            assert p[0][0]==p[3][0]>p[1][0]==p[2][0]
            assert p[0][1]!=p[1][1] and p[1][1]-p[0][1]==p[2][1]-p[1][1]==p[3][1]-p[2][1]
            controls+=1
def single(d,b,s):
    r=0
    for i in range(0,d,2):
        v=(1-((b>>i)&1))*((s>>i)&1)
        if i+1<d:v^=((b>>(i+1))&1)*((s>>(i+1))&1)
        r|=v<<(i//2)
    return r
add=0
for d in range(1,8):
    for b in range(1<<d):
        rest=((1<<d)-1)^b;w=rest
        while w:
            bp=b|w;assert (single(d,b,0)^single(d,b,w)) or (single(d,bp,0)^single(d,bp,w))
            add+=1;w=(w-1)&rest
# exact signed subset collision for an arbitrary finite abelian group product (Z/3)^2
v=[(1,0),(0,1),(2,1),(1,2),(2,2)]
S={}
for m in range(1<<len(v)):
    z=tuple(sum(v[j][i] for j in range(len(v)) if (m>>j)&1)%3 for i in range(2))
    if z in S:
        n=S[z];diff=[sum(((m>>j)&1)-((n>>j)&1) for j in range(len(v)))]
        assert m!=n and all(sum((((m>>j)&1)-((n>>j)&1))*v[j][i] for j in range(len(v)))%3==0 for i in range(2));break
    S[z]=m
else:raise AssertionError('pigeonhole expected')
print(dict(ordered_binary_tuple_witnesses=controls,singleton_comparable_pairs=add,finite_group_subset_collision=(n,m,z)))
print('PASS exact controls; general statements proved analytically; no global claim')
