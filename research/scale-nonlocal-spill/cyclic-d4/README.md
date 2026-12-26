# Exact cyclic D4 and regular-language recurrence
Private additive packet. Full exact D4 cyclic label-pair census 5,509,927,800 by terminal coverage bitsets; independent 9-state residual and 24-state positive-carry replays agree. Missing4008; exact compatible matching333 and two elementary branch component bounds prove minimum quotient104643 for this fixed source palette. No full vertex AP enumeration or global h/4c claim. Valid cyclic block composes all L and improves fixed-power internal product exponent to .5965041001572199, still weaker registered subpower. Generic finite deterministic count matrix and absorbing cyclic recurrence; D6 explicit clique refutes extrapolating triangle-free property.

Replay (single-thread, small memory, no solver discovery):
- rustc -O cyclic-d4.rs; cyclic-d4.exe digit-map.txt cyclic-missing-D4.csv (exact full coverage).
- rustc -O cyclic-d4-positive.rs; cyclic-d4-positive.exe digit-map.txt cyclic-missing-D4.csv (independent exact match).
- rustc -O conflicts.rs; conflicts.exe digit-map.txt candidate2.csv 4 candidate2-conflicts.csv (positive carry selected matching).
- rustc -O verify-selected.rs; verify-selected.exe digit-map.txt candidate2.csv (independent residual selected and branch conflicts).
- Python 3.12 verify-certificate.py: exact triangle-free/source matching membership, branch component bounds, inherited D3 pairs, final map. Compare result-certificate.json.
- The branch tree certificate D4-upper-attempt.json is verified by the component inequalities; no optimization algorithm trust. candidate2.csv gives the 333 selected merges. No binaries or optimization/discovery scripts included in SHA256SUMS.

Source digit map and D3 missing list are exact byte copies from previous source manifest8ebd27b4b27b2ddec0f617d08fa1d3e1a6b774b241ba9bb0b4593ed78a63d96a.
