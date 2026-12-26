# Pooled spill and cyclic repair bridge
Private analytical and computational packet, not a global h(N)/4c bound. Ordinary finite source arrays exact published Git blobs at4e829144; exact D2/D3 quotient maps from prior source manifest8ebd27b4b27b2ddec0f617d08fa1d3e1a6b774b241ba9bb0b4593ed78a63d96a. Original 144/274 reproduced; positive improved spills give142/270, D2 323, D3 5716 ordinary. Cyclic modular repair D2 323 (min deletion5), D3 5716 (min deletion646, spill3) all modular endpoints independently checked. Cyclic product transfer all lengths; largest class729 unchanged vs prior5830 cyclic source, palette averaging improves only within fixed-power family.

Replay:
- rustc -O enumerate.rs and enumerate-cyclic.rs. enumerate.exe explicit source-129.txt triples-129.csv (similarly 257; source-ordinary-D2.txt triples-D2.csv); enumerate.exe product ordinary-D3-map.txt digit-map.txt 3 triples-D3.csv; cyclic-D3-map.txt similarly. enumerate-cyclic.exe explicit source-ordinary-D2.txt triples-modular-D2.csv; product ordinary-D3-map.txt digit-map.txt 3 triples-modular-D3.csv.
- Python 3.12 spill.py and modular-spill.py reproduce exact minimum cuts and deterministic tie/first-fit results. Positive SAT spill witnesses supplied; no solver discovery required or UNSAT/optimality claims.
- Python independent-spill.py verifies exact hitting-set optima independently (immutable edge/component recursion), endpoint matching lower certificates, selected positive spill assignments.
- rustc -O verify-spill.rs and verify-modular-spill.rs; argument forms same as enumerators, then spill CSV and output filename (or "-" for no large explicit array). See full-spill-replay.txt and full-modular-replay.txt. For modular D3 use spill-modular-sat-D3.csv, ordinary optimized use spill-sat-D3.csv. Cyclic D3 baseline uses empty spill-original-cyclic-D3.csv.

All source labels and spill positions are 0-indexed. No binaries or solver discovery scripts in manifest. No Lean or new Palomar.
