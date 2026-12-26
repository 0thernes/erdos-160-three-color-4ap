from itertools import product,combinations
def setup(D):
 n=1<<D;ij=list(combinations(range(D),2));tri=list(combinations(range(D),3));M=1<<len(ij)
 BW=[];Q=[]
 for r in range(M):
  cols=[0]*D
  for k,(i,j)in enumerate(ij):
   if r>>k&1:cols[i]|=1<<j;cols[j]|=1<<i
  BW.append([sum(((cols[i]&w).bit_count()%2)<<i for i in range(D))for w in range(n)])
  Q.append([sum(int((r>>k&1)and(w>>i&1)and(w>>j&1))for k,(i,j)in enumerate(ij))%2 for w in range(n)])
 subs=[[a for a in range(b)if a&~b==0]for b in range(n)]
 def family(C,T):
  active=[set(z)for k,z in enumerate(tri)if T>>k&1];R=[]
  for b in range(n):
   r=C
   for k,(i,j)in enumerate(ij):
    if sum((b>>next(iter(S-{i,j})))&1 for S in active if {i,j}<=S)%2:r^=1<<k
   R.append(r)
  return R
 def gauge(R):
  rows={}
  def add(m,r):
   while m:
    k=m.bit_length()-1
    if k not in rows:rows[k]=(m,r);return True
    a,b=rows[k];m^=a;r^=b
   return not r
  for b,r in enumerate(R):
   for w in range(1,n):
    if not BW[r][w] and not add(w<<(D*b),Q[r][w]):return False
  for bp in range(n):
   for b in subs[bp]:
    w=b^bp;x=BW[R[b]][w];y=BW[R[bp]][w]
    assert not(x and y)or x==y
    if x and y and not add((w<<(D*b))^(w<<(D*bp)),Q[R[b]][w]^Q[R[bp]][w]):return False
  return True
 return n,M,tri,BW,Q,subs,family,gauge
D=5;n,M,tri,BW,Q,subs,family,gauge=setup(D)
R=family(250,702)
assert R==[250,794,502,534,694,342,954,90,497,529,253,797,957,93,689,337,109,909,353,641,545,449,813,205,358,646,106,906,810,202,550,454]
assert all(BW[R[b]][b^bp]==BW[R[bp]][b^bp]for bp in range(n)for b in subs[bp])
cert=[('e',21,29,0),('e',1,17,0),('e',16,21,0),('r',21,25,0),('e',29,31,0),('r',0,23,0),('e',1,5,0),('r',5,30,1),('r',16,24,0),('r',29,11,0),('e',5,31,0),('e',16,29,1),('r',7,31,0),('e',0,7,0),('e',7,31,0),('e',17,29,0),('e',1,21,0),('e',0,16,0),('r',17,28,1)]
lhs=rhs=0
for typ,b,w_or_bp,y in cert:
 if typ=='r':
  w=w_or_bp;assert not BW[R[b]][w] and Q[R[b]][w]==y
  lhs^=w<<(D*b)
 else:
  bp=w_or_bp;w=b^bp;assert b in subs[bp] and BW[R[b]][w]==BW[R[bp]][w]!=0 and Q[R[b]][w]^Q[R[bp]][w]==y
  lhs^=(w<<(D*b))^(w<<(D*bp))
 rhs^=y
assert lhs==0 and rhs==1 and not gauge(R)
rect=[(0,3),(0,7),(0,11),(0,15),(1,3),(1,7),(1,11),(1,15),(2,3),(2,7),(2,11),(2,15),(3,7),(3,11),(3,15)]
assert all(BW[R[b]][b^bp]for b,bp in rect)
print('gauge incompatible dependency',len(cert),'all-nonzero rectangle',len(rect))
# D3 exhaustive compatible family pruning
D=3;n,M,tri,BW,Q,subs,family,gauge=setup(D);count=0
def rec(R):
 global count
 b=len(R)
 if b==n:
  count+=1;assert gauge(R);return
 for r in range(M):
  if all(not(BW[R[a]][a^b]and BW[r][a^b])or BW[R[a]][a^b]==BW[r][a^b]for a in subs[b]):rec(R+[r])
rec([]);assert count==42670
for d in (3,4):
 n,M,tri,BW,Q,subs,family,gauge=setup(d);count_aff=0
 for C,T in product(range(M),range(1<<len(tri))):
  assert gauge(family(C,T));count_aff+=1
 print('affine families dimension',d,count_aff)
print('compatible D3 families',count)
print('PASS exact gauge certificate and small-scope checks; no valid F or universal claim')
