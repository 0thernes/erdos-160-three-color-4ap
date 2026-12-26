# Lean arithmetic verification receipt

The exact standalone source ParameterArithmetic.lean provides the natural-number elimination underlying the quartic cost argument and its generalized power-law algebra. It does not formalize the real analytic radius, logarithm, entropy, geometry, probabilistic existence, rank or asymptotic proof.

- Lean 4.36.0, x86_64-w64-windows-gnu, Lean commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, no Mathlib.
- Normalized LF source SHA-256 a7bcd1308ebfb2072f0bd8a322c3d53a8c0999b44d29a40071bdb70cf90b4b96.
- Exact locally generated .olean SHA-256 c5d91b337c5bbaf19e09203a33239c96fdf6ae15b239ff368db47040638f37f7; local compiler output SHA-256 da8d6214651241b3a39569e1d42bc7c6378a7286eb238944f592f7379e52105f. Binary retained in private evidence, not a published source artifact.
- Ordinary build exit 0 on these exact normalized bytes; fresh independent leanchecker exit 0 on this module.
- Named axiom audit:
  - Erdos160.ParameterFrontier.palette_quartic_budget: [propext]
  - Erdos160.ParameterFrontier.abstract_power_elimination: [propext]
  - Erdos160.ParameterFrontier.radius_constant: no axioms.

Replay in a clean folder with the specified Lean toolchain: compile ParameterArithmetic.lean with lean -o ParameterArithmetic.olean ParameterArithmetic.lean; set LEAN_PATH to the folder, then run leanchecker --fresh ParameterArithmetic. The named source contains its print-axioms commands. Do not extrapolate this receipt to the full parameter frontier theorem or the separate external/own upper proofs. The manuscript remains an independent analytical proof with this limited arithmetic support.
