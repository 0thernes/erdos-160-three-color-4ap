# Frozen mobility and coordinated recoloring: exact source packet

These are additive analytical results and finite computational certificates for Erdős problem 160. They do not solve the unrestricted problem, establish a new global bound or improve Tao 4c. The registered asymptotic upper bound is attributed to Danil Pokulevskii, Palomar entry PALOMAR-2026-12-18-000083-v1.

## Uniform mobility
- Isolated evacuation is impossible when its chosen class contains a frozen atom, regardless of ordering. On the specific prior 272-color finite quotient, all 272 classes have such a certificate.
- Exact isolated list-CSP and sufficient Hall-capacity criterion.
- Explicit cyclic radix-61 witness gives one frozen singleton atom in every product dimension.
- Full source scans and selected blocker certificates (93,033 rows) are supplied. The explicit witness verifier uses Python's standard library.

Run in uniform-mobility:
- python verify.py
- Compile frozen.rs with rustc -O. Run with arguments base-129.txt final-129.txt selected-129-output.txt (likewise 257); compare stdout with frozen-129.txt / frozen-257.txt and generated selected lists with selected-129.txt / selected-257.txt.
- Compile blockers.rs with rustc -O. Run with arguments base-129.txt final-129.txt selected-129.txt blockers-129-output.csv (likewise 257); compare generated output with supplied blocker certificate.

## Multi-class support
- Exact simultaneous new-equality-pair test, robust batch hypergraph, necessary blocker transversal.
- Finite prior source-style palette reductions 140→139 and 272→265; targeted frozen-atom swap is valid simultaneously despite both individual moves being invalid. Complete accepted-operation logs and explicit blocker evidence.
- Explicit cyclic radix-127, 24-color witness proves that at every dimension D, moving a designated whole-zero-class atom to any other existing product color requires at least 2^D outside singleton atoms to have net changes. This is a specific source-partition obstruction, not a universal lower on coloring number.

Run in multiclass-support:
- python verify-support.py
- Compile verify-log.rs with rustc -O; arguments BASE INITIAL LOG FINAL ESSENTIAL_CSV. Three cases:
  - base-129.txt initial-129.txt log-129.txt multi-129.txt essential-129-output.csv
  - base-257.txt initial-257.txt log-257.txt multi-257.txt essential-257-output.csv
  - base-257.txt initial-257.txt frozen-swap-log.txt frozen-swap-257.txt essential-frozen-swap-output.csv
  Compare stdout and output certificates to the supplied receipt and exact CSVs.
- Compile verify-full.rs with rustc -O; run against multi-129.txt, multi-257.txt and frozen-swap-257.txt; compare full-replay.txt.
- Explicit cyclic witnesses are verified independently of the original discovery method. No SAT search code or solver trust is necessary.

SOURCE-PROVENANCE.json maps the included exact bytes to the source packet manifests. The papers carry the complete analytical proofs and their limitations. No new Lean/Palomar result is asserted. All original materials here are associated with Alexander Stephen Donahue's Erdős 160 research, with AI assistance and primary-source attribution.
