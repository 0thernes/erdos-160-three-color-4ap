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
parameter = json.loads(subprocess.check_output([sys.executable, str(root / "verify-parameter-frontier.py")], text=True, encoding="utf-8"))
assert parameter == json.loads((root / "parameter-frontier-result.json").read_text(encoding="utf-8"))
assert (root / "parameter-frontier.pdf").read_bytes().startswith(b"%PDF-")
assert hashlib.sha256((root / "ParameterArithmetic.lean").read_bytes()).hexdigest() == "a7bcd1308ebfb2072f0bd8a322c3d53a8c0999b44d29a40071bdb70cf90b4b96"
assert hashlib.sha256((root / "LICENSE").read_bytes()).hexdigest() == "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30"
print(f"PASS: {len(listed)} exact file hashes, all finite replays, three PDF signatures, 20 initial and 35 final source receipts, parameter frontier diagnostics")

subprocess.run([sys.executable, str(root / "replay-v03.py")], check=True)
subprocess.run([sys.executable, str(root / "replay-v03-addendum.py")], check=True)

subprocess.run([sys.executable, str(root / "research" / "mobility-multiclass" / "replay.py")], check=True)

# Sealed developmental source bytes plus independent portable exact replay.
packet = root / "research" / "scale-nonlocal-spill"
rows = {}
for line in (packet / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines():
    expected, name = line.split("  ", 1)
    path = packet / name
    assert path.resolve().is_relative_to(packet) and name not in rows
    assert hashlib.sha256(path.read_bytes()).hexdigest() == expected
    rows[name] = expected
assert len(rows) == 171
assert hashlib.sha256((packet / "MANIFEST.sha256").read_bytes()).hexdigest() == "a261c9956ebbc8e1b536c24e6fe110959d469d5d1b85a288ceb29ecfcb674a54"
subprocess.run([sys.executable, str(packet / "replay.py")], check=True)

subprocess.run([sys.executable, str(root / "research" / "reverse-refinement" / "replay.py")], check=True)

subprocess.run([sys.executable, str(root / "research" / "norm-pair-conflict" / "replay.py")], check=True)

subprocess.run([sys.executable, str(root / "research" / "mask-architecture" / "replay.py")], check=True)

subprocess.run([sys.executable, str(root / "research" / "sequential-gluing" / "replay.py")], check=True)

subprocess.run([sys.executable, str(root / "research" / "quadratic-architecture" / "replay.py")], check=True)

subprocess.run([sys.executable, str(root / "research" / "quadratic-dimension" / "replay.py")], check=True)

subprocess.run([sys.executable, str(root / "research" / "degree-free-dimension" / "replay.py")], check=True)

subprocess.run([sys.executable, str(root / "research" / "overlap-three-local" / "replay.py")], check=True)
# Exact direct-eleven finite construction and two independent reviews.
packet = root / "research" / "direct-eleven"
assert hashlib.sha256((packet / "MANIFEST.sha256").read_bytes()).hexdigest() == "44f794586e7dad47c8b328614aa5a92a82d241ca926fbd13e4064084ae2dee83"
rows = {}
for line in (packet / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines():
    expected, name = line.split("  ", 1)
    path = packet / name
    assert path.resolve().is_relative_to(packet) and name not in rows
    assert hashlib.sha256(path.read_bytes()).hexdigest() == expected
    rows[name] = expected
assert len(rows) == 30
subprocess.run([sys.executable, str(packet / "replay-all.py")], check=True)
for name, expected in rows.items():
    assert hashlib.sha256((packet / name).read_bytes()).hexdigest() == expected
# Distinct, exact reviewed paired-family obstruction packets.
for packet_name, packet_hash, member_count in (
    ("direct-eleven-readout", "8371b4c5e58d4fafdb902c85dcbee3246625182e9ced72e40ff4ccf53e7ee18a", 73),
    ("ternary-selector-wall8", "ff64df13c29bdb470d150e0e93f91c7f8181cc930ce4147201197f857aa3b800", 41),
    ("nine-group-quotient", "38fc6d38ccaa067c5bb64e8b457ca71eed470ca5bb4eb180a043344d353ef531", 28),
):
    packet = root / "research" / packet_name
    assert hashlib.sha256((packet / "MANIFEST.sha256").read_bytes()).hexdigest() == packet_hash
    rows = {}
    for line in (packet / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        path = packet / name
        assert path.resolve().is_relative_to(packet) and name not in rows
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected
        rows[name] = expected
    assert len(rows) == member_count
    subprocess.run([sys.executable, str(packet / "replay-all.py")], check=True)
    for name, expected in rows.items():
        assert hashlib.sha256((packet / name).read_bytes()).hexdigest() == expected
# Distinct nonlinear ternary paired-family constructive and structural packets.
for packet_name, packet_hash, member_count in (
    ("nonlinear-half-gate", "f3c93393739d91eddff32820be34f29bd9b5ee459ceef9fcf4447e57d2392612", 30),
    ("weight-three-six", "b8944c3ee8e4ddb9a7fe09b5de7e9c8499d135caf0e661105caac4fc15747163", 21),
    ("ternary-cayley-shadow", "4374fcde1d465ec4cad19fb7a8e67ee273011a24b10b83123822257bc0f7ebe6", 35),
    ("ternary-gate-defect", "21ed8146a82724c7367d454971fbac91a7f82d35c475d6bf7020ccb5da12a740", 30),
):
    packet = root / "research" / packet_name
    assert hashlib.sha256((packet / "MANIFEST.sha256").read_bytes()).hexdigest() == packet_hash
    rows = {}
    for line in (packet / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        path = packet / name
        assert path.resolve().is_relative_to(packet) and name not in rows
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected
        rows[name] = expected
    assert len(rows) == member_count
    subprocess.run([sys.executable, str(packet / "replay-all.py")], check=True)
    for name, expected in rows.items():
        assert hashlib.sha256((packet / name).read_bytes()).hexdigest() == expected

# Fixed duplicated layers and quantitative ternary structural packets.
for packet_name, packet_hash, member_count in (('duplicate-layer-gate', '214b0d3d51127be3a87bd0652a188b969ab85d4bef7e4d163f5d44183a1e480b', 17), ('ternary-quantitative-rich', '8a4c7a469d0b78791b2ead2cb702295324a1a0e173140f8934590243ae5aa4c1', 27)):
    packet = root / "research" / packet_name
    assert hashlib.sha256((packet / "MANIFEST.sha256").read_bytes()).hexdigest() == packet_hash
    rows = {}
    for line in (packet / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        path = packet / name
        assert path.resolve().is_relative_to(packet) and name not in rows
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected
        rows[name] = expected
    assert len(rows) == member_count
    subprocess.run([sys.executable, str(packet / "replay-all.py")], check=True)
    for name, expected in rows.items():
        assert hashlib.sha256((packet / name).read_bytes()).hexdigest() == expected

# Whole-interval finite vertex-split evacuation, primary and independent replay.
packet=root/"research"/"vertex-split-evacuation"
assert hashlib.sha256((packet/"MANIFEST.sha256").read_bytes()).hexdigest()=="bc3ac1cf52aaf5a60492dba92db037e0184966cf0a733bdf7b45466446f5b6e7"
assert len((packet/"MANIFEST.sha256").read_text().splitlines())==44
subprocess.run([sys.executable,"-B",str(packet/"replay-all.py")],check=True)

# Independent-reviewed even-radix carry-pair composition.
packet=root/"research"/"even-radix-carry-pairs"
assert hashlib.sha256((packet/"MANIFEST.sha256").read_bytes()).hexdigest()=="e88094b088204e342907a9c10b360d5a4113e51a561a4bb2f36c0ea12dd238b8"
assert len((packet/"MANIFEST.sha256").read_text().splitlines())==17
subprocess.run([sys.executable,"-B",str(packet/"replay-all.py")],check=True)
