import gzip,hashlib,json,subprocess,sys,tempfile
from pathlib import Path
p=Path(__file__).resolve().parent;r=json.loads((p/'receipt.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest();assert h((p/'root.cnf').read_bytes())==r['cnf_sha256'];arc=(p/'root.drup.gz').read_bytes();assert h(arc)==r['archive_sha256'] and len(arc)==r['archive_bytes'];raw=gzip.decompress(arc);assert h(raw)==r['raw_sha256'] and len(raw)==r['raw_bytes']
subprocess.run([sys.executable,str(p/'verify.py')],check=True)
with tempfile.TemporaryDirectory()as d:
 q=Path(d);exe=q/'check.exe';subprocess.run(['rustc','-O',str(p/'check-rup.rs'),'-o',str(exe)],check=True);proof=q/'root.drup';proof.write_bytes(raw);z=subprocess.run([str(exe),str(p/'root.cnf'),str(proof)],check=True,text=True,capture_output=True);print(z.stdout,end='');assert 'EMPTY verified at line'in z.stdout
 sat=q/'sat.cnf';sat.write_text('p cnf 2 1\n1 0\n',encoding='ascii');bad=q/'bad.drup';bad.write_text('2 0\n',encoding='ascii');z=subprocess.run([str(exe),str(sat),str(bad)],capture_output=True,text=True);assert z.returncode!=0 and 'Not RUP at line 1'in z.stderr
 print('PASS negative control')
print('PASS exact selector proof and domain controls')
