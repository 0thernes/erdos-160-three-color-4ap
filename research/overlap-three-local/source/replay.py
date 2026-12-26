import gzip,hashlib,json,subprocess,sys,tempfile
from pathlib import Path
p=Path(__file__).resolve().parent;cases=sorted(p.glob('case-*'));assert len(cases)==6
selected=set(sys.argv[1:]);h=lambda b:hashlib.sha256(b).hexdigest()
with tempfile.TemporaryDirectory()as d:
 q=Path(d);exe=q/'check.exe';subprocess.run(['rustc','-O',str(p/'check-rup.rs'),'-o',str(exe)],check=True)
 for c in cases:
  if selected and c.name not in selected:continue
  r=json.loads((c/'receipt.json').read_text());assert h((c/'root.cnf').read_bytes())==r['cnf_sha256'] and h((c/'netlist.json').read_bytes())==r['netlist_sha256'];arc=(c/'root.drup.gz').read_bytes();assert h(arc)==r['archive_sha256'] and len(arc)==r['archive_bytes'];raw=gzip.decompress(arc);assert h(raw)==r['raw_proof_sha256'] and len(raw)==r['raw_proof_bytes']
  subprocess.run([sys.executable,str(p/'verify-encoding.py'),str(c)],check=True)
  proof=q/'root.drup';proof.write_bytes(raw);res=subprocess.run([str(exe),str(c/'root.cnf'),str(proof)],check=True,text=True,capture_output=True);print(c.name,res.stdout,end='');assert 'EMPTY verified at line' in res.stdout
 sat=q/'sat.cnf';sat.write_text('p cnf 2 1\n1 0\n',encoding='ascii');bad=q/'bad.drup';bad.write_text('2 0\n',encoding='ascii');neg=subprocess.run([str(exe),str(sat),str(bad)],capture_output=True,text=True);assert neg.returncode!=0 and 'Not RUP at line 1'in neg.stderr;print('PASS negative unjustified proof rejected on satisfiable control')
 print('PASS selected exact certificates:',','.join(sorted(selected))if selected else 'all six')
