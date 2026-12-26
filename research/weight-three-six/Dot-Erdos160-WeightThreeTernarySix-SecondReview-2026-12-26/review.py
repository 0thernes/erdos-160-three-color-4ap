import csv,json,hashlib,itertools,subprocess,sys,random
from collections import Counter
from pathlib import Path
P=Path(__file__).resolve().parent;R=P.parent;S=R/'Dot-Erdos160-WeightThreeTernarySix-2026-12-26';D11=R/'Dot-Erdos160-DirectTwoBitEleven-2026-12-26'
def check(p,h):
 f=p/'SHA256SUMS';assert hashlib.sha256(f.read_bytes()).hexdigest()==h
 a=f.read_text().splitlines()
 for l in a:
  x,y=l.split(maxsplit=1);assert hashlib.sha256((p/y.strip()).read_bytes()).hexdigest()==x
 return len(a)
M=[check(S,'75543094810589f1fc91f05eeffe21e5ca78d7c33d267f66dd427abf84905899'),check(D11,'357620f80ef9eb7020a666ef7c9ce5b7974a6be2aadb300cf1672ad1aeadad17')]
assert json.loads(subprocess.check_output([sys.executable,str(S/'verify.py')]))==json.loads((S/'RESULT.json').read_text())
A=[tuple(map(int,r)) for r in csv.reader((S/'rows.csv').open())];B={int(r['mask']):(int(r['a0']),int(r['a1'])) for r in csv.DictReader((D11/'rows.csv').open())}
par=lambda a,s:(a&s).bit_count()&1
def code(a,s):return sum(par(a[i],s)<<i for i in range(3))^a[3]
def F(a,s):return code(a,s).bit_count()%3
def L11(b,s):return sum(par(a,s)<<i for i,a in enumerate(B[b]))
def eqmask(a,w,N):
 d=code(a,0)^code(a,w);I=[i for i in range(3) if d>>i&1]
 if len(I)==1:return 0
 if not I:return (1<<N)-1
 if len(I)==2:
  x,y=I;return sum((par(a[x]^a[y],s)==(1^((a[3]>>x)&1)^((a[3]>>y)&1)))<<s for s in range(N))
 return sum((par(a[0]^a[1],s)==((a[3]&1)^((a[3]>>1)&1)) and par(a[0]^a[2],s)==((a[3]&1)^((a[3]>>2)&1)))<<s for s in range(N))
# Exhaust rank/degen through D4 against true equality using independent bit masks. Also random paired cut cases.
checks=0;pair=0;rng=random.Random(77)
for D in range(1,5):
 N=1<<D;rows=list(itertools.product(range(N),range(N),range(N),range(8)))
 for a in rows:
  val=[F(a,s) for s in range(N)]
  for w in range(1,N):
   e=sum((val[s]==val[s^w])<<s for s in range(N));assert eqmask(a,w,N)==e;checks+=1
 for _ in range(5000):
  a,b=rng.choice(rows),rng.choice(rows);w=rng.randrange(1,N);assert (eqmask(a,w,N)&eqmask(b,w,N)==0)==all(F(a,s)!=F(a,s^w)or F(b,s)!=F(b,s^w) for s in range(N));pair+=1
rank=Counter();classes=Counter();edges=0;dependent=0
for a in A:
 ims={code(a,s) for s in range(64)};r=len(ims).bit_length()-1;assert r in (2,3);rank[r]+=1
 c=tuple(Counter(F(a,s) for s in range(64))[j] for j in range(3));assert all(c);classes[(r,c)]+=1
 if r==3:assert c==(16,24,24) and len(ims)==8
for b,t in itertools.product(range(64),repeat=2):
 if b==t or b&t!=b:continue
 w=b^t;assert eqmask(A[b],w,64)&eqmask(A[t],w,64)==0;edges+=1
 if (code(A[b],0)^code(A[b],w)).bit_count()!=1 and (code(A[t],0)^code(A[t],w)).bit_count()!=1:dependent+=1
assert rank=={2:50,3:14} and edges==665 and dependent==38 and len({F(A[0],s) for s in range(64)})==3
# Actual independent complete-word search, no known direction or comparable mask prefilter.
physical=[]
for base in [8,11,13]:
 words={}
 for b,s in itertools.product(range(64),repeat=2):
  ds=[]
  for i in range(6):
   t=(3 if b>>i&1 else 1)*(s>>i&1)+(0 if b>>i&1 else 1);ds.extend([t,3-t])
  x=sum(a*base**i for i,a in enumerate(ds));assert x not in words;words[x]=(b,s,sum(a*a for a in ds),F(A[b],s))
 L=sorted(words);count=0
 for i,x in enumerate(L):
  for y in L[i+1:]:
   u=3*y-2*x
   if u not in words:continue
   z=2*y-x
   if z not in words:continue
   a,b,c,d=[words[x] for x in (x,y,z,u)];assert a[0]==d[0] and b[0]==c[0] and a[2]==d[2]>b[2]==c[2];assert len({(w[2],w[3])for w in (a,b,c,d)})>=3;assert a[0]^b[0]==a[1]^d[1]==b[1]^c[1];count+=1
 assert count==21280;physical.append({'radix':base,'increasing':count,'oriented':count*2})
# Independent finite restriction and block-product checks. Frozen omitted high mask bits chosen zero, signs zero.
restriction=0
for d in range(1,7):
 N=1<<d
 for b,t in itertools.product(range(N),repeat=2):
  if b==t or b&t!=b:continue
  for s in range(N):
   w=b^t;assert F(A[b],s)!=F(A[b],s^w) or F(A[t],s)!=F(A[t],s^w);restriction+=1
composed=0
for m in (1,2,3):
 n=11*m+6
 def palette(b,s):return tuple(L11((b>>(11*i))&2047,(s>>(11*i))&2047) for i in range(m))+(F(A[b>>(11*m)],s>>(11*m)),)
 for _ in range(3000):
  w=rng.randrange(1,1<<n);b=rng.randrange(1<<n)&~w;t=b|w;s=rng.randrange(1<<n)
  assert palette(b,s)!=palette(b,s^w)or palette(t,s)!=palette(t,s^w);composed+=1
print(json.dumps({'manifest_members':M,'source_replay':'exact','single_row_through_D4':checks,'sampled_combined_system':pair,'rank_and_class_count':{str(k):v for k,v in sorted(classes.items())},'actual_comparable_edges':edges,'nonweight1_edges':dependent,'physical_APs':physical,'restriction_controls':restriction,'D11_plus_D6_product_controls':composed},indent=2))
