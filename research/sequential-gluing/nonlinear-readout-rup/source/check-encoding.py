from itertools import product,combinations
from collections import Counter,defaultdict
from pathlib import Path
r=Path(__file__).parent
A=[19,30,30,29,20,21,31,10,12,5,11,22,9,10,23,24,24,9,11,6,7,6,5,18,19,18,17,10,29,28,14,15]
assert all(A)
def bit(b,s):return (A[b]&s).bit_count()%2
B={(b,bp,bit(b,b^bp),bit(bp,b^bp))for b,bp in product(range(32),repeat=2)if b&~bp==0}
O={b for b,bp,a,c in B if a==1 and c==0};I={bp for b,bp,a,c in B if a==0 and c==1}
assert set(range(32))-O=={7,23,27,29,30,31}
assert set(range(32))-I=={0,1,2,16}
W0={b:min(bp for u,bp,a,c in B if u==b and a==1 and c==0)for b in O}
W1={bp:min(b for b,v,a,c in B if v==bp and a==0 and c==1)for bp in I}
ok={x+32*y for x,y in product(range(32),repeat=2)if (x in O and y in O)or(x in I and y in I)}
assert len(ok)==976
def oldbit(b,s):return bit(b&31,s&31)+2*bit(b>>5,s>>5)
def word(d,b,s):
 t=[3*((s>>i)&1)if(b>>i)&1 else 1+((s>>i)&1)for i in range(d)]
 dig=[x for u in t for x in (u,3-u)]
 return sum(x*8**i for i,x in enumerate(dig)),sum(x*x for x in dig)
gadget=0
for b in ok:
 loc=(b&31,b>>5);side=0 if all(x in O for x in loc)else 1
 for U,V in combinations(range(4),2):
  lower=upper=S=0
  for j,x in enumerate(loc):
   u=(U>>j)&1;v=(V>>j)&1
   if u!=v:
    y=W0[x]if side==0 else W1[x]
    lo,hi=(x,y)if side==0 else(y,x);w=lo^hi
    s=w if u else 0
    assert bit(x,s)==u and bit(x,s^w)==v and bit(y,s)==bit(y,s^w)
   else:
    lo=hi=x;s=(A[x]&-A[x])if u else 0
    assert bit(x,s)==u
   lower|=lo<<(5*j);upper|=hi<<(5*j);S|=s<<(5*j)
  w=lower^upper;assert w and lower&~upper==0
  fixed=lower if side==0 else upper;other=upper if side==0 else lower
  assert fixed==b and oldbit(fixed,S)==U and oldbit(fixed,S^w)==V and oldbit(other,S)==oldbit(other,S^w)
  for e,z in product(range(2),repeat=2):
   lo=lower|(e<<10);hi=upper|(e<<10);s=S|(z<<10)
   points=[word(11,bb,ss)for bb,ss in ((hi,s),(lo,s),(lo,s^w),(hi,s^w))]
   assert points[0][0]!=points[1][0] and points[1][0]-points[0][0]==points[2][0]-points[1][0]==points[3][0]-points[2][0]
   assert points[0][1]==points[3][1]>points[1][1]==points[2][1]
   gadget+=1
assert gadget==976*6*4
# independent synchronous core; no source generator reuse.
E={(u+32*U,v+32*V,a+2*AA,c+2*CC)for (u,v,a,c),(U,V,AA,CC)in product(B,repeat=2)if u+32*U in ok and v+32*V in ok}
L=ok.copy();R=ok.copy();K=E.copy()
while True:
 ca=defaultdict(set);cb=defaultdict(set)
 for u,v,a,c in K:ca[u].add(a);cb[v].add(c)
 X={u for u in L if ca[u]==set(range(4))};Y={v for v in R if cb[v]==set(range(4))}
 if X==L and Y==R:break
 L,R=X,Y;K={e for e in K if e[0]in L and e[1]in R}
def var(side,b,a):return 4*(side*1024+b)+a+1
D=[]
for side,S in ((0,L),(1,R)):
 for b in S:
  D.append(tuple(var(side,b,a)for a in range(4)))
  D.extend(tuple(-var(side,b,a)for a in c)for c in combinations(range(4),2))
D.extend((-var(0,u,a),-var(1,v,c))for u,v,a,c in K)
assert 0 in L
D.append((-var(0,0,2),))
expected=Counter(tuple(sorted(c))for c in D)
lines=(r/'gluing.cnf').read_text().splitlines();assert lines[0]=='p cnf 8192 63189'
actual=Counter()
for line in lines[1:]:
 c=list(map(int,line.split()));assert c.pop()==0 and all(0<abs(a)<=8192 for a in c);actual[tuple(sorted(c))]+=1
assert expected==actual
def sw(b):return ((b&31)<<5)|(b>>5)
def sb(a):return ((a&1)<<1)|(a>>1)
assert {sw(b)for b in ok}==ok and {sw(b)for b in L}==L and {sw(b)for b in R}==R
assert {(sw(u),sw(v),sb(a),sb(c))for u,v,a,c in K}==K
print(dict(injective_masks=len(ok),actual_one_sided_AP_checks=gadget,core_left=len(L),core_right=len(R),core_edges=len(K),clauses=sum(actual.values())))
print('PASS exact actual injectivity gadgets, independent CNF clause multiset and symmetry')
