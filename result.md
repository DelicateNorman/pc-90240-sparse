# The optimal displacement lattice above an explicit area

**Xinglang Zhang** (Independent Researcher), **Zhiqing Cui** (HKUST)

Partial solution to [Physics Commons PC-90240](https://github.com/OpenRSI-Foundation/physics-commons/issues/2450).

Let $g=|0\rangle$ be the oscillator vacuum, $N=a^\dagger a$, $[a,a^\dagger]=1$, $W_z=\exp(za^\dagger-\bar z a)$. For a lattice $\Lambda$ let $m(\Lambda)$ denote the infimum of $\langle N\rangle$ over all finite-energy unit vectors with simultaneous zeros of $\langle W_z\rangle$ at its nonzero points. Put
$$
 h=2\pi\delta/\sqrt3,\quad \Delta_h=\sqrt h(\mathbb Z+e^{i\pi/3}\mathbb Z),
 \qquad m_*=m(\Delta_h).
$$

**Theorem.** At cell area $\pi\delta$ with $h\ge18$, in particular for every real $\delta\ge5$, the triangular lattice is uniquely optimal up to rotations. In terms of the reduced strain $t$ on page 9,
$$
 m(\Lambda)-m_*\ \ge\ .07\, h e^{-h}\min\{ht^2,1\}.
$$
The triangular optimizer is unique up to phase; in fact pages 2–6 prove this last statement for $h\ge10.88$, without the shape claim below 18. The entire all-area problem is not solved here.

Our [original analysis](https://github.com/DelicateNorman/oscillator-lattice/blob/3160613efe77393d4559fcc37f744ea830d9d571/inverse.md) had no explicit large-area threshold. We now bound the triangular inverse using a cancellation and compare shapes by moving only the vacuum part in a supporting form.

## Conventions

Set $A=2N$, $H=A+1$, $x=|z|^2$. Inner products are linear on the right. Arrays have norm $|\cdot|$ in $\ell^2$ on the **nonzero** triangular lattice. Write
$$
 U_v b=\sum_z b_z W_z v,\quad
 V(b)=\sum_z b_z W_z,\quad
 \Gamma(v,w)_z=\langle W_z v,w\rangle .
$$
We first solve $(A+V(b))w=\mu w$ and $\Gamma(w,w)=0$ with $w=g+u$, $u\perp g$, normalizing last.
