import itertools, math, json
from pathlib import Path

def aps(n,k):
    return [(a, d) for a in range(n) for d in range(1, (n-1-a)//(k-1)+1)]
def good(c):
    return all(len({c[a+j*d] for j in range(4)}) >= 3 for a,d in aps(len(c),4))
def apfree(c,k):
    return all(len({c[a+j*d] for j in range(k)})>=2 for a,d in aps(len(c),k))
def partitions(n):
    def rec(a):
        if len(a)==n: yield a
        else:
            for z in range(max(a)+2): yield from rec(a+(z,))
    yield from rec((0,))
def main():
    rows=[]
    for n in range(1,11):
        h=n; chi=n; r3=0; r4=0; valid=0
        for b in itertools.product((0,1),repeat=n):
            for k in (3,4):
                if not any(all(b[a+j*d] for j in range(k)) for a,d in aps(n,k)):
                    if k==3:r3=max(r3,sum(b))
                    else:r4=max(r4,sum(b))
        m=(2*n+1)//3
        for c in partitions(n):
            k=max(c)+1
            if apfree(c,3):chi=min(chi,k)
            if good(c):
                valid+=1;h=min(h,k)
                assert apfree(c[:m],3)
                ref=tuple((v,i>=((n+1)//2)) for i,v in enumerate(c))
                assert apfree(ref,3)
                assert all(not any(all(c[a+j*d] in (x,y) for j in range(4)) for a,d in aps(n,4)) for x,y in itertools.combinations(range(k),2))
        assert chi<=2*h and n<=2*h*r3
        if n>=4:assert 2*n<=h*r4
        assert chi<=math.ceil((2*n+1)/r3*math.log(2*n+1))+1
        rows.append(dict(n=n,h=h,chi3=chi,r3=r3,r4=r4,good_partitions=valid))
    assert apfree((0,0,1,1),3) and not good((0,0,1,1))
    old=tuple(map(int,(Path(__file__).parent/'h77-witness.txt').read_text().split()))
    assert len(old)==77 and max(old)+1==7 and good(old)
    seed=tuple(map(int,(Path(__file__).parent/'h78-seed.txt').read_text().split()))
    violations=[(a+1,d) for a,d in aps(len(seed),4) if len({seed[a+j*d] for j in range(4)})<3]
    assert len(seed)==78 and violations==[(3,25)]
    print(json.dumps(dict(exact_small_cases=rows,h77={'proper_4aps':len(aps(77,4)),'upper':7,'credit':'external witness; no lower recheck'},h78_failed_seed=violations),indent=2))
if __name__=='__main__': main()
