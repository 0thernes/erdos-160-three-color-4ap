from pathlib import Path
from collections import Counter
from itertools import combinations
import csv,hashlib,json
P=Path(__file__).parent; base=P.parent; upstream=base/'Dot-Erdos160-DirectTwoBitEleven-2026-12-26'; primary=base/'Dot-Erdos160-DirectTwoBitEleven-Irreducible-2026-12-26'
def verify(p,expected):
 b=(p/'SHA256SUMS').read_bytes(); assert hashlib.sha256(b).hexdigest()==expected
 count=0
 for line in b.decode().splitlines():
  h,n=line.split('  ');assert hashlib.sha256((p/n).read_bytes()).hexdigest()==h;count+=1
 return count
u='357620f80ef9eb7020a666ef7c9ce5b7974a6be2aadb300cf1672ad1aeadad17'; m='070201c9ec0a08bacf4908303a491453026f2ef0ab70d949a1932ecb61412048'; uc=verify(upstream,u); mc=verify(primary,m)
with (upstream/'rows.csv').open(newline='') as f:A={int(r['mask']):(int(r['a0']),int(r['a1'])) for r in csv.DictReader(f)}
assert len(A)==2048 and all(0<a<2048 and 0<b<2048 and a!=b for a,b in A.values())
def lab(b,s):return sum((bin(z&s).count('1')%2)<<j for j,z in enumerate(A[b]))
# independent discovery of all direction witnesses, no use of submitted witness table.
opts=set(); edges=0
for b in range(2048):
 for t in range(b+1,2048):
  if b&t!=b:continue
  w=t^b;a,c=lab(b,w),lab(t,w);edges+=1
  if a and not c:opts.add((b,a))
  if c and not a:opts.add((t,c))
assert edges==175099 and opts=={(b,d) for b in range(2048) for d in range(1,4)}
# alternate affine word encoding, independently evaluate every submitted orientation and quotient color.
weights=[-10*121**i for i in range(11)]; common=sum(33*121**i for i in range(11))
def val(b,s):return common+sum(weights[i]*(1-(b>>i&1)+(1+2*(b>>i&1))*(s>>i&1)) for i in range(11))
def norm(b):return 55+4*bin(b).count('1')
seen=set(); dirs=set(); sides=Counter()
with (primary/'witnesses.csv').open(newline='') as f:
 for r in csv.DictReader(f):
  b,d,c,w,l,h,s=[int(r[k]) for k in ('mask','difference','other_mask','W','label_first','label_second','sign')]
  assert 0<=s<2048 and b!=c and b&c in (b,c) and w==b^c and 0<=l<h<4 and l^h==d
  assert lab(b,w)==d and lab(c,w)==0 and lab(b,s)==l and lab(b,s^w)==h
  hi,lo=max(b,c),min(b,c); pos=[(hi,s),(lo,s),(lo,s^w),(hi,s^w)]; x,y,z,k=[val(i,j) for i,j in pos];assert x!=y and x+z==2*y and y+k==2*z
  before=[(norm(i),lab(i,j)) for i,j in pos];assert len(set(before))==3
  # quotient merge only target row b; other row unchanged.
  after=[(norm(i),l if i==b and lab(i,j)==h else lab(i,j)) for i,j in pos];assert len(set(after))==2
  key=(b,l,h);assert key not in seen;seen.add(key);dirs.add((b,d));sides['inner' if b==lo else 'outer']+=1
assert dirs==opts and seen=={(b,l,h) for b in range(2048) for l,h in combinations(range(4),2)}
out={'primary_manifest':m,'members':mc,'upstream_manifest':u,'upstream_members':uc,'independent_edge_search':edges,'one_sided_directions':len(opts),'exact_merge_witnesses':len(seen),'sides':dict(sides),'scope':'fixed table mask-specific postprocessing only'}
(P/'result.json').write_bytes((json.dumps(out,indent=2)+'\n').encode());print(out)
