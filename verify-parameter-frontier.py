from fractions import Fraction as F
from itertools import product, combinations
import json

def palette_exponents():
    tests=0
    # exact power arithmetic; log factors deliberately separate
    grid=[F(x,4) for x in range(13)]
    for alpha in (F(1,2),F(1),F(3,2),F(2)):
        for gamma in (F(0),F(1,2),F(1)):
            lower=(2/alpha+gamma)/(1+2/alpha+gamma)
            for a,c in product(grid,repeat=2):
                for b in grid:
                    if 2*b>a:continue
                    X=a+c+1
                    E=max(a+c,a+c+1-alpha*b,a+gamma)
                    assert E/X>=lower
                    tests+=1
            a=2/alpha;c=gamma;b=1/alpha
            X=a+c+1;E=max(a+c,a+c+1-alpha*b,a+gamma)
            assert E/X==lower
    return tests

def scales():
    tests=0
    # c0=1/2, beta=t^2, differential lower coefficient=1/6.
    # Multiply logarithmic inequality by 6k; exact rational powers.
    for k in range(1,25):
        for t in range(1,40):
            assert (1+F(t,2*k))**(6*k)>=t*t
            tests+=1
    return tests

def rank(A):
    a=[list(map(F,row)) for row in A];n=len(a);m=len(a[0]);r=0
    for j in range(m):
        i=next((i for i in range(r,n) if a[i][j]),None)
        if i is None:continue
        a[r],a[i]=a[i],a[r]
        z=a[r][j];a[r]=[v/z for v in a[r]]
        for i in range(n):
            if i==r:continue
            z=a[i][j]
            a[i]=[v-z*w for v,w in zip(a[i],a[r])]
        r+=1
        if r==n:break
    return r

def fine_rank():
    count=0
    for bits in product((-1,1),repeat=6):
        A=[bits[:3],bits[3:]]
        s=rank(A);q=5
        images={tuple(sum(a*b for a,b in zip(row,x)) for row in A) for x in product(range(q),repeat=3)}
        assert len(images)>=q**s
        # coordinates are integers before normalization, so distinct images differ by >=1
        assert all(sum((x-y)**2 for x,y in zip(a,b))>=1 for a,b in combinations(images,2))
        count+=1
    return count

def geometry_control():
    k=100
    rho=F(1);a=F(1,k);R=rho+F(1,k*k);x=F(0);w=a
    centers=(x-rho,w+rho)
    ri2=1-F(1,20000*k*k)
    assert R<rho+a
    assert all((u-v)**2>ri2 for u in (x,w) for v in centers)
    nx=[i for i,v in enumerate(centers) if abs(v-x)<=R]
    nw=[i for i,v in enumerate(centers) if abs(v-w)<=R]
    assert nx==[0] and nw==[1]
    # identical hash can isolate each local singleton but identify different centers
    hash_values=[0,0]
    assert hash_values[nx[0]]==hash_values[nw[0]] and nx[0]!=nw[0]
    return {"k":k,"x_query":nx,"w_query":nw,"same_hash":0,"different_centres":True}

def source_parameters():
    # Verify exact elementary component inequalities across a bounded dyadic range.
    tests=0
    for j in range(10,61):
        k=2**j
        n=10**8*k*k;m=k*j;D=m*n
        assert n>=5*10**7*k*k and D==10**8*k**3*j
        assert 57+9*j+2*k<=10*k
        assert 30+6*j<50*j
        assert 2*(5*k+1)>=4*k
        tests+=1
    return tests

if __name__=="__main__":
    print(json.dumps({"exact_power_count_cases":palette_exponents(),"scale_log_surrogate_cases":scales(),
                      "rank_matrix_cases":fine_rank(),"query_radius_negative_control":geometry_control(),
                      "source_parameter_cases":source_parameters(),
                      "scope":"finite algebraic diagnostics; the parameter barrier theorem is analytic; no h(N) lower or fresh Lean claim"},indent=2))
