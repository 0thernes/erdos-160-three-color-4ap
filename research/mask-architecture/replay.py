"""Exact reviewed packet bytes and finite replays; no solver, network or Lean."""
from pathlib import Path
import hashlib,json,subprocess,sys
P=Path(__file__).resolve().parent
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rows=json.loads((P/'source-provenance.json').read_text(encoding='utf8'))
assert len(rows)==10
for row in rows:
    q=P/row['dir'];m=q/'MANIFEST.sha256'
    assert q.resolve().is_relative_to(P) and H(m)==row['manifest_sha256']
    parsed={}
    for line in m.read_text(encoding='utf-8-sig').splitlines():
        a,f=line.split(maxsplit=1);assert f not in parsed and H(q/f)==a
        parsed[f]=a
    assert parsed==row['members']
    assert set(parsed)=={f.name for f in q.iterdir() if f.is_file() and f!=m}
    if q.name=='source':
        f=next(q.glob('*.py'))
        out=subprocess.check_output([sys.executable,'-B',str(f)],cwd=q,text=True,encoding='utf8')
        assert out.splitlines()==(q/'RESULT.txt').read_text(encoding='utf-8-sig').splitlines()
    else:
        data=json.loads((q/'result.json').read_text(encoding='utf-8-sig'))
        assert data
for line in (P/'MANIFEST.sha256').read_text(encoding='utf8').splitlines():
    a,f=line.split('  ',1);assert H(P/f)==a
print('PASS: five reviewed exact mask architecture packets, original manifests and finite arithmetic; no global bound or Lean claim')
