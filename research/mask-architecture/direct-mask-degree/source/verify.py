A1=[sum((1<<i)*a for i,a in enumerate(((b&1),((b>>1)&1)^(b&1),1))) for b in range(8)]
A2=[7,6,12,9,8,3,2,13,12,9,7,6,2,13,8,3]
A3=[4,25,15,30,1,21,14,3,28,3,18,21,28,31,23,25,23,30,20,5,19,25,21,18,13,18,27,8,13,4,31,15]
old=[19,30,30,29,20,21,31,10,12,5,11,22,9,10,23,24,24,9,11,6,7,6,5,18,19,18,17,10,29,28,14,15]
def deg(A):
    d=(len(A)-1).bit_length();f=A[:]
    for i in range(d):
        for b in range(1<<d):
            if b>>i&1:f[b]^=f[b^(1<<i)]
    return [max((b.bit_count() for b in range(1<<d) if f[b]>>i&1),default=0) for i in range(d)]
def cut(A,b,w):return (A[b]&w).bit_count()%2
def aux(A,d,b,w):
    width=(len(A)-1).bit_length();mask=len(A)-1
    return tuple(cut(A,(b>>i)&mask,(w>>i)&mask) for i in range(0,d,width))
base=0;comp=0
for r,A in enumerate((A1,A2,A3),1):
    assert len(A)==1<<(r+2)
    ds=deg(A);assert max(ds)==r;print('degree',r,ds,'table',A)
    for b in range(len(A)):
        for bp in range(len(A)):
            if b&~bp or b==bp:continue
            w=b^bp
            assert cut(A,b,w) or cut(A,bp,w);base+=1
    for d in range(1,11):
        for b in range(1<<d):
            rest=((1<<d)-1)^b;w=rest
            while w:
                assert any(aux(A,d,b,w)) or any(aux(A,d,b|w,w));comp+=1
                w=(w-1)&rest
def implications(b,bp):
    assert b&~bp==0
    w=b^bp;x=(-1 if cut(old,b,w) else 1)*(b+1);y=(-1 if cut(old,bp,w) else 1)*(33+bp)
    return {(-x,y),(-y,x)}
paths=[([1,-35,3,-39,-1],[(0,2),(2,2),(2,6),(0,6)]),([-1,-36,4,40,1],[(0,3),(3,3),(3,7),(0,7)])]
for path,E in paths:
    for a,b,p in zip(path,path[1:],E):assert (a,b) in implications(*p)
print(dict(base_comparable_pairs=base,composite_comparable_pairs=comp,implication_edges=8))
print('PASS exact degree and witness certificates; structural theorem analytic, no unrestricted optimum')
