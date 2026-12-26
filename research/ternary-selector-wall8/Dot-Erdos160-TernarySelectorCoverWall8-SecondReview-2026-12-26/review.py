from pathlib import Path
from itertools import product,combinations
from collections import Counter
import hashlib,json,subprocess,tempfile,gzip
P=Path(__file__).parent;A=P.parent;src=A/'Dot-Erdos160-TernarySelectorCoverWall8-2026-12-26'/'sealed'
H=lambda b:hashlib.sha256(b).hexdigest();pin='a169fdb2d28299b14b15365788030c378117f01ba1743aad62fee035b39858c1'
def manifest(d,sha):
 m=d/'SHA256SUMS';assert H(m.read_bytes())==sha;rows={}
 for ln in m.read_text(encoding='utf-8-sig').splitlines():
  h,n=ln.split(maxsplit=1);n=n.strip().lstrip('*');q=(d/n).resolve();assert q.is_relative_to(d.resolve()) and n not in rows and H(q.read_bytes())==h.lower();rows[n]=h.lower()
 return len(rows)
members=manifest(src,pin)
prior=manifest(A/'Dot-Erdos160-TernaryAdditiveSignWall-2026-12-26','ec279389778c39864cd3b0f6c9180d9a648158822e410ab7ae7b1943abe6dfa9')
# Source D5 exact cert is the premise of root-constant bridge; existing independent seal.
prior+=manifest(A/'Dot-Erdos160-RootConstantArbitraryD5Cert-2026-12-26'/'sealed','66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912')
prior+=manifest(A/'Dot-Erdos160-RootConstantArbitraryD5Cert-IndependentReview-2026-12-26','6adf8d1974a776db4989ffd1bfac5c1b9a4b432392af852335410671e330ba4e')
def submasks(x):
 s=x
 while True:
  yield s
  if not s:break
  s=(s-1)&x
def bits(x,d):return [i for i in range(d)if (x>>i)&1]
def Pid(b,i):return 1+6*b+i
def Qid(b,i):return 385+6*b+i
C=set()
for b in range(64):
 for ids in ([Pid(b,i) for i in bits(63^b,6)],[Qid(b,i)for i in bits(b,6)]):
  if ids:C.add(tuple(ids));C.update(tuple(sorted((-x,-y)))for x,y in combinations(ids,2))
assert len(C)==606
cover=0
for b in range(64):
 for w in submasks(63^b):
  if w.bit_count()<2:continue
  t=b|w;W=bits(w,6)
  C.add(tuple(sorted([Pid(b,i)for i in W]+[Qid(t,i)for i in W])));cover+=1
assert cover==473 and len(C)==1079
r=json.loads((src/'receipt.json').read_bytes());raw=(src/'root.cnf').read_bytes();assert H(raw)==r['cnf_sha256'];lines=raw.decode().splitlines();assert lines[0]=='p cnf 768 1079'
actual=set()
for l in lines[1:]:
 a=list(map(int,l.split()));assert a.pop()==0;k=tuple(sorted(a));assert k not in actual;actual.add(k)
assert C==actual
q=json.loads((src/'r5-witness.json').read_bytes());count=0
for b in range(32):
 p,t=q['p'][b],q['q'][b]
 assert (p==-1 if b==31 else p in bits(31^b,5)) and (t==-1 if b==0 else t in bits(b,5))
 for w in submasks(31^b):
  if w.bit_count()<2:continue
  assert q['p'][b] in bits(w,5) or q['q'][b|w] in bits(w,5);count+=1
assert count==131
# Independent signed-sum DP over packed pair residues, not prior verifier.
def valid(vec):
 p={0}
 for a,b in vec:
  p={((x//3+s*a)%3)*3+(x%3+s*b)%3 for x in p for s in (1,-1)}
 return 0 not in p
def typ(a,b):return None if a==b==0 else ((1,b*a%3)if a else(0,1))
# All projective multiplicities total <=8, independently match classification.
classchecks=0
for mult in product(range(9),repeat=4):
 if sum(mult)>8:continue
 v=[z for z,m in zip(((1,0),(0,1),(1,1),(1,2)),mult)for _ in range(m)]
 N=sum(mult);M=max(mult)
 assert valid(v)==(N in (1,2,4) if M<=1 else N-M==1);classchecks+=1
# Exact root null-group construction for all D8 coefficients with >=2 zeros;
# if root has these, disjoint signed cancellations yield >=5 groups.
groupchecks=0
for coeff in product(range(3),repeat=8):
 ze=[i for i,x in enumerate(coeff)if x==0];nz=[i for i,x in enumerate(coeff)if x]
 if len(ze)<2:continue
 groups=[(i,)for i in ze]+[tuple(nz[i:i+2])for i in range(0,len(nz)-1,2)]
 assert len(groups)>=5 and len({i for G in groups for i in G})==sum(map(len,groups))
 for G in groups:assert any(sum(s*coeff[i]for s,i in zip(sign,G))%3==0 for sign in product((1,-1),repeat=len(G)))
 groupchecks+=1
# All normalized extreme pairs incl common and distinct zero positions.
extreme=Counter();configs=set()
for rz in range(-1,8):
 root=tuple(0 if i==rz else 1 for i in range(8))
 for top in product(range(3),repeat=8):
  if top.count(0)>1 or not valid(zip(root,top)):continue
  aa,bb=(top,root) if top.count(0)>root.count(0) else (root,top)
  v=[typ(x,y)for x,y in zip(aa,bb)];cnt=Counter(x for x in v if x);line,N=cnt.most_common(1)[0]
  assert line[0] and line[1] and len(cnt)==2
  R=tuple(i for i,z in enumerate(v)if z==line);assert len(R)>=6
  assert all(aa[i] and bb[i] for i in R)
  if not aa.count(0) and not bb.count(0):kind='no_zero';assert len(R)==7
  elif bb.count(0)==0:kind='one_zero';assert aa.count(0)==1 and len(R)==7
  else:kind='common_zero';assert aa.count(0)==bb.count(0)==1 and aa.index(0)==bb.index(0) and len(R)==6
  # Coordinate sign-flip makes normalized root 1 on R; multiply top by
  # inverse ratio (same as ratio in F3). Canonical complement values recorded.
  bnorm=tuple((bb[i]*(aa[i] if aa[i] else 1)*line[1])%3 for i in range(8))
  assert all(bnorm[i]==1 for i in R)
  comps=tuple(sorted(bnorm[i]for i in range(8)if i not in R))
  configs.add((len(R),comps));extreme[kind]+=1
assert sum(extreme.values())==176
# Different-zero extremes never appear. Exhaust internal selectors by all
# changed-size coefficient patterns; external by all actual complement
# top normalized patterns including common zero and nonzero exception.
def selector(vals):return len(vals)<=2 or max(Counter(vals).values())>=len(vals)-1
inside=outside=0
for R,extras in sorted(configs):
 for k in range(2,R+1):
  for z in product(range(3),repeat=k):
   if valid(zip([1]*k,z)):assert selector(z);inside+=1
  top=[1]*k+list(extras)
  for z in product(range(3),repeat=len(top)):
   if valid(zip(z,top)):assert selector(z[:k]);outside+=1
# Direct cover implication if selected outside/inside points avoid W and |W|>=2:
# paired column constant across W; explicit signed-sum DP zero.
cover_controls=0
for k in range(2,9):
 for a,b in product(range(3),repeat=2):
  assert not valid([(a,b)]*k);cover_controls+=1
# Separate independent RUP checker, reused from our sealed D12 second review.
assert (P/'independent-rup.rs').read_bytes()==(A/'Dot-Erdos160-DirectElevenReadoutExtensionCert-SecondReview-2026-12-26'/'independent-rup.rs').read_bytes()
arc=(src/'root.drup.gz').read_bytes();assert H(arc)==r['archive_sha256'] and len(arc)==r['archive_bytes']
proof=gzip.decompress(arc);assert H(proof)==r['raw_sha256'] and len(proof)==r['raw_bytes']
with tempfile.TemporaryDirectory(prefix='selector-rup-')as tmp:
 d=Path(tmp);exe=d/'check.exe';subprocess.run(['rustc','-O',str(P/'independent-rup.rs'),'-o',str(exe)],check=True)
 p=d/'proof.drup';p.write_bytes(proof)
 t=subprocess.run([str(exe),str(src/'root.cnf'),str(p)],capture_output=True,text=True,check=True)
 assert t.stdout.strip()=='EMPTY 484 additions 474 deletions 10 base 1079'
 cert=t.stdout.strip()
 sat=d/'sat.cnf';sat.write_text('p cnf 2 1\n1 0\n',encoding='ascii')
 for bad in ('2 0\n','0\n'):
  p.write_text(bad,encoding='ascii')
  t=subprocess.run([str(exe),str(sat),str(p)],capture_output=True,text=True);assert t.returncode!=0 and 'RUP rejection' in t.stderr
assert 3**5>2**7 and 11>10
out={'primary':pin,'members':members,'prior_members':prior,'selector_CNF':len(actual),'cover_clauses':cover,'r5_witness_cover':count,'independent_projective_classification':classchecks,'root_group_controls':groupchecks,'extreme_classes':dict(extreme),'canonical_normalized_configs':sorted(configs),'inside_valid_patterns':inside,'outside_valid_patterns':outside,'identical_column_cover_controls':cover_controls,'independent_RUP':cert,'negative_RUP_controls':2,'status':'PASS ternary sign-additive paired wall D<=7 only, selector exact capacity5; no D7 attainment or global bound'}
(P/'result.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8');print(out)
