# Verification scope and checks

See [commands](README.md), [input](data.json) and [recorded outputs](check_output.txt). Assertions must be enabled.

* [center.py](center.py) checks the trial bounds, full oscillator residual, weighted overlap residual and its tail, and interpolation estimates. The reported two maxima per strip are **node bounds**; B5–B6 explain extension to the continuum.
* [margins.py](margins.py) uses real balls for the scalar inequalities. For B11 use also [the previous bound on $G$](../middle/far.py) and its [independent check](../middle/rational.py).
* [shape.py](shape.py) constructs the finite responses afresh and certifies the polynomial inequalities. The dyadic choices need not be unique. All estimates use the actual response chosen.
* [cross.py](cross.py) is a separate numerical diagnostic. It evaluates direct generalized Laguerre matrix entries, summing the rotated shifts separately. At 42 points (including both ends of every strip) it checks the center residual with outputs through 864 and computes the weighted error directly on 547 points. It also tests 20 shape responses with nontrivial phases, including the undeformed case, by direct matrix multiplication and finite diagonalization. For positive deformation it expands the Rayleigh numerator independently, accounting for the trial center defect. The samples are not used to establish uniformity.
* [controls.py](controls.py) rejects eight modified trial data and a response reduced to order zero. The direct calculation also rejects a missing $dE_*w$ term. These failures do not assert any failure of optimality.
* [sample.py](sample.py) describes how the trial polynomials were selected by finite sector optimization and interpolation. Floating search is not an input to the proof once the integer coefficients are fixed.

This extends the range of the shape comparison from $h\ge10.88$ to $h\ge6.76$. The methods build on our [narrow interval solution](https://github.com/OpenRSI-Foundation/physics-commons/issues/2679) but require none of its numerical tables. The previously proved stronger gap estimates at larger areas continue to apply.
