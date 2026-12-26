from pathlib import Path
from itertools import combinations
import csv,hashlib,json,subprocess,tempfile,gzip
P=Path(__file__).parent;A=P.parent;src=A/'Dot-Erdos160-DirectElevenReadoutExtensionCert-2026-12-26'/'sealed'
H=lambda b:hashlib.sha256(b).hexdigest();pin='7d305a7af5e814a2a8dba23e6da77b74faf8cd70cfcc5dc680fbc18760ae54e5'
def manifest(d,sha):
 m=d/'SHA256SUMS';assert H(m.read_bytes())==sha;rows={}
 for ln in m.read_text(encoding='utf-8-sig').splitlines():
  h,n=ln.split(maxsplit=1);n=n.strip().lstrip('*');q=(d/n).resolve();assert q.is_relative_to(d.resolve()) and n not in rows and H(q.read_bytes())==h.lower();rows[n]=h.lower()
 return len(rows)
members=manifest(src,pin)
orig=A/'Dot-Erdos160-DirectTwoBitEleven-2026-12-26';wits=A/'Dot-Erdos160-DirectTwoBitEleven-Irreducible-2026-12-26'
prev=manifest(orig,'357620f80ef9eb7020a666ef7c9ce5b7974a6be2aadb300cf1672ad1aeadad17')+manifest(wits,'070201c9ec0a08bacf4908303a491453026f2ef0ab70d949a1932ecb61412048')
assert (src/'rows.csv').read_bytes()==(orig/'rows.csv').read_bytes() and (src/'witnesses.csv').read_bytes()==(wits/'witnesses.csv').read_bytes()
D=11;n=2**D;mask=n-1;rows={int(r['mask']):(int(r['a0']),int(r['a1'])) for r in csv.DictReader((src/'rows.csv').open())}
assert set(rows)==set(range(n)) and all(0<a<n and 0<b<n and a!=b for a,b in rows.values())
def lab(b,s):a,c=rows[b];return ((a&s).bit_count()&1)+2*((c&s).bit_count()&1)
powers=[13**i for i in range(24)]
def phys(b,s,d=12):
 digs=[]
 for i in range(d):
  t=3*((s>>i)&1) if (b>>i)&1 else 1+((s>>i)&1);digs.extend((t,3-t))
 return sum(t*powers[i] for i,t in enumerate(digs)),sum(t*t for t in digs)
def actual(b,t,s,d=12):
 if b&t==t:b,t=t,b
 assert b&t==b and b!=t
 W=b^t;z=[phys(B,S,d)for B,S in ((t,s),(b,s),(b,s^W),(t,s^W))]
 assert z[1][0]-z[0][0]==z[2][0]-z[1][0]==z[3][0]-z[2][0]!=0
 assert z[0][1]==z[3][1]>z[1][1]==z[2][1]
def submasks(x):
 s=x
 while True:
  yield s
  if not s:break
  s=(s-1)&x
states=[]
for b in range(n):
 for w in submasks(mask^b):
  t=b|w
  if w:assert lab(b,w) or lab(t,w)
  actual(b,n+t,0);states.append((b,t,w))
assert len(states)==3**D and sum(w!=0 for b,t,w in states)==175099
seen=set();wrecords=[]
for row in csv.DictReader((src/'witnesses.csv').open()):
 b,t,s,l,h,W=[int(row[k])for k in ('mask','other_mask','sign','label_first','label_second','W')]
 assert b!=t and b&t in (b,t) and W==b^t and 0<=l<h<4
 assert lab(b,s)==l and lab(b,s^W)==h and lab(t,s)==lab(t,s^W)
 assert (b,l,h)not in seen;seen.add((b,l,h));wrecords.append((b,t,s,l,h,W))
 for z in (0,n):actual(b,t,s+z)
assert seen=={(b,l,h)for b in range(n)for l,h in combinations(range(4),2)}
modes={'identity':(tuple(range(D)),0),'reverse':(tuple(reversed(range(D))),0),'rotate':(tuple(range(1,D))+(0,),0),'random':((9,4,0,10,5,7,8,2,1,6,3),0),'complement':(tuple(range(D)),1),'revcomp':(tuple(reversed(range(D))),1)}
def var(e,b,k):return 1+4*(e*n+b)+k
base=set()
for e in range(2):
 for b in range(n):
  v=[var(e,b,k)for k in range(4)];base.add(tuple(v));base.update(tuple(sorted((-x,-y)))for x,y in combinations(v,2))
assert len(base)==28672
results=[]
with tempfile.TemporaryDirectory(prefix='d12-independent-') as tmp:
 d=Path(tmp);exe=d/'independent-rup.exe';subprocess.run(['rustc','-O',str(P/'independent-rup.rs'),'-o',str(exe)],check=True)
 for name,(pi,c) in modes.items():
  q=src/name;rec=json.loads((q/'receipt.json').read_bytes())
  assert tuple(rec['perm'])==pi and rec['complement']==bool(c) and sorted(pi)==list(range(D))
  pp=[sum(1<<pi[j] for j in range(D) if x&(1<<j))for x in range(n)]
  inverse=[0]*n
  for x,y in enumerate(pp):inverse[y]=x
  assert len(set(pp))==n
  def G(b,s):return lab(pp[b]^(mask if c else 0),pp[s])
  for b,t,s,l,h,w in wrecords:
   B=inverse[b^(mask if c else 0)];T=inverse[t^(mask if c else 0)];S=inverse[s];W=B^T
   assert {G(B,S),G(B,S^W)}=={l,h} and G(T,S)==G(T,S^W)
   for z in (0,n):actual(B+n,T+n,S+z)
  C=base.copy()
  for b,t,w in states:C.add(tuple(sorted((-var(0,b,lab(b,w)),-var(1,t,G(t,w))))))
  assert len(C)==205819
  raw=(q/'root.cnf').read_bytes();assert H(raw)==rec['cnf_sha256']
  lines=raw.decode('ascii').splitlines();assert lines[0]=='p cnf 16384 205819'
  actual_clauses=set()
  for line in lines[1:]:
   a=list(map(int,line.split()));assert a.pop()==0;key=tuple(sorted(a));assert key not in actual_clauses;actual_clauses.add(key)
  assert actual_clauses==C
  arc=(q/'root.drup.gz').read_bytes();assert H(arc)==rec['archive_sha256'] and len(arc)==rec['archive_bytes']
  proof=gzip.decompress(arc);assert H(proof)==rec['raw_sha256'] and len(proof)==rec['raw_bytes']
  f=d/'proof.drup';f.write_bytes(proof)
  t=subprocess.run([str(exe),str(q/'root.cnf'),str(f)],capture_output=True,text=True,check=True)
  assert t.stdout.startswith('EMPTY ');print(name,t.stdout.strip(),flush=True)
  results.append({'mode':name,'cnf':H(raw),'proof':H(proof),'clauses':len(actual_clauses),'transported_physical_witnesses':24576,'independent_rup':t.stdout.strip()})
 sat=d/'sat.cnf';sat.write_text('p cnf 2 1\n1 0\n',encoding='ascii')
 for bad in ('2 0\n','0\n'):
  f=d/'bad.drup';f.write_text(bad,encoding='ascii');t=subprocess.run([str(exe),str(sat),str(f)],capture_output=True,text=True)
  assert t.returncode!=0 and 'RUP rejection' in t.stderr
out={'primary':pin,'members':members,'prior_members':prev,'exact_D11_rows':n,'strict_comparable_source_pairs':175099,'source_pair_witnesses':len(seen),'fixed_lower_layer_physical_witnesses':24576,'cross_mask_physical_AP_at_sign_zero':len(states),'modes':results,'negative_RUP_controls':2,'scope':'PASS six fixed layer-pair arbitrary readout necessity and exact semantic CNF/RUP; no unrestricted D12 claim'}
(P/'result.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8');print(out)
