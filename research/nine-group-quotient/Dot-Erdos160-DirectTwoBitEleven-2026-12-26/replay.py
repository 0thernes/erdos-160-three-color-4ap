import json,subprocess,sys,tempfile
from pathlib import Path
p=Path(__file__).resolve().parent
raw=subprocess.check_output([sys.executable,str(p/'verify.py')],cwd=p);assert json.loads(raw)==json.loads((p/'RESULT.json').read_bytes());print(raw.decode(),end='')
with tempfile.TemporaryDirectory()as d:
 exe=Path(d)/'physical.exe';subprocess.run(['rustc','-O',str(p/'verify-physical.rs'),'-o',str(exe)],check=True)
 r=subprocess.run([str(exe)],cwd=p,check=True,text=True,capture_output=True);print(r.stdout,end='');print(r.stderr,end='')
 assert 'ordered sign APs=358602752 zero failures'in r.stdout
print('PASS independent exact model and physical replay')
