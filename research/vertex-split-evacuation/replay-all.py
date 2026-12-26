from pathlib import Path
import hashlib,subprocess,sys
P=Path(__file__).resolve().parent
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rows={}
for l in (P/"MANIFEST.sha256").read_text().splitlines():
 h,n=l.split("  ",1);q=(P/n).resolve();assert q.is_relative_to(P) and n not in rows and H(q)==h;rows[n]=h
assert set(rows)=={q.relative_to(P).as_posix()for q in P.rglob("*")if q.is_file()and q.name!="MANIFEST.sha256"}
subprocess.run([sys.executable,"-B",str(P/"primary/replay.py")],check=True)
subprocess.run([sys.executable,"-B",str(P/"independent/replay.py")],check=True)
assert all(H(P/n)==h for n,h in rows.items())
print("PASS exact original and independent ordinary-interval vertex split witnesses; finite internal improvement only.")
