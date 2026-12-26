import csv,itertools,json,hashlib,random,subprocess,sys
from pathlib import Path
p=Path(__file__).resolve().parent; root=p.parent
src=root/'Dot-Erdos160-D11NineGroupQuotientObstruction-2026-12-26'; prev=root/'Dot-Erdos160-DirectTwoBitEleven-2026-12-26'
def sha(x):return hashlib.sha256(x.read_bytes()).hexdigest()
def man(a,h):
 assert sha(a/'SHA256SUMS')==h
 lines=(a/'SHA256SUMS').read_text().splitlines()
 for l in lines:
  x,y=l.split(maxsplit=1);assert sha(a/y.strip())==x
 return len(lines)
counts=[man(src,'89c264e2ff89eab3c2ad362a6dc285f6e750035edba583f01d920c3d1cb9016a'),man(prev,'357620f80ef9eb7020a666ef7c9ce5b7974a6be2aadb300cf1672ad1aeadad17')]
assert (src/'rows.csv').read_bytes()==(prev/'rows.csv').read_bytes()
A={int(r['mask']):(int(r['a0']),int(r['a1'])) for r in csv.DictReader((prev/'rows.csv').open())};assert set(A)==set(range(2048))
def cut(b,s):return sum(((v&s).bit_count()&1)<<i for i,v in enumerate(A[b]))
# Generate all set partitions directly by assigning each original coordinate either to the omitted block or to the first existing/new group.
expected=set()
def partition(i,group,omit):
 if len(group)>9 or len(group)+11-i<9:return
 if i==11:
  assert len(group)==9
  for mask in range(2048):
   if mask&omit==mask:expected.add((tuple(sorted(group)),mask))
  return
 bit=1<<i
 partition(i+1,group,omit|bit)
 for j in range(len(group)):
  partition(i+1,group[:j]+[group[j]|bit]+group[j+1:],omit)
 partition(i+1,group+[bit],omit)
partition(0,[],0);assert len(expected)==2365
rng=random.Random(36741)
def word(b,s,base):
 ds=[]
 for i in range(11):
  t=(3 if b>>i&1 else 1)*(s>>i&1)+(0 if b>>i&1 else 1);ds.extend([t,3-t])
 return sum(d*base**j for j,d in enumerate(ds)),sum(d*d for d in ds)
def actual(m0,m1,s,W,base):
 lo,hi=sorted((m0,m1));assert lo&hi==lo and lo!=hi
 Q=[word(m,z,base) for m,z in [(hi,s),(lo,s),(lo,s^W),(hi,s^W)]]
 a,b,c,d=[q[0] for q in Q];assert b-a==c-b==d-c!=0 and Q[0][1]==Q[3][1]>Q[1][1]==Q[2][1]
seen=set();nphysical=0;nabstract=0;surj=0;nmerges=0
for r in csv.DictReader((src/'witnesses.csv').open()):
 G=[int(r[f'g{i}']) for i in range(9)];fixed=int(r['fixed']);witness=int(r['witness_mask']);key=(tuple(sorted(G)),fixed);assert key in expected and key not in seen;seen.add(key)
 lift=lambda z:sum(G[j] for j in range(9) if z>>j&1)
 old=fixed|lift(witness)
 for offset in (0,2047,rng.randrange(2048)):
  # Build affine label preimages from the group basis, with no enumeration of arbitrary readout functions.
  labels={cut(old,offset):0}
  for j,g in enumerate(G):
   labels.update({label^cut(old,g):z^(1<<j) for label,z in list(labels.items())})
  assert set(labels)=={0,1,2,3};surj+=1
  for d in (1,2,3):
   t=int(r[f't{d}']);w=int(r[f'w{d}']);neigh=fixed|lift(t);W=lift(w);assert w==witness^t and w and W==old^neigh and cut(old,W)==d and cut(neigh,W)==0
   for l,z in labels.items():
    if l>(l^d):continue
    s=offset^lift(z);assert cut(old,s)==l and cut(old,s^W)==l^d and cut(neigh,s)==cut(neigh,s^W)
    actual(old,neigh,s,W,8 if offset==0 else 13);nphysical+=1;nmerges+=1
    # Complementing every abstract mask swaps the ordering, no sign relabel needed.
    for b0,b1 in [(witness,t),(511^witness,511^t)]:
     # Abstract nine groups: compare actual arithmetic using same paired construction (pad two common masks/signs).
     actual(b0,b1,z,w,8);nabstract+=1
assert seen==expected and nphysical==2365*3*6
print(json.dumps({'manifest_members':counts,'layout_count':len(seen),'affine_surjectivity_checks':surj,'physical_radix8_13_APs':nphysical,'abstract_APs_including_mask_reversal':nabstract,'distinct_merge_pair_controls':nmerges,'proof_scope':'fixed D11 table only; mask-wise readout of old labels; affine fixed signs; no global ternary obstruction'},indent=2))
