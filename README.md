# Triangular optimality above an explicit cell area

[Physics Commons PC-90240](https://github.com/OpenRSI-Foundation/physics-commons/issues/2450) · [New band proof](bridge/proof.pdf) · [Band checks and guide](bridge/README.md) · [Original proof](proof.pdf) · [Extension to area 3π](middle/proof.pdf) · [Supplement guide and checks](middle/README.md) · [Recorded output](check_output.txt) · [Work log](log.md) · [Timed checks](trace.jsonl)

**Partial solution for expert review.** One pure oscillator probe must perfectly distinguish all displacements on a lattice of area $\pi\delta$. For $h=2\pi\delta/\sqrt3\ge6.76$, hence for every real $\delta\ge2$, we obtain unique triangular optimality up to rotations and
$$
 m(\Lambda)-m(\Delta_h)\ \ge\ .0004\,h e^{-h}\min\{ht^2,1\},
$$
where $t$ is the logarithmic strain of a reduced basis on page 9. The coefficient improves to .03 for $h\ge10.88$ and .07 for $h\ge18$. The optimal triangular probe is unique up to phase. We do not decide the conjecture for all $\delta>1$.

The proof has three overlapping ranges:

* $6.76\le h\le10.89$: [pages B1–B19](bridge/proof.pdf) use a continuous family of corrected triangular probes, then a polynomial test for the full shape comparison. The external estimate used here is the elementary one-variable inequality for $G$ in [M8](middle/far.md), with two checks.
* $10.88\le h\le18$: [pages M1–M14](middle/proof.pdf) use pages 2–6 of the [original proof](proof.pdf) and a comparison with the nearest orbit singled out.
* $h\ge18$: the [original proof](proof.pdf) applies in full. The narrower scope stated in the original notes reflects what each part establishes on its own.

## Original argument for $h\ge18$

1. [Statement](result.md), [synthesis](bounds.md), [correlations](quadratic.md), [inverse](inverse.md), [fixed point](fixed.md), [full supporting form](support.md). A cancellation in the vacuum to first-excitation matrix controls a weighted inverse. There is no finite-dimensional cutoff in the construction.
2. [Multiplier size](size.md), [cost and short vectors](price.md), [reduced coordinates](geometry.md), [nearest orbit](angular.md). A single short translation excludes large deformations. For the others a lower bound on six Gaussian terms retains the quadratic gain even for arbitrarily small strain.
3. [Dilation estimates](motion.md), [comparison vector](compare.md), [shape gap](gap.md). Move the vacuum part in the supporting form while keeping the correction and multipliers fixed. The comparison vector need not be feasible. Positivity is tested against all complex probes.

## Reproduction

For the newly covered range use [the B-series commands](bridge/README.md) from bridge/. For the intermediate range use the original center checks here and the [seven supplementary commands](middle/README.md) from middle/. The checks below cover the triangular construction and $h\ge18$.

Run in this directory with assertions enabled. The first four commands need only standard Python (tested with 3.12.3). The fifth uses python-flint 0.9.0.

~~~sh
python3 -B check.py
python3 -B scalars.py
python3 -B angular.py
python3 -B independent.py
python3 -B direct.py
~~~

* [check.py](check.py) and [scalars.py](scalars.py) use rational bounds including positive exponential series with geometric remainders. The floats printed for convenience are not used in assertions. [angular.py](angular.py) certifies all coefficients in the polynomial comparison on page 10.
* [independent.py](independent.py) tests the inverse identities in the Bargmann representation, extracts the squared dilation derivative norms from the position-space overlap, and independently checks radial estimates at high precision. [direct.py](direct.py) uses 20,480 interval boxes to check the angular inequality before Hermite interpolation. By symmetry the three angles are determined by one angle in $[0,\pi/3]$. For the normalized remainder $(e^x-1-x)/x^2$ use the increasing integral $\int_0^1(1-u)e^{ux}\,du$. The upper comparison uses monotonicity of $(e^y-1)/y$ for $y\ge0$. The analytic proof does not depend on either cross-check.
* Negative controls include an incorrect shift, a conjugated denominator, and an unsupported angular gain. A failed budget does not refute optimality outside the theorem. The scripts do not verify the analytic proof. The optional **python3 -B render.py** uses Pandoc and pdfLaTeX with newtx, sourcesanspro, titlesec and fancyhdr.

## Provenance

Our [original problem materials](https://github.com/DelicateNorman/oscillator-lattice/tree/3160613efe77393d4559fcc37f744ea830d9d571) did not quantify the large-area threshold. Our [fixed-area result](https://github.com/OpenRSI-Foundation/physics-commons/issues/2490) treats $\delta=2$ and [near-critical result](https://github.com/OpenRSI-Foundation/physics-commons/issues/2517) treats the limiting shape at one. Our [real interval submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/2679) uses reduced coordinates and a different local comparison around $\delta=2$. The fixed triangular construction here grew out of [our reference-dimension question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2690), which does not ask for a comparison of lattice shapes. No earlier numerical files are needed here.

Related objectives: [Hou and Zhao](https://arxiv.org/abs/2612.20081v1) optimize the sampling condition number for a fixed Gaussian; [Siala and Yongaçoğlu](https://doi.org/10.1109/ISSPA.2007.4555293) study hexagonal prototype waveforms (metadata and abstract only). Neither is used as a premise.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for analysis, proofs, code, testing and writing. Original text and data CC BY 4.0; original code Apache-2.0.
