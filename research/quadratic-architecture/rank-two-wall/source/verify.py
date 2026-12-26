from itertools import product,combinations
# exact seam homogeneous equation system, all solution basis checked.
def basis(d):
 n=1<<d;N=2*n*d+n
 def x(b,j):return b*d+j
 def y(b,j):return n*d+b*d+j
 def c(b):return 2*n*d+b
 rows={}
 for b,S in product(range(n),repeat=2):
  if b&~S:continue
  w=b^S;a=(1<<c(b))^(1<<c(S))
  for j in range(d):
   if w>>j&1:a^=(1<<x(b,j))^(1<<y(S,j))
  while a:
   k=a.bit_length()-1
   if k not in rows:rows[k]=a;break
   a^=rows[k]
 free=[i for i in range(N)if i not in rows]
 for i in free:
  v=1<<i
  for k,a in sorted(rows.items()):
   if (a&v).bit_count()%2:v^=1<<k
  assert all(not((a&v).bit_count()%2)for a in rows.values())
  yield d,n,v
seam=0;basis_count=0
for d in range(1,6):
 for d,n,v in basis(d):
  basis_count+=1
  def X(b,j):return (v>>(b*d+j))&1
  for b in range(n):
   for j in range(d):
    if b>>j&1:continue
    val=X(0,j)
    for i in range(d):
     if b>>i&1:val^=X(0,j)^X(1<<i,j)
    assert val==X(b,j);seam+=1
# exact parity obstruction for all zero-constant quadratics and linears in d4
d=4;n=1<<d
mons=[1<<i for i in range(d)]+[(1<<i)|(1<<j)for i,j in combinations(range(d),2)]
pairs=0
for co in range(1<<len(mons)):
 Z=[w for w in range(1,n)if sum(1 for j,m in enumerate(mons)if co>>j&1 and w&m==m)%2==0]
 for l in range(n):
  assert any((l&w).bit_count()%2==0 for w in Z);pairs+=1
# all sorted zero+nonzero type counts, reserve one nonzero and group
packing=0;small=0
for D in range(6,33):
 for z in range(D-1):
  for a in range(D-z+1):
   for b in range(D-z-a+1):
    c=D-z-a-b
    if not a<=b<=c or b==0:continue
    # reserve one from the largest nonzero type
    tags=[0]*z+[1]*a+[2]*b+[3]*(c-1)
    rem=[tags.count(t)%2 for t in (1,2,3)]
    groups=z+sum(tags.count(t)//2 for t in (1,2,3))+int(all(rem))
    assert groups>=(len(tags)-1)//2
    if D>=10:assert groups>=4;packing+=1
    if D==6 and (z,a,b,c)==(4,0,1,1):assert groups>=4;small+=1
assert small==1
# paired arithmetic actual radical group embedding: four singleton free coords + nonradical coord.
ap=0;d=5
def word(b,s):
 t=[3*((s>>i)&1)if(b>>i)&1 else 1+((s>>i)&1)for i in range(d)]
 dig=[x for t0 in t for x in(t0,3-t0)]
 return sum(x*8**j for j,x in enumerate(dig)),sum(x*x for x in dig)
for b,bp in product(range(16),repeat=2):
 if b&~bp:continue
 hi=bp|16;lo=b;W=hi^lo
 for s in range(32):
  p=[word(bb,ss)for bb,ss in ((hi,s),(lo,s),(lo,s^W),(hi,s^W))]
  assert p[0][0]!=p[1][0] and p[1][0]-p[0][0]==p[2][0]-p[1][0]==p[3][0]-p[2][0]
  assert p[0][1]==p[3][1]>p[1][1]==p[2][1];ap+=1
print(dict(seam_linear_basis_vectors=basis_count,seam_affine_checks=seam,degree2_linear_pairs=pairs,packing_types=packing,D6_special=small,actual_group_AP_checks=ap))
print('PASS exact controls; analytic common rank2 wall only')
