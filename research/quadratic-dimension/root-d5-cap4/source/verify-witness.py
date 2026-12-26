from itertools import product,combinations
# Exact witness, quadratic mask code lex-pair order.
D=4;n=16;B=[0]*15+[30];A=[0,15,6,13,12,9,3,10,10,3,9,12,5,6,15,8];ij=list(combinations(range(D),2))
def f(b,s):
 return ((A[b]&s).bit_count()+sum(int((B[b]>>k&1)and(s>>i&1)and(s>>j&1))for k,(i,j)in enumerate(ij)))%2
def word(b,s):
 t=[3*((s>>i)&1)if(b>>i)&1 else 1+((s>>i)&1)for i in range(D)]
 dig=[x for u in t for x in(u,3-u)]
 return sum(x*8**i for i,x in enumerate(dig)),sum(x*x for x in dig)
assert all(f(0,s)==0 for s in range(n))
cnt=0;edges=0
for b,bp in product(range(n),repeat=2):
 if b==bp or b&~bp:continue
 edges+=1;w=b^bp
 for s in range(n):
  p=[word(x,y)for x,y in ((bp,s),(b,s),(b,s^w),(bp,s^w))]
  assert p[0][0]!=p[1][0] and p[1][0]-p[0][0]==p[2][0]-p[1][0]==p[3][0]-p[2][0]
  assert p[0][1]==p[3][1]>p[1][1]==p[2][1]
  assert (f(b,s)!=f(b,s^w))or(f(bp,s)!=f(bp,s^w))
  assert ((A[b]&w).bit_count()%2) or ((A[bp]&w).bit_count()%2)
  cnt+=1
assert edges==65 and cnt==1040
print('PASS exact root-constant D4 witness',edges,cnt,'all actual proper paired APs')
