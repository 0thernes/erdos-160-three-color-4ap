from pathlib import Path
from itertools import combinations,product
from collections import Counter
import json
p=Path(__file__).parent;M=json.loads((p/'netlist.json').read_text());D=M['D'];assert D==6;n=1<<D;ij=list(combinations(range(D),2))
F=M['false'];B=M['B'];A=M['A'];assert F==1
assert [x for row in B for x in row]+[x for row in A for x in row]==list(range(2,2+n*(len(ij)+D)))
# canonical semantics: affine F2 bitset with bit0 constant, variable v as bit v;
# OR of sorted expressions, and negation for non-affine expressions.
def aff(x):return ('a',x)
def neg(x):
 if x[0]=='a':return aff(x[1]^1)
 if x[0]=='not':return x[1]
 return ('not',x)
def xor(x,y):
 assert x[0]=='a' and y[0]=='a' # all actual XORs operate on affine expressions
 return aff(x[1]^y[1])
def X(xs):
 a=aff(0)
 for x in xs:a=xor(a,x)
 return a
def OR(xs):return ('or',tuple(sorted(xs)))
def AND(xs):return neg(OR([neg(x)for x in xs]))
sem={F:aff(0)};sem.update({v:aff(1<<v)for row in B+A for v in row})
def S(l):return sem[l]if l>0 else neg(sem[-l])
gateclauses=Counter()
def add(cl):gateclauses[tuple(sorted(cl))]+=1
for typ,y,x in M['gates']:
 assert y not in sem and all(abs(v)in sem for v in x)
 if typ=='or':
  sem[y]=OR([S(z)for z in x]);add([-y]+x)
  for z in x:add([y,-z])
 elif typ=='xor':
  a,b=x;sem[y]=xor(S(a),S(b))
  for cl in ([-a,-b,-y],[a,b,-y],[a,-b,y],[-a,b,y]):add(cl)
 else:raise AssertionError(typ)
# Affine formulae for all recorded partial quantities.
V={(b,w):z for b,w,z in M['polar']};Z={(b,w):z for b,w,z in M['null']}
Q={(b,w):z for b,w,z in M['quad']};K={(b,w):z for b,w,z in M['constant']}
def BB(b,i,j):return aff(0)if i==j else S(B[b][ij.index(tuple(sorted((i,j))))])
def pol(b,w):return tuple(X(BB(b,i,j)for j in range(D)if w>>j&1)for i in range(D))
def quad(b,w):return X(S(B[b][k])for k,(i,j)in enumerate(ij)if w>>i&1 and w>>j&1)
def cons(b,w):return X([quad(b,w)]+[S(A[b][i])for i in range(D)if w>>i&1])
for (b,w),ls in V.items():assert tuple(S(x)for x in ls)==pol(b,w)
for (b,w),l in Z.items():assert S(l)==neg(OR(list(pol(b,w))))
for (b,w),l in Q.items():assert S(l)==quad(b,w)
for (b,w),l in K.items():assert S(l)==cons(b,w)
# CNF netlist definitions exactly contained; remaining clauses must encode only given constraints.
lines=(p/'root.cnf').read_text().splitlines();assert lines[0]=='p cnf 23906 96377'
actual=Counter()
for line in lines[1:]:
 cl=list(map(int,line.split()));assert cl.pop()==0;actual[tuple(sorted(cl))]+=1
assert not gateclauses-actual
actual.subtract(gateclauses);actual=+actual
actual_sem=Counter()
for cl,num in actual.items():actual_sem[tuple(sorted(S(l)for l in cl))]+=num
expected=Counter()
def require(*xs):expected[tuple(sorted(xs))]+=1
require(neg(S(F))) # sem false, literal -F is true by intended definition
for x in B[0]+A[0]:require(neg(S(x)))
for b in range(1,n):
 require(neg(OR(list(pol(b,b)))))
 require(cons(b,b))
edges=0
for b,bp in product(range(n),repeat=2):
 if b==bp or b&~bp:continue
 w=b^bp;u,v=pol(b,w),pol(bp,w)
 z0,z1=neg(OR(list(u))),neg(OR(list(v)));a,cc=cons(b,w),cons(bp,w)
 eq=AND([neg(xor(x,y))for x,y in zip(u,v)])
 require(AND([z0,a]),AND([z1,cc]),AND([neg(z0),neg(z1),eq,xor(a,cc)]));edges+=1
assert actual_sem==expected,(actual_sem-expected,expected-actual_sem)
assert edges==665
print(dict(gates=len(M['gates']),CNF_clauses=sum(gateclauses.values())+sum(expected.values()),actual_edge_constraints=edges,root_nonzero_masks=n-1))
print('PASS independent Tseitin clauses and semantic polar/constant/OR formulae')
