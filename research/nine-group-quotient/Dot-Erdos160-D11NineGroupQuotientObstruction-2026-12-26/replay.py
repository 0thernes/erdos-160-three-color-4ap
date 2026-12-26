import hashlib,json,subprocess,sys,tempfile,shutil
from pathlib import Path
p=Path(__file__).resolve().parent;out=subprocess.check_output([sys.executable,str(p/'verify.py')],cwd=p);assert json.loads(out)==json.loads((p/'RESULT.json').read_bytes());print(out.decode(),end='')
with tempfile.TemporaryDirectory()as d:
 q=Path(d);shutil.copy2(p/'rows.csv',q/'rows.csv');exe=q/'census.exe';subprocess.run(['rustc','-O',str(p/'census.rs'),'-o',str(exe)],check=True);r=subprocess.run([str(exe)],cwd=q,check=True,text=True,capture_output=True);print(r.stdout,end='');assert (q/'witnesses.csv').read_bytes()==(p/'witnesses.csv').read_bytes();print('PASS exact census witness byte match')
