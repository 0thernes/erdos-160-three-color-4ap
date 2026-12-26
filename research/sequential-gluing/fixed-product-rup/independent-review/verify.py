from pathlib import Path
from itertools import product,combinations
from collections import Counter
from tempfile import TemporaryDirectory
import hashlib,json,subprocess,sys,re,gzip,time
B=Path(__file__).resolve().parent.parent;O=Path(__file__).resolve().parent
P=B/'Dot-Erdos160-GluingProductCert-2026-12-26'/'sealed'
primary='1d5de0c337f86158b69234be840e26fb8d94451b3e5e2beaa822f4ddb62ef8b5';H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert H(P/'SHA256SUMS')==primary
members={}
for l in (P/'SHA256SUMS').read_text().splitlines():
 a,n=l.split(None,1);n=n.strip();assert H(P/n)==a.lower();members[n]=a.lower()
assert len(members)==9 and sum((P/n).stat().st_size for n in members)==10595030
D=B/'Dot-Erdos160-MaskLinearFive-2026-12-26';assert H(D/'SHA256SUMS')=='ce85e6fc33dae6f7c1065a897f546065369a68acddd987d030ef0c146f92477a'
for l in (D/'SHA256SUMS').read_text().splitlines():
 a,n=l.split(None,1);assert H(D/n.strip())==a
text=' '.join(f.read_text(encoding='utf8') for f in D.glob('*.py'))
A=[19,30,30,29,20,21,31,10,12,5,11,22,9,10,23,24,24,9,11,6,7,6,5,18,19,18,17,10,29,28,14,15]
assert A in [list(map(int,re.findall(r'\d+',s))) for s in re.findall(r'\[[\d,\s]+\]',text)]
def deriv(mask,diff):
 return ((A[mask&31]&(diff&31)).bit_count()%2)+2*((A[mask>>5]&(diff>>5)).bit_count()%2)
# Independently construct all D10 comparable pairs, no tensor edge enumeration.
E=[]
for b,bp in product(range(1024),repeat=2):
 if b&~bp:continue
 w=b^bp;E.append((b,bp,deriv(b,w),deriv(bp,w)))
assert len(E)==59049
# Synchronous incidence recomputation until answer-complete; compare actual exact product counts.
L=R=set(range(1024));rounds=0
while True:
 lm={v:set() for v in L};rm={v:set() for v in R}
 for u,v,a,c in E:lm[u].add(a);rm[v].add(c)
 l={v for v in L if len(lm[v])==4};r={v for v in R if len(rm[v])==4}
 if l==L and r==R:break
 L,R=l,r;E=[e for e in E if e[0] in L and e[1] in R];rounds+=1
assert (len(L),len(R),len(E))==(729,900,53361)
# All independent original base tables product symmetry.
swapmask=lambda b:32*(b&31)+(b>>5)
swapans=lambda a:2*(a&1)+(a>>1)
assert L==set(map(swapmask,L)) and R==set(map(swapmask,R))
assert set(E)=={(swapmask(u),swapmask(v),swapans(a),swapans(c)) for u,v,a,c in E}
V=lambda e,b,a:4*(1024*e+b)+a+1
canonical=lambda cl:tuple(sorted(cl))
cs=Counter()
for side,S in [(0,L),(1,R)]:
 for b in S:
  cs[canonical([V(side,b,a) for a in range(4)])]+=1
  for a,c in combinations(range(4),2):cs[canonical([-V(side,b,a),-V(side,b,c)])]+=1
for u,v,a,c in E:cs[canonical([-V(0,u,a),-V(1,v,c)])]+=1
assert sum(cs.values())==64764
# Anchor b=0 retained and mask fixed; swap answer2->1, so only one orbit representative excluded.
assert 0 in L and swapmask(0)==0 and swapans(2)==1 and swapans(1)==2
assert swapans(0)==0 and swapans(3)==3
# Check literal substitution preserves every nonunit clause, independent of edge symmetry.
def swaplit(l):
 e,b,a=(abs(l)-1)//4096,((abs(l)-1)//4)%1024,(abs(l)-1)%4
 x=V(e,swapmask(b),swapans(a));return x if l>0 else -x
assert cs==Counter({canonical(map(swaplit,c)):n for c,n in cs.items()})
cs[(-V(0,0,2),)]+=1
cnf=P/'gluing.cnf';lines=cnf.read_text(encoding='ascii').splitlines()
assert lines[0]=='p cnf 8192 64765';parsed=[]
for l in lines[1:]:
 z=list(map(int,l.split()));assert z.pop()==0 and all(0<abs(a)<=8192 for a in z);parsed.append(canonical(z))
assert Counter(parsed)==cs
receipt=json.loads((P/'receipt.json').read_bytes());archive=P/'gluing.drup.gz'
assert H(cnf)==receipt['cnf_sha256'] and H(archive)==receipt['archive_sha256']
start=time.monotonic()
with TemporaryDirectory() as temp:
 q=Path(temp)
 for n,h in members.items():assert H(P/n)==h;(q/n).write_bytes((P/n).read_bytes())
 (q/'SHA256SUMS').write_bytes((P/'SHA256SUMS').read_bytes())
 # Verify raw proof independently, including final empty on exact last line.
 d=gzip.decompress((q/'gluing.drup.gz').read_bytes());assert len(d)==33342541 and hashlib.sha256(d).hexdigest()==receipt['raw_proof_sha256']
 ls=d.splitlines();assert len(ls)==262138 and ls[-1].strip()==b'0'
 assert sum(l.startswith(b'd ') for l in ls)==121576 and sum(not l.startswith(b'd ') for l in ls)==140562
 del d,ls
 cp=subprocess.run([sys.executable,'-B',str(q/'replay.py')],cwd=q,check=True,capture_output=True,text=True)
 assert 'EMPTY verified at line 262138: 140562 RUP additions, 121576 skipped deletions, 64765 base clauses' in cp.stdout
 assert 'PASS negative invalid-proof control rejected' in cp.stdout
 (O/'independent-replay.log').write_text(cp.stdout,encoding='utf8',newline='\n')
 print(cp.stdout,end='')
 print('Independent CNF and exact manifest-only Rust replay PASS',flush=True)
out={'status':'PASS fixed-copy sign-linear nonextension','primary_manifest':primary,'source_members':len(members),'cnf_sha256':H(cnf),'archive_sha256':H(archive),'raw_sha256':receipt['raw_proof_sha256'],'original_edges':59049,'core_left':len(L),'core_right':len(R),'core_edges':len(E),'independent_prune_rounds':rounds,'literal_symmetry_clauses':64764,'anchor_unit':-V(0,0,2),'cnf_clauses':len(parsed),'rup_additions':140562,'skipped_deletions':121576,'empty_line':262138,'isolated_replay_seconds':round(time.monotonic()-start,2),'unrestricted_d11':'NOT CLAIMED'}
(O/'result.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8',newline='\n')
