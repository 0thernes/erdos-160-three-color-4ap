"""Optional online check of exact public GitHub artifact ZIP receipts, no writes."""
import hashlib,io,json,subprocess,zipfile
from pathlib import Path
p=Path(__file__).resolve().parent;data=json.loads((p/'hosted-replay.json').read_text(encoding='utf8'))
repo=data['repository'];run=data['run_id']
meta=json.loads(subprocess.check_output(['gh','api',f'repos/{repo}/actions/runs/{run}/artifacts']))
live={x['id']:x for x in meta['artifacts']}
for job in data['jobs']:
 aid=job['artifact_id'];assert not live[aid]['expired'],f'artifact {aid} expired'
 assert live[aid]['digest']=='sha256:'+job['artifact_sha256']
 b=subprocess.check_output(['gh','api',f'repos/{repo}/actions/artifacts/{aid}/zip'])
 assert hashlib.sha256(b).hexdigest()==job['artifact_sha256']
 with zipfile.ZipFile(io.BytesIO(b)) as z:
  assert sorted(z.namelist())==sorted(x['name'] for x in job['members'])
  for member in job['members']:
   raw=z.read(member['name'])
   assert len(raw)==member['bytes'] and hashlib.sha256(raw).hexdigest()==member['sha256']
   if 'text' in member:assert raw.decode('utf8').strip()==member['text']
 print(job['name'],'digest/member/status receipt PASS')
