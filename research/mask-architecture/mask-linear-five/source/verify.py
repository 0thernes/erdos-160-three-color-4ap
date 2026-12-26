from collections import Counter
A=[19,30,30,29,20,21,31,10,12,5,11,22,9,10,23,24,24,9,11,6,7,6,5,18,19,18,17,10,29,28,14,15]
def f(b,s):return (A[b]&s).bit_count()%2
def word(d,b,s):
    t=[3*((s>>i)&1) if (b>>i)&1 else 1+((s>>i)&1) for i in range(d)]
    digits=[x for t0 in t for x in (t0,3-t0)]
    return sum(x*8**i for i,x in enumerate(digits)),sum(x*x for x in digits)
def aux(d,b,s):
    return tuple(f((b>>i)&31,(s>>i)&31) for i in range(0,d,5))
C=Counter();direct=0
for b in range(32):
    for bp in range(32):
        if b==bp or b&~bp:continue
        w=b^bp;cut=((A[b]&w).bit_count()%2,(A[bp]&w).bit_count()%2)
        assert any(cut);C[cut]+=1
        for s in range(32):
            assert (f(b,s)^f(b,s^w),f(bp,s)^f(bp,s^w))==cut
            v0,v1,v2,v3=[word(5,x,y) for x,y in ((bp,s),(b,s),(b,s^w),(bp,s^w))]
            assert v0[0]!=v1[0] and v1[0]-v0[0]==v2[0]-v1[0]==v3[0]-v2[0]
            assert v0[1]==v3[1]>v1[1]==v2[1]
            assert len({(v0[1],f(bp,s)),(v1[1],f(b,s)),(v2[1],f(b,s^w)),(v3[1],f(bp,s^w))})>=3
            direct+=1
assert C==Counter({(0,1):94,(1,0):91,(1,1):26})
assert (f(0,0)^f(0,2),f(2,0)^f(2,2))==(1,1)
assert (f(1,0)^f(1,2),f(3,0)^f(3,2))==(1,0)
# All comparable pairs on up to ten dimensions, derivatives independent of orientation.
composite=0
for d in range(1,11):
    for b in range(1<<d):
        rest=((1<<d)-1)^b;w=rest
        while w:
            bp=b|w
            assert aux(d,b,w)!=aux(d,b,0) or aux(d,bp,w)!=aux(d,bp,0)
            composite+=1;w=(w-1)&rest
print('cuts',dict(C),'direct geometry',direct,'all comparable block-composition pairs',composite)
print('PASS: explicit five-coordinate witness and block product, no optimality or global claim')
