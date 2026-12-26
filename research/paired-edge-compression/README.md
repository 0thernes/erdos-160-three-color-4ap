# Paired-edge compression and realized stamp barrier (development proof packet)

See paired-edge-compression.pdf and .tex for the full mathematical note and CLAIMS.md for exact status. This is an additive development research packet. No new release, DOI, SWHID or leaderboard change is asserted.

## Portable replay

Use Python 3.12 and Rust stable. From this directory run:

1. python compress.py (reconstructs complete residual digit events and writes color-129-2.txt, color-257-2.txt)
2. python merge-singletons.py (writes merged-129-2.txt, merged-257-2.txt)
3. rustc -O verify-degrees.rs -o verify-degrees ; run verify-degrees for each of the four witnesses above and compare degrees-result.csv (four-set incidence counts occurrences, safely overcounting deduplicated sets).
4. rustc --edition 2021 -O resample-quotient.rs -o resample-quotient ; run resample-quotient color-129-2.txt 2492 lll-129 and resample-quotient color-257-2.txt 5026 lll-257. Deterministic sorted-variable resampling, with 50,000 step guard; achieved 56 and 194 resamples, respectively.
5. rustc -O verify-full.rs -o verify-full ; run verify-full on all six color assignments. It tests every actual proper integer 4AP directly with no imported theorem oracle.
6. python verify-scope.py (binary parity finite sweep, actual base range, exact comparison, independent quotient maps). Its JSON should match scope-result.json.
7. Lean arithmetic source, build and fresh receipt: see LEAN-RECEIPT.md. No Mathlib required for the standalone arithmetic file.

The finite proofs do not rely on raw cached event lists. All source inputs in source-receipts.json are pinned. No third-party source bodies are copied here. Finite colors are not global minima (except extra palette in explicitly scoped base-preserving instances).

The final separate AI review seal is 312d9579b8704531a935267f375fa400e044bb0f944c287f49111323de0ee188; the original private source packet manifest was a46aa8c3312a8eb68c8e6b6622fbd1c17bdc7eec2f5736b949336acf3827a57d. The public-safe projection includes its exact reconciliation JSON, a review summary, and portable independent replay algorithm verify-independent.py. Source/witness line ending normalization is transport-only; any script-path adaptation is explicit. This is independent AI mathematical/computational red-team review, not external peer review.
