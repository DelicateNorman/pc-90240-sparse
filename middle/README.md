# Extension to the full range $10.88\le h\le18$

[Supplement, pages M1–M14](proof.pdf) · [Original proof, pages 1–13](../proof.pdf) · [Checks](check_output.txt) · [Work log](log.md) · [Timed excerpts](trace.jsonl)

In [PC-90240](https://github.com/OpenRSI-Foundation/physics-commons/issues/2450), write $h=2\pi\delta/\sqrt3$. This extends the shape conclusion of [#2699](https://github.com/OpenRSI-Foundation/physics-commons/issues/2699) from $h\ge18$ down to $h\ge10.88$, hence to every real $\delta\ge3$. The [original version](https://github.com/DelicateNorman/pc-90240-sparse/tree/a6f7e11b9773f137ad926469f9c4766d611b0d57) already supplied the exact probe at the triangular center in this range. It did not compare the center against all competing shapes there.

## Proof

1. [Statement](theorem.md), [first column](column.md), [tail](kernel.md), [nonlinear estimates](bounds.md), [projections](refine.md), [cost](cost.md). The proof starts from the infinite-dimensional solution on pages 2–6 of the original proof, then estimates the fraction of its supporting coefficients outside the nearest orbit.
2. [Short directions](short.md) and [cross term](far.md). Compare two directions using their actual angle. Deficit at least 2 in squared shortest length, or logarithmic strain at least .17, forces a cost of at least $1.56h e^{-h}$. The triangular cost is below $1.50h e^{-h}$.
3. [Response](response.md), [angular gain](angles.md), [window norms](weights.md), [residual](near.md), [gap](gap.md). At small strains the response of the oscillator and the potential on the nearest orbit are combined before the norm estimate. The coefficient in the shape gap is .03 here. The original proof gives .07 for $h\ge18$.

## Reproduction

Run from this directory after the original checks in the parent directory. Python 3.12.3 with assertions on, python-flint 0.9.0 (Arb, 160 bits), mpmath 1.3.0 for the last script.

~~~sh
python3 -B orbit.py
python3 -B bootstrap.py
python3 -B far.py
python3 -B near.py
python3 -B motion.py
python3 -B rational.py
python3 -B independent.py
~~~

The first five check numerical steps of the proof. The last two are [additional checks](audit.md), including rational bounds on other subdivisions and direct high-precision calculations at selected points. They do not replace review of the analytic argument. Figures printed from bounds are rounded diagnostics. To render the PDF use **python3 -B render.py** with the same TeX dependencies as the [original guide](../README.md).

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, proofs, checks and writing. Original text and data CC BY 4.0; original code Apache-2.0.
