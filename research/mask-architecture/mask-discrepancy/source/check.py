from itertools import combinations
from collections import Counter
from math import ceil,comb
rows=[(0,3,9),(0,7,10),(0,11,2),(0,15,2),
      (1,3,8),(1,7,10),(1,11,2),(1,15,2),
      (2,3,8),(2,7,8),(2,11,0),(2,15,0),
      (3,7,8),(3,11,0),(3,15,0)]
C=Counter();Wlist=[]
for b,bp,s in rows:
    assert b&~bp==0 and b!=bp
    w=b^bp;Wlist.append(w)
    C.update(((b,s),(b,s^w),(bp,s),(bp,s^w)))
assert sorted(Wlist)==list(range(1,16)) and all(v%2==0 for v in C.values())
def bit(x,i):return (x>>i)&1
def term(T,b,s):
    if len(T)==1:
        i=T[0];return bit(b,i)*bit(s,i)
    if len(T)==2:
        i,j=T;return bit(b,i)*bit(s,j)
    i,j,k=T
    return (bit(b,i)*bit(s,j)*bit(s,k))^(bit(b,j)*bit(s,i)*bit(s,k))^(bit(b,k)*bit(s,i)*bit(s,j))
def F_C(C,b,s):
    ans=0
    for r in range(1,len(C)+1):
        for T in combinations(C,r):ans^=term(T,b,s)
    return ans
def F(d,blocksize,b,s):
    ans=0
    for i in range(0,d,blocksize):
        C=list(range(i,min(i+3,d))); val=F_C(C,b,s)
        if blocksize==4 and i+3<d: val^=bit(s,i+3)
        ans|=val<<(i//blocksize)
    return ans
monomials=0
for d in range(1,4):
    T=tuple(range(d));n=1<<d
    for b in range(n):
        for w in range(n):
            for s in range(n):
                a=term(T,b,s)^term(T,b,s^w)^term(T,b^w,s)^term(T,b^w,s^w)
                assert a==int(w==n-1);monomials+=1
strong=actual=0
for d in range(1,7):
    n=1<<d
    for b in range(n):
        for bp in range(n):
            if b&~bp or b==bp:continue
            w=b^bp
            for s in range(n):
                f=lambda k,bb,ss:F(d,k,bb,ss)
                x=f(3,b,s)^f(3,b,s^w);y=f(3,bp,s)^f(3,bp,s^w)
                assert x^y!=0;strong+=1
                x=f(4,b,s)^f(4,b,s^w);y=f(4,bp,s)^f(4,bp,s^w)
                assert x or y;actual+=1
                # Exact direction-only discrepancy of four-coordinate construction
                expected=sum(int(any(bit(w,j) for j in range(i,min(i+3,d))))<<(i//4) for i in range(0,d,4))
                assert x^y==expected
    # F(0,s) is affine with fourth coordinate as asserted
    for s in range(n):
        assert F(d,4,0,s)==sum(bit(s,i+3)<<(i//4) for i in range(0,d,4) if i+3<d)
# exact finite rank inequality uses integers; establish nontrivial bits lower for e.g. D=1000
bits=next(k for k in range(1001) if 2**(k+1)*sum(comb(1000,j) for j in range(min(1000,3*k//2)+1))>=2**1000)
print('rectangle corner parity multiplicities:', sorted(C.items()))
print(dict(rectangles=len(rows),corners=len(C),monomial_controls=monomials,strong_controls=strong,actual_controls=actual,D1000_bits_lower=bits))
print('PASS exact finite certificates and construction checks; no arbitrary-OR optimality or global claim')
