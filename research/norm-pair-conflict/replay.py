"""Portable exact provenance and finite replay; no solver, network or Lean."""
from pathlib import Path
import hashlib,json,sys,subprocess
P=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
pins=['e9299051f012a53e984fd6a7d2e45f854e2164c47527ba35f456a51a71fa1850','337a891b9fc3edb7571fe08a73408e72d5d3b602bb2bb6349beafccc32d1afce']
rev=['0924d272d2130c7ff2e58855be61db2d9d96f34fa936f7b31cd193ce9c9fc218','8a102437816c080a008bfce8c72b480a4385e1a6460e22cd056d2e2a69ca64c3']
expected_names=[{'README.md','check.py','RESULT.txt'},{'README.md','result.json'}]
info=json.loads((P/'source-provenance.json').read_text(encoding='utf8'))
assert len(info)==2
for row,slug,pin,names,previous in zip(info,['source','independent-review'],pins,expected_names,rev):
    q=P/slug; m=q/'MANIFEST.sha256'
    assert row['manifest_sha256']==pin==H(m.read_bytes())
    parsed={}
    for line in m.read_text(encoding='utf8').splitlines():
        a,n=line.split(maxsplit=1)
        assert n in names and n not in parsed and H((q/n).read_bytes())==a,n
        parsed[n]=a
    assert parsed==row['members'] and set(parsed)==names
    assert names=={f.name for f in q.iterdir() if f.is_file() and f!=m}
    assert H((P.parent/'reverse-refinement'/slug/'MANIFEST.sha256').read_bytes())==previous
actual=subprocess.check_output([sys.executable,'-B',str(P/'source'/'check.py')],cwd=P/'source',text=True,encoding='utf8')
assert actual.splitlines()==(P/'source'/'RESULT.txt').read_text(encoding='utf8').splitlines()
review=json.loads((P/'independent-review'/'result.json').read_text(encoding='utf8'))
assert review['primary']==pins[0] and review['replay'] and review['independent_box_cases']==24 and review['independent_chain_edges']==717
print('PASS exact norm-pair conflict source/review, pinned reverse-refinement dependency and finite paired-word controls; restricted auxiliary barriers only, no global bound')
