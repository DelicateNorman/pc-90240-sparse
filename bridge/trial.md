# Trial data at the triangular lattice

Use inner products linear on the right. Set $H=2N+1=Q^2+P^2$, $Q=(a+a^\dagger)/\sqrt2$, $P=(a-a^\dagger)/(i\sqrt2)$. Use $\|\cdot\|_H$ for the form norm $\|H^{1/2}\cdot\|$, $\|\cdot\|$ for Hilbert norm and $|\cdot|$ for the sequence $\ell^2$ norm. For $p=(i,j)$, set
$$
 z_p=i+\omega j,\qquad \lambda_p=\sqrt h\, z_p,\quad
 W_p=W_{\lambda_p},\quad D_p=1+2|\lambda_p|^2.
$$
Include the origin in all arrays. Use the same definitions as in [our interval argument](https://github.com/OpenRSI-Foundation/physics-commons/issues/2679):
$$
 \Gamma(v,w)_p=\langle W_p v,w\rangle,\quad
 V(c)=\sum_p c_p W_p,\qquad U_v c=V(c)v.
$$

In strip $i=0,\ldots,13$ write $\sqrt h=(105+2i+s)/40$, $-1\le s\le1$. Each strip of [data.json](data.json) gives eight rows of 33 integers. Divide by $10^{16}$ and take successive rows as coefficients of $s^0,\ldots,s^7$. Read the resulting list as:

* The 24 real coefficients of $u$ at levels $0,6,\ldots,138$.
* A scalar $E$ and eight potential values $c_p$, each used at every point in a dihedral orbit with representative
$$
 (1,0),(1,1),(2,0),(2,1),(3,0),(2,2),(3,1),(4,0)
$$
in that order. Other entries including $c_0$ are zero.

Set $S=H+V(c)-E$. With $e_0$ the unit array at the origin, the two trial defects are $Su$ and $(\Gamma(u,u)-e_0)/2$. We will correct **both**, including the normalization and the multiplier at zero. We need no compatibility of the two polynomials at a strip endpoint: either suffices there.
