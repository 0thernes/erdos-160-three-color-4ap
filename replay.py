from pathlib import Path
import hashlib
import json
import subprocess
import sys

root = Path(__file__).resolve().parent
manifest = root / "SHA256SUMS"
listed = set()
for line in manifest.read_text(encoding="utf-8").splitlines():
    expected, name = line.split("  ", 1)
    p = root / name
    assert p.is_file() and p.resolve().is_relative_to(root)
    assert name not in listed and name != "SHA256SUMS"
    assert hashlib.sha256(p.read_bytes()).hexdigest() == expected, name
    listed.add(name)
expected_files = {str(p.relative_to(root)).replace("\\", "/")
                  for p in root.rglob("*") if p.is_file()
                  and ".git" not in p.relative_to(root).parts
                  and "__pycache__" not in p.relative_to(root).parts
                  and p.name != "SHA256SUMS"}
assert listed == expected_files, (listed - expected_files, expected_files - listed)
actual = json.loads(subprocess.check_output([sys.executable, str(root / "verify.py")],
                                          text=True, encoding="utf-8"))
assert actual == json.loads((root / "exact-result.json").read_text(encoding="utf-8"))
assert (root / "bridge.pdf").read_bytes().startswith(b"%PDF-")
assert len(json.loads((root / "sources.json").read_text(encoding="utf-8"))["selected_source_receipts"]) == 20
reconstructed = json.loads(subprocess.check_output([sys.executable, str(root / "verify-reconstruction.py")], text=True, encoding="utf-8"))
assert reconstructed == json.loads((root / "reconstruction-result.json").read_text(encoding="utf-8"))
assert (root / "full-proof.pdf").read_bytes().startswith(b"%PDF-")
index = json.loads((root / "source-index.json").read_text(encoding="utf-8"))
rows = index["external"]["rows"]
assert len(rows) == len({r["path"] for r in rows}) == 35
assert all(len(r["git_blob"]) == 40 and len(r["sha256"]) == 64 for r in rows)
assert not index["external"]["internal_imports_missing"]
print(f"PASS: {len(listed)} exact file hashes, finite replay, two PDF signatures, 20 initial and 35 final source receipts, reconstruction diagnostics")
