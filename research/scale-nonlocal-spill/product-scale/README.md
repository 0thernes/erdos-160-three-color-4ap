# Product-scale recoloring link
Private packet. Exact good 24?18 cyclic map at radix127 preserving all four zero digits. General one-source-atom common-refinement path with temporary palette, prefix-dependent product goodness and terminal-only bounded context switching, mixed-radix tuple branching barrier. Fixed radix path 24^D?18^D with peak102?24^(D?1), per-step support one, designated T unchanged. Terminal layer 24^D?24^(D?1)?18 with no palette overhead and ?121 changed singleton atoms per context. Total net support remains ?4^D(24^D?18^D) if T preserved and final palette?18^D. Not a global h or 4c improvement. Wrong upper-context switch counterexample AP(758,763,768,773) exact.

- Python verify.py rebuilds D2 schedule, four product witnesses, verifies both cyclic maps, all prefix context palettes, wrong-context control, and structural invariants.
- Python verify-refinement-log.py independently reads the 48,006 accepted log rows and checks refinement phase, endpoint palette, T unchanged and peaks.
- rustc -O verify-full.rs; verify-full.exe old-product.txt, half-terminal.txt, full-terminal.txt, new-product.txt. All four direct and pair-role full checks.
- Explicit new map is verified independently of SAT discovery; no solver trust needed. No Lean or Palomar.
- Source old-gadget.json exact byte copy of two-anchor-result.json SHA8a5e9660dea294f8ac2f4ffaa7ae661814f1faa2971a8b23f835b112f2d01ca1, from prior source manifest4affbd9ba3fcf83935d4d6940b5d644a79d893f5c0d6d03ec6b84e66e24cfc95.
