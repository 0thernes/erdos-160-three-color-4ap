from pathlib import Path
from itertools import product
import json,hashlib
p=Path(__file__).resolve().parent;q=p.parent/'Dot-Erdos160-NonlinearTernaryHalfGate-2026-12-26';m=q/'SHA256SUMS';assert hashlib.sha256(m.read_bytes()).hexdigest()=='2a9d9728c002bf6437bfde5177c7a363053bd278134c7702cb473fb2da9b8158'
for l in m.read_text().splitlines():
 h,f=l.split('  ',1);assert hashlib.sha256((q/f).read_bytes()).hexdigest()==h
A=json.loads((q/'rows.json').read_text());g=[z[0]for z in A];N=len(g);d=5;assert len(g)==1<<d and g[0]==0 and all((g[b]&b).bit_count()%2 for b in range(1,N));P=lambda b,w:(g[b]&w).bit_count()%2
exc=[];wits=[]
for b,t in product(range(1,N),repeat=2):
 if b==t or b&~t:continue
 W=b^t
 if P(b,W)or P(t,W):continue
 assert g[b]==g[t]!=0;exc.append((b,t))
 for v in (b,t):
  for q in range(v+1,N):
   if not v&~q and P(v,v^q)and not P(q,v^q):wits.append((b,t,v,q))
assert (4,5,4,6)in wits
# Directly test local gate-extension necessary constraints for every motif, all u,v and c assignments on relevant rows.
# Root forces upper new coefficients zero at nonzero old masks; use gate criterion forgetting secondary (only necessary).
def gate_ok(g1,g2,c1,c2,w):return bool((g1&w).bit_count()%2 or (g2&w).bit_count()%2 or(g1==g2 and g1!=0 and c1!=c2))
controls=0;physical=0
for b,t,v,q in wits:
 W=b^t;old=v^q
 for u_b,u_t,c_lb,c_lt,c_ut,c_uq in product(range(2),repeat=6):
  Lb=g[b]|u_b*N;Lt=g[t]|u_t*N;Ut=g[t];Uq=g[q];Lv=Lb if v==b else Lt;cv=c_lb if v==b else c_lt
  ok=[gate_ok(Lb,Lt,c_lb,c_lt,W),gate_ok(Lb,Ut,c_lb,c_ut,W|N),gate_ok(Lt,Ut,c_lt,c_ut,N),gate_ok(Lv,Uq,cv,c_uq,old|N)]
  assert not all(ok);controls+=1
 # Every edge in the local contradiction is an actual proper radix11 paired AP for all 64 signs.
 def word(b,s):
  vals=[3*(s>>j&1)if b>>j&1 else 1+(s>>j&1)for j in range(6)];ds=[x for v in vals for x in(v,3-v)];return sum(x*11**j for j,x in enumerate(ds)),sum(x*x for x in ds)
 for l,h in [(b,t),(b,t|N),(t,t|N),(v,q|N)]:
  assert l!=h and not l&~h;w=l^h
  for s in range(2*N):
   Z=[word(k,u)for k,u in ((h,s),(l,s),(l,s^w),(h,s^w))];a,c,e,f=[z[0]for z in Z];assert c-a==e-c==f-e!=0 and Z[0][1]==Z[3][1]>Z[1][1]==Z[2][1];physical+=1
print(json.dumps({'conditional_old_edges':len(exc),'contradiction_motifs':len(wits),'example_motif':[4,5,4,6],'all_local_gate_constant_assignments':controls,'actual_physical_D6_AP_controls':physical},indent=2,sort_keys=True))
