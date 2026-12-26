import json,hashlib,itertools,subprocess,sys
from pathlib import Path
from collections import Counter
P=Path(__file__).resolve().parent;R=P.parent
S=R/'Dot-Erdos160-NonlinearTernaryHalfGate-2026-12-26'
def check(p,h):
 f=p/'SHA256SUMS';assert hashlib.sha256(f.read_bytes()).hexdigest()==h
 a=f.read_text().splitlines()
 for l in a:
  x,y=l.split(maxsplit=1);assert hashlib.sha256((p/y.strip()).read_bytes()).hexdigest()==x
 return len(a)
manifest=[check(S,'2a9d9728c002bf6437bfde5177c7a363053bd278134c7702cb473fb2da9b8158'),check(R/'Dot-Erdos160-TernaryAdditiveSignWall-2026-12-26','ec279389778c39864cd3b0f6c9180d9a648158822e410ab7ae7b1943abe6dfa9'),check(R/'Dot-Erdos160-RootConstantArbitraryD5Cert-2026-12-26'/'sealed','66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912'),check(R/'Dot-Erdos160-RootConstantArbitraryD5Cert-IndependentReview-2026-12-26','6adf8d1974a776db4989ffd1bfac5c1b9a4b432392af852335410671e330ba4e')]
# Independent direct finite partition identity: encode equal-label pairs, permutations irrelevant.
par=lambda x,y:(x&y).bit_count()&1
def raw(a,h,c,s):return 0 if par(a,s)==c else 1+par(h,s)
def F(row,s):
 a,h,c=row
 return raw(a,h,c,s) if h else par(a,s)
normalize=0;criterion=0;lin=0;odd=0;good=0
for D in range(1,6):
 N=1<<D
 for a,h,c in itertools.product(range(N),range(N),range(2)):
  if a and h and a!=h:continue
  values=[raw(a,h,c,s) for s in range(N)]
  # The raw degenerate partition equals some affine-binary or constant partition; not necessarily identical integer labels.
  vector=sum((values[0]!=v)<<s for s,v in enumerate(values));assert any(vector==sum(par(z,s)<<s for s in range(N)) for z in (0,a,h));normalize+=1
 if D>4:continue
 rows=[(a,h,c) for a,h,c in itertools.product(range(N),range(N),range(2)) if h==0 or(a and a!=h)]
 for w in range(1,N):
  lookup=[sum((F(x,s)==F(x,s^w))<<s for s in range(N)) for x in rows]
  cuts=[(par(a,w),par(h,w)) for a,h,c in rows]
  for i,(a,h,c) in enumerate(rows):
   for j,(b,k,e) in enumerate(rows):
    actual=not(lookup[i]&lookup[j]);pred=bool(cuts[i][0] or cuts[j][0] or (a==b and c!=e and cuts[i][1] and cuts[j][1]));assert actual==pred;criterion+=1
 for a in range(1,N):
  K=[w for w in range(1,N) if not par(a,w)]
  for c in range(2):
   half=[s for s in range(N) if par(a,s)!=c];I={s:i for i,s in enumerate(half)}
   for table in range(1<<len(half)):
    req=[w for w in K if all(((table>>I[s])^(table>>I[s^w]))&1 for s in half)]
    # construct signed parity map on span by generator extension; contradictory representation rejected.
    parity={0:0}
    for w in req:
     for x,y in list(parity.items()):
      if x^w in parity:assert parity[x^w]==(y^1)
      else:parity[x^w]=y^1
    assert any(all(par(h,w)==1 for w in req) for h in range(N));lin+=1
   # Converse for every possible required set: an odd dependency is equivalent to no linear split.
   for bits in range(1<<len(K)):
    req=[w for i,w in enumerate(K) if bits>>i&1];image={(0,0)}
    for w in req:image|={(x^w,y^1) for x,y in list(image)}
    exists=any(all(par(h,w) for w in req) for h in range(N));assert exists==((0,1) not in image)
    if exists:good+=1
    else:odd+=1
A=json.loads((S/'rows.json').read_text()); assert len(A)==32 and len({F(A[0],s) for s in range(32)})==1;assert all(len({F(A[b],s) for s in range(32)})==3 for b in range(1,32))
# Enumerate every actual integer 4-AP in the complete 1024-word set, independently of comparable-mask generation.
actual=[]
for base in [8,11,13]:
 words={}
 for b,s in itertools.product(range(32),repeat=2):
  digits=[]
  for i in range(5):
   t=(3 if b>>i&1 else 1)*(s>>i&1)+(0 if b>>i&1 else 1);digits.extend([t,3-t])
  w=sum(d*base**j for j,d in enumerate(digits));assert w not in words
  words[w]=(b,s,sum(d*d for d in digits),F(A[b],s))
 L=sorted(words);found=0;conditional=0
 for i,x in enumerate(L):
  for y in L[i+1:]:
   z=2*y-x;v=3*y-2*x
   if v not in words or z not in words:continue
   a,b,c,d=[words[q] for q in [x,y,z,v]];assert a[0]==d[0] and b[0]==c[0] and a[0]!=b[0];assert a[2]==d[2]>b[2]==c[2]; assert len({(w[2],w[3]) for w in [a,b,c,d]})>=3
   W=a[1]^d[1];assert W==a[0]^b[0]==b[1]^c[1] and a[1]==b[1]
   if not par(A[a[0]][0],W) and not par(A[b[0]][0],W):conditional+=1
   found+=1
 assert found==3376 and conditional==192
 actual.append({'radix':base,'all_increasing_APs':found,'conditional_only_APs':conditional})
# All six permutations still have a nonzero mixed second difference at some coordinate square in the fixed witness row.
perm_nonadd=0
for perm in itertools.permutations(range(3)):
 assert any((perm[F(A[1],(1<<i)|(1<<j))]-perm[F(A[1],1<<i)]-perm[F(A[1],1<<j)]+perm[F(A[1],0)])%3 for i,j in itertools.combinations(range(5),2));perm_nonadd+=1
print(json.dumps({'manifest_member_counts':manifest,'degenerate_normalization':normalize,'independent_pair_truth_controls_D1_D4':criterion,'arbitrary_split_half_tables_D1_D4':lin,'required_sets_with_linear_solution':good,'required_sets_with_odd_dependency':odd,'physical_full_set_enumeration':actual,'nonadditive_under_all_label_permutations':perm_nonadd},indent=2))
