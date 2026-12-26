# Exact Lean arithmetic support

Normalized source BaseStampArithmetic.lean SHA-256 637c987af2a222248498a97a9a938db1642e3a147f32ca70344ada7e8cd1fc8c. Lean 4.36.0 (commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9), no Mathlib. Ordinary build exit0; fresh leanchecker --fresh BaseStampArithmetic exit0 on exact module. Locally generated olean SHA 85d930f99f7e74764f6e25c594ca8e202eb4b175d183ca0f0f1cd933be95cff7; compiler log SHA c8ebd7fb97083e1bc3d87ddf215ac3908220dd4603d2f3a304fb97fc89feb88c. Olean retained privately outside this sealed source packet.

Named axioms:
- Erdos160.BaseStamp.half_step_span: propext, Quot.sound
- Erdos160.BaseStamp.odd_cyclic_count_impossible: propext, Quot.sound
- Erdos160.BaseStamp.exact_log_comparison: axiom-free
- Erdos160.BaseStamp.coefficient_comparison: axiom-free

These are arithmetic support lemmas only. The actual cyclic window reindexing, base range counting, graph orientation, probabilistic quotient lemma, and all asymptotics remain analytical, not full Lean formalizations.
