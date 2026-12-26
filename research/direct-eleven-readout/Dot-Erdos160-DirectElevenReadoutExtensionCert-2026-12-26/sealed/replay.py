from pathlib import Path
import gzip,hashlib,json,subprocess,sys,tempfile
p=Path(__file__).resolve().parent;h=lambda b:hashlib.sha256(b).hexdigest()
subprocess.run([sys.executable,str(p/'verify-encoding.py')],check=True)
with tempfile.TemporaryDirectory()as d:
 q=Path(d);exe=q/'check.exe';subprocess.run(['rustc','-O',str(p/'check-rup.rs'),'-o',str(exe)],check=True)
 for mode in ['identity','reverse','rotate','random','complement','revcomp']:
  c=p/mode;meta=json.loads((c/'receipt.json').read_text());assert h((c/'root.cnf').read_bytes())==meta['cnf_sha256'];arc=(c/'root.drup.gz').read_bytes();assert h(arc)==meta['archive_sha256'] and len(arc)==meta['archive_bytes'];raw=gzip.decompress(arc);assert h(raw)==meta['raw_sha256'] and len(raw)==meta['raw_bytes'];proof=q/'root.drup';proof.write_bytes(raw)
  r=subprocess.run([str(exe),str(c/'root.cnf'),str(proof)],check=True,text=True,capture_output=True);print(mode,r.stdout,end='');assert 'EMPTY verified at line' in r.stdout
 sat=q/'sat.cnf';sat.write_text('p cnf 2 1\n1 0\n',encoding='ascii');bad=q/'bad.drup';bad.write_text('2 0\n',encoding='ascii');r=subprocess.run([str(exe),str(sat),str(bad)],capture_output=True,text=True);assert r.returncode!=0 and 'Not RUP at line 1'in r.stderr;print('PASS negative invalid proof rejected')
print('PASS all six exact source-bound readout-extension certificates')
