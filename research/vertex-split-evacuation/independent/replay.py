from pathlib import Path
import json,hashlib,subprocess,csv,tempfile,itertools
P=Path(__file__).resolve().parent;S=P.parent/"primary"
R=P.parents[2]
H=lambda b:hashlib.sha256(b).hexdigest()
mf=S/'SHA256SUMS';assert H(mf.read_bytes())=='73a42f79f4f6f7349bfbb4a2a43df339c16db4f7285986686d103f9e11714397'
for line in mf.read_text(encoding='utf-8-sig').splitlines():
 h,n=line.split(maxsplit=1);assert H((S/n).read_bytes())==h
pr=json.loads((S/'source-provenance.json').read_bytes())
for row in pr["source_paths"].values():
 b=(R/row["path"]).read_bytes()
 assert b==(S/row["copy"]).read_bytes() and H(b)==row["sha256"] and len(b)==row["bytes"]
 assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==row["git_blob"]
chains=json.loads((S/'chains.json').read_bytes())
old=[dict(v.split('=') for v in line.split()) for line in (S/'independent-scan.txt').read_text().splitlines()]
records=[];moves_count=[];certs={}
with tempfile.TemporaryDirectory() as td:
 T=Path(td);exe=T/'review.exe'
 subprocess.run(['rustc','-O',str(P/'review.rs'),'-o',str(exe)],check=True)
 for name,chain in chains.items():
  raw=(S/f'initial-multi-{name}.txt').read_bytes();c=list(map(int,raw.split()))
  for step in range(len(chain)+1):
   # independent raw map written, scan APs and dual masks
   f=T/'current.txt';f.write_bytes(raw)
   line=subprocess.check_output([str(exe),str(f)],text=True).strip()
   rd=dict(z.split('=') for z in line.split());print(line,flush=True)
   hist=old[len(records)]
   assert all(rd[k]==v for k,v in hist.items() if k!='all_lists_match')
   records.append(rd)
   if step==len(chain):
    K=len(set(c));assert raw==(S/f'final-{K}.txt').read_bytes()
    fixed={}
    with (S/f'frozen-{K}.csv').open(encoding='utf8',newline='') as fin:
     for row in csv.DictReader(fin):
      cl,x,t,a,d=[int(row[z]) for z in ('class','vertex','target','start','step')]
      assert 0<=cl<K and 0<=t<K and cl!=t and 1<=a and d>0 and a+3*d<=len(c)
      assert c[x-1]==cl
      pts=[a+j*d for j in range(4)]
      assert x in pts and sum(c[z-1]==cl for z in pts)==1
      other={c[z-1] for z in pts if z!=x};assert len(other)==2 and t in other
      point,seen=fixed.setdefault(cl,(x,set()));assert point==x and t not in seen;seen.add(t)
    assert set(fixed)==set(range(K))
    for cl,(x,labels) in fixed.items():assert labels==set(range(K))-{cl}
    certs[K]=sum(len(labels) for _,labels in fixed.values());break
   info=chain[step];K=info['source_palette'];target=info['target']
   assert H(raw)==info['source_sha256'] and set(c)==set(range(K))
   move_rows=json.loads((S/info['moves_file']).read_bytes());changes=dict(move_rows)
   assert len(changes)==len(move_rows)==sum(x==target for x in c)
   assert set(changes)=={i+1 for i,v in enumerate(c) if v==target} and all(0<=v<K and v!=target for v in changes.values())
   renumber={z:i for i,z in enumerate(v for v in range(K) if v!=target)}
   c=[renumber[changes.get(i+1,v)] for i,v in enumerate(c)]
   assert set(c)==set(range(K-1))
   raw=(' '.join(map(str,c))+'\n').encode()
   assert H(raw)==info['normalized_sha256'];moves_count.append(len(changes))
assert moves_count==[115,238,241,245,247,247,250,268]
assert sum(int(x['total'])for x in records)==5908653994
assert certs=={138:18906,258:66306}
# Exhaust all good old AP colorings and new assignments for one class, independently test CSP.
controls=0
for old4 in itertools.product(range(4),repeat=4):
 if len(set(old4))<3:continue
 for r in set(old4):
  positions=[i for i,x in enumerate(old4)if x==r];other={x for x in old4 if x!=r}
  for new in itertools.product(set(range(4))-{r},repeat=len(positions)):
   c=list(old4)
   for i,x in zip(positions,new):c[i]=x
   if len(positions)==1:allowed=len(other)==3 or new[0] not in other
   else:allowed=not all(x in other for x in new)
   assert allowed==(len(set(c))>=3);controls+=1
res={'status':'PASS','primary_manifest':H(mf.read_bytes()),'source_commit':pr['commit'],'git_blobs_exact':2,'maps':records,'AP_checks':5908653994,'moves_counts':moves_count,'frozen_rows':certs,'CSP_exhaustive_local_cases':controls,'scope':'Finite ordinary integer maps; single-class fixed-outside obstruction only, no global rate or Lean.'}
assert json.loads(json.dumps(res))==json.loads((P/'result.json').read_bytes())
print('PASS',controls,flush=True)