# Triangular optimality down to area $3\pi$

**Xinglang Zhang** (Independent Researcher), **Zhiqing Cui** (HKUST)

Supplement to [Physics Commons PC-90240, #2699](https://github.com/OpenRSI-Foundation/physics-commons/issues/2699). Ordinary page numbers refer to the [original proof](https://github.com/DelicateNorman/pc-90240-sparse/blob/a6f7e11b9773f137ad926469f9c4766d611b0d57/proof.pdf), included one directory above. Pages here have prefix M.

**Additional theorem.** For $10.88\le h=2\pi\delta/\sqrt3\le18$ and every lattice of area $\pi\delta$,
$$
 m(\Lambda)-m(\Delta_h)\ge .03h e^{-h}\min\{ht^2,1\}.
$$
Here $m$ minimizes mean input photon number over complex unit probes with zero expectations at all nonzero lattice shifts. The triangle is $\Delta_h=\sqrt h(\mathbb Z+e^{i\pi/3}\mathbb Z)$. As on page 9, order a reduced basis with a shortest vector first and nonnegative projection up to half its length, reflecting if needed. If $T$ sends the triangular basis to it, $T^\top T$ has eigenvalues $e^{\pm t}$, $t\ge0$.

Combining with page 1 gives the bound for **all** $h\ge10.88$, hence for all real $\delta\ge3$. The stronger $.07$ in the old range $h\ge18$ still applies. Only rotations of the triangle attain equality of costs, and its optimal probe is unique up to phase by page 6. The full question down to $\delta>1$ remains open here.

## Inputs

Use pages 2–6 for the exact triangular solution and the coordinate and dilation identities on page 9. We do not assume the old $h\ge18$ estimates in the middle range. Set $A=2N$, $H=A+1$, $g=|0\rangle$, $W_z=\exp(za^\dagger-\bar z a)$. The solution is $w=g+u$ with $u$ real in number levels $6,12,\ldots$, and
$$
 V=\sum_{z\ne0} b_z W_z,\qquad (A+V)w=\mu w,\qquad m(\Delta_h)=\mu/2.
$$
The coefficients are real and dihedrally invariant. Their $\ell^2$ norm is $\beta=|b|$.
