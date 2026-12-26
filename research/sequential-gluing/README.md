# Sequential-state and fixed-summary gluing development

Four independent reviewed packets, exact source bytes and original manifests (renamed MANIFEST.sha256 for nesting).

1. [Sequential-state](sequential-state/source/README.md): bounded state architectures, stationary/nonstationary orbit and reachable-set conditions, group/permutation and nilpotent word obstructions. Actual palette bounds require the explicit output interface; hidden state is not a palette lower bound.
2. [Gluing hedge core](gluing-hedge/source/README.md): one-copy eight-clause core UNSAT, but two-copy OR hedge succeeds all 64 pairs. Answer-complete pruning tensorizes, not unsatisfiability.
3. [Fixed-product RUP](fixed-product-rup/source/README.md): exact 64765 clauses, 140562 RUP additions, final empty. No four-label fixed two-D5-table sign-linear gluing of an eleventh sign under the specified interface.
4. [Nonlinear mask-aware readout RUP](nonlinear-readout-rup/source/README.md): exact 23424 concrete AP injection gadgets; 63189 clauses and 95842 RUP additions, final empty. Even arbitrary nonlinear readout of the two *fixed* old D5 bits, full mask and extra sign cannot retain at most four labels across both signs per fixed full mask. It does not receive the remaining old signs. The independent review checked 46848 ordered AP gadgets in base 11.

**Scope:** no general D11 impossibility, no different D5 tables or richer summaries ruled out, no bound for unrestricted good4, h(N) or C4c, no new Lean, registry or peer-review claim. The first hedge result does not establish general extension; the later two proofs address more complete but different fixed interfaces.

Reproduce `python replay.py` with Python3 and Rust compiler. It verifies all original and independent review bytes, runs the two finite scripts and both standalone exact encoding/RUP replays without any SAT solver. Compressed proofs are included exactly; no binary or decompressed proof. Historical independent fixed-product script uses original packet layout; its recorded review is retained and the reproduced source verifier is portable. Optional Minisat script is historical only and not required.
