from pathlib import Path
import hashlib,csv,json,itertools,subprocess,tempfile,gzip
from collections import Counter
P=Path(__file__).parent; base=P.parent; Q=base/'Dot-Erdos160-DirectElevenReadoutExtensionCert-2026-12-26'/'sealed'; U=base/'Dot-Erdos160-DirectTwoBitEleven-2026-12-26'; W=base/'Dot-Erdos160-DirectTwoBitEleven-Irreducible-2026-12-26'
def sha(b):return hashlib.sha256(b).hexdigest()
def manifest(p,pin):
 m=(p/'SHA256SUMS').read_bytes();assert sha(m)==pin; n=0
 for line in m.decode().splitlines():
  h,f=line.split('  ',1);assert sha((p/f).read_bytes())==h;n+=1
 return n
pins={'primary':'7d305a7af5e814a2a8dba23e6da77b74faf8cd70cfcc5dc680fbc18760ae54e5','table':'357620f80ef9eb7020a666ef7c9ce5b7974a6be2aadb300cf1672ad1aeadad17','witness':'070201c9ec0a08bacf4908303a491453026f2ef0ab70d949a1932ecb61412048'}
counts=[manifest(p,pin) for p,pin in zip((Q,U,W),pins.values())];assert (Q/'rows.csv').read_bytes()==(U/'rows.csv').read_bytes() and (Q/'witnesses.csv').read_bytes()==(W/'witnesses.csv').read_bytes()
A={int(r['mask']):(int(r['a0']),int(r['a1'])) for r in csv.DictReader((U/'rows.csv').open())}; assert len(A)==2048 and all(0<a<2048 and 0<b<2048 and a!=b for a,b in A.values())
def lab(b,s):return sum((bin(a&s).count('1')%2)<<j for j,a in enumerate(A[b]))
# Independently enumerate affected mask set through all ordered endpoints, including equality.
E=[];D=11;n=2048;weights=[-10*121**i for i in range(12)]; common=sum(33*121**i for i in range(12))
def val(b,s):return common+sum(weights[i]*(1-(b>>i&1)+(1+2*(b>>i&1))*(s>>i&1)) for i in range(12))
def norm(b):return 60+4*bin(b).count('1')
for b in range(n):
 for t in range(b,n):
  if b&t!=b:continue
  w=b^t; E.append((b,t,w)); top=t+n; change=w+n; x,y,z,k=val(top,0),val(b,0),val(b,change),val(top,change)
  assert x!=y and x+z==2*y and y+k==2*z and norm(top)>norm(b)
assert len(E)==3**D
# Rank two and prior pair-witness proof: verify actual orientations and full row/pair coverage again.
seen=set()
with (W/'witnesses.csv').open() as f:
 for r in csv.DictReader(f):
  b,d,t,w,l,h,s=[int(r[k]) for k in ('mask','difference','other_mask','W','label_first','label_second','sign')]
  assert b!=t and b&t in (b,t) and w==b^t and l^h==d and lab(b,s)==l and lab(b,s^w)==h and lab(t,w)==0
  hi,lo=max(b,t),min(b,t);x,y,z,k=val(hi,s),val(lo,s),val(lo,s^w),val(hi,s^w);assert x!=y and x+z==2*y and y+k==2*z
  assert (b,l,h) not in seen;seen.add((b,l,h))
assert seen=={(b,l,h) for b in range(n) for l,h in itertools.combinations(range(4),2)}
# CNF parse as multiset, remove exactly one-hot clauses then subtract all actual necessary cross constraints.
expected_modes={'identity':(list(range(D)),False),'reverse':(list(range(D-1,-1,-1)),False),'rotate':(list(range(1,D))+[0],False),'random':([9,4,0,10,5,7,8,2,1,6,3],False),'complement':(list(range(D)),True),'revcomp':(list(range(D-1,-1,-1)),True)}
results={}
with tempfile.TemporaryDirectory() as td:
 T=Path(td);exe=T/'rup.exe';subprocess.run(['rustc','-O',str(P/'rup.rs'),'-o',str(exe)],check=True)
 for mode,(perm,comp) in expected_modes.items():
  f=Q/mode;meta=json.loads((f/'receipt.json').read_text());assert meta['perm']==perm and meta['complement']==comp and meta['vars']==16384 and meta['clauses']==205819
  cnf=(f/'root.cnf').read_bytes();assert sha(cnf)==meta['cnf_sha256'];lines=cnf.decode().splitlines();assert lines[0]=='p cnf 16384 205819' and len(lines)==205820
  c=Counter()
  for l in lines[1:]:
   v=list(map(int,l.split()));assert v.pop()==0 and all(1<=abs(x)<=16384 for x in v);c[tuple(sorted(v))]+=1
  def pop(cl):
   key=tuple(sorted(cl));assert c[key]>0;c[key]-=1
  for b in range(4096):
   v=range(4*b+1,4*b+5);pop(v)
   for a,z in itertools.combinations(v,2):pop((-a,-z))
  mp=[sum(1<<perm[i] for i in range(D) if x>>i&1) for x in range(n)];assert len(set(mp))==n
  for b,t,w in E:
   a=lab(b,w); z=lab(mp[t]^(2047 if comp else 0),mp[w]);pop((-(4*b+a+1),-(4*(n+t)+z+1)))
  assert not any(c.values())
  rawz=(f/'root.drup.gz').read_bytes();raw=gzip.decompress(rawz);assert len(rawz)==meta['archive_bytes'] and sha(rawz)==meta['archive_sha256'] and len(raw)==meta['raw_bytes'] and sha(raw)==meta['raw_sha256']
  cert=T/'proof.drup';cert.write_bytes(raw);r=subprocess.check_output([str(exe),str(f/'root.cnf'),str(cert)],text=True).strip();assert 'final_empty' in r;results[mode]=r;print(mode,r,flush=True)
 # Invalid addition in satisfiable control must fail; valid contradiction sequence passes.
 (T/'sat.cnf').write_bytes(b'p cnf 2 1\n1 0\n');(T/'bad.drup').write_bytes(b'2 0\n');v=subprocess.run([str(exe),str(T/'sat.cnf'),str(T/'bad.drup')],capture_output=True);assert v.returncode!=0 and b'non-RUP' in v.stderr
 (T/'unsat.cnf').write_bytes(b'p cnf 2 4\n1 2 0\n1 -2 0\n-1 2 0\n-1 -2 0\n');(T/'good.drup').write_bytes(b'1 0\n0\n'); v=subprocess.check_output([str(exe),str(T/'unsat.cnf'),str(T/'good.drup')]);assert b'final_empty' in v
result={'pins':pins,'manifest_members':counts,'old_mask_pair_witnesses':len(seen),'physical_cross_pairs':len(E),'one_hot_clauses':28672,'cross_clauses':len(E),'modes':results,'negative_rejected':True,'positive_control':True,'scope':'six fixed D11 layer variants and four-label summary readout only'}
(P/'result.json').write_bytes((json.dumps(result,indent=2)+'\n').encode());print(result)
