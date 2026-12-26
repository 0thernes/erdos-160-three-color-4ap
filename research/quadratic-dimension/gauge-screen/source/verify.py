from itertools import product,combinations
D=5;n=32;ij=list(combinations(range(D),2))
R=[205,253,0,0,0,732,0,90,0,428,794,0,0,0,0,3,109,93,747,731,588,636,202,0,0,0,954,906,797,813,411,427]
def bw(b,w):
 r=R[b];z=0
 for k,(i,j)in enumerate(ij):
  if r>>k&1:z^=((w>>j)&1)<<i;z^=((w>>i)&1)<<j
 return z
def q(b,w):
 r=R[b];return sum(int((r>>k&1)and(w>>i&1)and(w>>j&1))for k,(i,j)in enumerate(ij))%2
pairs=0
for b,bp in product(range(n),repeat=2):
 if b==bp or b&~bp:continue
 x,y=bw(b,b^bp),bw(bp,b^bp);assert not(x and y)or x==y;pairs+=1
rect=[(0,3),(0,7),(0,11),(0,15),(1,3),(1,7),(1,11),(1,15),(2,3),(2,7),(2,11),(2,15),(3,7),(3,11),(3,15)]
emb=0;min_hits=30
for cats in product(range(6),repeat=D):
 if not all(j in cats for j in (2,3,4,5)):continue
 base=sum(1<<i for i,x in enumerate(cats)if x==1)
 def e(m):return sum(1<<i for i,x in enumerate(cats)if x>=2 and m>>(x-2)&1)
 hits=0
 for b,bp in rect:
  W=e(b^bp);assert W
  hits+=int(bw(base|e(b),W)==0)+int(bw(base|e(bp),W)==0)
 assert hits>0;min_hits=min(min_hits,hits);emb+=1
cert=[('e',21,29),('e',1,17),('e',16,21),('r',21,25),('e',29,31),('r',0,23),('e',1,5),('r',5,30),('r',16,24),('r',29,11),('e',5,31),('e',16,29),('r',7,31),('e',0,7),('e',7,31),('e',17,29),('e',1,21),('e',0,16),('r',17,28)]
lhs=rhs=0;rhs_list=[]
for typ,b,w_or_bp in cert:
 if typ=='r':
  w=w_or_bp;assert w and not bw(b,w);z=q(b,w);lhs^=w<<(D*b)
 else:
  bp=w_or_bp;w=b^bp;assert b&~bp==0 and w and bw(b,w)==bw(bp,w)!=0
  z=q(b,w)^q(bp,w);lhs^=(w<<(D*b))^(w<<(D*bp))
 rhs^=z;rhs_list.append(z)
assert lhs==0 and rhs==1
assert R[2]==0;ws=[]
for bp in (7,10,15):
 w=2^bp;assert 2&~bp==0 and not bw(2,w) and bw(bp,w) and q(2,w)==0;ws.append(w)
assert ws==[5,8,13] and ws[0]^ws[1]^ws[2]==0
assert pairs==211 and emb==480
print(dict(compatible_pairs=pairs,embeddings=emb,min_endpoint_null_hits=min_hits,gauge_rhs=rhs_list,mandatory_triangle_directions=ws))
print('PASS exact polar screens + gauge contradiction + mandatory cut triangle; no valid F')
