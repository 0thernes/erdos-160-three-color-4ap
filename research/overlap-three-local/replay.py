from pathlib import Path
import hashlib,json,subprocess,sys
P=Path(__file__).resolve().parent;H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rows=json.loads((P/'source-provenance.json').read_text(encoding='utf8'));assert len(rows)==2
for row in rows:
 q=P/row['dir'];m=q/'MANIFEST.sha256';assert q.resolve().is_relative_to(P) and H(m)==row['manifest_sha256'];parsed={}
 for line in m.read_text(encoding='utf-8-sig').splitlines():
  a,f=line.split(maxsplit=1);assert f not in parsed and H(q/f)==a;parsed[f]=a
 assert parsed==row['members'] and set(parsed)=={f.relative_to(q).as_posix() for f in q.rglob('*') if f.is_file() and f!=m}
q=P/'source';review=json.loads((P/'independent-review'/'result.json').read_text(encoding='utf8'))
layout=subprocess.check_output([sys.executable,'-B',str(q/'verify-layout.py')],cwd=q,text=True,encoding='utf8');print(layout,end='')
out=subprocess.check_output([sys.executable,'-B',str(q/'replay.py')],cwd=q,text=True,encoding='utf8');print(out,end='')
assert 'PASS selected exact certificates: all six' in out and 'PASS negative unjustified proof rejected on satisfiable control' in out
for name,r in review['exact_RUP_receipts'].items():
 assert f"EMPTY verified at line {r['empty_line']}: {r['rup_additions']} RUP additions, {r['skipped_deletions']} skipped deletions, {r['clauses']} base clauses" in out
assert review['layout_counts']=={'eligible':148,'exclusive':106,'perfect':12,'survivors':30}
assert len(review['independent_full_CNF_cases'])==6
ex=[r for r in review['independent_full_CNF_cases'] if r['case']=='case-4-0-unrestricted'];assert len(ex)==1 and ex[0]['clauses']==155904 and ex[0]['central_anti_units']==ex[0]['perfect_leaf_clauses']==0
for l in (P/'MANIFEST.sha256').read_text(encoding='utf8').splitlines():
 a,f=l.split('  ',1);assert H(P/f)==a
print('PASS exact six overlap cases and independent reviewed source scope')
