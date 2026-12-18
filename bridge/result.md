# Minimum photon cost across a continuous band of cell areas

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)

Further partial solution to [Physics Commons PC-90240](https://github.com/OpenRSI-Foundation/physics-commons/issues/2450) in [#2699](https://github.com/OpenRSI-Foundation/physics-commons/issues/2699). The notation B1, B2, ... refers to this note.

For the oscillator $[a,a^\dagger]=1$, $N=a^\dagger a$, $W_z=\exp(za^\dagger-\bar z a)$, let $m(\Lambda)$ be the infimum of $\langle N\rangle$ over finite-energy complex unit probes with $\langle W_z\rangle=0$ for every nonzero $z\in\Lambda$. Write
$$
 h=2\pi\delta/\sqrt3,\quad \omega=e^{i\pi/3},\quad
 \Delta_h=\sqrt h\,(\mathbb Z+\omega\mathbb Z),\quad m_*=m(\Delta_h).
$$
**Theorem.** For every lattice of area $\pi\delta$ with $6.76\le h\le10.89$, the unique minimizing shape up to rotations is triangular, with a unique minimizing probe up to phase. In fact, with $t$ the reduced logarithmic strain on B10,
$$
 m(\Lambda)-m_*\ge .0004\,h e^{-h}\min\{ht^2,1\}.
$$
There is no rationality condition on the area, symmetry assumption on the probe, or cutoff on the modes. Together with [the previous result](https://github.com/DelicateNorman/pc-90240-sparse/tree/555ab9154c61347cd69ec041a78a9989f0fcdb18) starting at $h=10.88$, this gives the bound for **all $h\ge6.76$**, in particular every real $\delta\ge2$.

## Method

B2–B9 give a uniform correction of a piecewise polynomial probe and potential to an exact solution of the infinite equations. B10–B13 compare shapes by a supporting operator and remove the quadratic zero at the triangle before approximation. B14–B18 prove strict separation by a finite polynomial certificate with explicit operator errors. We do not settle the question down to $\delta=1$.
