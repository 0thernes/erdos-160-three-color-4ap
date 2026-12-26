from pathlib import Path
from collections import Counter
import csv,hashlib,json,itertools,re,subprocess,tempfile
P=Path(__file__).parent; base=P.parent
primary=base/'Dot-Erdos160-DirectTwoBitEleven-2026-12-26'; five=base/'Dot-Erdos160-MaskLinearFive-2026-12-26'
def verify(p,expected):
 b=(p/'SHA256SUMS').read_bytes(); assert hashlib.sha256(b).hexdigest()==expected
 count=0
 for line in b.decode().splitlines():
  h,n=line.split('  ');assert hashlib.sha256((p/n).read_bytes()).hexdigest()==h;count+=1
 return count
manifest='357620f80ef9eb7020a666ef7c9ce5b7974a6be2aadb300cf1672ad1aeadad17'; fmanifest='ce85e6fc33dae6f7c1065a897f546065369a68acddd987d030ef0c146f92477a'
mc=verify(primary,manifest);fc=verify(five,fmanifest)
with (primary/'rows.csv').open(newline='') as f: table=[tuple(map(int,(r['mask'],r['a0'],r['a1']))) for r in csv.DictReader(f)]
assert len(table)==2048; rows={b:(a,c) for b,a,c in table};assert len(rows)==2048 and set(rows)==set(range(2048)); assert all(0<a<2048 and 0<c<2048 and a!=c for a,c in rows.values())
def cut(row,w): return sum((bin(a&w).count('1')&1)<<j for j,a in enumerate(row))
# enumerate by changed coordinates first, then arbitrary outer fixed coordinates.
distribution=Counter(); total=0
for w in range(1,2048):
 fixed=[i for i in range(11) if not w>>i&1]
 for bits in itertools.product((0,1),repeat=len(fixed)):
  b=sum(z<<i for i,z in zip(fixed,bits)); t=b+w
  a,c=cut(rows[b],w),cut(rows[t],w)
  assert a or c; distribution[a,c]+=1;total+=1
assert total==3**11-2**11==175099
# Independent D5 table transcription and source binding; find same 32-row contiguous text in README.
tab5=[19,30,30,29,20,21,31,10,12,5,11,22,9,10,23,24,24,9,11,6,7,6,5,18,19,18,17,10,29,28,14,15]
read=(five/'README.md').read_text(encoding='utf-8'); assert re.sub(r'\s+','',','.join(map(str,tab5))) in re.sub(r'\s+','',read)
remainder={}
for r in range(1,11):
 t5=r<=5; n=1<<r; c=0
 for b in range(n):
  for t in range(b+1,n):
   if (b&t)!=b:continue
   w=b^t
   if t5: assert cut((tab5[b],),w) or cut((tab5[t],),w)
   else: assert cut(rows[b],w) or cut(rows[t],w)
   c+=1
 assert c==3**r-2**r; remainder[r]=c
# all nonconstant digit APs in [0,3] exact.
aps=[v for v in itertools.product(range(4),repeat=4) if v[0]+v[2]==2*v[1] and v[1]+v[3]==2*v[2]]
assert set(aps)=={(0,0,0,0),(1,1,1,1),(2,2,2,2),(3,3,3,3),(0,1,2,3),(3,2,1,0)}
# physical full replay compiled in temp; no output binary retained.
with tempfile.TemporaryDirectory() as td:
 exe=str(Path(td)/'review.exe'); subprocess.run(['rustc','-O',str(P/'physical.rs'),'-o',exe],check=True)
 output=subprocess.check_output([exe,str(primary/'rows.csv')],text=True).strip()
 assert '358602752' in output and 'PASS' in output
out={'primary_manifest':manifest,'primary_members':mc,'D5_manifest':fmanifest,'D5_members':fc,'rank_two_rows':len(rows),'comparable_edges':total,'cut_histogram':[[distribution[i,j] for j in range(4)] for i in range(4)],'restricted_remainder_edges':remainder,'physical':output,'scope':'paired digit subbox only; no entire interval or C4c claim'}
(P/'result.json').write_bytes((json.dumps(out,indent=2)+'\n').encode());print(json.dumps(out))
