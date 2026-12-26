from pathlib import Path
import tempfile,subprocess,json,hashlib,csv,sys
P=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
m=P/'SHA256SUMS'
if m.exists():
 for line in m.read_text(encoding='utf-8-sig').splitlines():
  h,n=line.split(maxsplit=1);assert H((P/n).read_bytes())==h
prov=json.loads((P/'source-provenance.json').read_bytes())
for n,row in prov['source_paths'].items():
 b=(P/row['copy']).read_bytes();assert H(b)==row['sha256'] and len(b)==row['bytes']
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==row['git_blob']
chains=json.loads((P/'chains.json').read_bytes());expected=(P/'independent-scan.txt').read_text().splitlines();out=[]
def cert(k,c):
 rows=list(csv.DictReader((P/f'frozen-{k}.csv').open(newline='',encoding='utf-8')))
 assert len(rows)==k*(k-1);seen=set();point={}
 for row in rows:
  cl,x,t,a,d=(int(row[z]) for z in ('class','vertex','target','start','step'))
  assert 0<=cl<k and 0<=t<k and t!=cl and 1<=x<=len(c) and c[x-1]==cl
  assert point.setdefault(cl,x)==x
  assert d>0 and 1<=a and a+3*d<=len(c)
  pos=[a+i*d for i in range(4)];assert x in pos
  other=[c[j-1] for j in pos if j!=x]
  assert len(set(other))==2 and cl not in other and t in other
  assert (cl,t) not in seen;seen.add((cl,t))
 assert seen=={(cl,t)for cl in range(k) for t in range(k) if cl!=t}
 return len(rows)
with tempfile.TemporaryDirectory() as td:
 q=Path(td);bins={}
 for name in ('unary','independent'):
  exe=q/(name+'.exe');subprocess.run(['rustc','-O',str(P/(name+'.rs')),'-o',str(exe)],check=True);bins[name]=exe
 for label,chain in chains.items():
  cur=(P/f'initial-multi-{label}.txt').read_bytes()
  for i in range(len(chain)+1):
   # All maps in original chain exactly reconstructed, both independent full and pair-role algorithms.
   f=q/'cur.txt';f.write_bytes(cur);lists=q/'lists.txt'
   primary=subprocess.check_output([str(bins['unary']),str(f),str(lists)],text=True)
   secondary=subprocess.check_output([str(bins['independent']),str(f),str(lists)],text=True).strip()
   print(secondary,flush=True);out.append(secondary)
   assert secondary==expected[len(out)-1]
   c=list(map(int,cur.split()))
   if i==len(chain):
    k=len(set(c));assert cur==(P/f'final-{k}.txt').read_bytes()
    count=cert(k,c);print(f'frozen_certificate_rows={count}',flush=True);break
   row=chain[i];k=row['source_palette'];target=row['target'];assert H(cur)==row['source_sha256']
   assert set(c)==set(range(k))
   moves=json.loads((P/row['moves_file']).read_bytes());sr=json.loads((P/row['solver_receipt']).read_bytes())
   assert sr['sat'] and sr['target']==target and sr['vertices']==len(moves)
   ix={x for x,t in moves};assert len(ix)==len(moves) and ix=={j+1 for j,x in enumerate(c)if x==target}
   lr=[z.split() for z in lists.read_text().splitlines()]
   for x,t in moves:
    assert 0<=t<k and t!=target and c[x-1]==target
    rr=lr[x-1];assert int(rr[0])==x and int(rr[1])==target
    assert (int(rr[3+t//64],16)>>(t%64))&1==0
    c[x-1]=t
   assert set(c)==set(range(k))-{target}
   cur=(' '.join(str(t-(t>target)) for t in c)+'\n').encode()
   assert H(cur)==row['normalized_sha256']
assert out==expected
print('PASS: both full-interval final witnesses, all 8 deletion steps, exact unary lists, independent equal-pair-role enumeration and both frozen certificates')
