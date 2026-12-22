# Prime peaks and a proof of Benfield and Lippard's oscillation conjecture

**Authors:** Haobo Ma, Wenlin Zhang

We prove Benfield and Lippard’s Conjecture 10.5 (§10.1, p. 10, arXiv:2404.08193v2) by combining a count in residue classes with Jeffrey Zeng’s bound for odd exponents (Erdős Problems, problem 769, claim 132, 24 July 2026). The number of stable exceptions to representation by sums of positive powers has a strict local maximum at p−1 for every prime p≥7. Its value there is (p−1)p^(p−1)/2 + O(p^(p−2)). The ratio to either neighbor grows faster than any fixed exponential in p.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25501167](https://doi.org/10.5281/zenodo.25501167)
- Concept DOI: [https://doi.org/10.5281/zenodo.25501166](https://doi.org/10.5281/zenodo.25501166)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [benfield-lippard-2025-exception-set-oscillation](https://mathesis-omega-research.apps.chrono-ai.fun/papers/benfield-lippard-2025-exception-set-oscillation?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Prime peaks and a proof of Benfield and Lippard's oscillation conjecture. Mathesis, version 2. https://doi.org/10.5281/zenodo.25501167

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/daf186cf68fbe752c9843d18f12b2df5819baf86/D5/S3/Arith/Additive/BenfieldLippard/Result.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
