# Monochromatic cliques from binary pairings

Mack Grenfell · 20 December 2026 · [Read the paper](output/pdf/main.pdf)

Give each vertex a pair of binary vectors with dot product one. Between two vertices there are two cross dot products. Does it help to reverse their order on some edges, or to change how the two bits determine the colour?

In dimension $k-1$, the sharp worst-case sample size for a monochromatic clique of order $k$ is $(k/e)2^{(k-1)/2}$ to leading order. Every orientation fixed before sampling and every common randomized rule on the two bits obeys the upper bound. The rule can change with $k$. The transitive orientation and the first bit give the matching example.

The ordered construction and lower side are due to [Domagoj Bradač, Section 3](https://arxiv.org/abs/2605.28793v3). This paper studies the converse. The conclusion concerns typical random samples and leaves the general diagonal Ramsey lower bound open.

## Reproduction

Compile [main.tex](main.tex) three times with pdfLaTeX. From a Lean 4.35.0 project with matching Mathlib, run `lake env lean Checks.lean`. Run `python3 -B border.py` using Python 3.10 or later. Compare with [checks.log](checks.log). The release files can be verified with `shasum -a 256 -c SHA256SUMS`.

* [Checks.lean](Checks.lean) proves a nesting property of tournament cuts, cancellation of the colour likelihood, and two exponent identities.
* [border.py](border.py) checks the two variations of a three-state support and the determinant argument on every nonidentity unit-diagonal binary minor of orders two through four. It enumerates the remaining incident bits for a selected pair of entries.

The main theorem relies on a written proof. AI generated the research and manuscript under Mack Grenfell’s direction. No human verification, peer review or priority claim.
